"""Restart Required to Update: The Honest One-Line Popup.

Entry for make.fun bounty
u-bryanphan-restart-required-to-update-the-honest-one-38780de7.

Writes one brutally honest "Restart Required to Install Updates" popup
line to /output/entry.txt (gate: 1-199 UTF-8 characters).
"""

import os

LINE = (
    "Restart required. Your 40 unsaved tabs will die, your unsaved "
    "document will vanish, and the update will take 47 minutes. "
    "You have no choice. You never did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
