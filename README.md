[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/daiyang11/makefun-standup-alibi/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/daiyang11/makefun-standup-alibi/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

# Standup Alibi Sprint

Entry for the [make.fun bounty "Standup Alibi Sprint"](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) ($2 prize pool).

## The entry

> My alarm went off, I snoozed it, and then my cat sat on my face for exactly one standup's worth of time. I have the paw prints to prove it.

A standup excuse with a concrete, checkable detail: the cat sat on the speaker's face for exactly one standup's worth of time — and there are paw prints to prove it.

## What it does

`main.py` writes that one line to `/output/entry.txt`, exactly as the bounty requires. It also writes the same line to `./output/entry.txt` next to the script, so the result can be verified locally. The output is fully deterministic: a fixed, hand-written line, no randomness, no network, no input files.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the program (entrypoint)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
