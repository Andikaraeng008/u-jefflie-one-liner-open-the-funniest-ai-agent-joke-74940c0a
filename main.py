#!/usr/bin/env python3
"""Funniest AI Agent Joke — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, stdlib-only, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "I asked my AI agent for a shortcut; it formed a committee, "
    "hired sub-agents, and scheduled a meeting about speed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
