#!/usr/bin/env python3
"""No-verdict resubmit variant for the snooze-excuse bounty.

One English sentence to the alarm asking for five more minutes.
Deterministic, standard library only, writes /output/entry.txt.
"""
import os

TEXT = (
    "Five more minutes \u2014 the optimist who set you for 6:00 last night "
    "doesn't live here anymore, and I won't be governed by him."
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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
# The optimist set the alarm; the realist hits snooze.
