#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one text message to entry.txt in the output directory.
The clock is not angry about the snoozing. It is keeping receipts:
last night's gym clothes were laid out like a sworn promise, and
by the fifth snooze they have been demoted to a rug with sleeves.
"""
import os
from pathlib import Path

TEXT = (
    "Fifth snooze. Last night you laid out gym clothes like a promise; "
    "this morning you're using them as a rug."
)
MAX_CHARS = 139


def main() -> None:
    text = TEXT.strip()
    assert 0 < len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
