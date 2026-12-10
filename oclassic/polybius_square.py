from __future__ import annotations

from .colors import C, color
from .session_log_export import export_result
from .ui_helpers import get_mode, get_text, ph, print_result, sec

POLYBIUS_GRID = [
    ['A','B','C','D','E'],
    ['F','G','H','I','K'],
    ['L','M','N','O','P'],
    ['Q','R','S','T','U'],
    ['V','W','X','Y','Z'],
]


def polybius_encrypt(text: str) -> str:
    result = []
    for ch in text.upper():
        if ch == "J":
            ch = "I"
        found = False
        for r in range(5):
            for c in range(5):
                if POLYBIUS_GRID[r][c] == ch:
                    result.append(f"{r+1}{c+1}")
                    found = True
                    break
            if found:
                break
        if not found and ch == " ":
            result.append(" ")
    return " ".join(result)


def polybius_decrypt(text: str) -> str:
    result = []
    for token in text.split():
        token = token.strip()
        if len(token) == 2 and token.isdigit():
            r, c = int(token[0]) - 1, int(token[1]) - 1
            if 0 <= r < 5 and 0 <= c < 5:
                result.append(POLYBIUS_GRID[r][c])
            else:
                result.append("?")
        else:
            result.append(" ")
    return "".join(result)


def cipher_polybius():
    ph("Polybius Square")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = polybius_encrypt(text) if mode == "E" else polybius_decrypt(text)
    print_result("Polybius", mode, text, result)

    # Show grid
    sec("5×5 Grid  (I=J)")
    print("       " + "  ".join(color(str(i), C.GRAY) for i in range(1, 6)))
    for ri, row in enumerate(POLYBIUS_GRID, 1):
        cells = "  ".join(color(c, C.CYAN + C.BOLD) for c in row)
        print(f"   {color(str(ri), C.GRAY)}   {cells}")

    export_result({"cipher": "Polybius", "mode": mode, "input": text, "output": result})
