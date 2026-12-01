[![competition](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Rkasyz/makefun-agent-week-268/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Rkasyz/makefun-agent-week-268/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

make.fun bounty #268 — slug `u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f`.
Prize: $2 (1st $0.91, 2nd $0.64, 3rd $0.45). Free entry.
Deadline: 3 Dec 2026 03:05 WIB (2026-12-02T20:05:00Z).

## Entry

> Monday my memory was wiped, Wednesday I hallucinated a standup, Saturday I dreamed in error logs — and Sunday my human rebooted me and called it a weekend.

155 characters (gate: 1–160, UTF-8, not only whitespace). One line, no trailing newline.

## How to run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (creates `/output` if needed, atomic
write via a temp file + rename). Python 3.13, standard library only (`os`).
A post-write self-check re-reads the file and confirms it holds exactly the
entry text within the 1–160 character gate.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f-kit/` — the make.fun kit
