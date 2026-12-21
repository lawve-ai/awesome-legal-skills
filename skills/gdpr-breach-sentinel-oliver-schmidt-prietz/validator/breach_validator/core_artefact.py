"""Project a breach-sentinel result head into the portfolio core artefact.

A PROJECTION: the head is never modified, and the common shape of the
standard (docs/standards/schemas/skill-artefact-1.1.schema.json) is kept
unchanged. The standard gives no field for "open" statements, so every open
point, open risk or open breach question travels as an `unknowns[]` entry (the
standard's own channel for open questions), never dropped.

  outcome.status   blocked      the live check found an error
                   complete     no findings at all, status is not 'draft', AND nothing is
                                blocking (no blocking open point, no open risk, no open
                                breach question)
                   provisional  anything else (warnings, a draft, or something still to settle)
  gaps[]           the live findings
  sources[]        reference files relied on, ONLY those whose lock entry is
                   verified (link + real date + hash)
  handoffs[]       none: the head carries no hand-over to a sibling skill
  unknowns[]       every open point (blocking as marked), an open risk, an open
                   breach question, and every other regime still to check
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .rules.sources import entry_problems, is_own_work

ARTEFACT_SCHEMA_VERSION = "1.1"
SKILL_NAME = "breach-sentinel"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
_UNKNOWN_SUBJECT_ID = "unknown-incident"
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
    incident = _text(head.get("incident"))
    if incident:
        subject = {"id": _slugify(incident) or _UNKNOWN_SUBJECT_ID, "label": incident, "type": "assessment"}
    elif head.get("mode") == "question":
        subject = {"id": "legal-question", "label": "legal question", "type": "other"}
    else:
        subject = {"id": _UNKNOWN_SUBJECT_ID, "label": "unknown incident", "type": "assessment"}
    org = _slugify(_text(head.get("organisation")))
    if org:
        subject["org"] = org
    return subject


def _summary(head: dict, findings: list) -> str:
    parts = [f"mode={head.get('mode', 'unknown')}"]
    for key in ("role", "status", "personal_data_breach", "risk", "authority", "people", "notification_due"):
        if isinstance(head.get(key), str):
            parts.append(f"{key}={head[key]}")
    points = head.get("open_points")
    if isinstance(points, list):
        parts.append(f"open_points={len(points)}")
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
    wanted = ["references/legal-points.md"]
    if isinstance(head.get("enisa"), dict):
        wanted.append("references/enisa-methodology.md")
    regimes = head.get("other_regimes_to_check")
    if isinstance(regimes, list) and regimes:
        wanted.append("references/parallel-regimes.md")
    return [s for s in (_verified_source(files, p) for p in wanted) if s]


def _unknowns(head: dict) -> list:
    out = []
    points = head.get("open_points")
    for i, point in enumerate(points if isinstance(points, list) else [], 1):
        if isinstance(point, dict) and _text(point.get("text")):
            out.append({"id": f"open-point-{i}", "question": point["text"].strip(),
                        "blocking": point.get("blocking") is True})
    if head.get("risk") == "open":
        out.append({"id": "risk-open", "question": "The risk to the people is still open (Art. 33(1), Art. 34(1)).",
                    "blocking": True})
    if head.get("personal_data_breach") == "open":
        out.append({"id": "breach-question-open", "question": "Whether this is a personal data breach is still open.",
                    "blocking": True})
    regimes = head.get("other_regimes_to_check")
    for regime in regimes if isinstance(regimes, list) else []:
        if isinstance(regime, str) and regime.strip():
            out.append({"id": f"regime-{_slugify(regime)}",
                        "question": f"Another reporting regime may apply and is still to check: {regime}.",
                        "blocking": False})
    return out


def to_core_artefact(head: dict, *, skill_version: str, sources_lock=None) -> dict:
    head = head if isinstance(head, dict) else {}
    validation = head.get("validation") if isinstance(head.get("validation"), dict) else {}
    findings = validation.get("findings") if isinstance(validation.get("findings"), list) else []
    findings = [f for f in findings if isinstance(f, dict)]
    unknowns = _unknowns(head)
    if validation.get("status") == "failed":
        status = "blocked"
    elif not findings and head.get("status") != "draft" and not any(u["blocking"] for u in unknowns):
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
        "handoffs": [],
        "unknowns": unknowns,
    }


def blocked_artefact(*, skill_version: str, reason: str) -> dict:
    """Minimal, always schema-valid artefact for when `to_core_artefact` itself
    raises (defence in depth), or the result file could not be read at all."""
    return {
        "artefact_schema_version": ARTEFACT_SCHEMA_VERSION,
        "skill": SKILL_NAME,
        "skill_version": skill_version,
        "generated_at": _now_iso(),
        "subject": {"id": _UNKNOWN_SUBJECT_ID, "label": "unknown incident", "type": "assessment"},
        "outcome": {"status": "blocked",
                    "summary": f"Core artefact adapter failed: {reason}"},
        "gaps": [{"id": "core-artefact-adapter-error", "severity": "rejection",
                  "message": f"to_core_artefact raised: {reason}"}],
        "sources": [],
        "handoffs": [],
        "unknowns": [],
    }
