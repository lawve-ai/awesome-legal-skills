"""Project a tia result head into the portfolio core artefact.

A PROJECTION: the head is never modified, and the common shape of the standard
(docs/standards/schemas/skill-artefact-1.1.schema.json) is kept unchanged. The standard
gives no field for stops or open recommendations, so they travel as `unknowns[]` entries
(the standard's own channel for open questions), never dropped.

  outcome.status   blocked      the live check found an error
                   complete     no findings at all, status is not 'draft', the EFFECTIVE outcome
                                is proceed or not_applicable, and nothing is blocking (no
                                blocking open point, no stop, no open path). The effective
                                outcome is the exporter's `decision` when one is present, the
                                recommendation otherwise.
                   provisional  anything else: a draft, a warning, conditions, a redesign, a
                                decision or recommendation not to transfer, a stop, a measure
                                not in place or a blocking open point
  gaps[]           the live findings
  sources[]        reference files relied on, ONLY those whose lock entry is verified
  handoffs[]       none: the head carries no hand-over to a sibling skill (the delta file
                   for ropa is gone; ropa files the envelope itself)
  unknowns[]       every open point (blocking as marked), every stop, every measure not in
                   place, and a proceed_with_conditions, redesign, do_not_transfer or open
                   recommendation or decision. Nothing is dropped; a decision that goes
                   against the recommendation leaves the recommendation's item in place and
                   the decision and its reason in the summary.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .rules.sources import entry_problems, is_own_work

ARTEFACT_SCHEMA_VERSION = "1.1"
SKILL_NAME = "tia"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
_UNKNOWN_SUBJECT_ID = "unknown-transfer"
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
    exporter, importer = _text(head.get("exporter")), _text(head.get("importer"))
    country = _text(head.get("country")) or _text(head.get("country_detail"))
    if head.get("mode") == "question":
        subject = {"id": "legal-question", "label": "legal question", "type": "other"}
    elif exporter or importer:
        label = f"{exporter or '?'} to {importer or '?'}" + (f" ({country})" if country else "")
        subject = {"id": _slugify("-".join(x for x in (exporter, importer, country) if x)) or _UNKNOWN_SUBJECT_ID,
                   "label": label, "type": "transfer"}
    else:
        subject = {"id": _UNKNOWN_SUBJECT_ID, "label": "unknown transfer", "type": "transfer"}
    org = _slugify(exporter)
    if org and head.get("mode") != "question":
        subject["org"] = org
    return subject


def _summary(head: dict, findings: list) -> str:
    parts = [f"mode={head.get('mode', 'unknown')}"]
    for key in ("status", "path", "mechanism", "country", "recommendation", "decision",
                "law_practice_conclusion"):
        if isinstance(head.get(key), str):
            parts.append(f"{key}={head[key]}")
    if _text(head.get("deviation_reason")):
        parts.append(f"deviation_reason={_text(head['deviation_reason'])}")
    points = head.get("open_points")
    if isinstance(points, list):
        parts.append(f"open_points={len(points)}")
    stops = head.get("stops")
    if isinstance(stops, list):
        parts.append(f"stops={len(stops)}")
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
    if head.get("path") == "adequacy":
        wanted.append("references/adequacy.json")
    return [s for s in (_verified_source(files, p) for p in wanted) if s]


_OUTCOME_ITEMS = {
    "proceed_with_conditions": "is to proceed only on conditions; the stops and measures listed must be done first.",
    "redesign": "is to redesign the transfer; it is not to start as planned.",
    "do_not_transfer": "is not to transfer the data.",
    "open": "is still open.",
}


def _effective_outcome(head: dict):
    """The exporter's decision when there is one, otherwise the recommendation."""
    decision = head.get("decision")
    if isinstance(decision, str) and decision:
        return decision
    return head.get("recommendation")


def _unknowns(head: dict) -> list:
    out = []
    points = head.get("open_points")
    for i, point in enumerate(points if isinstance(points, list) else [], 1):
        if isinstance(point, dict) and _text(point.get("text")):
            out.append({"id": f"open-point-{i}", "question": point["text"].strip(),
                        "blocking": point.get("blocking") is True})
    stops = head.get("stops")
    for i, stop in enumerate(stops if isinstance(stops, list) else [], 1):
        if _text(stop):
            out.append({"id": f"stop-{i}", "blocking": True,
                        "question": f"Stop, to be done before the transfer starts: {stop.strip()}"})
    measures = head.get("measures")
    for i, m in enumerate(measures if isinstance(measures, list) else [], 1):
        if isinstance(m, dict) and m.get("in_place") is False:
            name = _text(m.get("name")) or "(unnamed)"
            out.append({"id": f"measure-{i}-not-in-place", "blocking": True,
                        "question": f"A measure the result relies on is not in place yet: {name}"})
    for source, label in (("recommendation", "The recommendation"), ("decision", "The exporter's decision")):
        value = head.get(source)
        text = _OUTCOME_ITEMS.get(value) if isinstance(value, str) else None
        if text:
            out.append({"id": f"{source}-{value.replace('_', '-')}", "blocking": True,
                        "question": f"{label} {text}"})
    return out


def to_core_artefact(head: dict, *, skill_version: str, sources_lock=None) -> dict:
    head = head if isinstance(head, dict) else {}
    validation = head.get("validation") if isinstance(head.get("validation"), dict) else {}
    findings = validation.get("findings") if isinstance(validation.get("findings"), list) else []
    findings = [f for f in findings if isinstance(f, dict)]
    unknowns = _unknowns(head)
    if validation.get("status") == "failed":
        status = "blocked"
    elif (not findings and head.get("status") != "draft"
          and _effective_outcome(head) in ("proceed", "not_applicable")
          and not any(u["blocking"] for u in unknowns)):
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
        "subject": {"id": _UNKNOWN_SUBJECT_ID, "label": "unknown transfer", "type": "transfer"},
        "outcome": {"status": "blocked",
                    "summary": f"Core artefact adapter failed: {reason}"},
        "gaps": [{"id": "core-artefact-adapter-error", "severity": "rejection",
                  "message": f"to_core_artefact raised: {reason}"}],
        "sources": [],
        "handoffs": [],
        "unknowns": [],
    }
