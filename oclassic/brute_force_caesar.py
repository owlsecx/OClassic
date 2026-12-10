from __future__ import annotations

from .caesar import caesar
from .colors import C, color
from .cryptanalysis_utilities import chi_squared, frequency_analysis
from .session_log_export import export_result
from .ui_helpers import get_text, ph, sec

def cipher_brute_force():
    ph("Brute Force — Caesar (All 26 Shifts)")
    text = get_text()
    if not text:
        return
    sec("All Shifts")
    print(color(f"   {'Shift':<8}  {'Chi²':>8}  Result", C.YELLOW + C.BOLD))
    print(color("   " + "─" * 70, C.DIM))

    candidates = []
    for shift in range(26):
        dec  = caesar(text, shift, "D")
        freq = frequency_analysis(dec)
        chi2 = chi_squared(freq)
        candidates.append((shift, chi2, dec))

    # Sort by chi2 ascending = most English-like first
    ranked = sorted(candidates, key=lambda x: x[1])
    for rank, (shift, chi2, dec) in enumerate(ranked):
        marker = ""
        if rank == 0:
            marker = color("  ← BEST MATCH", C.GREEN + C.BOLD)
        elif rank < 3:
            marker = color("  ← possible", C.YELLOW)
        chi_c = color(f"{chi2:8.1f}", C.GREEN if rank == 0 else C.WHITE)
        print(f"   {color(str(shift)+':',C.CYAN):<10}  {chi_c}  {color(dec[:60], C.WHITE)}{marker}")

    best = ranked[0]
    sec(f"Best Candidate — shift {best[0]}")
    print(color(f"   {best[2]}", C.GREEN + C.BOLD))
    export_result({"cipher": "Brute Force Caesar", "input": text,
                   "best_shift": best[0], "best_result": best[2],
                   "all_shifts": [{"shift": s, "chi2": c, "text": d} for s, c, d in ranked]})
