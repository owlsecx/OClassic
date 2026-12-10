from __future__ import annotations

from .cryptanalysis_utilities import frequency_analysis, index_of_coincidence, print_freq_chart, suggest_vigenere_key_length
from .session_log_export import export_result
from .ui_helpers import err, get_text, info, kv, ph, sec

def cipher_freq_analysis():
    ph("Frequency Analysis")
    text = get_text("[»] Enter ciphertext to analyze: ")
    if not text:
        return
    freq = frequency_analysis(text)
    if not freq:
        err("No letters found in text")
        return
    print_freq_chart(freq)
    ic = index_of_coincidence(text)
    sec("Statistics")
    kv("Index of Coincidence", f"{ic:.4f}")
    kv("IC Interpretation",
       "English monoalpha ≈0.065  |  English polyalpha ≈0.045  |  Random ≈0.038")

    alpha_len = sum(1 for c in text if c.isalpha())
    kv("Letters analyzed", alpha_len)

    if ic > 0.060:
        info("High IC → likely monoalphabetic (Caesar, Atbash, Affine, Substitution)")
    elif ic > 0.045:
        info("Moderate IC → possibly short-key Vigenere or polyalphabetic")
    else:
        info("Low IC → likely long-key Vigenere, Playfair, or transposition")

    # Vigenere key length guess
    kl = suggest_vigenere_key_length(text)
    if kl:
        info(f"Kasiski suggested key lengths: {kl}")

    export_result({"analysis": "Frequency", "text": text[:200], "IC": ic, "freq": freq})
