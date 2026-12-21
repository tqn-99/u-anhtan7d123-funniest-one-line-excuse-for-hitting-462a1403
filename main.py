#!/usr/bin/env python3
"""Entry u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.

Funniest One-Line Excuse for Hitting Snooze: one English sentence a sleepy
person says to their alarm while asking for five more minutes. Writes the
line to /output/entry.txt using only the standard library; deterministic.
"""
import os

TEXT = (
    "Five more minutes, Gary \u2014 Tuesday you woke the baby at 5:51 "
    "and let me take the blame, so you owe me."
)
MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
# Gary owes five minutes; the baby remembers Tuesday.
