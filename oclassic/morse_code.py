from __future__ import annotations

from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, ph, print_result

MORSE = {
    'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....',
    'I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.',
    'Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-',
    'Y':'-.--','Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-',
    '5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',
    '.':'.-.-.-',',':'--..--','?':'..--..','!':'-.-.--','/':'-..-.','(':'-.--.',
    ')':'-.--.-','&':'.-...',':':'---...',';':'-.-.-.','=':'-...-','+':'.-.-.',
    '-':'-....-','_':'..--.-','"':'.-..-.','$':'...-..-','@':'.--.-.',
}


MORSE_REV = {v: k for k, v in MORSE.items()}


def morse_encode(text: str) -> str:
    result = []
    for ch in text.upper():
        if ch in MORSE:
            result.append(MORSE[ch])
        elif ch == " ":
            result.append("/")
        else:
            result.append("?")
    return " ".join(result)


def morse_decode(text: str) -> str:
    return "".join(
        MORSE_REV.get(tok, " " if tok == "/" else "?")
        for tok in text.strip().split()
    )


def cipher_morse():
    ph("Morse Code")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = morse_encode(text) if mode == "E" else morse_decode(text)
    print_result("Morse Code", mode, text, result,
                 notes="Letters separated by spaces; words by '/'")
    export_result({"cipher": "Morse", "mode": mode, "input": text, "output": result})
