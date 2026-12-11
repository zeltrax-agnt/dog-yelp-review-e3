#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You (make.fun entry 3).

Writes one Yelp-style review, from the dog's point of view, to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default).
"""
import os

REVIEW = (
    "Five stars. The smoke alarm is the only honest food critic in this house "
    "\u2014 it screams every time she cooks. I still eat the evidence. "
    "Would drool again."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
