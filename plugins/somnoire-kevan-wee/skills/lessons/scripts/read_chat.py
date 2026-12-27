import argparse
import io
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

PAGE_CHARACTERS = 24000
REPLY_CHARACTERS = 1500
ADDED_BY_HOST = re.compile(
    r"<(system-reminder|task-notification|ide_opened_file|local-command-[a-z]+)>.*?</\1>", re.DOTALL
)

CODEX_SPEAKERS = {"UserMessage": "user", "AgentMessage": "assistant"}
CODEX_BOOKKEEPING = {"Reasoning", "ContextCompaction"}


def text_of(entry: dict[str, Any]) -> str:
    content = entry["message"]["content"]
    if isinstance(content, str):
        return content
    return "\n".join(block["text"] for block in content if block["type"] == "text")


def tools_in(entry: dict[str, Any]) -> list[str]:
    content = entry["message"]["content"]
    if isinstance(content, str):
        return []
    return [
        block["input"].get("skill", block["name"]) if block["name"] == "Skill" else block["name"]
        for block in content
        if block["type"] == "tool_use"
    ]


def shortened(text: str) -> str:
    left_out = len(text) - REPLY_CHARACTERS
    return text if left_out <= 0 else f"[{left_out} earlier characters left out] {text[-REPLY_CHARACTERS:]}"


def as_claude_entry(entry: dict[str, Any]) -> dict[str, Any]:
    payload = entry.get("payload", {})
    if payload.get("type") != "item_completed":
        return entry
    item = payload["item"]
    if item["type"] in CODEX_SPEAKERS:
        texts = [{"type": "text", "text": part["text"]} for part in item["content"] if "text" in part]
        return {"type": CODEX_SPEAKERS[item["type"]], "message": {"content": texts}}
    if item["type"] in CODEX_BOOKKEEPING:
        return entry
    return {
        "type": "assistant",
        "message": {"content": [{"type": "tool_use", "name": item["type"], "input": {}}]},
    }


def read_turns(path: Path) -> list[str]:
    turns: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        entry = as_claude_entry(json.loads(line))
        if entry.get("type") not in {"user", "assistant"} or entry.get("isSidechain") or entry.get("isMeta"):
            continue
        text = ADDED_BY_HOST.sub("", text_of(entry)).strip()
        if entry["type"] == "user" and text:
            speaker = "SUMMARY OF EARLIER CHAT" if entry.get("isCompactSummary") else "USER"
            turns.append({"heading": speaker, "said": text, "reply": "", "tools": []})
        if entry["type"] == "assistant" and turns:
            turns[-1]["reply"] = text or turns[-1]["reply"]
            turns[-1]["tools"] += tools_in(entry)
    return [
        f"=== {number} {turn['heading']}\n{turn['said']}\n"
        f"--- tools: {', '.join(dict.fromkeys(turn['tools'])) or 'none'}\n"
        f"--- last reply: {shortened(turn['reply'])}\n"
        for number, turn in enumerate(turns, start=1)
    ]


def find_chat(session: str) -> Path | None:
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
    codex = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    saved = [(path.stem, path) for path in claude.glob("projects/*/*.jsonl")]
    saved += [(path.stem.split("-", 6)[-1], path) for path in codex.glob("sessions/*/*/*/rollout-*.jsonl")]
    return next((path for name, path in saved if name == session), None)


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Print one chat, by its exact session ID.")
    parser.add_argument("session", nargs="?", default=os.environ.get("CODEX_THREAD_ID", ""))
    parser.add_argument("--start", type=int, default=1, help="message to start from")
    parsed = parser.parse_args(arguments)
    path = find_chat(parsed.session)
    if path is None:
        print("NOT FOUND  No saved chat has this ID. Review only what is visible, and say so.")
        return 2
    turns = read_turns(path)
    printed = 0
    for number, turn in enumerate(turns[parsed.start - 1 :], start=parsed.start):
        if printed and printed + len(turn) > PAGE_CHARACTERS:
            print(f"MORE       Messages {number} to {len(turns)} remain. Run again with --start {number}.")
            return 0
        print(turn)
        printed += len(turn)
    print(f"END        All {len(turns)} messages read.")
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
