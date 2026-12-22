"""Send WhatsApp medicine reminders from an approved schedule.json (demo only).

Runs every 15 minutes (GitHub Actions). Each run handles the 15-minute slot it falls in,
so a reminder at 08:00 is sent by the run that lands between 08:00 and 08:14.

Standard library only. Configuration comes from environment variables:
  TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN  Twilio credentials (GitHub secrets)
  TWILIO_WHATSAPP_FROM                   e.g. whatsapp:+14155238886 (the sandbox number)
  REMINDER_TO                            e.g. whatsapp:+91XXXXXXXXXX (your own number)
  DRY_RUN=1                              print instead of sending (default if creds missing)
  NOW=2026-12-22T08:05                   override the current time (for testing)
"""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
SLOT_MINUTES = 15
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def load_schedule(path: Path) -> dict:
    schedule = json.loads(path.read_text())
    if schedule.get("status") != "approved":
        raise SystemExit(
            f"Refusing to send: schedule status is {schedule.get('status')!r}, not 'approved'. "
            "A human must check the schedule against the prescription and approve it first."
        )
    return schedule


def current_time(tz: ZoneInfo) -> datetime:
    override = os.environ.get("NOW")
    if override:
        return datetime.fromisoformat(override).replace(tzinfo=tz)
    return datetime.now(tz)


def slot_start(now: datetime) -> datetime:
    """Round down to the start of the 15-minute slot."""
    return now.replace(minute=now.minute - now.minute % SLOT_MINUTES, second=0, microsecond=0)


def still_active(med: dict, start_date: str | None, today: datetime) -> bool:
    """False once a course like "30 days" / "8 weeks" has ended (counted from start_date).

    With no start_date or an unreadable duration, the reminder keeps running: a human
    set the schedule, so we don't silently stop it.
    """
    duration = (med.get("duration") or "").split()
    if not start_date or len(duration) != 2 or not duration[0].isdigit():
        return True
    days = int(duration[0]) * {"day": 1, "days": 1, "week": 7, "weeks": 7}.get(duration[1].lower(), 0)
    if days == 0:
        return True
    elapsed = (today.date() - datetime.fromisoformat(start_date).date()).days
    return 0 <= elapsed < days


def due_reminders(schedule: dict, now: datetime) -> dict[str, list[dict]]:
    """Return {slot_name: [medicines]} for slots whose time falls in the current 15-min slot."""
    start = slot_start(now)
    today = DAYS[now.weekday()]
    start_date = schedule.get("start_date")
    due: dict[str, list[dict]] = {}
    for slot, hhmm in schedule["slot_times"].items():
        hour, minute = map(int, hhmm.split(":"))
        if (hour, minute - minute % SLOT_MINUTES) != (start.hour, start.minute):
            continue
        for med in schedule["medicines"]:
            days = med.get("days", "daily")
            if (slot in med["slots"] and (days == "daily" or today in days)
                    and still_active(med, start_date, now)):
                due.setdefault(slot, []).append(med)
    return due


def format_message(slot: str, meds: list[dict]) -> str:
    lines = [f"Medicine reminder ({slot}):"]
    for med in meds:
        note = f" ({med['instructions']})" if med.get("instructions") else ""
        lines.append(f"- {med['name']}{note}")
    lines.append("Demo reminder, as per the approved schedule.")
    return "\n".join(lines)


def template_variables(body: str, now: datetime) -> dict[str, str]:
    """Fit our message into Twilio's 2-variable trial template ({{1}} = date, {{2}} = details).

    Trial accounts may only send Twilio-provided templates, so the reminder text is
    squeezed into the template's two placeholders.
    """
    lines = body.splitlines()
    if len(lines) > 1:  # drop the demo footer line of a reminder
        lines = lines[:-1]
    details = " ".join(line.strip("- ") for line in lines)
    return {"1": f"{now:%a %d %b}", "2": f"{now:%H:%M}. {details}"[:1000]}


def build_payload(body: str, now: datetime) -> dict[str, str]:
    """Twilio request fields. With TWILIO_CONTENT_SID set, send a template (needed on trial
    accounts); otherwise send free text (works with an approved, non-trial WhatsApp sender)."""
    payload = {"From": os.environ["TWILIO_WHATSAPP_FROM"], "To": os.environ["REMINDER_TO"]}
    content_sid = os.environ.get("TWILIO_CONTENT_SID")
    if content_sid:
        payload["ContentSid"] = content_sid
        payload["ContentVariables"] = json.dumps(template_variables(body, now))
    else:
        payload["Body"] = body
    return payload


def send_whatsapp(body: str, now: datetime | None = None) -> str:
    sid = os.environ["TWILIO_ACCOUNT_SID"]
    token = os.environ["TWILIO_AUTH_TOKEN"]
    data = urllib.parse.urlencode(build_payload(body, now or datetime.now())).encode()
    req = urllib.request.Request(
        f"https://api.twilio.com/2010-04-01/Accounts/{sid}/Messages.json", data=data
    )
    req.add_header("Authorization", "Basic " + base64.b64encode(f"{sid}:{token}".encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)["sid"]
    except urllib.error.HTTPError as err:
        # Show Twilio's own reason (code, message, docs link); never the credentials.
        try:
            detail = json.load(err)
        except ValueError:
            detail = {}
        raise SystemExit(
            f"Twilio refused the message (HTTP {err.code}).\n"
            f"  Twilio error code: {detail.get('code')}\n"
            f"  Message: {detail.get('message')}\n"
            f"  How to fix: {detail.get('more_info')}\n"
            "  Common causes: a typo in a secret name or value, a missing 'whatsapp:' prefix, "
            "or your sandbox join has expired (send the join message again)."
        ) from None


def main() -> int:
    if os.environ.get("TEST_MESSAGE") == "1":
        # Connection check: sends a fixed message, no schedule or medicine involved.
        body = "Test from the med-reminder demo: WhatsApp connection works."
        if os.environ.get("DRY_RUN") == "1":
            print(f"[dry run] would send test message:\n{body}")
        else:
            print(f"Sent test message, Twilio message {send_whatsapp(body, datetime.now(ZoneInfo('Asia/Kolkata')))}")
        return 0

    path = Path(os.environ.get("SCHEDULE", HERE / "schedule.json"))
    schedule = load_schedule(path)
    now = current_time(ZoneInfo(schedule.get("timezone", "Asia/Kolkata")))
    creds = all(os.environ.get(k) for k in
                ("TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_WHATSAPP_FROM", "REMINDER_TO"))
    dry_run = os.environ.get("DRY_RUN") == "1" or not creds

    due = due_reminders(schedule, now)
    if not due:
        print(f"{now:%a %H:%M}: nothing due in this slot.")
        return 0
    for slot, meds in due.items():
        body = format_message(slot, meds)
        if dry_run:
            print(f"[dry run] would send at {now:%a %H:%M}:\n{body}\n")
        else:
            print(f"Sent {slot} reminder, Twilio message {send_whatsapp(body, now)}")
    return 0


def run() -> int:
    """Run main(); on GitHub, also show any failure reason on the run's summary page."""
    try:
        return main()
    except SystemExit as stop:
        if isinstance(stop.code, str) and os.environ.get("GITHUB_ACTIONS") == "true":
            print("::error title=med-reminder::" + stop.code.replace("\n", "%0A"))
            summary = os.environ.get("GITHUB_STEP_SUMMARY")
            if summary:
                with open(summary, "a") as f:
                    f.write("### ❌ med-reminder could not send\n\n```\n" + stop.code + "\n```\n")
        raise
    except KeyError as missing:
        raise SystemExit(f"Missing setting: {missing}. Check the GitHub secret names.") from None


if __name__ == "__main__":
    sys.exit(run())
