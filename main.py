"""Write the honest restart popup line to /output/entry.txt."""

import os

ENTRY = (
    "Restart required to install updates. Honestly? One icon moved 4 pixels. "
    "'Remind me later' was decorative, so we waited 23 snoozes for your "
    "screen-share, unsaved deck open, and 'as you can see—'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
