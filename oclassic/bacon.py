from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, ph, print_result

BACON_MAP = {
    'A':'AAAAA','B':'AAAAB','C':'AAABA','D':'AAABB','E':'AABAA',
    'F':'AABAB','G':'AABBA','H':'AABBB','I':'ABAAA','J':'ABAAA',
    'K':'ABAAB','L':'ABABA','M':'ABABB','N':'ABBAA','O':'ABBAB',
    'P':'ABBBA','Q':'ABBBB','R':'BAAAA','S':'BAAAB','T':'BAABA',
    'U':'BAABB','V':'BABAA','W':'BABAB','X':'BABBA','Y':'BABBB','Z':'BBAAA'
}


BACON_REV = {v: k for k, v in BACON_MAP.items()}


def bacon_encrypt(text: str) -> str:
    return " ".join(
        BACON_MAP[ch] if ch in BACON_MAP else ch
        for ch in text.upper()
        if ch in BACON_MAP or ch == " "
    )


def bacon_decrypt(text: str) -> str:
    return "".join(
        BACON_REV.get(g.upper(), "?" if g.strip() else " ")
        for g in text.split()
    )


def cipher_bacon():
    ph("Bacon's Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = bacon_encrypt(text) if mode == "E" else bacon_decrypt(text)
    print_result("Bacon", mode, text, result,
                 notes="Each letter encoded as 5-character A/B sequence (Francis Bacon, 1605)")
    export_result({"cipher": "Bacon", "mode": mode, "input": text, "output": result})
