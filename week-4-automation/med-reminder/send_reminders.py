"""Send medicine reminders (Telegram or WhatsApp) from an approved schedule.json (demo only).

Runs every 15 minutes when the schedule is switched on (GitHub Actions). Each run handles the 15-minute slot it falls in,
so a reminder at 08:00 is sent by the run that lands between 08:00 and 08:14.

Standard library only. Configuration comes from environment variables:
  TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID   if both are set, send on Telegram (free, full text)
  otherwise WhatsApp via Twilio:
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
APPROVED_STATUSES = ("approved", "approved-by-merge")
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def load_schedule(path: Path) -> dict:
    schedule = json.loads(path.read_text())
    # "approved": a human set it. "approved-by-merge": Claude proposed it in a pull request and
    # a human merged it (Claude never merges). Anything else, e.g. "proposed", is refused.
    if schedule.get("status") not in APPROVED_STATUSES:
        raise SystemExit(
            f"Refusing to send: schedule status is {schedule.get('status')!r}, not approved. "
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
    due: dict[str, list[dict]] = {}
    for slot, hhmm in schedule["slot_times"].items():
        hour, minute = map(int, hhmm.split(":"))
        if (hour, minute - minute % SLOT_MINUTES) != (start.hour, start.minute):
            continue
        meds = meds_for_slot(schedule, slot, now)
        if meds:
            due[slot] = meds
    return due


def meds_for_slot(schedule: dict, slot: str, now: datetime) -> list[dict]:
    """Medicines for one slot on today's date: right weekday, course still running."""
    today = DAYS[now.weekday()]
    return [med for med in schedule["medicines"]
            if slot in med["slots"]
            and (med.get("days", "daily") == "daily" or today in med.get("days", []))
            and still_active(med, schedule.get("start_date"), now)]


def preview_message(schedule: dict, slot: str, now: datetime) -> str | None:
    """Today's real reminder for one slot, sent now and marked as a test. Changes nothing."""
    if slot not in schedule["slot_times"]:
        raise SystemExit(f"Unknown slot {slot!r}; use one of {', '.join(schedule['slot_times'])}.")
    meds = meds_for_slot(schedule, slot, now)
    if not meds:
        return None
    return ("🧪 TEST PREVIEW (sent now, not at the scheduled time)\n\n"
            + format_message(slot, meds, schedule["slot_times"][slot]))


GREETINGS = {"morning": "Good morning!", "afternoon": "Good afternoon!",
             "night": "Good evening!", "bedtime": "Good night!"}


def clock_12h(hhmm: str) -> str:
    """'08:00' -> '8:00 AM', '20:00' -> '8:00 PM'."""
    hour, minute = (int(x) for x in hhmm.split(":"))
    return f"{hour % 12 or 12}:{minute:02d} {'AM' if hour < 12 else 'PM'}"


def format_message(slot: str, meds: list[dict], slot_time: str | None = None) -> str:
    """The reminder text. Medicine names and instructions are copied exactly from the
    approved schedule (which copies the prescription); only the wording around them is ours."""
    when = f" ({clock_12h(slot_time)})" if slot_time else ""
    lines = [f"💊 {GREETINGS.get(slot, 'Hello!')} Time for your medicines{when}", ""]
    for med in meds:
        note = f", {med['instructions']}" if med.get("instructions") else ""
        lines.append(f"• {med['name']}{note}")
    lines += ["", "Reply ✅ once taken.", "(Demo reminder from an approved schedule)"]
    return "\n".join(lines)


def template_variables(body: str, now: datetime) -> dict[str, str]:
    """Fit our message into Twilio's 2-variable trial template ({{1}} = date, {{2}} = details).

    Trial accounts may only send Twilio-provided templates, so the reminder text is
    squeezed into the template's two placeholders.
    """
    lines = body.splitlines()
    bullets = [line[2:] for line in lines if line.startswith("• ")]
    details = "; ".join(bullets) if bullets else " ".join(lines)  # a test message has no bullets
    return {"1": f"{now:%a %d %b}", "2": f"{now:%H:%M}. {details}"[:1000]}


def whatsapp_number(raw: str) -> str:
    """Normalise "+1 (415) 523-8886" or "whatsapp:+14155238886" to "whatsapp:+14155238886"."""
    value = raw.strip().removeprefix("whatsapp:").strip()
    digits = "".join(ch for ch in value if ch.isdigit())
    return f"whatsapp:+{digits}" if digits else ""


def build_payload(body: str, now: datetime) -> dict[str, str]:
    """Twilio request fields. With TWILIO_CONTENT_SID set, send a template (needed on trial
    accounts); otherwise send free text (works with an approved, non-trial WhatsApp sender)."""
    payload = {"From": whatsapp_number(os.environ["TWILIO_WHATSAPP_FROM"]),
               "To": whatsapp_number(os.environ["REMINDER_TO"])}
    content_sid = os.environ.get("TWILIO_CONTENT_SID")
    if content_sid:
        payload["ContentSid"] = content_sid
        # Trial accounts send the template's default text and reject our own variables;
        # set TWILIO_TEMPLATE_VARIABLES=1 with your own approved template to fill them.
        if os.environ.get("TWILIO_TEMPLATE_VARIABLES") == "1":
            payload["ContentVariables"] = json.dumps(template_variables(body, now))
    else:
        payload["Body"] = body
    return payload


CONFIG_CHECKS = {
    # name: (required, check, what a correct value looks like)
    "TWILIO_ACCOUNT_SID": (True, lambda v: v.startswith("AC") and len(v) == 34, "starts with AC, 34 characters"),
    "TWILIO_AUTH_TOKEN": (True, lambda v: len(v) == 32, "32 characters"),
    "TWILIO_WHATSAPP_FROM": (True, lambda v: 11 <= len(whatsapp_number(v)) - 10 <= 15, "a phone number with country code, e.g. +14155238886"),
    "REMINDER_TO": (True, lambda v: 11 <= len(whatsapp_number(v)) - 10 <= 15, "your number with country code, e.g. +919876543210"),
    "TWILIO_CONTENT_SID": (False, lambda v: v.startswith("HX") and len(v) == 34, "starts with HX, 34 characters"),
}


TELEGRAM_CHECKS = {
    "TELEGRAM_BOT_TOKEN": (True, lambda v: ":" in v and v.split(":")[0].isdigit() and len(v) >= 40,
                           "the token from @BotFather, like 123456789:AA..."),
    "TELEGRAM_CHAT_ID": (True, lambda v: v.lstrip("-").isdigit(), "a number, e.g. 123456789"),
}


def use_telegram() -> bool:
    return bool(os.environ.get("TELEGRAM_BOT_TOKEN", "").strip())


def config_report() -> list[str]:
    """One line per setting: present / format OK. Never prints the values themselves."""
    checks = TELEGRAM_CHECKS if use_telegram() else CONFIG_CHECKS
    lines = [f"  channel: {'Telegram' if use_telegram() else 'WhatsApp (Twilio)'}"]
    for name, (required, ok, expected) in checks.items():
        raw = os.environ.get(name, "")
        value = raw.strip()
        if not value:
            status = "MISSING" if required else "not set (needed on trial accounts)"
        elif not ok(value):
            status = f"WRONG FORMAT (length {len(value)}); expected {expected}"
        else:
            status = "ok" if raw == value else "ok (extra spaces removed automatically)"
        lines.append(f"  {name}: {status}")
    return lines


def _post(sid: str, token: str, payload: dict[str, str]) -> str:
    data = urllib.parse.urlencode(payload).encode()
    req = urllib.request.Request(
        f"https://api.twilio.com/2010-04-01/Accounts/{sid}/Messages.json", data=data
    )
    req.add_header("Authorization", "Basic " + base64.b64encode(f"{sid}:{token}".encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)["sid"]
    except urllib.error.HTTPError as err:
        try:
            detail = json.load(err)
        except ValueError:
            detail = {}
        raise TwilioError(err.code, detail) from None


def list_templates(sid: str, token: str) -> list[str]:
    """Ask Twilio which content templates this account can use (shown when a template fails)."""
    req = urllib.request.Request("https://content.twilio.com/v1/Content?PageSize=50")
    req.add_header("Authorization", "Basic " + base64.b64encode(f"{sid}:{token}".encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            contents = json.load(resp).get("contents", [])
    except (urllib.error.URLError, ValueError) as err:
        return [f"  (could not list templates: {err})"]
    if not contents:
        return ["  (this account has no templates; create one in Twilio's Content Template Builder)"]
    lines = []
    for c in contents:
        kinds = ", ".join(c.get("types", {}))
        text = next((v.get("body", "") for v in c.get("types", {}).values() if isinstance(v, dict)), "")
        lines.append(f"  {c.get('sid')} | {c.get('friendly_name')} | {kinds} | vars {list(c.get('variables', {}))} | {text[:80]!r}")
    return lines


class TwilioError(Exception):
    def __init__(self, status: int, detail: dict):
        super().__init__(detail.get("message"))
        self.status, self.detail = status, detail

    def explain(self, fields: list[str]) -> str:
        # Twilio's own reason (code, message, docs link) plus a config check; never values.
        return "\n".join([
            f"Twilio refused the message (HTTP {self.status}).",
            f"  Twilio error code: {self.detail.get('code')}",
            f"  Message: {self.detail.get('message')}",
            f"  How to fix: {self.detail.get('more_info')}",
            f"  Fields sent: {', '.join(fields)}",
            "Configuration check (values hidden):",
            *config_report(),
            *(["Templates available in this account:",
               *list_templates(os.environ["TWILIO_ACCOUNT_SID"].strip(),
                               os.environ["TWILIO_AUTH_TOKEN"].strip())]
              if self.detail.get("code") in (21655, 63016, 63027) else []),
        ])


def send_telegram(body: str) -> str:
    """Send the full message text with the Telegram Bot API. Returns the message id."""
    token = os.environ["TELEGRAM_BOT_TOKEN"].strip()
    data = urllib.parse.urlencode({"chat_id": os.environ["TELEGRAM_CHAT_ID"].strip(),
                                   "text": body}).encode()
    request = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=data)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return str(json.load(response)["result"]["message_id"])
    except urllib.error.HTTPError as err:
        try:
            reason = json.load(err).get("description", "")
        except ValueError:
            reason = ""
        hint = {401: "TELEGRAM_BOT_TOKEN is wrong: copy it again from @BotFather.",
                400: "TELEGRAM_CHAT_ID is wrong, or you haven't sent your bot a message yet.",
                403: "You blocked the bot, or never pressed Start in its chat."}.get(err.code, "")
        raise SystemExit(f"Telegram refused the message (HTTP {err.code}): {reason}\n{hint}\n"
                         "Configuration check (values hidden):\n" + "\n".join(config_report())) from None


def send_message(body: str, now: datetime | None = None) -> str:
    if use_telegram():
        return "Telegram message " + send_telegram(body)
    return "Twilio message " + send_whatsapp(body, now)


def send_whatsapp(body: str, now: datetime | None = None) -> str:
    sid = os.environ["TWILIO_ACCOUNT_SID"].strip()
    token = os.environ["TWILIO_AUTH_TOKEN"].strip()
    payload = {k: v.strip() for k, v in build_payload(body, now or datetime.now()).items()}
    try:
        return _post(sid, token, payload)
    except TwilioError as err:
        trial_block = "trial accounts" in str(err.detail.get("message", ""))
        if trial_block and "ContentVariables" in payload:
            # Some trial accounts only allow To, From and ContentSid: retry without our text.
            print("Trial account rejected custom text; retrying with the template's own sample text.")
            fallback = {k: v for k, v in payload.items() if k != "ContentVariables"}
            try:
                return _post(sid, token, fallback)
            except TwilioError as err2:
                raise SystemExit(err2.explain(list(fallback))) from None
        raise SystemExit(err.explain(list(payload))) from None


def main() -> int:
    print("Configuration check (values hidden):")
    print("\n".join(config_report()))
    if os.environ.get("TEST_MESSAGE") == "1":
        # Connection check: sends a fixed message, no schedule or medicine involved.
        body = "Test from the med-reminder demo: the connection works."
        if os.environ.get("DRY_RUN") == "1":
            print(f"[dry run] would send test message:\n{body}")
        else:
            print(f"Sent test message, {send_message(body, datetime.now(ZoneInfo('Asia/Kolkata')))}")
        return 0

    path = Path(os.environ.get("SCHEDULE", HERE / "schedule.json"))
    schedule = load_schedule(path)
    now = current_time(ZoneInfo(schedule.get("timezone", "Asia/Kolkata")))
    needed = (TELEGRAM_CHECKS if use_telegram() else
              ("TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_WHATSAPP_FROM", "REMINDER_TO"))
    creds = all(os.environ.get(k) for k in needed)
    dry_run = os.environ.get("DRY_RUN") == "1" or not creds

    preview = os.environ.get("PREVIEW_SLOT", "none").strip()
    if preview and preview != "none":
        body = preview_message(schedule, preview, now)
        if body is None:
            print(f"Preview: no medicines in the {preview} slot today ({now:%a}). Nothing sent.")
        elif dry_run:
            print(f"[dry run] would send preview:\n{body}")
        else:
            print(f"Sent {preview} preview, {send_message(body, now)}")
        return 0

    due = due_reminders(schedule, now)
    if not due:
        print(f"{now:%a %H:%M}: nothing due in this slot.")
        return 0
    for slot, meds in due.items():
        body = format_message(slot, meds, schedule["slot_times"].get(slot))
        if dry_run:
            print(f"[dry run] would send at {now:%a %H:%M}:\n{body}\n")
        else:
            print(f"Sent {slot} reminder, {send_message(body, now)}")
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
