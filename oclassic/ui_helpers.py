from __future__ import annotations

import os
from typing import Any, Optional

from .colors import C, color

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    try:
        input(color("\n [↵] Press Enter to return…", C.YELLOW))
    except EOFError:
        print()


def ph(title: str, width: int = 72):
    bar = "═" * width
    print()
    print(color(f"╔{bar}╗", C.CYAN))
    pad = width - len(title) - 2
    print(color(f"║  {title}", C.BOLD + C.CYAN) + color(" " * max(pad, 0) + "║", C.CYAN))
    print(color(f"╚{bar}╝", C.CYAN))


def sec(title: str):
    print()
    print(color(f" ╔═  {title}", C.YELLOW + C.BOLD))
    print(color(f" ╚{'─' * (len(title) + 4)}", C.DIM + C.YELLOW))


def subsec(title: str):
    print(color(f"   ├─ {title}", C.TEAL))


def gi(prompt: str = "[»] ") -> str:
    try:
        return input(color(f"\n {prompt}", C.CYAN)).strip()
    except (EOFError, KeyboardInterrupt):
        return ""


def kv(key: str, val: Any, key_width: int = 18):
    k = color(f"   {key:<{key_width}}", C.CYAN)
    v = color(str(val), C.WHITE)
    print(f"{k}  {v}")


def good(msg: str): print(color(f"   [✔] {msg}", C.GREEN))


def warn(msg: str): print(color(f"   [⚠] {msg}", C.ORANGE))


def err(msg: str):  print(color(f"   [✖] {msg}", C.RED))


def info(msg: str): print(color(f"   [·] {msg}", C.GRAY))


def get_mode(symmetric: bool = False) -> Optional[str]:
    if symmetric:
        print(color("  Note: This cipher is symmetric — same operation encrypts and decrypts.", C.DIM + C.TEAL))
        return "E"
    print()
    print(color(f"  {'[E] Encrypt':20}  {'[D] Decrypt':20}", C.WHITE))
    m = gi("[»] Mode (E/D): ").upper()
    if m not in ("E", "D"):
        err("Invalid mode. Enter E or D.")
        return None
    return m


def get_text(prompt: str = "[»] Enter text: ") -> Optional[str]:
    t = gi(prompt)
    if not t:
        err("No text entered.")
        return None
    return t


def print_result(
    cipher_name: str,
    mode: str,
    original: str,
    result: str,
    key: Any = None,
    notes: str = "",
):
    sec("Result")
    kv("Cipher",    cipher_name)
    kv("Mode",      "Encrypt" if mode in ("E", "E/D") else "Decrypt")
    if key is not None:
        kv("Key",   str(key))
    kv("Input",     original[:120] + ("…" if len(original) > 120 else ""))
    print()
    print(f"   {color('Output', C.CYAN + C.BOLD)}  →  {color(result, C.GREEN + C.BOLD)}")
    if notes:
        print(color(f"   ℹ  {notes}", C.DIM + C.TEAL))
    print()
