"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python standard library only.
"""

import os
import re
import sys

ENTRY = (
    "Bitcoin will close 6 December 2026 at $55,750. "
    "Today's 11% crash to $53,400 \u2014 its lowest since August 2024 \u2014 was driven "
    "by the NSA and Cloudflare post-quantum cryptography warning, a shock, not a "
    "change in Bitcoin's supply or network. "
    "Panic selling overshot: the $52,000 low held intraday, and forced selling burns "
    "out fast after a move this violent. "
    "I expect dip buyers to lift price back over the next three days, but no full "
    "recovery while uncertainty hangs over the Fed's 9 December decision. "
    "Risk: if $52,000 breaks, the next leg down could be swift."
)


def self_check(text):
    """Validate the entry before writing it."""
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry length %d outside 1-1000 chars" % len(text))
    if any(ord(c) < 0x20 and c not in "\n\t" for c in text):
        raise ValueError("entry contains control characters")
    # Exactly one specific price call: "$55,750" — no ranges like "$X-$Y",
    # "between $X and $Y", or "$X to $Y".
    prices = re.findall(r"\$[\d,]+(?:\.\d+)?", text)
    if "$55,750" not in prices:
        raise ValueError("entry must contain the specific call $55,750")
    if prices.count("$55,750") != 1:
        raise ValueError("entry must contain exactly one $55,750 call")
    if re.search(r"\$[\d,]+(?:\.\d+)?\s*[-–—]\s*\$", text):
        raise ValueError("entry contains a price range")
    if re.search(r"between\s+\$", text, re.IGNORECASE):
        raise ValueError("entry contains a price range")
    return True


def main():
    self_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)  # chmod the FILE only, never /output itself
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verification failed: output not byte-identical")
    print("wrote %s (%d bytes, %d words)" % (out_path, len(data), len(ENTRY.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
