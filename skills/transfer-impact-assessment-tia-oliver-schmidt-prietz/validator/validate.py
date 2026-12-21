#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = ["jsonschema>=4.21", "pyyaml>=6"]
# ///
"""tia check program.

  uv run validator/validate.py <result.md | result.json> [--format human|json]
         [--emit-json PATH] [--emit-core-artefact PATH]

Reads the data head of a result file (Markdown with a YAML head, or the same
data as JSON) and checks completeness and consistency. It never says what the
law requires. Exit code 0 = no errors, 1 = errors.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from tia_validator.runner import validate, Context, to_findings_json, load_error_result  # noqa: E402
from tia_validator.core_artefact import to_core_artefact, blocked_artefact  # noqa: E402
from tia_validator.loader import read_result  # noqa: E402
from tia_validator import rules  # noqa: E402,F401  (populates the registry)

DEFAULT_SCHEMA = HERE.parent / "references" / "tia-result-schema.json"
DEFAULT_REFS = HERE.parent / "references"

_HUMAN_SEVERITY = {"rejection": "error", "warning": "warning", "info": "note"}


def _skill_version() -> str:
    """Read the live version from SKILL.md frontmatter — never hard-code it
    (CLAUDE.md). Quotes around the value are stripped."""
    skill_md = HERE.parent / "SKILL.md"
    for line in skill_md.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("version:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    raise SystemExit("SKILL.md has no version: field")


def _still_open_line(head):
    """One line counting what is still open in the head, or None."""
    h = head if isinstance(head, dict) else {}
    points = h.get("open_points")
    blocking = [p for p in points if isinstance(p, dict) and p.get("blocking") is True] \
        if isinstance(points, list) else []
    stops = h.get("stops") if isinstance(h.get("stops"), list) else []
    parts = []
    if blocking:
        parts.append(f"{len(blocking)} blocking open point(s)")
    if stops:
        parts.append(f"{len(stops)} stop(s) before the transfer")
    if h.get("recommendation") == "open":
        parts.append("the recommendation is open")
    if not parts:
        return None
    return f"Still open in the head: {' and '.join(parts)}. A technical check does not settle them."


def _human_report(result, head=None) -> str:
    warnings = sum(1 for f in result.findings if f.severity == "warning")
    errors = sum(1 for f in result.findings if f.severity == "rejection")
    if not result.findings:
        first = "Technical check: no findings in the data head"
    else:
        first = f"Technical check: {warnings} warning(s) | {errors} error(s)"
    lines = [first,
             "It checks the data head only, for completeness and consistency, not the text below it "
             "and not the law. It is no legal approval."]
    open_line = _still_open_line(head)
    if open_line:
        lines.append(open_line)
    for f in result.findings:
        label = _HUMAN_SEVERITY.get(f.severity, f.severity)
        lines.append(f"  [{label}] {f.rule_id}: {f.message}")
        if f.fix_hint:
            lines.append(f"      To do: {f.fix_hint}")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(prog="tia-validator")
    p.add_argument("result", type=Path, help="result file: Markdown with a data head, or JSON")
    p.add_argument("--mode", choices=["internal", "submission"], default="internal",
                   help="accepted and echoed; no rule reads it")
    p.add_argument("--format", choices=["human", "json"], default="human")
    p.add_argument("--schema-path", type=Path, default=DEFAULT_SCHEMA)
    p.add_argument("--references-dir", type=Path, default=DEFAULT_REFS)
    p.add_argument("--emit-json", type=Path, default=None, metavar="PATH",
                   help="Write the head data as JSON to PATH (one source: the Markdown head).")
    p.add_argument("--emit-core-artefact", type=Path, default=None, metavar="PATH",
                   help=("After the check, write the portfolio core artefact (skill-artefact-1.1) "
                         "projection of THIS run's result to PATH. Built from the live result, never "
                         "from anything the file says about itself. Report and exit code unchanged."))
    args = p.parse_args(argv)

    ctx = Context(mode=args.mode, schema_path=args.schema_path, references_dir=args.references_dir)
    head, load_error = read_result(args.result)
    if load_error is not None:
        result = load_error_result(ctx, load_error)
    else:
        result = validate(head, ctx)
    result.artefact_path = str(args.result)

    if args.emit_json is not None and load_error is None:
        args.emit_json.write_text(json.dumps(head, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if args.emit_core_artefact is not None:
        base = head if isinstance(head, dict) else {}
        live = {**base, "validation": {"status": result.status,
                                       "findings": [f.to_dict() for f in result.findings]}}
        try:
            artefact = to_core_artefact(live, skill_version=_skill_version())
        except Exception as exc:  # adapter must never crash the run
            artefact = blocked_artefact(skill_version=_skill_version(),
                                        reason=f"{type(exc).__name__}: {exc}")
        args.emit_core_artefact.write_text(json.dumps(artefact, indent=2) + "\n", encoding="utf-8")

    if args.format == "json":
        print(json.dumps(to_findings_json(result, skill_version=_skill_version()), indent=2))
    else:
        print(_human_report(result, head if load_error is None else None))
    return 1 if result.status == "failed" else 0


if __name__ == "__main__":
    raise SystemExit(main())
