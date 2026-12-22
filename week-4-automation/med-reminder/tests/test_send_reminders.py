"""Tests for send_reminders.py. Run: python3 -m unittest discover week-4-automation/med-reminder/tests"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import send_reminders as sr  # noqa: E402

TZ = ZoneInfo("Asia/Kolkata")
SCHEDULE = {
    "status": "approved",
    "timezone": "Asia/Kolkata",
    "start_date": "2026-12-21",
    "slot_times": {"morning": "08:00", "night": "20:00", "bedtime": "22:00"},
    "medicines": [
        {"name": "Tab. A 500 mg", "slots": ["morning", "night"], "days": "daily",
         "instructions": "after food", "duration": "30 days"},
        {"name": "Tab. B 5 mg", "slots": ["morning"], "days": "daily", "duration": "30 days"},
        {"name": "Cap. D3", "slots": ["morning"], "days": ["sun"], "duration": "8 weeks"},
        {"name": "Tab. C 10 mg", "slots": ["bedtime"], "days": "daily", "duration": "30 days"},
    ],
}


def at(text: str) -> datetime:
    return datetime.fromisoformat(text).replace(tzinfo=TZ)


def names(due: dict, slot: str) -> list[str]:
    return [m["name"] for m in due.get(slot, [])]


class DueReminders(unittest.TestCase):
    def test_morning_slot_weekday(self):  # 2026-12-22 is a Tuesday
        due = sr.due_reminders(SCHEDULE, at("2026-12-22T08:07"))
        self.assertEqual(names(due, "morning"), ["Tab. A 500 mg", "Tab. B 5 mg"])

    def test_weekly_dose_only_on_its_day(self):  # 2026-12-27 is a Sunday
        due = sr.due_reminders(SCHEDULE, at("2026-12-27T08:00"))
        self.assertIn("Cap. D3", names(due, "morning"))

    def test_nothing_outside_slot(self):
        self.assertEqual(sr.due_reminders(SCHEDULE, at("2026-12-22T08:15")), {})
        self.assertEqual(sr.due_reminders(SCHEDULE, at("2026-12-22T07:59")), {})

    def test_bedtime_separate_from_night(self):
        self.assertEqual(names(sr.due_reminders(SCHEDULE, at("2026-12-22T20:10")), "night"),
                         ["Tab. A 500 mg"])
        self.assertEqual(names(sr.due_reminders(SCHEDULE, at("2026-12-22T22:00")), "bedtime"),
                         ["Tab. C 10 mg"])

    def test_course_ends_after_duration(self):
        # Day 30 counted from 2026-12-21 is 2027-01-19 (last day); 2027-01-20 is over.
        self.assertTrue(names(sr.due_reminders(SCHEDULE, at("2027-01-19T08:00")), "morning"))
        self.assertEqual(sr.due_reminders(SCHEDULE, at("2027-01-20T20:00")), {})

    def test_weekly_course_runs_eight_weeks(self):
        self.assertIn("Cap. D3", names(sr.due_reminders(SCHEDULE, at("2027-02-14T08:00")), "morning"))
        self.assertEqual(sr.due_reminders(SCHEDULE, at("2027-02-21T08:00")), {})

    def test_no_start_date_keeps_running(self):
        no_start = {**SCHEDULE, "start_date": None}
        self.assertTrue(sr.due_reminders(no_start, at("2027-06-01T08:00")))

    def test_message_text(self):
        msg = sr.format_message("morning", SCHEDULE["medicines"][:1], "08:00")
        self.assertTrue(msg.startswith("💊 Good morning! Time for your medicines (8:00 AM)"))
        self.assertIn("• Tab. A 500 mg, after food", msg)  # name and instructions verbatim
        self.assertIn("Demo reminder", msg)

    def test_preview_sends_real_slot_now_and_respects_weekdays(self):
        weekly = {**SCHEDULE, "medicines": SCHEDULE["medicines"] + [
            {"name": "Cap. D3", "slots": ["morning"], "days": ["sun"]}]}
        tuesday = sr.preview_message(weekly, "morning", at("2026-12-22T16:30"))  # any time of day
        self.assertTrue(tuesday.startswith("🧪 TEST PREVIEW"))
        self.assertIn("Good morning! Time for your medicines (8:00 AM)", tuesday)
        self.assertNotIn("Cap. D3", tuesday)  # Sunday-only medicine not on a Tuesday
        self.assertIn("Cap. D3", sr.preview_message(weekly, "morning", at("2026-12-27T16:30")))
        self.assertIsNone(sr.preview_message({**SCHEDULE, "medicines": []}, "morning", at("2026-12-22T16:30")))

    def test_greeting_and_12_hour_time_per_slot(self):
        self.assertIn("Good evening! Time for your medicines (8:00 PM)",
                      sr.format_message("night", [], "20:00"))
        self.assertIn("Good night!", sr.format_message("bedtime", [], "22:00"))
        self.assertEqual(sr.clock_12h("12:30"), "12:30 PM")
        self.assertEqual(sr.clock_12h("00:15"), "12:15 AM")


class Payload(unittest.TestCase):
    ENV = {"TWILIO_WHATSAPP_FROM": "whatsapp:+10000000000", "REMINDER_TO": "whatsapp:+910000000000"}

    def setUp(self):
        self._saved = {k: os.environ.get(k) for k in [*self.ENV, "TWILIO_CONTENT_SID"]}
        os.environ.update(self.ENV)
        os.environ.pop("TWILIO_CONTENT_SID", None)

    def tearDown(self):
        for k, v in self._saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def test_free_text_without_template(self):
        payload = sr.build_payload("hello", at("2026-12-22T08:00"))
        self.assertEqual(payload["Body"], "hello")
        self.assertNotIn("ContentSid", payload)

    def test_trial_template_sends_no_variables(self):
        os.environ["TWILIO_CONTENT_SID"] = "HXtest"
        payload = sr.build_payload("hello", at("2026-12-22T08:05"))
        self.assertEqual(set(payload), {"From", "To", "ContentSid"})  # what the trial allows

    def test_template_with_variables(self):
        os.environ["TWILIO_CONTENT_SID"] = "HXtest"
        os.environ["TWILIO_TEMPLATE_VARIABLES"] = "1"
        self.addCleanup(os.environ.pop, "TWILIO_TEMPLATE_VARIABLES", None)
        body = sr.format_message("morning", SCHEDULE["medicines"][:2])
        payload = sr.build_payload(body, at("2026-12-22T08:05"))
        self.assertNotIn("Body", payload)  # trial accounts reject free text
        self.assertEqual(payload["ContentSid"], "HXtest")
        variables = json.loads(payload["ContentVariables"])
        self.assertEqual(variables["1"], "Tue 22 Dec")
        self.assertIn("08:05", variables["2"])
        self.assertIn("Tab. A 500 mg, after food", variables["2"])
        self.assertNotIn("Demo reminder", variables["2"])

    def test_template_keeps_single_line_test_message(self):
        variables = sr.template_variables("Connection works.", at("2026-12-22T08:05"))
        self.assertIn("Connection works.", variables["2"])


class ApprovalGate(unittest.TestCase):
    def run_script(self, schedule: dict, now: str) -> subprocess.CompletedProcess:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(schedule, f)
        env = {k: v for k, v in os.environ.items() if not k.startswith("TWILIO")}
        env.update({"SCHEDULE": f.name, "NOW": now, "DRY_RUN": "1"})
        return subprocess.run([sys.executable, str(HERE / "send_reminders.py")],
                              env=env, capture_output=True, text=True)

    def test_accepts_schedule_approved_by_merge(self):
        result = self.run_script({**SCHEDULE, "status": "approved-by-merge"}, "2026-12-22T08:00")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_refuses_unapproved_schedule(self):
        result = self.run_script({**SCHEDULE, "status": "proposed"}, "2026-12-22T08:00")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing to send", result.stderr)

    def test_dry_run_prints_instead_of_sending(self):
        result = self.run_script(SCHEDULE, "2026-12-22T08:00")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("[dry run] would send", result.stdout)

    def test_repo_schedule_is_valid_and_demo_only(self):
        sample = json.loads((HERE / "schedule.json").read_text())
        self.assertIn(sample["status"], ("proposed", *sr.APPROVED_STATUSES))
        self.assertTrue(sample.get("demo_only"), "The repo schedule must be the demo sample.")
        for med in sample["medicines"]:
            self.assertTrue(set(med["slots"]) <= set(sample["slot_times"]), med["name"])

    def test_test_message_needs_no_schedule(self):
        env = {k: v for k, v in os.environ.items() if not k.startswith("TWILIO")}
        env.update({"TEST_MESSAGE": "1", "DRY_RUN": "1", "SCHEDULE": "/nonexistent.json"})
        result = subprocess.run([sys.executable, str(HERE / "send_reminders.py")],
                                env=env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("would send test message", result.stdout)




class PhoneNumbers(unittest.TestCase):
    def test_adds_whatsapp_prefix_and_cleans_formatting(self):
        for raw in ["+14155238886", "whatsapp:+14155238886", "+1 (415) 523-8886", " 14155238886 "]:
            self.assertEqual(sr.whatsapp_number(raw), "whatsapp:+14155238886", raw)

    def test_config_check_accepts_numbers_without_prefix(self):
        saved = {k: os.environ.get(k) for k in ("TWILIO_WHATSAPP_FROM", "REMINDER_TO")}
        try:
            os.environ.update({"TWILIO_WHATSAPP_FROM": "+14155238886", "REMINDER_TO": "+919876543210"})
            report = "\n".join(sr.config_report())
            self.assertIn("TWILIO_WHATSAPP_FROM: ok", report)
            self.assertIn("REMINDER_TO: ok", report)
        finally:
            for k, v in saved.items():
                os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)


class Telegram(unittest.TestCase):
    TOKEN = "123456789:" + "A" * 35

    def setUp(self):
        self.env = {k: os.environ.get(k) for k in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID")}
        os.environ["TELEGRAM_BOT_TOKEN"] = self.TOKEN
        os.environ["TELEGRAM_CHAT_ID"] = "987654321"
        self.sent = []

        class FakeResponse:
            def __enter__(s): return s
            def __exit__(s, *a): return False
            def read(s): return b'{"ok": true, "result": {"message_id": 42}}'

        def fake_urlopen(request, timeout=0):
            self.sent.append((request.full_url, request.data.decode()))
            return FakeResponse()
        self.real_urlopen = sr.urllib.request.urlopen
        sr.urllib.request.urlopen = fake_urlopen

    def tearDown(self):
        sr.urllib.request.urlopen = self.real_urlopen
        for k, v in self.env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def test_sends_full_medicine_text_on_telegram(self):
        body = sr.format_message("morning", [{"name": "Tab. Metformin 500 mg", "instructions": "after food"}])
        self.assertEqual(sr.send_message(body), "Telegram message 42")
        url, data = self.sent[0]
        self.assertTrue(url.endswith("/sendMessage"))
        self.assertIn("Metformin", sr.urllib.parse.unquote_plus(data))  # the real text, not a template
        self.assertIn("chat_id=987654321", data)

    def test_config_report_checks_telegram_and_hides_values(self):
        report = "\n".join(sr.config_report())
        self.assertIn("channel: Telegram", report)
        self.assertIn("TELEGRAM_BOT_TOKEN: ok", report)
        self.assertIn("TELEGRAM_CHAT_ID: ok", report)
        self.assertNotIn(self.TOKEN, report)
        self.assertNotIn("TWILIO", report)

    def test_wrong_chat_id_is_reported(self):
        os.environ["TELEGRAM_CHAT_ID"] = "@me"
        self.assertIn("TELEGRAM_CHAT_ID: WRONG FORMAT", "\n".join(sr.config_report()))


if __name__ == "__main__":
    unittest.main()
