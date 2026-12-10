from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import get_text, ph, print_result

def rot47(text: str) -> str:
    out = []
    for ch in text:
        o = ord(ch)
        out.append(chr(33 + (o - 33 + 47) % 94) if 33 <= o <= 126 else ch)
    return "".join(out)


def cipher_rot47():
    ph("ROT47 Cipher")
    text = get_text()
    if not text:
        return
    result = rot47(text)
    print_result("ROT47", "E/D", text, result,
                 notes="Rotates all printable ASCII (33-126) by 47; self-inverse")
    export_result({"cipher": "ROT47", "input": text, "output": result})
