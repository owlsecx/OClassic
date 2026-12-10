from __future__ import annotations

import re

from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, ph, print_result

def a1z26_encode(text: str) -> str:
    words = []
    for w in text.lower().split(" "):
        nums = [str(ord(c) - 96) for c in w if c.isalpha()]
        words.append("-".join(nums))
    return " ".join(words)


def a1z26_decode(text: str) -> str:
    words = []
    for w in text.strip().split():
        letters = []
        for tok in re.split(r"[-,]", w):
            tok = tok.strip()
            if tok.isdigit() and 1 <= int(tok) <= 26:
                letters.append(chr(int(tok) + 96))
        words.append("".join(letters))
    return " ".join(words)


def cipher_a1z26():
    ph("A1Z26 Cipher  (A=1 … Z=26)")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = a1z26_encode(text) if mode == "E" else a1z26_decode(text)
    print_result("A1Z26", mode, text, result,
                 notes="Letters → numbers (A=1..Z=26); '-' joins letters, space joins words")
    export_result({"cipher": "A1Z26", "mode": mode, "input": text, "output": result})
