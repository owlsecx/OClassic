from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, gi, ph, print_result

def caesar(text: str, shift: int, mode: str) -> str:
    if mode == "D":
        shift = -shift
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)


def cipher_caesar():
    ph("Caesar Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        shift = int(gi("[»] Shift (1–25): ")) % 26
    except (ValueError, TypeError):
        err("Invalid shift — must be integer 1-25")
        return
    result = caesar(text, shift, mode)
    print_result("Caesar", mode, text, result, f"shift={shift}")
    export_result({"cipher": "Caesar", "mode": mode, "shift": shift, "input": text, "output": result})


def rot13(text: str) -> str:
    return caesar(text, 13, "E")


def cipher_rot13():
    ph("ROT13")
    text = get_text()
    if not text:
        return
    result = rot13(text)
    print_result("ROT13", "E/D", text, result, notes="ROT13 is self-inverse — apply twice to recover original")
    export_result({"cipher": "ROT13", "input": text, "output": result})
