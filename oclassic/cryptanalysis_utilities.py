from __future__ import annotations

import collections
import string
from typing import Dict, List

from .colors import C, EN_FREQ, color
from .ui_helpers import sec

def index_of_coincidence(text: str) -> float:
    text = text.upper()
    text = "".join(c for c in text if c.isalpha())
    n = len(text)
    if n < 2:
        return 0.0
    counts = collections.Counter(text)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def frequency_analysis(text: str) -> Dict[str, float]:
    text   = text.upper()
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return {}
    total   = len(letters)
    counts  = collections.Counter(letters)
    return {ch: round(counts.get(ch, 0) / total * 100, 2) for ch in string.ascii_uppercase}


def chi_squared(observed: Dict[str, float]) -> float:
    total = 0.0
    for ch in string.ascii_uppercase:
        exp = EN_FREQ.get(ch, 0.1)
        obs = observed.get(ch, 0.0)
        total += (obs - exp) ** 2 / exp
    return round(total, 4)


def kasiski_test(ciphertext: str, min_len: int = 3) -> Dict[int, int]:
    text    = "".join(c for c in ciphertext.upper() if c.isalpha())
    spacings: List[int] = []
    for length in range(min_len, 6):
        seen: Dict[str, int] = {}
        for i in range(len(text) - length):
            sub = text[i:i+length]
            if sub in seen:
                spacings.append(i - seen[sub])
            seen[sub] = i
    factors: Dict[int, int] = {}
    for sp in spacings:
        for f in range(2, sp + 1):
            if sp % f == 0:
                factors[f] = factors.get(f, 0) + 1
    return dict(sorted(factors.items(), key=lambda x: -x[1])[:10])


def suggest_vigenere_key_length(ciphertext: str) -> List[int]:
    factors = kasiski_test(ciphertext)
    return list(factors.keys())[:5]


def print_freq_chart(freq: Dict[str, float]):
    sec("Letter Frequency Analysis")
    bar_width = 30
    sorted_freq = sorted(freq.items(), key=lambda x: -x[1])
    for ch, pct in sorted_freq:
        en_pct = EN_FREQ.get(ch, 0)
        bar    = int((pct / 15.0) * bar_width)
        en_bar = int((en_pct / 15.0) * bar_width)
        diff   = pct - en_pct
        diff_s = color(f"{diff:+.1f}%", C.GREEN if abs(diff) < 3 else C.ORANGE)
        print(
            f"  {color(ch, C.CYAN+C.BOLD)}  "
            f"{color('█'*bar + '░'*(bar_width-bar), C.TEAL)}  "
            f"{color(f'{pct:5.2f}%', C.WHITE)}  {diff_s}"
        )
