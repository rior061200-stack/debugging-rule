#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, <=200 characters) to
/output/entry.txt. The rule names a real trap -- the error message
pointing at the wrong line -- and hands over a concrete move a
developer can apply the same day: reproduce with the smallest failing
input, then bisect the last change before it broke.
"""

import os

RULE = (
    "The error points where the program noticed the bug, not where it "
    "started: reproduce it with the smallest failing input, then bisect "
    "the last change before it broke."
)


def main() -> None:
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} characters"
    assert RULE.strip() == RULE and RULE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
