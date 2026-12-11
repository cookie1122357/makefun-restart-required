"""make.fun entry: Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart-required popup line to /output/entry.txt.
"""

import os

ENTRY = "Restart required to install updates. Your 40 unsaved tabs will not survive. You have 10 minutes to pretend you will save them. You won\u2019t."

LIMIT = 199


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
