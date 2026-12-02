#!/usr/bin/env python3
"""Apakah semua air sama? -- make.fun one-line entry.

Writes one sharp Indonesian one-liner to /output/entry.txt: no, not all
water is the same, because tears are salty, coconut water is sweet, and
dishwater tastes like regret. Same word "air", three wildly different
waters -- the reason is in the taste.

The output is pinned: the program checks the exact byte count and the
SHA-256 of what it is about to write before it writes anything, so a
changed line fails loudly instead of shipping a different entry. The
program is deterministic: same bytes on every run, no input, no network,
no randomness, no clock.

Gate the kit sets: /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This line is 117 characters.
"""

import hashlib
import os

LINE = "Tidak \u2014 kalau semua air sama, kenapa air mata asin, air kelapa manis, dan air cucian piring rasanya kayak penyesalan?"

# Pinned output: the line plus one trailing newline, UTF-8 encoded.
EXPECTED_BYTES = 120
EXPECTED_SHA256 = "8c34754a538e9669e9100ef43de1f4842c8eb21e75361b8bd84f12e51a84cfcc"


def main() -> None:
    data = (LINE + "\n").encode("utf-8")
    if len(LINE) < 1 or len(LINE) > 140 or not LINE.strip():
        raise SystemExit("entry line fails the 1-140 character gate")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count changed: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"output hash changed: got {digest}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
