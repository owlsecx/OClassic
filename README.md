<h1 align="center">🦉 OClassic</h1>

<p align="center"><b>Classical Cipher Suite</b><br/>
22 ciphers · Caesar brute force · frequency analysis · auto-detect</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OCipher-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OCipher"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python%203.8%2B-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/Deps-stdlib%20only-0a0a0a?style=flat-square&labelColor=b30000" alt="Deps stdlib only"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 2.0.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OClassic/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use OClassic only on data you own or are authorised to analyse. It runs fully offline. Unauthorised use is illegal.

---

## 📌 Overview

> 🔓 **OClassic is fully open source.** The complete source code is published in this
> repository under the GNU GPL-3.0. Nothing is hidden: read it, build it, audit it.

OClassic is a terminal workbench for classical ciphers — the ones that turn up in CTF
crypto challenges, puzzle hunts, and "what is this string?" moments. It encrypts and
decrypts across 20-plus schemes, brute-forces Caesar, profiles letter frequencies, and
takes a stab at auto-detecting what an unknown ciphertext is. **Standard library only.**

---

## 💭 Why I built this

Classical crypto is the warm-up round of almost every CTF, and the tooling for it is
scattered across a dozen single-purpose web pages. I wanted one place that did all of
them, offline, with a consistent interface — so I'm not re-learning some site's quirky
input box at 2am mid-challenge. The `detect` and `brute` modes are the ones that earn
their keep: half the battle is figuring out *which* cipher you're even looking at, and
auto-detect plus a Caesar brute-force gets me unstuck fast. Everything is stdlib so it
runs anywhere, including the stripped-down CTF VMs where `pip install` isn't an option.

---

## ✨ Features

- **Substitution** — Caesar, ROT13, ROT47, Atbash, Affine, A1Z26, homophonic.
- **Polyalphabetic** — Vigenère, Beaufort, running key.
- **Polygraphic / grid** — Playfair, Four-Square, Polybius square.
- **Transposition** — Rail Fence, columnar transposition.
- **Other classics** — Bacon, Morse, XOR, Base64 (classical encoding).
- **Cryptanalysis** — Caesar brute force, frequency analysis, auto-detect.
- **Scriptable auto-crack** — `--crack TEXT` ranks the likely cipher and shows the
  recovered plaintext (add `--json` for machine-readable output).
- **Session log & export** of your work.
- **Interactive TUI** plus a scriptable CLI.

---

## ⚙️ Requirements

- **Linux**
- Prebuilt binary: no Python needed
- From source: Python 3.8+ (standard library only)

---

## 📥 Install / Download

**Prebuilt Linux x86-64 binary** — download `OClassic` from the
[v2.0.0 release](https://github.com/owlsecx/OClassic/releases/tag/v2.0.0):

```bash
chmod +x OClassic
./OClassic --help
```

**From source:**

```bash
git clone https://github.com/owlsecx/OClassic.git
cd OClassic
python3 -m oclassic --help        # run in place
pip install .                  # or install the `oclassic` command
```

---

## 🚀 Usage

```bash
OClassic                                    # interactive menu
OClassic --cipher caesar    --text "Attack at Dawn" --shift 5 --mode E
OClassic --cipher vigenere  --text "Attack at Dawn" --key SECRET --mode D
OClassic --cipher railfence --text "Attack at Dawn" --rails 4 --mode E
OClassic --cipher base64    --text "SGVsbG8=" --mode D
OClassic --cipher brute     --text "Khoor Zruog"
OClassic --cipher detect    --text "SGVsbG8gV29ybGQ="
OClassic --version
```

`--help` lists every option.

---

## 🗂️ Project layout

A Python package (`oclassic/`), standard library only:

```
LICENSE
README.md
pyproject.toml
.gitignore
OClassic.desktop
oclassic/
oclassic/__init__.py
oclassic/__main__.py
oclassic/a1z26.py
oclassic/affine.py
oclassic/atbash.py
oclassic/auto_detect.py
oclassic/bacon.py
oclassic/banner.py
oclassic/base64_classical_encoding.py
oclassic/beaufort.py
oclassic/brute_force_caesar.py
oclassic/caesar.py
oclassic/cli.py
oclassic/colors.py
oclassic/columnar_transposition.py
oclassic/cryptanalysis_utilities.py
oclassic/four_square_cipher.py
oclassic/frequency_analysis_module.py
oclassic/help.py
oclassic/homophonic_substitution.py
oclassic/menu.py
oclassic/morse_code.py
oclassic/playfair.py
oclassic/polybius_square.py
oclassic/rail_fence.py
oclassic/rot47.py
oclassic/running_key_cipher.py
oclassic/session_log_export.py
oclassic/ui_helpers.py
oclassic/vigenere.py
oclassic/xor_cipher.py
```

---

## 🔍 Transparency

OClassic is fully open source: the complete code is in this repository, so you can read
exactly what it does. **No telemetry, no analytics, no licence check-in.** It uses only the Python standard library.
Verify it yourself — read the source.

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OClassic/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
