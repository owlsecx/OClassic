from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, gi, ph, print_result

def beaufort(text: str, key: str) -> str:
    key = "".join(c for c in key.upper() if c.isalpha())
    if not key:
        return text
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord("A")
            base  = ord("A") if ch.isupper() else ord("a")
            result.append(chr((shift - (ord(ch) - base)) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return "".join(result)


def cipher_beaufort():
    ph("Beaufort Cipher")
    get_mode(symmetric=True)
    text = get_text()
    if not text:
        return
    key = gi("[»] Key: ")
    if not key:
        return
    result = beaufort(text, key)
    print_result("Beaufort", "E/D", text, result, key, notes="Beaufort is self-inverse (symmetric)")
    export_result({"cipher": "Beaufort", "key": key, "input": text, "output": result})
