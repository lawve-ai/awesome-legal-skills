#!/usr/bin/env python3
"""breach-sentinel deadline calculator (Art. 33(1) GDPR: 72 hours).

  python3 scripts/deadline.py --aware "2026-12-18T17:40" --tz Europe/Berlin
          [--now "2026-12-19T09:00"] [--hours 72] [--json]

Latest time = awareness time + 72 hours, counted in ABSOLUTE hours (a clock
change inside the period does not add or remove an hour). Weekends and public
holidays count. The program computes; it does not say what the law requires.

Times: ISO, "2026-12-18T17:40" (needs --tz) or with an offset
"2026-12-18T17:40+01:00" (--tz then only sets how the result is shown).

Exit codes: 0 = computed (also when the time is already over);
            2 = the input cannot be used (message on stderr, nothing computed).
Standard library only; Python 3.9 or later (zoneinfo).
"""
import argparse
import json
import math
import re
import sys
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
except ImportError:  # Python older than 3.9
    ZoneInfo = None

    class ZoneInfoNotFoundError(Exception):
        pass

_TIME_RE = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})(?::(\d{2})(?:[.,](\d{1,6}))?)?(Z|z|[+-]\d{2}:?\d{2})?$")
MAX_HOURS = 24 * 365  # one year: more is a typing error
_DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


class InputError(Exception):
    """The input cannot be used; the message says what to do."""


def load_zone(name):
    """The time zone, or an InputError that says what is wrong."""
    if not name:
        raise InputError("No time zone given. Use --tz with an IANA name, for example --tz Europe/Berlin.")
    if "/" not in name and name.upper() not in ("UTC", "GMT", "ZULU"):
        raise InputError(
            f"Time zone '{name}' is an abbreviation or a fixed zone, which is ambiguous and ignores the "
            "clock change. Use the region name, for example Europe/Berlin.")
    if ZoneInfo is None:
        raise InputError("This Python has no zoneinfo module (Python 3.9 or later is needed).")
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError, OSError):
        raise InputError(
            f"Time zone '{name}' was not found. Check the spelling (for example Europe/Berlin), or the "
            "time zone data is missing on this computer (the Python package 'tzdata' provides it).")


def _fixed_offset(text, what, shown):
    sign = -1 if text[0] == "-" else 1
    digits = text[1:].replace(":", "")
    hours, minutes = int(digits[:2]), int(digits[2:])
    total = sign * (hours * 60 + minutes)
    if minutes > 59 or not (-12 * 60 <= total <= 14 * 60):
        raise InputError(
            f"{what} '{shown}' has an offset ({text}) that no time zone uses. Offsets run from -12:00 "
            "to +14:00 (Germany: +01:00 in winter, +02:00 in summer).")
    return timezone(timedelta(minutes=total))


def parse_time(text, zone, what):
    """An aware datetime. A time without offset is read in `zone` and must be unambiguous."""
    m = _TIME_RE.match(text.strip())
    if not m:
        raise InputError(
            f"{what} '{text}' is not a time I can read. Write it like 2026-12-18T17:40 "
            "or 2026-12-18T17:40+01:00.")
    year, month, day, hour, minute, second, fraction, off = m.groups()
    micro = int((fraction or "0").ljust(6, "0"))
    try:
        naive = datetime(int(year), int(month), int(day), int(hour), int(minute), int(second or 0), micro)
    except ValueError:
        raise InputError(f"{what} '{text}' is not a real date and time.")
    if off:
        tz = timezone.utc if off in ("Z", "z") else _fixed_offset(off, what, text)
        return naive.replace(tzinfo=tz)
    if zone is None:
        raise InputError(
            f"{what} '{text}' has no offset and no time zone is given. Add --tz (for example "
            "--tz Europe/Berlin) or write the offset (2026-12-18T17:40+01:00).")
    first = naive.replace(tzinfo=zone, fold=0)
    second_reading = naive.replace(tzinfo=zone, fold=1)
    roundtrip = first.astimezone(timezone.utc).astimezone(zone)
    if roundtrip.replace(tzinfo=None) != naive:
        raise InputError(
            f"{what} '{text}' does not exist in {zone.key}: the clocks go forward and this local time "
            "is skipped. Check the time, or write the offset.")
    if first.utcoffset() != second_reading.utcoffset():
        raise InputError(
            f"{what} '{text}' occurs twice in {zone.key}: the clocks go back and this local time "
            "happens two times. Say which one by writing the offset, for example "
            f"{naive.isoformat(timespec='minutes')}{_format_offset(first.utcoffset())} or "
            f"{naive.isoformat(timespec='minutes')}{_format_offset(second_reading.utcoffset())}.")
    return first


def _format_offset(delta):
    total = int(delta.total_seconds() // 60)
    sign = "+" if total >= 0 else "-"
    total = abs(total)
    return f"{sign}{total // 60:02d}:{total % 60:02d}"


def local_text(moment, zone):
    local = moment.astimezone(zone) if zone is not None else moment
    return (f"{_DAYS[local.weekday()]} {local.strftime('%Y-%m-%d %H:%M')} "
            f"({_format_offset(local.utcoffset())})")


def utc_text(moment):
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def calendar_days_touched(start, end, zone):
    """The calendar days (in `zone`) from start to end, both included."""
    a, b = start.astimezone(zone), end.astimezone(zone)
    d, out = a.date(), []
    while d <= b.date():
        out.append(d)
        d += timedelta(days=1)
    return out


def compute(aware_text, tz_name, now_text=None, hours=72.0):
    """Everything the program reports, as a dict. Raises InputError."""
    if not isinstance(hours, (int, float)) or not math.isfinite(hours) or hours <= 0 or hours > MAX_HOURS:
        raise InputError(f"--hours must be a number above zero and at most {MAX_HOURS} (one year); "
                         f"'{hours}' cannot be used.")
    zone = load_zone(tz_name) if tz_name else None
    aware = parse_time(aware_text, zone, "The awareness time")
    if now_text is not None:
        now = parse_time(now_text, zone, "The time given with --now")
    else:
        now = datetime.now(timezone.utc)
    # Arithmetic only in UTC: with a ZoneInfo zone, '+ timedelta' and '-' on two times of the
    # same zone would count wall-clock time and be wrong across a clock change.
    own_tz = aware.tzinfo
    aware_shown, now_shown = local_text(aware, zone), local_text(now, zone)
    aware, now = aware.astimezone(timezone.utc), now.astimezone(timezone.utc)
    if aware > now:
        raise InputError(
            f"The awareness time ({aware_shown}) is after the current time "
            f"({now_shown}). Check the awareness time, the time zone, or --now.")
    try:
        latest = aware + timedelta(hours=hours)
        latest.astimezone(zone if zone is not None else own_tz)
    except (OverflowError, ValueError):
        raise InputError("The latest time would fall beyond the year 9999. Check the awareness time and --hours.")
    gone = (now - aware).total_seconds() / 3600
    left = hours - gone
    shown_zone = zone if zone is not None else own_tz
    days = calendar_days_touched(aware, latest, shown_zone)
    weekend = [d for d in days if d.weekday() >= 5]
    shift = None
    if zone is not None:
        a_off = aware.astimezone(zone).utcoffset()
        l_off = latest.astimezone(zone).utcoffset()
        if a_off != l_off:
            shift = (_format_offset(a_off), _format_offset(l_off))
    return {
        "aware_local": local_text(aware, shown_zone),
        "aware_utc": utc_text(aware),
        "latest_local": local_text(latest, shown_zone),
        "latest_utc": utc_text(latest),
        "latest_iso": latest.astimezone(shown_zone).isoformat(timespec="minutes"),
        "now_local": local_text(now, shown_zone),
        "now_source": "given with --now" if now_text is not None else "clock of this computer",
        "hours": hours,
        "hours_gone": round(gone, 2),
        "hours_left": round(left, 2),
        "status": "over" if left < 0 else ("now" if left == 0 else "running"),
        "weekend_days": [d.isoformat() for d in weekend],
        "clock_change": {"offset_at_start": shift[0], "offset_at_end": shift[1]} if shift else None,
        "time_zone": tz_name,
    }


def render(r):
    lines = [
        f"Aware:    {r['aware_local']}   [{r['aware_utc']}]",
        f"Latest:   {r['latest_local']}   [{r['latest_utc']}]   ({r['hours']:g} hours after awareness)",
        f"Now:      {r['now_local']}   ({r['now_source']})",
    ]
    if r["status"] == "over":
        lines.append(f"Hours gone: {r['hours_gone']:g}. The {r['hours']:g} hours are over by "
                     f"{-r['hours_left']:g} hours. Notify now, with the reasons for the delay (Art. 33(1)). "
                     "If this awareness time is only a cautious assumption, that is not a finding that "
                     "the notification is late.")
    elif r["status"] == "now":
        lines.append(f"Hours gone: {r['hours_gone']:g}. The {r['hours']:g} hours end now.")
    else:
        lines.append(f"Hours gone: {r['hours_gone']:g}. Hours left: {r['hours_left']:g}.")
    if r["weekend_days"]:
        lines.append("Weekend: the period covers " + ", ".join(r["weekend_days"]) +
                     ". Weekends and public holidays count (Reg. 1182/71 Art. 3(3)); do not wait for Monday.")
    if r["clock_change"]:
        lines.append(f"Clock change: the offset goes from {r['clock_change']['offset_at_start']} to "
                     f"{r['clock_change']['offset_at_end']} inside the period. The hours are counted "
                     "as absolute hours, so the local time of the end is not 'the same time three days later'.")
    lines.append(f"Counting: the safe latest time is awareness + {r['hours']:g} hours exactly. Reg. 1182/71 Art. 3(1) "
                 "(the hour of the event is not counted) and Art. 3(5) are a possible reserve; whether "
                 "Art. 3(5) helps for the 72 hours is not checked. Never plan with it.")
    lines.append("For the head: notification_due: \"" + r["latest_iso"] + "\"")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="deadline.py",
        description="Latest time to notify the authority: awareness time + 72 hours, in absolute hours.",
        epilog="Exit codes: 0 computed; 2 input cannot be used (message on stderr).")
    p.add_argument("--aware", required=True, metavar="TIME",
                   help='awareness time, e.g. "2026-12-18T17:40" (with --tz) or "2026-12-18T17:40+01:00"')
    p.add_argument("--tz", metavar="ZONE", help="IANA time zone, e.g. Europe/Berlin")
    p.add_argument("--now", metavar="TIME", help="the current time (default: the clock of this computer)")
    p.add_argument("--hours", type=float, default=72.0,
                   help=f"length of the period in hours (default 72, at most {MAX_HOURS})")
    p.add_argument("--json", action="store_true", help="print the result as JSON")
    args = p.parse_args(argv)
    try:
        result = compute(args.aware, args.tz, args.now, args.hours)
    except InputError as exc:
        print(f"deadline.py: {exc}", file=sys.stderr)
        return 2
    except (OverflowError, ValueError):
        print("deadline.py: a time or the period is outside what can be computed (year 1 to 9999). "
              "Check the awareness time, --now and --hours.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
