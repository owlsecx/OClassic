from __future__ import annotations

from .colors import C, color
from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, gi, ph, print_result

def xor_cipher(text: str, key: str, output_hex: bool = False) -> str:
    kb  = key.encode("utf-8")
    raw = bytearray()
    for i, b in enumerate(text.encode("utf-8")):
        raw.append(b ^ kb[i % len(kb)])
    if output_hex:
        return raw.hex()
    try:
        return raw.decode("utf-8", errors="replace")
    except Exception:
        return raw.hex()


def xor_hex(hex_str: str, key: str) -> str:
    try:
        raw = bytes.fromhex(hex_str.replace(" ", ""))
    except ValueError:
        return "Invalid hex input"
    kb  = key.encode("utf-8")
    out = bytearray(b ^ kb[i % len(kb)] for i, b in enumerate(raw))
    try:
        return out.decode("utf-8", errors="replace")
    except Exception:
        return out.hex()


def cipher_xor():
    ph("XOR Cipher")
    get_mode(symmetric=True)
    print()
    print(color("  Input format:  [T] Plain text  [H] Hex string", C.WHITE))
    fmt = gi("[»] Format (T/H): ").upper() or "T"

    if fmt == "H":
        text = gi("[»] Enter hex string (e.g. 4f776c): ")
        if not text:
            return
        key = gi("[»] Key: ")
        if not key:
            return
        result = xor_hex(text, key)
        print_result("XOR", "D", text, result, key)
        export_result({"cipher": "XOR", "format": "hex", "key": key, "input": text, "output": result})
    else:
        text = get_text()
        if not text:
            return
        key  = gi("[»] Key (any string): ")
        if not key:
            return
        hex_out = gi("[?] Output as hex? (Y/N, default N): ").upper() == "Y"
        result  = xor_cipher(text, key, hex_out)
        print_result("XOR", "E/D", text, result, key,
                     notes="XOR is symmetric — reapply with same key to reverse")
        export_result({"cipher": "XOR", "key": key, "input": text, "output": result})
