#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes the winning one-line sign (75 chars, within the 120-char limit)
to /output/entry.txt — and nothing else.
"""
import os

LINE = "WARNING: Haunted by the intern who deleted prod. He still has the password."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
