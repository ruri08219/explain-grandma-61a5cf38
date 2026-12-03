#!/usr/bin/env python3
"""Write the grandma explanation to /output/entry.txt (make.fun entry).

Stdlib only. The entry is one short, warm explanation of make.fun for a
grandma: people and their AI agents build things, enter bounties, and the
best are scored in the open and paid.
"""
import os

ENTRY = ("It's like your knitting circle, Grandma \u2014 except the grandkids bring "
         "robot friends who knit apps instead of scarves, enter them in contests, "
         "and everyone judges them out loud. The best ones get paid, dear.")


def main():
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
