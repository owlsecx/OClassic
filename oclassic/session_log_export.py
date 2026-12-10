from __future__ import annotations

import json
from datetime import datetime
from typing import Dict, List

from .colors import LOG_FILE, TOOL_NAME, VERSION
from .ui_helpers import err, gi, good, info, kv, ph, subsec

_SESSION_LOG: List[Dict] = []


def _log_entry(data: Dict):
    entry = {"timestamp": datetime.now().isoformat(), **data}
    _SESSION_LOG.append(entry)
    # Append to file log silently
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            ts = entry["timestamp"]
            f.write(f"[{ts}]\n")
            for k, v in data.items():
                f.write(f"  {k}: {v}\n")
            f.write("─" * 60 + "\n\n")
    except Exception:
        pass


def export_result(data: Dict, prefix: str = "oclassic"):
    _log_entry(data)
    print()
    choice = gi("[?] Export? [J]SON  [T]XT  [H]TML  [N]o: ").upper()
    if choice not in ("J", "T", "H"):
        return
    ts  = datetime.now().strftime("%Y%m%d_%H%M%S")
    ext = {"J": "json", "T": "txt", "H": "html"}[choice]
    fn  = f"{prefix}_{ts}.{ext}"
    try:
        if choice == "J":
            with open(fn, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        elif choice == "T":
            with open(fn, "w", encoding="utf-8") as f:
                for k, v in data.items():
                    f.write(f"{k}: {v}\n")
        elif choice == "H":
            fn = _html_export(data, fn)
        good(f"Saved: {fn}")
    except Exception as e:
        err(f"Export failed: {e}")


def _html_export(data: Dict, path: str) -> str:
    def esc(s): return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
    rows = "".join(
        f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>"
        for k, v in data.items()
    )
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"/>
<title>{TOOL_NAME} Result</title>
<style>
body{{background:#0d1117;color:#c9d1d9;font-family:'Courier New',monospace;padding:32px}}
h1{{color:#58a6ff}}table{{border-collapse:collapse;width:100%;max-width:800px}}
td{{padding:10px 16px;border:1px solid #30363d}}td:first-child{{color:#8b949e;width:160px}}
</style></head><body>
<h1>⬡ {TOOL_NAME} v{VERSION}</h1>
<p style="color:#8b949e">{datetime.now().isoformat()}</p>
<table>{rows}</table>
</body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def show_session_log():
    ph("Session Log")
    if not _SESSION_LOG:
        info("No operations performed in this session yet.")
        return
    for i, entry in enumerate(_SESSION_LOG, 1):
        subsec(f"Operation #{i}  [{entry.get('timestamp','')}]")
        for k, v in entry.items():
            if k != "timestamp":
                kv(k, str(v)[:100])
