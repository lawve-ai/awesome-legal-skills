"""SCHEMA-1: the head matches references/tia-result-schema.json.
Unreadable head, unknown field, wrong value, missing field for the mode.
Findings-based, never raises; messages are written for a lawyer.
"""
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from ..findings import Finding
from ..iso import ISO_ALPHA2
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
        return (f"{name} is not allowed here: it does not fit the mode, the path or the mechanism of this result.",
                "Remove the field (for example SCC fields belong to mechanism 'sccs' only, adequacy fields to path "
                "'adequacy' only, and a 'question' result holds no assessment fields).")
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
    if kind == "pattern" and err.validator_value == "\\S":
        return (f"{name} is empty or holds only spaces.",
                "Write the text. A field that holds nothing is not an answer.")
    if kind in ("pattern", "format") and where == "country":
        return (f"{name} has the value {err.instance!r}, which is not an ISO 3166-1 alpha-2 country code.",
                "Use the two capital letters of the country (US, IN, BR). Put a region such as California in "
                "'country_detail'. A recipient that is no country (for example the European Patent Organisation) "
                "uses recipient_kind: international_organisation instead.")
    if kind in ("pattern", "format"):
        return (f"{name} has the value {err.instance!r}, which does not have the expected form.",
                "Dates are written YYYY-MM-DD (put them in quotes).")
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
    country = head.get("country") if isinstance(head, dict) else None
    if isinstance(country, str) and re.match(r"^[A-Z]{2}$", country) and country not in ISO_ALPHA2:
        out.append(Finding(rule_id="SCHEMA-1", category="schema", severity="rejection",
                           message=f"Field 'country' has the value {country!r}, which is not an assigned ISO 3166-1 "
                                   "alpha-2 country code.",
                           spec_anchor=SPEC, field="country",
                           fix_hint="Use the two capital letters of the country (US, IN, BR). Put a region such as "
                                    "California in 'country_detail'."))
    return out
