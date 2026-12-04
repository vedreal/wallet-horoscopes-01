"""Wallet Horoscopes for Next Week — make.fun one-liner entry.

Writes the chosen horoscope line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: no randomness, no network,
no wall-clock dependence. The line is 18 words, 97 characters.
"""
import os

LINE = ("The cosmos shrugs next week: your wallet doubles on Monday, "
        "and your rent is still due on Friday.")


def main():
    # Gate from the kit: 1-140 chars, at most 20 words, not only whitespace.
    words = LINE.split()
    assert 1 <= len(LINE) <= 140, "line fails the 140-char gate"
    assert 1 <= len(words) <= 20, "line fails the 20-word gate"
    assert LINE.strip(), "line is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
