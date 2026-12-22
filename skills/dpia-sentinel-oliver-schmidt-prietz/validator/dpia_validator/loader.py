"""Read a result file into its head data. Never raises: returns (data, None)
or (None, plain message).

Two input kinds:
  - a Markdown result: the YAML data head between the first two `---` lines;
  - a JSON file holding the same data (what --emit-json writes).
An old-format data file (schema 1.0 sidecar) gets one clear message.
"""
from __future__ import annotations

import datetime as _dt
import json
import re
from pathlib import Path

_HEAD_RE = re.compile(r"\A\ufeff?---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL)

OLD_FORMAT_MESSAGE = (
    "This is the old data file format (a version 1.0 sidecar). It cannot be "
    "checked in the new format. Give it to the skill as starting material: the "
    "skill takes the facts from it and writes a new result file."
)


class DuplicateKeyError(ValueError):
    """The same key is written twice in one mapping."""

    def __init__(self, key, line=None):
        self.key = key
        self.line = line
        super().__init__(key)


def _duplicate_message(exc, where):
    at = f" (line {exc.line})" if exc.line else ""
    return (f"{where} writes the key '{exc.key}' twice{at}, so one of the two values would be silently "
            f"dropped. Keep one value for '{exc.key}' and delete the other.")


def _json_pairs(pairs):
    seen = {}
    for key, value in pairs:
        if key in seen:
            raise DuplicateKeyError(key)
        seen[key] = value
    return seen


def _unique_key_safe_loader(yaml):
    """A safe YAML loader that refuses a repeated key, at any depth."""

    class UniqueKeySafeLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            seen = set()
            for key_node, _ in node.value:
                if key_node.tag == "tag:yaml.org,2002:merge":
                    continue
                try:
                    key = self.construct_object(key_node, deep=True)
                    hash(key)
                except Exception:   # a bad key is reported by the normal loader below
                    continue
                if key in seen:
                    # the head starts on line 2 of the file (line 1 is the opening '---')
                    raise DuplicateKeyError(key, key_node.start_mark.line + 2)
                seen.add(key)
            return super().construct_mapping(node, deep)

    return UniqueKeySafeLoader


def _safe_load(yaml, text: str):
    """Like yaml.safe_load, with the extra refusals above. Only plain data comes out: a tag that asks for a Python object is an error."""
    loader = _unique_key_safe_loader(yaml)(text)
    try:
        return loader.get_single_data()
    finally:
        loader.dispose()


def _plain_dates(value):
    """YAML turns an unquoted 2026-12-18 into a date object; the data head
    wants plain text. Convert recursively."""
    if isinstance(value, (_dt.datetime, _dt.date)):
        return value.isoformat()
    if isinstance(value, dict):
        return {str(k): _plain_dates(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain_dates(v) for v in value]
    return value


def _read_text(path: Path):
    try:
        return path.read_text(encoding="utf-8"), None
    except FileNotFoundError:
        return None, f"The result file was not found: {path}"
    except IsADirectoryError:
        return None, f"The path is a directory, not a result file: {path}"
    except UnicodeDecodeError as exc:
        return None, f"The result file is not valid UTF-8 text ({exc}): {path}"
    except OSError as exc:
        return None, f"The result file could not be read ({type(exc).__name__}: {exc}): {path}"


def _parse_markdown(text: str):
    match = _HEAD_RE.match(text)
    if not match:
        return None, ("The result file has no data head. It must start with a line "
                      "'---', then the head fields, then a second line '---'.")
    try:
        import yaml
    except ImportError:
        return None, ("The Markdown reader needs the pyyaml package. Run the program "
                      "with 'uv run validator/validate.py ...' or give it the JSON file.")
    try:
        return _safe_load(yaml, match.group(1)), None
    except DuplicateKeyError as exc:
        return None, _duplicate_message(exc, "The data head")
    except yaml.YAMLError as exc:
        first = str(exc).splitlines()[0] if str(exc) else type(exc).__name__
        return None, (f"The data head is not valid YAML ({first}). Quote text that "
                      "contains a colon, and check the indentation.")
    except Exception as exc:  # defensive: the loader must never raise
        return None, f"The data head could not be read ({type(exc).__name__})."


def read_result(path: Path):
    text, error = _read_text(Path(path))
    if error:
        return None, error
    if Path(path).suffix.lower() == ".json":
        try:
            data = json.loads(text, object_pairs_hook=_json_pairs)
        except DuplicateKeyError as exc:
            return None, _duplicate_message(exc, "The JSON file")
        except json.JSONDecodeError as exc:
            return None, f"The file is not valid JSON ({exc}): {path}"
    else:
        data, error = _parse_markdown(text)
        if error:
            return None, error
    data = _plain_dates(data)
    if isinstance(data, dict) and "schema_version" in data and "format_version" not in data:
        return None, OLD_FORMAT_MESSAGE
    return data, None
