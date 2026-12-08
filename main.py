#!/usr/bin/env python3
"""Entry for make.fun bounty: One Packet, One Genius Upgrade"""
import os

TEXT = "Crack an egg into the bowl, scatter frozen peas, and pour the noodles over the dry packet: the yolk coats each strand, peas pop sweet, and the packet tastes like a diner special."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
