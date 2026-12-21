"""Read references/adequacy.json (the Commission's list of adequacy decisions).

Never raises: returns (data, None) or (None, plain message). The check program uses
only id, code, kind, expiry and list_checked_on; the rest is for the reader.
"""
from __future__ import annotations

import json
from pathlib import Path


def load_adequacy(ctx):
    override = getattr(ctx, "adequacy_override", None)
    if override is not None:
        data, where = override, "the supplied adequacy list"
    else:
        path = Path(ctx.references_dir) / "adequacy.json"
        where = str(path)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None, f"The adequacy list was not found: {path}"
        except (OSError, ValueError) as exc:
            return None, f"The adequacy list could not be read ({exc}): {path}"
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return None, f"{where} has no 'entries' list."
    entries = {}
    for item in data["entries"]:
        if isinstance(item, dict) and isinstance(item.get("id"), str):
            entries[item["id"]] = item
    return {"entries": entries, "list_checked_on": data.get("list_checked_on")}, None
