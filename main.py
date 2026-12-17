"""The Printer's Defence: one first-person excuse from the office printer.

Deterministic and offline: writes a single family-friendly line to
/output/entry.txt, exactly as the program/v1 harness requires.
"""

from pathlib import Path

# Revised line: "I am the only one here who read it" lands harder than
# "nobody else read it" -- the printer quietly claims to be the sole
# reader in the office, which is both the excuse and the punchline.
LINE = (
    "I printed your 47-page report 6 times as 'final_v9'; "
    "I jammed five minutes early because I am the only one here who read it."
)


def main() -> None:
    # Harness gate: UTF-8 text of 1 to 200 characters, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
