from __future__ import annotations

import string
from typing import List, Tuple

from .colors import C, color
from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, gi, ph, print_result, sec

def _build_playfair(key: str) -> List[List[str]]:
    key  = key.upper().replace("J", "I")
    seen: List[str] = []
    for ch in key + string.ascii_uppercase:
        if ch == "J":
            continue
        if ch not in seen:
            seen.append(ch)
    return [seen[i*5:(i+1)*5] for i in range(5)]


def _find_pos(matrix: List[List[str]], ch: str) -> Tuple[int, int]:
    ch = ch.upper().replace("J", "I")
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c
    return -1, -1


def _playfair_prep(text: str) -> List[str]:
    text   = text.upper().replace("J", "I")
    text   = "".join(c for c in text if c.isalpha())
    result = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "X"
        if a == b:
            result.append(a + "X")
            i += 1
        else:
            result.append(a + b)
            i += 2
    return result


def playfair(text: str, key: str, mode: str) -> str:
    matrix = _build_playfair(key)
    pairs  = _playfair_prep(text)
    d      = 1 if mode == "E" else -1
    result = []
    for pair in pairs:
        r1, c1 = _find_pos(matrix, pair[0])
        r2, c2 = _find_pos(matrix, pair[1])
        if r1 < 0 or r2 < 0:
            continue
        if r1 == r2:
            result.append(matrix[r1][(c1+d)%5] + matrix[r2][(c2+d)%5])
        elif c1 == c2:
            result.append(matrix[(r1+d)%5][c1] + matrix[(r2+d)%5][c2])
        else:
            result.append(matrix[r1][c2] + matrix[r2][c1])
    return "".join(result)


def cipher_playfair():
    ph("Playfair Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = gi("[»] Key: ")
    if not key:
        return
    result = playfair(text, key, mode)
    print_result("Playfair", mode, text, result, key,
                 notes="J is treated as I in Playfair; padding 'X' may appear in output")

    # Show matrix
    show_m = gi("[?] Show Playfair matrix? (Y/N): ").upper()
    if show_m == "Y":
        matrix = _build_playfair(key)
        sec("Playfair Matrix")
        for row in matrix:
            print("   " + "  ".join(color(c, C.CYAN + C.BOLD) for c in row))

    export_result({"cipher": "Playfair", "mode": mode, "key": key, "input": text, "output": result})
