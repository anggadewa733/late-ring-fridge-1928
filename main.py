"""Late again: one excuse, 160 characters at most.

Revised mechanism: a tiny kitchen mishap carrying irreplaceable
stakes. The wedding ring under the fridge is the cause, Grandma is
the named authority, and her verdict -- leaving without it means
leaving the marriage -- makes staying to retrieve it the only move.
The line lands at 120 of the 160 allowed characters.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my wedding ring rolled under the fridge, and "
    "Grandma said leaving without it meant leaving the marriage."
)


def main() -> None:
    assert len(LINE) == 120, f"line is exactly 120 chars, got {len(LINE)}"
    assert "\n" not in LINE, "exactly one line"
    for token in ("wedding ring", "fridge", "Grandma", "marriage"):
        assert token in LINE, f"missing stakes token: {token}"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
