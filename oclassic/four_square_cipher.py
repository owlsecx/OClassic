from __future__ import annotations

import string
from typing import List, Tuple

from .playfair import _playfair_prep
from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, gi, ph, print_result

def _build_square(key: str) -> List[str]:
    key  = "".join(c for c in key.upper() if c.isalpha() and c != "J")
    seen: List[str] = []
    for ch in key + string.ascii_uppercase:
        if ch == "J":
            continue
        if ch not in seen:
            seen.append(ch)
    return seen[:25]


def four_square(text: str, key1: str, key2: str, mode: str) -> str:
    alpha   = [c for c in string.ascii_uppercase if c != "J"]
    sq1     = _build_square(key1)   # upper-right
    sq2     = _build_square(key2)   # lower-left
    plain_s = alpha                  # upper-left  (plaintext)
    ciph_s  = alpha                  # lower-right (ciphertext)

    def pos(sq: List[str], ch: str) -> Tuple[int, int]:
        ch = ch.upper().replace("J", "I")
        idx = sq.index(ch) if ch in sq else 0
        return divmod(idx, 5)

    pairs = _playfair_prep(text)
    result = []
    for pair in pairs:
        r1, c1 = pos(plain_s, pair[0])
        r2, c2 = pos(plain_s, pair[1])
        if mode == "E":
            result.append(sq1[r1*5+c2] + sq2[r2*5+c1])
        else:
            result.append(plain_s[r1*5+c2] + plain_s[r2*5+c1])
    return "".join(result)


def cipher_four_square():
    ph("Four-Square Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key1 = gi("[»] Key 1 (for upper-right square): ")
    key2 = gi("[»] Key 2 (for lower-left square): ")
    if not key1 or not key2:
        err("Both keys required")
        return
    result = four_square(text, key1, key2, mode)
    print_result("Four-Square", mode, text, result, f"K1={key1.upper()}, K2={key2.upper()}")
    export_result({"cipher": "Four-Square", "mode": mode, "key1": key1, "key2": key2, "input": text, "output": result})
