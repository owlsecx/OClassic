from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import get_text, ph, print_result

def atbash(text: str) -> str:
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr(base + 25 - (ord(ch) - base)))
        else:
            result.append(ch)
    return "".join(result)


def cipher_atbash():
    ph("Atbash Cipher")
    text = get_text()
    if not text:
        return
    result = atbash(text)
    print_result("Atbash", "E/D", text, result, notes="Atbash is symmetric — reverses the alphabet (A↔Z, B↔Y…)")
    export_result({"cipher": "Atbash", "input": text, "output": result})
