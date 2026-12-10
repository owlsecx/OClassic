from __future__ import annotations

import base64
import re
from typing import List, Tuple

from .polybius_square import polybius_decrypt
from .morse_code import morse_decode
from .caesar import caesar, rot13
from .atbash import atbash
from .bacon import bacon_decrypt
from .colors import C, color
from .cryptanalysis_utilities import chi_squared, frequency_analysis, index_of_coincidence, suggest_vigenere_key_length
from .session_log_export import export_result
from .ui_helpers import get_text, info, kv, ph, sec

def auto_detect(text: str) -> List[Tuple[str, str, str]]:
    clues: List[Tuple[str, str, str]] = []
    clean  = "".join(c for c in text.upper() if c.isalpha() or c.isspace())
    tokens = clean.split()

    # Bacon — all tokens are 5-char A/B strings
    if tokens and all(len(t) == 5 and set(t).issubset({"A", "B"}) for t in tokens):
        clues.append(("Bacon", "HIGH", bacon_decrypt(text)))

    # Polybius — all tokens are 2-digit combos of 1-5
    if tokens and all(len(t) == 2 and t.isdigit() and all(c in "12345" for c in t) for t in tokens):
        clues.append(("Polybius", "HIGH", polybius_decrypt(text)))

    # Morse — contains dots, dashes, slashes
    if re.search(r"^[.\- /]+$", text.strip()):
        clues.append(("Morse Code", "HIGH", morse_decode(text)))

    # Base64 — matches base64 pattern
    if re.match(r"^[A-Za-z0-9+/]+=*$", text.strip()) and len(text) % 4 == 0:
        try:
            decoded = base64.b64decode(text).decode("utf-8", errors="replace")
            if decoded.isprintable():
                clues.append(("Base64", "HIGH", decoded[:60]))
        except Exception:
            pass

    # ROT13
    rot = rot13(text)
    if sum(c.isalpha() for c in rot) > len(rot) * 0.5:
        clues.append(("ROT13", "MEDIUM", rot[:60]))

    # Atbash
    atb = atbash(text)
    if atb != text:
        clues.append(("Atbash", "LOW", atb[:60]))

    # XOR — non-ASCII characters present
    if any(ord(c) > 127 for c in text):
        clues.append(("XOR", "MEDIUM", "Non-ASCII bytes detected — likely XOR or binary"))

    # IC-based hints
    ic = index_of_coincidence(text)
    if ic > 0.060:
        best = cipher_brute_candidates(text)
        hint = f"shift={best[0]} → {best[2][:40]}"
        clues.append(("Caesar",  "MEDIUM", hint))
        clues.append(("Affine",  "LOW",    "Try affine with brute force a/b values"))
    elif ic > 0.045:
        kl = suggest_vigenere_key_length(text)
        clues.append(("Vigenere",  "MEDIUM", f"Suggested key lengths: {kl}"))
        clues.append(("Beaufort",  "LOW",    "Similar IC to Vigenere"))
    else:
        clues.append(("Playfair",  "LOW",    "Low IC consistent with Playfair digraph cipher"))
        clues.append(("Rail Fence","LOW",    "Transposition ciphers preserve IC"))
        clues.append(("Columnar",  "LOW",    "Transposition — try various key lengths"))

    return clues


def cipher_brute_candidates(text: str) -> Tuple[int, float, str]:
    best_shift, best_chi2, best_dec = 0, float("inf"), text
    for shift in range(26):
        dec  = caesar(text, shift, "D")
        freq = frequency_analysis(dec)
        chi2 = chi_squared(freq)
        if chi2 < best_chi2:
            best_chi2, best_shift, best_dec = chi2, shift, dec
    return best_shift, best_chi2, best_dec


def cipher_auto_detect():
    ph("Auto-Detect Cipher Type")
    text = get_text("[»] Enter ciphertext: ")
    if not text:
        return
    clues = auto_detect(text)
    ic    = index_of_coincidence(text)

    sec("Detection Results")
    print(color(
        f"   {'Confidence':<12}  {'Cipher':<22}  Best Guess / Hint",
        C.YELLOW + C.BOLD
    ))
    print(color("   " + "─" * 70, C.DIM))
    for cipher, conf, hint in clues:
        conf_clr = C.GREEN if conf == "HIGH" else C.YELLOW if conf == "MEDIUM" else C.GRAY
        print(
            f"   {color(f'[{conf}]', conf_clr + C.BOLD):<22}"
            f"  {color(cipher, C.CYAN):<22}"
            f"  {color(hint[:55], C.WHITE)}"
        )
    sec("Text Statistics")
    kv("Index of Coincidence", f"{ic:.4f}")
    kv("Letter count",  sum(1 for c in text if c.isalpha()))
    kv("Total length",  len(text))
    print()
    info("Start with HIGH confidence matches. Use Brute Force for Caesar confirmation.")
    export_result({"analysis": "Auto-Detect", "IC": ic, "candidates": [
        {"cipher": c, "confidence": conf, "hint": h} for c, conf, h in clues
    ]})
