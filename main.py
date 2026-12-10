#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers to /output/entry.txt: exactly
one sentence, no more than 200 characters. Deterministic, stdlib only:
no network, no randomness, no clock, no model call.

Why this entry: a TLS certificate expiring on Black Friday is a
recognizably real developer nightmare — the shop is at its busiest
exactly when the site goes dark, and there is no quick fix while
customers watch. The scare is concrete (midnight, Black Friday,
89 days of silent failure) and the payoff lands on the last words:
the alerts that could have saved us went to the inbox of the
engineer who quit in June. Field research (49 newest public
entries) found the field saturated with empty backups, rm -rf in the
wrong folder, Friday deploys, passwords committed to public repos and
migrations rewriting history; no entry touched TLS/cert expiry, and
the median field entry used only 149 of the 200 characters.
"""

import os
import sys

ENTRY = "Our TLS certificate expired at midnight on Black Friday, and the renewal cron had been failing silently for 89 days because its failure alerts went to the inbox of the engineer who quit in June."

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if text != text.strip():
        raise ValueError("entry must not be padded with whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be ASCII")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
