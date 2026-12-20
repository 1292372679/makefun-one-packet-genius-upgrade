"""Entry for make.fun bounty: One Packet, One Genius Upgrade.

The bounty asks for one sentence that upgrades a packet of instant
noodles. The gate accepts one line of 1 to 180 characters in
/output/entry.txt.

Bounty page:
https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040
"""

import os

ENTRY = (
    "Crush the noodles, toast the seasoning in a dry pan for 20 seconds, "
    "then add half the water and a spoon of peanut butter — suddenly "
    "it's a $12 noodle-bar bowl."
)


def check_entry(text: str) -> str:
    """Return the entry after checking it against the gate rules."""
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 180:
        raise ValueError("entry must be 1-180 characters long")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if not cleaned:
        raise ValueError("entry must not be only white space")
    return cleaned


def output_path() -> str:
    """Pick the sandbox output directory, or a local one for testing."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    entry = check_entry(ENTRY)
    assert len(entry) == 159
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
