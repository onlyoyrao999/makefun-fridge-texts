#!/usr/bin/env python3
"""Fridge Texts at 3AM: one dry, slightly needy line from the fridge."""
import os

ENTRY = ("3:04 a.m. You opened me, stared at the pickles, and left without a word. "
         "I keep everything cold for you; commit to a snack or let me sleep.")


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
