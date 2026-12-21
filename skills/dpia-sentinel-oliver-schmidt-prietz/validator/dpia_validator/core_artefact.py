"""Project a dpia-sentinel result head into the portfolio core artefact.

A PROJECTION: the head is never modified, and the common shape of the
standard (docs/standards/schemas/skill-artefact-1.1.schema.json) is kept
unchanged. The standard gives no field for "stop", "recommendation" or
"measure not yet in place", so those travel as `unknowns[]` entries (the
standard's own channel for open questions), never dropped.

  outcome.status   blocked      the live check found an error
                   complete     no findings at all, status is not 'draft', AND nothing is
                                blocking (no stop, no blocking open point, no measure
                                not in place, no recommendation to consult or redesign)
                   provisional  anything else (warnings, a draft, or something still to settle)
  gaps[]           the live findings
  sources[]        reference files relied on, ONLY those whose lock entry is
                   verified (link + real date + hash) — an unverified entry is
                   already reported as a gap, and its date is not a check date
  handoffs[]       toms-art32, when measures are not yet in place (full mode)
  unknowns[]       every stop, every open point (blocking as marked), the
                   measures not yet in place, and a recommendation to consult
                   the authority or to redesign/abandon. Stops, measures and
                   such a recommendation are marked blocking: they are things
                   to settle before the processing starts.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .counts import whole_number
from .rules.sources import entry_problems, is_own_work

ARTEFACT_SCHEMA_VERSION = "1.1"
SKILL_NAME = "dpia-sentinel"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
_UNKNOWN_SUBJECT_ID = "unknown-subject"

# country code -> references/jurisdictions/<slug>.md (the seven files that exist)
_JURISDICTION_FILE = {
    "DE": "de-dsk", "FR": "fr-cnil", "IE": "ie-dpc", "BE": "be-apd",
    "NL": "nl-ap", "IT": "it-garante", "PL": "pl-uodo",
}
_DEFAULT_SOURCES_LOCK = Path(__file__).resolve().parents[2] / "sources.lock.json"


def _slugify(value) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(value).strip().lower()).strip("-")


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def _generated_at(head: dict) -> str:
    value = head.get("date")
    if isinstance(value, str):
        if _DATETIME_RE.match(value):
            return value
        if _DATE_RE.match(value):
            return value + "T00:00:00Z"
    return _now_iso()


def _subject(head: dict) -> dict:
    processing = _text(head.get("processing"))
    if processing:
        subject = {"id": _slugify(processing) or _UNKNOWN_SUBJECT_ID, "label": processing,
                   "type": "processing_activity"}
    elif head.get("mode") == "question":
        subject = {"id": "legal-question", "label": "legal question", "type": "other"}
    else:
        subject = {"id": _UNKNOWN_SUBJECT_ID, "label": "unknown subject", "type": "other"}
    org = _slugify(_text(head.get("organisation")))
    if org:
        subject["org"] = org
    return subject


def _summary(head: dict, findings: list) -> str:
    parts = [f"mode={head.get('mode', 'unknown')}"]
    for key in ("status", "assessment_required", "high_risk_remains", "recommendation", "decision"):
        if isinstance(head.get(key), str):
            parts.append(f"{key}={head[key]}")
    for key in ("stops", "open_points"):
        if isinstance(head.get(key), list):
            parts.append(f"{key}={len(head[key])}")
    warnings = sum(1 for f in findings if isinstance(f, dict) and f.get("severity") == "warning")
    errors = sum(1 for f in findings if isinstance(f, dict) and f.get("severity") == "rejection")
    parts.append(f"technical check: {warnings} warning(s), {errors} error(s) (data head only, "
                 "completeness and consistency, no legal approval)")
    return "; ".join(parts)


def _gap(f: dict) -> dict:
    gap = {
        "id": f.get("rule_id") or "gap",
        "severity": f.get("severity") if f.get("severity") in ("rejection", "warning", "info") else "rejection",
        "message": f.get("message") or "(no message on this finding)",
    }
    if f.get("fix_hint"):
        gap["fix_hint"] = f["fix_hint"]
    return gap


def _load_lock(sources_lock):
    if sources_lock is not None:
        return sources_lock if isinstance(sources_lock, dict) else {}
    try:
        return json.loads(_DEFAULT_SOURCES_LOCK.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _verified_source(files: dict, path: str):
    entry = files.get(path)
    if not isinstance(entry, dict) or is_own_work(entry) or entry_problems(entry):
        return None
    citation = _text(entry.get("notes")) or f"{entry.get('source_type', 'source')} ({entry.get('jurisdiction', 'n/a')})"
    return {"id": path, "citation": f"{citation} — {entry['url']}", "last_verified": entry["last_verified"]}


def _sources(head: dict, sources_lock) -> list:
    files = _load_lock(sources_lock).get("files")
    files = files if isinstance(files, dict) else {}
    wanted = []
    if head.get("mode") in ("threshold", "full"):
        wanted.append("references/edpb-criteria.md")
        countries = head.get("countries")
        for code in countries if isinstance(countries, list) else []:
            slug = _JURISDICTION_FILE.get(code) if isinstance(code, str) else None
            if slug:
                wanted.append(f"references/jurisdictions/{slug}.md")
    if head.get("mode") == "full":
        wanted.append("references/scoring.md")
    return [s for s in (_verified_source(files, p) for p in wanted) if s]


def _handoffs(head: dict) -> list:
    n = whole_number(head.get("measures_not_in_place"))
    if head.get("mode") == "full" and n is not None and n > 0:
        return [{
            "sibling_skill": "toms-art32",
            "reason": f"{n} measure(s) this assessment relies on are not yet in place. Whether a "
                      "measure is appropriate, implemented and effective is toms-art32's question; "
                      "dpia-sentinel never certifies it.",
        }]
    return []


def _unknowns(head: dict) -> list:
    out = []
    stops = head.get("stops")
    for i, stop in enumerate(stops if isinstance(stops, list) else [], 1):
        if _text(stop):
            out.append({"id": f"stop-{i}", "question": f"Stop (to settle before the processing starts): {stop.strip()}",
                        "blocking": True})
    points = head.get("open_points")
    for i, point in enumerate(points if isinstance(points, list) else [], 1):
        if isinstance(point, dict) and _text(point.get("text")):
            out.append({"id": f"open-point-{i}", "question": point["text"].strip(),
                        "blocking": point.get("blocking") is True})
    n = whole_number(head.get("measures_not_in_place"))
    if n is not None and n > 0:
        out.append({"id": "measures-not-in-place",
                    "question": f"{n} measure(s) relied on are not yet in place; each is a condition "
                                "before the processing starts.",
                    "blocking": True})
    if head.get("recommendation") == "consult_authority":
        out.append({"id": "recommendation-consult-authority",
                    "question": "The recommendation is to consult the supervisory authority before "
                                "starting the processing (Art. 36).",
                    "blocking": True})
    if head.get("recommendation") == "redesign_or_abandon":
        out.append({"id": "recommendation-redesign-or-abandon",
                    "question": "The recommendation is to redesign the processing or to abandon it.",
                    "blocking": True})
    return out


def to_core_artefact(head: dict, *, skill_version: str, sources_lock=None) -> dict:
    head = head if isinstance(head, dict) else {}
    validation = head.get("validation") if isinstance(head.get("validation"), dict) else {}
    findings = validation.get("findings") if isinstance(validation.get("findings"), list) else []
    findings = [f for f in findings if isinstance(f, dict)]
    if validation.get("status") == "failed":
        status = "blocked"
    elif not findings and head.get("status") != "draft" \
            and not any(u.get("blocking") for u in _unknowns(head)):
        status = "complete"
    else:
        status = "provisional"
    return {
        "artefact_schema_version": ARTEFACT_SCHEMA_VERSION,
        "skill": SKILL_NAME,
        "skill_version": skill_version,
        "generated_at": _generated_at(head),
        "subject": _subject(head),
        "outcome": {"status": status, "summary": _summary(head, findings)},
        "gaps": [_gap(f) for f in findings],
        "sources": _sources(head, sources_lock),
        "handoffs": _handoffs(head),
        "unknowns": _unknowns(head),
    }


def blocked_artefact(*, skill_version: str, reason: str) -> dict:
    """Minimal, always schema-valid artefact for when `to_core_artefact` itself
    raises (defence in depth), or the result file could not be read at all."""
    return {
        "artefact_schema_version": ARTEFACT_SCHEMA_VERSION,
        "skill": SKILL_NAME,
        "skill_version": skill_version,
        "generated_at": _now_iso(),
        "subject": {"id": _UNKNOWN_SUBJECT_ID, "label": "unknown subject", "type": "other"},
        "outcome": {"status": "blocked",
                    "summary": f"Core artefact adapter failed: {reason}"},
        "gaps": [{"id": "core-artefact-adapter-error", "severity": "rejection",
                  "message": f"to_core_artefact raised: {reason}"}],
        "sources": [],
        "handoffs": [],
        "unknowns": [],
    }
