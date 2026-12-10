from __future__ import annotations

from .colors import AUTHOR, C, TOOL_NAME, VERSION, WEBSITE, color

def banner():
    b = r"""
   ██████╗  ██████╗██╗      █████╗ ███████╗███████╗██╗ ██████╗
  ██╔═══██╗██╔════╝██║     ██╔══██╗██╔════╝██╔════╝██║██╔════╝
  ██║   ██║██║     ██║     ███████║███████╗███████╗██║██║
  ██║   ██║██║     ██║     ██╔══██║╚════██║╚════██║██║██║
  ╚██████╔╝╚██████╗███████╗██║  ██║███████║███████║██║╚██████╗
   ╚═════╝  ╚═════╝╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝ ╚═════╝"""
    print(color(b, C.CYAN))
    print()
    print(color(f"  {TOOL_NAME} — Classical Cipher Suite  v{VERSION}", C.BOLD + C.MAGENTA))
    print(color("  22 Ciphers · Frequency Analysis · Auto-Detect · Chi² Ranking · Export", C.WHITE))
    print()
    print(
        color("  Author : ", C.DIM + C.WHITE) + color(AUTHOR, C.CYAN) +
        color("  |  Website : ", C.DIM + C.WHITE) + color(WEBSITE, C.CYAN)
    )
    print(color("  " + "─" * 68, C.CYAN))
    print()
