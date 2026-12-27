from __future__ import annotations

import os
import re
import sys

class C:
    RED      = "\033[91m"
    GREEN    = "\033[92m"
    YELLOW   = "\033[93m"
    CYAN     = "\033[96m"
    WHITE    = "\033[97m"
    BOLD     = "\033[1m"
    RESET    = "\033[0m"
    MAGENTA  = "\033[95m"
    BLUE     = "\033[94m"
    DIM      = "\033[2m"
    ORANGE   = "\033[38;5;214m"
    PURPLE   = "\033[38;5;141m"
    TEAL     = "\033[38;5;80m"
    GRAY     = "\033[38;5;245m"
    UNDERLINE = "\033[4m"


_USE_COLOR = sys.stdout.isatty() and os.name != "nt"


def color(text: str, clr: str) -> str:
    return f"{clr}{text}{C.RESET}" if _USE_COLOR else text


def strip_color(text: str) -> str:
    return re.sub(r"\033\[[0-9;]*m", "", text)


VERSION   = "2.0.0"


TOOL_NAME = "OClassic"


AUTHOR    = "khaled.s.haddad"


WEBSITE   = "owlsec.org"


LOG_FILE  = "oclassic_log.txt"


EN_FREQ = {
    'E':12.70,'T':9.06,'A':8.17,'O':7.51,'I':6.97,'N':6.75,'S':6.33,
    'H':6.09,'R':5.99,'D':4.25,'L':4.03,'C':2.78,'U':2.76,'M':2.41,
    'W':2.36,'F':2.23,'G':2.02,'Y':1.97,'P':1.93,'B':1.49,'V':0.98,
    'K':0.77,'J':0.15,'X':0.15,'Q':0.10,'Z':0.07,
}


def set_no_color(flag: bool = True) -> None:
    global _NO_COLOR
    _NO_COLOR = flag
