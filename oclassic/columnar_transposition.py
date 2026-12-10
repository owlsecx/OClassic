from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, gi, ph, print_result

def columnar_encrypt(text: str, key: str) -> str:
    key   = key.upper()
    order = sorted(range(len(key)), key=lambda i: key[i])
    cols  = len(key)
    pad   = (cols - len(text) % cols) % cols
    text  += "X" * pad
    grid  = [text[i:i+cols] for i in range(0, len(text), cols)]
    return "".join("".join(row[c] for row in grid) for c in order)


def columnar_decrypt(text: str, key: str) -> str:
    key    = key.upper()
    cols   = len(key)
    rows   = len(text) // cols
    order  = sorted(range(cols), key=lambda i: key[i])
    col_data = [text[i*rows:(i+1)*rows] for i in range(cols)]
    grid   = [""] * cols
    for i, orig_col in enumerate(order):
        grid[orig_col] = col_data[i]
    return "".join(grid[c][r] for r in range(rows) for c in range(cols))


def cipher_columnar():
    ph("Columnar Transposition Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = gi("[»] Keyword (letters, length = number of columns): ")
    if not key or not key.isalpha():
        err("Key must contain only letters")
        return
    if len(key) > len(text):
        err("Key length must be ≤ text length")
        return
    result = columnar_encrypt(text, key) if mode == "E" else columnar_decrypt(text, key)
    print_result("Columnar Transposition", mode, text, result, key,
                 notes="Padding 'X' characters may be present in encrypted output")
    export_result({"cipher": "Columnar", "mode": mode, "key": key, "input": text, "output": result})
