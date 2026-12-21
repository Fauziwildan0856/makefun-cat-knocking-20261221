"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Cat Gave for Knocking It Over."""

import os
from pathlib import Path

ENTRY = (
    "Inventory audit, 3:04 a.m., shelf 2: the glass had been listed as "
    "'standing' for 14 days without my approval, so I corrected the "
    "ledger — it is now filed under floor, in 38 pieces, directly in "
    "front of your bare feet."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back verification failed"
    assert entry_path.read_bytes() == ENTRY.encode("utf-8"), (
        "entry.txt must be byte-identical to ENTRY, with no trailing newline"
    )
    assert 1 <= len(written) <= MAX_CHARS, "written entry length out of range"

    print(f"Wrote {len(written)} characters to {entry_path}")


if __name__ == "__main__":
    main()
