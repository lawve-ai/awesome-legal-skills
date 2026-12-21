"""SRC-1: source lock (sources.lock.json). Warnings only; never raises.

A lock entry counts as VERIFIED only if it carries all three of
  - `url`          a link to the official source,
  - `last_verified` a real date (YYYY-MM-DD, not in the future) on which the
                    source was actually checked, and
  - `sha256`       the hash (64 hex characters) of what was read.
The date a file was last edited is not a verification date. An entry may carry
`also`: further official sources it rests on, each with `url` and `sha256`.

A file that is the skill's own method or format and reproduces nothing official is
marked `"kind": "own_work"` with a one-line `notes`. It needs no link, date or hash,
is not reported as unverified and is never listed as a verified source. Without the
mark, a file is judged like any other.

An entry missing
any of the three is reported; so is a verified entry whose check is older
than 12 months, a reference file with no entry at all, and a lock that cannot
be loaded. The unverified entries are reported in ONE finding (a list), the
undeclared files in one finding each.

The manifest is ctx.sources_lock_override if set (tests), else
<skill-root>/sources.lock.json.
"""
import datetime as _dt
import json
import re
from pathlib import Path

from ..findings import Finding
from ..registry import rule

SPEC = "sources.lock.json#verified-entries"
STALE_AFTER_DAYS = 365
_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


def is_own_work(entry) -> bool:
    return isinstance(entry, dict) and entry.get("kind") == "own_work"


def entry_problems(entry, today=None) -> list:
    """Why a lock entry does not count as verified (empty list = in order)."""
    today = today or _dt.date.today()
    if not isinstance(entry, dict):
        return ["not an object"]
    if is_own_work(entry):
        notes = entry.get("notes")
        return [] if isinstance(notes, str) and notes.strip() else ["own work without a note"]
    problems = []
    url = entry.get("url")
    if not (isinstance(url, str) and url.strip()):
        problems.append("no link")
    when = entry.get("last_verified")
    verified_on = None
    if isinstance(when, str):
        try:
            verified_on = _dt.date.fromisoformat(when)
        except ValueError:
            verified_on = None
    if verified_on is None:
        problems.append("no real verification date")
    elif verified_on > today:
        problems.append("verification date is in the future")
    elif (today - verified_on).days > STALE_AFTER_DAYS:
        problems.append("last check is older than 12 months")
    sha = entry.get("sha256")
    if not (isinstance(sha, str) and _SHA256.match(sha)):
        problems.append("no hash")
    also = entry.get("also")
    for i, extra in enumerate(also if isinstance(also, list) else [], 1):
        if not isinstance(extra, dict):
            problems.append(f"also[{i}]: not an object")
            continue
        if not (isinstance(extra.get("url"), str) and extra["url"].strip()):
            problems.append(f"also[{i}]: no link")
        if not (isinstance(extra.get("sha256"), str) and _SHA256.match(extra["sha256"])):
            problems.append(f"also[{i}]: no hash")
    return problems


def _load_manifest(ctx):
    override = getattr(ctx, "sources_lock_override", None)
    if override is not None:
        manifest, where = override, "the supplied source lock"
    else:
        path = Path(ctx.references_dir).parent / "sources.lock.json"
        where = str(path)
        if not path.exists():
            return None, f"sources.lock.json not found at {path}"
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            return None, f"sources.lock.json could not be read ({exc})"
    if not isinstance(manifest, dict):
        return None, f"{where} is not a JSON object"
    files = manifest.get("files")
    if files is not None and not isinstance(files, dict):
        return None, f"{where}: 'files' is not a JSON object"
    return manifest, None


def _on_disk(ctx):
    base = Path(ctx.references_dir)
    if not base.exists():
        return set()
    return {f"references/{p.relative_to(base).as_posix()}" for p in base.rglob("*.md")}


@rule(id="SRC-1", severity="warning", category="sources",
      description="A source-lock entry counts as verified only with a link, a real "
                  "verification date and a hash; every reference file needs an entry.",
      spec_anchor=SPEC)
def source_lock_verified(head, ctx):
    manifest, error = _load_manifest(ctx)
    if manifest is None:
        return [Finding(
            rule_id="SRC-1", category="sources", severity="warning", priority="high",
            message=f"The source lock could not be used: {error}. No reference file can be "
                    "treated as verified.",
            spec_anchor=SPEC,
            fix_hint="Restore skills/breach-sentinel/sources.lock.json (valid JSON with a 'files' object).")]
    files = manifest.get("files") or {}
    out = []
    for missing in sorted(_on_disk(ctx) - set(files)):
        out.append(Finding(
            rule_id="SRC-1", category="sources", severity="warning", priority="high",
            entry_type="reference_file", entry_id=missing, field="files",
            message=f"{missing} exists but has no entry in the source lock, so it is not verified.",
            spec_anchor=SPEC,
            fix_hint=f"Add an entry for {missing} with link, verification date and hash."))
    today = _dt.date.today()
    weak = []
    for path in sorted(files):
        problems = entry_problems(files[path], today)
        if problems:
            weak.append(f"{path} ({', '.join(problems)})")
    if weak:
        out.append(Finding(
            rule_id="SRC-1", category="sources", severity="warning", priority="high",
            entry_type="manifest", field="files",
            message=f"{len(weak)} of {len(files)} reference files are not verified against an official "
                    "source (an entry needs a link, a real check date and a hash; the date a file "
                    "was last edited does not count). First: " + "; ".join(weak[:3])
                    + (f"; and {len(weak) - 3} more." if len(weak) > 3 else "."),
            spec_anchor=SPEC,
            fix_hint="Check each source, then record link, check date and hash in sources.lock.json."))
    return out
