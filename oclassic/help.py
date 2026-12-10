from __future__ import annotations

from .colors import C, LOG_FILE, color
from .ui_helpers import ph

def show_help():
    ph("Help & Cipher Reference")
    ciphers_info = [
        (" 1", "Caesar",                "Shift alphabet by N; monoalphabetic; easily broken"),
        (" 2", "ROT13",                 "Caesar shift=13; self-inverse"),
        (" 3", "Atbash",                "Reverse alphabet (A↔Z); self-inverse"),
        (" 4", "Vigenere",              "Polyalphabetic key; IC test breaks it"),
        (" 5", "Beaufort",              "Vigenere variant; symmetric"),
        (" 6", "Affine",                "y=(ax+b)mod26; key must be coprime 26"),
        (" 7", "Playfair",              "Digraph substitution; 5×5 key matrix"),
        (" 8", "Rail Fence",            "Zigzag transposition; N rails"),
        (" 9", "Bacon",                 "5-bit A/B encoding (1605)"),
        ("10", "Polybius Square",       "5×5 grid coordinates; I=J"),
        ("11", "XOR",                   "Bitwise XOR with repeating key"),
        ("12", "Columnar Transposition","Reorder columns by keyword"),
        ("13", "Four-Square",           "Two Playfair keys; stronger digraph cipher"),
        ("14", "Running Key",           "Vigenere with book/passage as key"),
        ("15", "Homophonic",            "Multiple code symbols per letter; defeats freq. analysis"),
        ("16", "Morse Code",            "International dot-dash encoding"),
        ("17", "Base64",                "Binary-to-text encoding (not encryption)"),
        ("18", "Brute Force Caesar",    "Try all 26 shifts; ranked by chi-square score"),
        ("19", "Frequency Analysis",    "Letter freq + IC + Kasiski for cipher identification"),
        ("20", "Auto-Detect",           "Heuristic cipher type identification"),
    ]
    print()
    print(color(f"   {'#':3}  {'Cipher':<28}  Notes", C.YELLOW + C.BOLD))
    print(color("   " + "─" * 72, C.DIM))
    for num, name, note in ciphers_info:
        print(f"   {color(num, C.GREEN):3}  {color(name, C.CYAN):<28}  {color(note, C.WHITE)}")
    print()
    print(color("   ⚠  Classical ciphers are NOT secure for modern data protection.", C.ORANGE + C.BOLD))
    print(color("      Use OCrypt (owlsec.org) for real-world encryption needs.", C.DIM + C.WHITE))
    print()
    print(color("   Session log:", C.YELLOW + C.BOLD))
    print(color(f"      All operations logged to: {LOG_FILE}", C.WHITE))
    print()
