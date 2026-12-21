"""SCHEMA-1: the head matches references/breach-result-schema.json.
Unreadable head, unknown field, wrong value, missing field for the mode.
Findings-based, never raises; messages are written for a lawyer.
"""
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from ..findings import Finding
from ..registry import rule

SPEC = "references/result-format.md#the-head"
_REQUIRED_RE = re.compile(r"^'(.*)' is a required property$")
_UNKNOWN_RE = re.compile(r"\('(.*)' (?:was|were) unexpected\)")


def _schema(ctx) -> dict:
    return json.loads(Path(ctx.schema_path).read_text(encoding="utf-8"))


def _where(err) -> str:
    return ".".join(str(p) for p in err.path)


def _plain(err) -> tuple:
    """(message, fix_hint) in plain words for one schema error."""
    where = _where(err)
    name = f"Field '{where}'" if where else "The head"
    kind = err.validator
    if kind == "not":
        return (f"{name} is not allowed here: it belongs to another role or another mode.",
                "A result file is for one role (controller or processor) and one mode; "
                "remove the field or write a separate result file for the other role.")
    if kind == "required":
        m = _REQUIRED_RE.match(err.message)
        field = m.group(1) if m else err.message
        return (f"{name} is missing the required field '{field}'.",
                f"Add '{field}' to the head (see references/result-format.md for what it holds).")
    if kind == "additionalProperties":
        m = _UNKNOWN_RE.search(err.message)
        field = m.group(1) if m else "?"
        return (f"{name} contains the unknown field '{field}'. Unknown fields are not allowed.",
                f"Remove '{field}' or correct its spelling; put the content in the document body instead.")
    if kind in ("enum", "const"):
        allowed = err.validator_value if kind == "enum" else [err.validator_value]
        return (f"{name} has the value {err.instance!r}, which is not allowed. "
                f"Allowed values: {', '.join(str(a) for a in allowed)}.",
                "Use one of the allowed values exactly as written (English code values).")
    if kind == "type":
        return (f"{name} has the wrong kind of value ({err.message}).",
                "Correct the value; text in quotes, numbers without quotes, lists in square brackets or as a dash list.")
    if kind == "anyOf":
        return (f"{name} has the value {err.instance!r}, which is not allowed.",
                "Use a time with offset in quotes (e.g. \"2026-12-18T17:40+01:00\"), or the fixed word "
                "the reference names for this field ('unknown', 'not_yet'), or a whole number from 1.")
    if kind in ("pattern", "format"):
        return (f"{name} has the value {err.instance!r}, which does not have the expected form.",
                "Dates are YYYY-MM-DD; times are ISO with offset in quotes, e.g. \"2026-12-18T17:40+01:00\".")
    return (f"{name}: {err.message}", "Correct the value in the head.")


@rule(id="SCHEMA-1", severity="rejection", category="schema",
      description="The head matches the result schema: no unknown field, no wrong "
                  "value, every field the mode needs is present.",
      spec_anchor=SPEC)
def schema_conformance(head, ctx):
    out = []
    validator = Draft202012Validator(_schema(ctx), format_checker=FormatChecker())
    for err in sorted(validator.iter_errors(head), key=lambda e: [str(p) for p in e.path]):
        message, hint = _plain(err)
        out.append(Finding(rule_id="SCHEMA-1", category="schema", severity="rejection",
                           message=message, spec_anchor=SPEC, fix_hint=hint,
                           field=_where(err) or None))
    return out
