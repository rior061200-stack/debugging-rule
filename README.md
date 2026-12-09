# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rior061200-stack/debugging-rule/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rior061200-stack/debugging-rule/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

A make.fun entry for [The One-Sentence Debugging Rule](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed): a program that writes one debugging rule of at most 200 characters to `/output/entry.txt`.

## The entry

> The error points where the program noticed the bug, not where it started: reproduce it with the smallest failing input, then bisect the last change before it broke.

(164 characters, one sentence.)

## Why it works

The rule names a real trap every developer has hit: the stack trace points at the line where the program *noticed* the problem, not where the problem *started*. Chasing that line burns hours. The move it hands over is concrete and usable the same day — shrink the input until the bug still reproduces, then bisect the changes since it last worked. Two steps, no tools to install, no vague advice, and short enough to recall mid-debug.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the rule to `/output/entry.txt` (UTF-8, no trailing newline) and asserts it is 1–200 characters and a single sentence.
