from __future__ import annotations

from typing import Optional

from .colors import C, color
from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, gi, ph, print_result

AFFINE_VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]


def _mod_inverse(a: int, m: int = 26) -> Optional[int]:
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def affine(text: str, a: int, b: int, mode: str) -> Optional[str]:
    if a not in AFFINE_VALID_A:
        return None
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            x    = ord(ch) - base
            if mode == "E":
                y = (a * x + b) % 26
            else:
                a_inv = _mod_inverse(a)
                if a_inv is None:
                    return None
                y = (a_inv * (x - b)) % 26
            result.append(chr(y + base))
        else:
            result.append(ch)
    return "".join(result)


def cipher_affine():
    ph("Affine Cipher")
    print(color(f"   Valid 'a' values: {AFFINE_VALID_A}", C.DIM + C.TEAL))
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        a = int(gi("[»] Key a (coprime with 26): "))
        b = int(gi("[»] Key b (0–25): "))
    except (ValueError, TypeError):
        err("Keys must be integers")
        return
    b = b % 26
    result = affine(text, a, b, mode)
    if result is None:
        err(f"'a={a}' is not valid. Must be coprime with 26. Valid: {AFFINE_VALID_A}")
        return
    print_result("Affine", mode, text, result, f"a={a}, b={b}")
    export_result({"cipher": "Affine", "mode": mode, "a": a, "b": b, "input": text, "output": result})
