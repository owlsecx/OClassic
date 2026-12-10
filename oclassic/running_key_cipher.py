from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, gi, info, ph, print_result, warn

def running_key(text: str, key: str, mode: str) -> str:
    key_letters = [c for c in key.upper() if c.isalpha()]
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha() and ki < len(key_letters):
            shift = ord(key_letters[ki]) - ord("A")
            if mode == "D":
                shift = -shift
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return "".join(result)


def cipher_running_key():
    ph("Running Key Cipher")
    info("Key must be as long as the message (e.g., a passage from a book).")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = gi("[»] Running key (long text): ")
    if not key:
        return
    key_alpha = [c for c in key.upper() if c.isalpha()]
    text_alpha = sum(1 for c in text if c.isalpha())
    if len(key_alpha) < text_alpha:
        warn(f"Key shorter than message ({len(key_alpha)} < {text_alpha} letters) — some chars unchanged")
    result = running_key(text, key, mode)
    print_result("Running Key", mode, text, result,
                 notes="Security depends entirely on key secrecy and non-repetition")
    export_result({"cipher": "Running Key", "mode": mode, "input": text, "output": result})
