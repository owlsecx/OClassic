from __future__ import annotations

from .cryptanalysis_utilities import index_of_coincidence
from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, gi, info, ph, print_result

def vigenere(text: str, key: str, mode: str) -> str:
    key = "".join(c for c in key.upper() if c.isalpha())
    if not key:
        return text
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord("A")
            if mode == "D":
                shift = -shift
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return "".join(result)


def cipher_vigenere():
    ph("Vigenere Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = gi("[»] Key (letters only): ")
    if not key:
        err("Key cannot be empty")
        return
    key_clean = "".join(c for c in key.upper() if c.isalpha())
    if not key_clean:
        err("Key must contain at least one letter")
        return
    result = vigenere(text, key, mode)
    print_result("Vigenere", mode, text, result, key_clean)

    # Show IC for analysis hint
    ic = index_of_coincidence(result)
    info(f"Index of Coincidence (ciphertext): {ic:.4f}  (English ≈ 0.065, random ≈ 0.038)")
    export_result({"cipher": "Vigenere", "mode": mode, "key": key_clean, "input": text, "output": result, "IC": ic})
