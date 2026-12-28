import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import sys
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from docx_text import docx_not_read, docx_text, text_signs

REFERENCES = Path(__file__).resolve().parent.parent / "references"
OWN_WORKFLOWS = Path.home() / ".somnoire" / "workflows"
WORKFLOWS: dict[str, Any] = json.loads((REFERENCES / "workflows.json").read_text(encoding="utf-8"))
COMPONENTS: dict[str, Any] = json.loads((REFERENCES / "components.json").read_text(encoding="utf-8"))
LOG_COLUMNS = ["time", "check", "result", "summary", "evidence", "evidence_sha256", "covers", "covers_sha256"]
DECISION = "decision"
READABLE = {".docx", ".txt", ".md"}
CHECK_RESULTS = ["pass", "fail", "not-checked"]


class MatterError(Exception):
    pass


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def own_workflow(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8-sig")
    logged = re.findall(r"\bLog (`[a-z0-9-]+`(?:(?:,| and|, and) `[a-z0-9-]+`)*)", text)
    names = dict.fromkeys(re.findall(r"`([a-z0-9-]+)`", " ".join(logged)))
    checks = [name for name in names if name not in CHECK_RESULTS]
    if not checks:
        raise MatterError(f"{path} names no checks. Add at least one step that ends: Log `check-name`.")
    if DECISION in checks:
        raise MatterError(f"{path} uses '{DECISION}' as a check. Choose another name.")
    skills = set(re.findall(r"\*\*([a-z0-9-]+)\*\*", text))
    return {
        "needs_sources": "source-identified" in checks,
        "components": [name for name, component in COMPONENTS.items() if skills & {*component["skills"]}],
        "checks": checks,
    }


def find_workflow(name: str) -> dict[str, Any]:
    path = OWN_WORKFLOWS / f"{name}.md"
    if path.is_file():
        return own_workflow(path)
    if name in WORKFLOWS:
        workflow: dict[str, Any] = WORKFLOWS[name]
        return workflow
    raise MatterError(f"No workflow called '{name}'. Run 'workflows' to list them.")


def list_workflows(arguments: argparse.Namespace) -> int:
    own = {path.stem: path for path in sorted(OWN_WORKFLOWS.glob("*.md"))}
    unusable = False
    for name, path in own.items():
        try:
            checks = ", ".join(own_workflow(path)["checks"])
        except MatterError as error:
            unusable = True
            print(f"UNUSABLE  {error}")
            continue
        replaced = " (replaces the built-in workflow)" if name in WORKFLOWS else ""
        print(f"OWN       {name}{replaced}: {path}\n          checks: {checks}")
    for name in [name for name in WORKFLOWS if name not in own]:
        print(f"BUILT-IN  {name}")
    if not own:
        print(f"No workflows of your own in {OWN_WORKFLOWS}")
    return int(unusable)


def record_folder(matter: Path) -> Path:
    return matter / ".matter"


def read_json(path: Path) -> Any:
    if not path.is_file():
        raise MatterError(f"No matter record at {path.parent}. Run 'open' first.")
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def existing_file(matter: Path, name: str) -> tuple[str, str]:
    candidates = [Path(name).resolve(), (matter / name).resolve()]
    path = next((candidate for candidate in candidates if candidate.is_file()), None)
    if path is None:
        raise MatterError(f"File not found: {' or '.join(map(str, dict.fromkeys(candidates)))}")
    root = matter.resolve()
    recorded = path.relative_to(root) if path.is_relative_to(root) else path
    return recorded.as_posix(), digest(path)


def read_log(matter: Path) -> list[dict[str, str]]:
    path = record_folder(matter) / "log.tsv"
    if not path.is_file():
        return []
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def open_matter(arguments: argparse.Namespace) -> int:
    workflow = find_workflow(arguments.workflow)
    folder = record_folder(arguments.matter)
    if (folder / "matter.json").exists():
        raise MatterError(f"A matter record already exists at {folder}. Resume it instead.")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / ".gitignore").write_text("*\n", encoding="utf-8")
    opened = datetime.now().astimezone().isoformat(timespec="seconds")
    write_json(
        folder / "matter.json",
        {
            "workflow": arguments.workflow,
            "checks": workflow["checks"],
            "needs_sources": workflow["needs_sources"],
            "instruction": arguments.instruction,
            "opened": opened,
        },
    )
    write_json(folder / "sources.json", {})
    print(f"Opened {folder}. Required checks: {', '.join(workflow['checks'])}")
    return 0


def read_document(path: Path) -> tuple[str, list[str]]:
    if path.suffix.lower() == ".docx":
        try:
            return docx_text(path), docx_not_read(path)
        except ValueError as error:
            raise MatterError(str(error)) from error
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    return text, text_signs(text)


def show_text(arguments: argparse.Namespace) -> int:
    for path in arguments.files:
        if path.suffix.lower() not in READABLE:
            raise MatterError(f"{path} is not a .docx, .txt or .md file. Extract its text another way.")
        text, notes = read_document(path)
        print("\n".join([f"=== {path.name}", *notes, text]))
    return 0


def add_sources(arguments: argparse.Namespace) -> int:
    path = record_folder(arguments.matter) / "sources.json"
    sources = read_json(path)
    for name in arguments.files:
        relative, sha256 = existing_file(arguments.matter, name)
        if sources.get(relative, sha256) != sha256:
            raise MatterError(f"{relative} was recorded with different content. Save it under a new name.")
        sources[relative] = sha256
        print(f"{sha256[:12]}  {relative}")
        document = arguments.matter / relative
        for note in read_document(document)[1] if document.suffix.lower() in READABLE else []:
            print(f"              {note}")
    write_json(path, sources)
    return 0


def log_check(arguments: argparse.Namespace) -> int:
    matter = read_json(record_folder(arguments.matter) / "matter.json")
    required = matter["checks"]
    if arguments.check not in [*required, DECISION]:
        raise MatterError(f"'{arguments.check}' is not one of the checks: {', '.join(required)}")
    if (arguments.result == "noted") != (arguments.check == DECISION):
        raise MatterError("Use 'noted' for a decision, and pass, fail or not-checked for a check.")
    if arguments.result == "pass" and not arguments.evidence:
        raise MatterError("A pass needs --evidence naming a file that shows it.")
    evidence, evidence_hash = (
        existing_file(arguments.matter, arguments.evidence) if arguments.evidence else ("", "")
    )
    covers, covers_hash = existing_file(arguments.matter, arguments.covers) if arguments.covers else ("", "")
    path = record_folder(arguments.matter) / "log.tsv"
    is_new = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        if is_new:
            writer.writerow(LOG_COLUMNS)
        writer.writerow(
            [
                datetime.now().astimezone().isoformat(timespec="seconds"),
                arguments.check,
                arguments.result,
                " ".join(arguments.summary.split()),
                evidence,
                evidence_hash,
                covers,
                covers_hash,
            ]
        )
    print(f"Logged {arguments.check}: {arguments.result}")
    return 0


def changed_file(matter: Path, name: str, sha256: str) -> str | None:
    path = matter / name
    if not path.is_file():
        return f"{name} is missing"
    return None if digest(path) == sha256 else f"{name} changed after it was recorded"


def check_problem(matter: Path, check: str, row: dict[str, str] | None) -> str | None:
    if row is None:
        return f"{check}: not recorded"
    if row["result"] == "fail":
        return f"{check}: failed ({row['summary']})"
    for name, sha256 in ((row["evidence"], row["evidence_sha256"]), (row["covers"], row["covers_sha256"])):
        change = changed_file(matter, name, sha256) if name else None
        if change:
            return f"{check}: out of date, {change}"
    return None


def report_readiness(arguments: argparse.Namespace) -> int:
    folder = record_folder(arguments.matter)
    matter = read_json(folder / "matter.json")
    sources = read_json(folder / "sources.json")
    latest = {row["check"]: row for row in read_log(arguments.matter)}
    problems = [
        change
        for name, sha256 in sources.items()
        if (change := changed_file(arguments.matter, name, sha256))
    ]
    if matter["needs_sources"] and not sources:
        problems.append("no source documents recorded")
    problems += [
        problem
        for check in matter["checks"]
        if (problem := check_problem(arguments.matter, check, latest.get(check)))
    ]
    for problem in problems:
        print(f"BLOCKED   {problem}")
    for check in matter["checks"]:
        if check in latest and latest[check]["result"] == "not-checked":
            print(f"DISCLOSE  {check} was not checked: {latest[check]['summary']}")
    print("Not ready for review." if problems else "Ready for a lawyer's review. This is not approval.")
    return int(bool(problems))


def report_tools(arguments: argparse.Namespace) -> int:
    missing = False
    for name in find_workflow(arguments.workflow)["components"]:
        component = COMPONENTS[name]
        for skill in component["skills"]:
            print(f"SKILL    {skill}: start it. This list cannot tell whether a skill is installed")
        if "marketplace" in component:
            publisher = component["marketplace"]
            print(f"OUTSIDE  {name}: published by {publisher}. To install it in Claude Code:")
            print(f"         /plugin marketplace add {publisher}")
            print(f"         /plugin install {name}@{publisher.split('/')[1]}")
        if "command" not in component:
            continue
        if shutil.which(component["command"]):
            print(f"COMMAND  {component['command']}: installed")
            continue
        missing = True
        address = f"https://github.com/kevanwee/{name}/archive/{component['commit']}.zip"
        print(f'MISSING  {component["command"]}: needs the package "{component["package"]} @ {address}"')
    return int(missing)


def parse_arguments(arguments: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="matter.py", description="Record the checks for one matter.")
    commands = parser.add_subparsers(required=True)

    def command(
        name: str, handler: Callable[[argparse.Namespace], int], summary: str
    ) -> argparse.ArgumentParser:
        subparser = commands.add_parser(name, help=summary)
        subparser.set_defaults(handler=handler)
        return subparser

    opening = command("open", open_matter, "start a record")
    opening.add_argument("matter", type=Path)
    opening.add_argument("--workflow", required=True)
    opening.add_argument("--instruction", required=True, help="the user's request, in their words")
    sources = command("source", add_sources, "record source documents and their hashes")
    sources.add_argument("matter", type=Path)
    sources.add_argument("files", nargs="+", help="paths from the current or matter folder")
    text = command("text", show_text, "print documents, with warnings about text a reader cannot see")
    text.add_argument("files", nargs="+", type=Path)
    logging = command("log", log_check, "record a check or a decision")
    logging.add_argument("matter", type=Path)
    logging.add_argument("--check", required=True)
    logging.add_argument("--result", required=True, choices=[*CHECK_RESULTS, "noted"])
    logging.add_argument("--summary", required=True)
    logging.add_argument("--evidence", help="file that shows the result")
    logging.add_argument("--covers", help="work product that was checked")
    readiness = command("ready", report_readiness, "report whether the work can go to a lawyer")
    readiness.add_argument("matter", type=Path)
    tools = command("tools", report_tools, "list the components a workflow needs")
    tools.add_argument("workflow")
    command("workflows", list_workflows, "list your own workflows and the built-in ones")
    return parser.parse_args(arguments)


def main(arguments: list[str]) -> int:
    parsed = parse_arguments(arguments)
    try:
        return int(parsed.handler(parsed))
    except MatterError as error:
        print(f"ERROR     {error}")
        return 2


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
