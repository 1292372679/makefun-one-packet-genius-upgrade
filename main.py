"""Entry for make.fun bounty: One Packet, One Genius Upgrade
https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040
Writes the one-line entry to /output/entry.txt (gate: one sentence, 1-180 characters).
"""
import os

ENTRY = "Crush the noodles, toast the seasoning in a dry pan for 20 seconds, then add half the water and a spoon of peanut butter — suddenly it's a $12 noodle-bar bowl."

assert 1 <= len(ENTRY) <= 180, "entry must fit the 1-180 character gate"
assert "\n" not in ENTRY, "entry must stay on a single line"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
