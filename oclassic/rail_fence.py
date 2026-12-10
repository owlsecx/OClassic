from __future__ import annotations

from .colors import C, color
from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, gi, ph, print_result, sec

def rail_fence_encrypt(text: str, rails: int) -> str:
    fence     = [[] for _ in range(rails)]
    rail, dir = 0, 1
    for ch in text:
        fence[rail].append(ch)
        if rail == 0:           dir = 1
        elif rail == rails - 1: dir = -1
        rail += dir
    return "".join("".join(r) for r in fence)


def rail_fence_decrypt(text: str, rails: int) -> str:
    n       = len(text)
    pattern = []
    rail, dir = 0, 1
    for _ in range(n):
        pattern.append(rail)
        if rail == 0:           dir = 1
        elif rail == rails - 1: dir = -1
        rail += dir
    lengths = [pattern.count(r) for r in range(rails)]
    starts  = [sum(lengths[:r]) for r in range(rails)]
    fence   = [list(text[starts[r]:starts[r]+lengths[r]]) for r in range(rails)]
    ptrs    = [0] * rails
    result  = []
    for r in pattern:
        result.append(fence[r][ptrs[r]])
        ptrs[r] += 1
    return "".join(result)


def cipher_rail_fence():
    ph("Rail Fence Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        rails = int(gi("[»] Number of rails (2–20): "))
        if not 2 <= rails <= 20:
            raise ValueError
    except (ValueError, TypeError):
        err("Rails must be integer between 2 and 20")
        return
    result = rail_fence_encrypt(text, rails) if mode == "E" else rail_fence_decrypt(text, rails)
    print_result("Rail Fence", mode, text, result, f"rails={rails}")

    # Visualize zigzag for small inputs
    if len(text) <= 40 and mode == "E":
        sec("Zigzag Visualization")
        fence_vis = [[" "] * len(text) for _ in range(rails)]
        rail, dir = 0, 1
        for i, ch in enumerate(text):
            fence_vis[rail][i] = ch
            if rail == 0:           dir = 1
            elif rail == rails - 1: dir = -1
            rail += dir
        for row in fence_vis:
            print("   " + "".join(color(c, C.CYAN + C.BOLD) if c != " " else " " for c in row))

    export_result({"cipher": "Rail Fence", "mode": mode, "rails": rails, "input": text, "output": result})
