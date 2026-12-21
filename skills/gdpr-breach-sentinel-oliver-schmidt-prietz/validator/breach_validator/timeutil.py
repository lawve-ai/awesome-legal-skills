"""ISO-8601 time reading for the data head.

The head holds times as text (`2026-12-18T17:40+01:00`). The check needs a real
instant, so it parses them here, once. A time WITHOUT an offset cannot anchor
the 72-hour clock; `parse_time` still reads it, and says so.
"""
from __future__ import annotations

import re
from datetime import date, datetime
from typing import Optional, Tuple


def parse_time(value: object) -> Tuple[Optional[datetime], bool]:
    """Return (datetime, has_offset). (None, False) when `value` is not a
    readable ISO date-time. Never raises. A trailing Z means UTC."""
    if not isinstance(value, str):
        return None, False
    text = value.strip()
    if text[-1:] in ("Z", "z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None, False
    return parsed, parsed.utcoffset() is not None


def parse_aware(value: object) -> Optional[datetime]:
    """The datetime if it carries an offset, else None."""
    parsed, has_offset = parse_time(value)
    return parsed if has_offset else None


_PLAIN_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def is_impossible_day(value: object) -> bool:
    """True for text written like a date (2026-02-30) that is not a real day."""
    if not isinstance(value, str) or not _PLAIN_DATE.match(value.strip()):
        return False
    try:
        date.fromisoformat(value.strip())
    except ValueError:
        return True
    return False


def parse_day(value: object) -> Optional[date]:
    """The calendar day of a date (`2026-12-18`) or of a date-time, else None."""
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value.strip()[:10])
    except ValueError:
        return None
