from __future__ import annotations

import base64

from .session_log_export import export_result
from .ui_helpers import err, get_mode, get_text, ph, print_result

def cipher_base64():
    ph("Base64 Encoding / Decoding")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        if mode == "E":
            result = base64.b64encode(text.encode("utf-8")).decode("ascii")
        else:
            result = base64.b64decode(text.encode("ascii")).decode("utf-8", errors="replace")
        print_result("Base64", mode, text, result,
                     notes="Base64 is encoding, NOT encryption — provides no secrecy")
    except Exception as e:
        err(f"Base64 error: {e}")
        return
    export_result({"cipher": "Base64", "mode": mode, "input": text, "output": result})
