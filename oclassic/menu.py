from __future__ import annotations

import os
import sys
import traceback

from .polybius_square import cipher_polybius
from .xor_cipher import cipher_xor
from .columnar_transposition import cipher_columnar
from .four_square_cipher import cipher_four_square
from .running_key_cipher import cipher_running_key
from .homophonic_substitution import cipher_homophonic
from .morse_code import cipher_morse
from .base64_classical_encoding import cipher_base64
from .brute_force_caesar import cipher_brute_force
from .frequency_analysis_module import cipher_freq_analysis
from .caesar import cipher_caesar, cipher_rot13
from .auto_detect import cipher_auto_detect
from .rot47 import cipher_rot47
from .a1z26 import cipher_a1z26
from .atbash import cipher_atbash
from .vigenere import cipher_vigenere
from .beaufort import cipher_beaufort
from .affine import cipher_affine
from .playfair import cipher_playfair
from .rail_fence import cipher_rail_fence
from .bacon import cipher_bacon
from .banner import banner
from .colors import C, WEBSITE, color, strip_color
from .help import show_help
from .session_log_export import show_session_log
from .ui_helpers import clear, err, pause, warn

MENU_ITEMS = [
    ("1",  "Caesar Cipher",           cipher_caesar),
    ("2",  "ROT13",                   cipher_rot13),
    ("3",  "Atbash Cipher",           cipher_atbash),
    ("4",  "Vigenere Cipher",         cipher_vigenere),
    ("5",  "Beaufort Cipher",         cipher_beaufort),
    ("6",  "Affine Cipher",           cipher_affine),
    ("7",  "Playfair Cipher",         cipher_playfair),
    ("8",  "Rail Fence Cipher",       cipher_rail_fence),
    ("9",  "Bacon's Cipher",          cipher_bacon),
    ("10", "Polybius Square",         cipher_polybius),
    ("11", "XOR Cipher",              cipher_xor),
    ("12", "Columnar Transposition",  cipher_columnar),
    ("13", "Four-Square Cipher",      cipher_four_square),
    ("14", "Running Key Cipher",      cipher_running_key),
    ("15", "Homophonic Substitution", cipher_homophonic),
    ("16", "Morse Code",              cipher_morse),
    ("17", "Base64 Encoding",         cipher_base64),
    ("18", "Brute Force Caesar",      cipher_brute_force),
    ("19", "Frequency Analysis",      cipher_freq_analysis),
    ("20", "Auto-Detect Cipher",      cipher_auto_detect),
    ("21", "ROT47 Cipher",            cipher_rot47),
    ("22", "A1Z26 Cipher",            cipher_a1z26),
]


EXTRA = [
    ("L",  "Session Log",  show_session_log),
    ("H",  "Help",         show_help),
    ("0",  "Exit",         None),
]


def main_menu():
    dispatch = {k: fn for k, _, fn in MENU_ITEMS + EXTRA if fn}
    half     = (len(MENU_ITEMS) + 1) // 2
    col1     = MENU_ITEMS[:half]
    col2     = MENU_ITEMS[half:]

    while True:
        clear()
        banner()

        W = 36
        print(color(f"  ┌{'─'*W}┬{'─'*W}┐", C.DIM + C.CYAN))
        max_r = max(len(col1), len(col2))
        for i in range(max_r):
            def fmt(item):
                if item is None:
                    return " " * W
                k, name, _ = item
                raw = f"  {color(f'[{k:>2}]', C.GREEN)} {color(name, C.WHITE)}"
                visible = len(strip_color(raw))
                return raw + " " * max(W - visible, 0)
            l = fmt(col1[i] if i < len(col1) else None)
            r = fmt(col2[i] if i < len(col2) else None)
            print(color("  │", C.DIM + C.CYAN) + l + color("│", C.DIM + C.CYAN) + r + color("│", C.DIM + C.CYAN))
        print(color(f"  └{'─'*W}┴{'─'*W}┘", C.DIM + C.CYAN))
        print()
        print(
            color("  [L]", C.TEAL)   + " Session Log    " +
            color("[H]", C.YELLOW)   + " Help    " +
            color("[0]", C.RED)      + " Exit"
        )
        print(color("  ─" + "─" * 70, C.DIM + C.CYAN))
        print(color("  ⚑ Companion tool to OCrypt — owlsec.org", C.DIM + C.CYAN))
        print()

        try:
            choice = input(color("\n [»] Select cipher: ", C.CYAN)).strip().upper()
        except (EOFError, KeyboardInterrupt):
            choice = "0"   # Ctrl-D / closed input / Ctrl-C at the menu: exit cleanly

        if choice == "0":
            print(color(f"\n  Goodbye! — {WEBSITE}\n", C.CYAN))
            sys.exit(0)
        elif choice in dispatch:
            try:
                clear()
                dispatch[choice]()
            except KeyboardInterrupt:
                warn("Interrupted")
            except Exception as e:
                err(f"Unexpected error: {e}")
                if os.getenv("OCLASSIC_DEBUG"):
                    traceback.print_exc()
            pause()
        else:
            err("Invalid choice — enter 1-22, L, H, or 0")
            import time; time.sleep(1)
