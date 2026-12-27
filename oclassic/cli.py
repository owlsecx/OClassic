from __future__ import annotations

import argparse
import base64
import sys

from .polybius_square import polybius_decrypt, polybius_encrypt
from .xor_cipher import xor_cipher
from .morse_code import morse_decode, morse_encode
from .caesar import caesar, rot13
from .auto_detect import auto_detect
from .rot47 import rot47
from .a1z26 import a1z26_decode, a1z26_encode
from .atbash import atbash
from .vigenere import vigenere
from .beaufort import beaufort
from .rail_fence import rail_fence_decrypt, rail_fence_encrypt
from .bacon import bacon_decrypt, bacon_encrypt
from .colors import AUTHOR, C, TOOL_NAME, VERSION, WEBSITE, color
from .menu import main_menu

def _cli():
    parser = argparse.ArgumentParser(
        prog="oclassic",
        description=f"{TOOL_NAME} v{VERSION} — Classical Cipher Suite",
        epilog=f"Website: {WEBSITE}  |  Author: {AUTHOR}",
    )
    parser.add_argument("--cipher",  help="Cipher name (caesar, rot13, atbash, vigenere, xor…)")
    parser.add_argument("--mode",    help="E (encrypt) or D (decrypt)", default="E")
    parser.add_argument("--text",    help="Input text")
    parser.add_argument("--key",     help="Cipher key")
    parser.add_argument("--shift",   type=int, default=3, help="Shift for Caesar (default 3)")
    parser.add_argument("--rails",   type=int, default=3, help="Rails for Rail Fence (default 3)")
    parser.add_argument("--crack",   metavar="TEXT", help="Auto-detect & break a classical cipher (scriptable)")
    parser.add_argument("--json",    action="store_true", help="With --crack: JSON output")
    parser.add_argument("--version", action="version", version=f"{TOOL_NAME} {VERSION}")
    args = parser.parse_args()

    if args.crack is not None:
        hits = auto_detect(args.crack)
        if args.json:
            import json
            print(json.dumps({"input": args.crack, "candidates": [
                {"cipher": c, "confidence": conf, "result": hint} for c, conf, hint in hits]},
                ensure_ascii=False, indent=2))
        else:
            print(color(f"  {TOOL_NAME} — auto-crack ({len(hits)} candidate(s))", C.CYAN + C.BOLD))
            for c, conf, hint in hits:
                print(f"  [{conf:>6}] {color(c, C.GREEN)}: {hint}")
        sys.exit(0 if hits else 1)

    if args.cipher and args.text:
        text   = args.text
        mode   = args.mode.upper()
        cipher = args.cipher.lower()
        result = None

        if cipher == "caesar":
            result = caesar(text, args.shift, mode)
        elif cipher == "rot13":
            result = rot13(text)
        elif cipher == "atbash":
            result = atbash(text)
        elif cipher == "vigenere" and args.key:
            result = vigenere(text, args.key, mode)
        elif cipher == "beaufort" and args.key:
            result = beaufort(text, args.key)
        elif cipher == "xor" and args.key:
            result = xor_cipher(text, args.key)
        elif cipher == "rail":
            fn = rail_fence_encrypt if mode == "E" else rail_fence_decrypt
            result = fn(text, args.rails)
        elif cipher == "morse":
            result = morse_encode(text) if mode == "E" else morse_decode(text)
        elif cipher == "base64":
            if mode == "E":
                result = base64.b64encode(text.encode()).decode()
            else:
                result = base64.b64decode(text.encode()).decode("utf-8", errors="replace")
        elif cipher == "bacon":
            result = bacon_encrypt(text) if mode == "E" else bacon_decrypt(text)
        elif cipher == "rot47":
            result = rot47(text)
        elif cipher == "a1z26":
            result = a1z26_encode(text) if mode == "E" else a1z26_decode(text)
        elif cipher == "polybius":
            result = polybius_encrypt(text) if mode == "E" else polybius_decrypt(text)
        elif cipher == "brute":
            for shift in range(26):
                print(f"[{shift:2d}] {caesar(text, shift, 'D')}")
            sys.exit(0)
        elif cipher == "detect":
            for c, conf, hint in auto_detect(text):
                print(f"[{conf:6}] {c}: {hint}")
            sys.exit(0)

        if result is not None:
            print(result)
            sys.exit(0)
        else:
            parser.print_help()
            sys.exit(1)

    try:
        main_menu()
    except KeyboardInterrupt:
        print(color("\n\n  [!] Interrupted.\n", C.YELLOW))
        sys.exit(0)
