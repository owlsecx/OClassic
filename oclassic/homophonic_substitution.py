from __future__ import annotations

import random
from typing import Dict, List

from .colors import EN_FREQ
from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, ph, print_result

_HOMO_TABLE: Dict[str, List[str]] = {}


_HOMO_REV:   Dict[str, str]       = {}


def _init_homo():
    global _HOMO_TABLE, _HOMO_REV
    codes = list(f"{i:02d}" for i in range(100))
    # Distribute codes by English frequency
    freq_order = sorted(EN_FREQ, key=lambda c: -EN_FREQ[c])
    alloc = [4,4,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1]
    idx   = 0
    for i, ch in enumerate(freq_order):
        n = alloc[i] if i < len(alloc) else 1
        _HOMO_TABLE[ch] = codes[idx:idx+n]
        idx += n
    for ch, cs in _HOMO_TABLE.items():
        for c in cs:
            _HOMO_REV[c] = ch


_init_homo()


def homo_encrypt(text: str) -> str:
    result = []
    for ch in text.upper():
        if ch in _HOMO_TABLE:
            result.append(random.choice(_HOMO_TABLE[ch]))
        elif ch == " ":
            result.append(" ")
        else:
            result.append(ch)
    return " ".join(result)


def homo_decrypt(text: str) -> str:
    result = []
    for tok in text.split():
        result.append(_HOMO_REV.get(tok, tok if not tok.isdigit() else "?"))
    return "".join(result)


def cipher_homophonic():
    ph("Homophonic Substitution Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = homo_encrypt(text) if mode == "E" else homo_decrypt(text)
    print_result("Homophonic", mode, text, result,
                 notes="Multiple code numbers per letter defeat simple frequency analysis")
    export_result({"cipher": "Homophonic", "mode": mode, "input": text, "output": result})
