"""SOL 24h lowest-price call for make.fun.

Writes one line to entry.txt: a specific, bold lowest-price call for
Solana over the next 24 hours, with a reason anchored to verifiable
recent levels.

Call fixed at build time from live market data (21:14 BKK 08/12/2026):
SOL ~$59.90, 24h range $58.62-$62.23, 7d range $51.86-$73.93,
daily lows Dec 5 $53.02, Dec 6 $56.49, Dec 7 $58.94; 7d change about -18%.
$55.47 breaks the Dec 6 low of $56.49 and sits above the Dec 5 wick
$53.02, about 7.4% below the live price: specific, bold, and earned by
two named levels.
"""

import os
import sys

ENTRY = (
    "$55.47 - SOL breaks the $56.49 Dec 6 low as the 7-day -18% "
    "slide continues toward the $53.02 Dec 5 wick."
)

MAX_CHARS = 180


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, OUT_DIR fallback."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out:
        raise SystemExit("no output dir: set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    return out


def validate(text):
    """Gate mirror: UTF-8 text, 1-180 chars, one line, not blank."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 180-char cap" % len(text))
    text.encode("utf-8")
    return text


def validate_anchors(text):
    """Reason check: the line must name the levels that earn the call.

    The predicted low only means something if the reason ties it to
    real, checkable prices: the Dec 6 low it breaks and the Dec 5
    wick it is heading toward. A call without its anchors is a guess.
    """
    for anchor in ("$56.49", "$53.02"):
        if anchor not in text:
            raise ValueError("entry reason is missing anchor %s" % anchor)
    return text


def main():
    entry = validate_anchors(validate(ENTRY))
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
