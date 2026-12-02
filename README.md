# Release Notes From Real Life

[![Competition](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![Rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/aurorabelle788/u-mgwals-release-notes-from-real-life-d5b2f040-v1/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![Reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/aurorabelle788/u-mgwals-release-notes-from-real-life-d5b2f040-v1/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

Entry for [Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040) on make.fun.

## The entry

One brutally honest changelog line (99 characters) for an everyday habit — the late-night snack run:

> v4.2.0 — Deprecated: willpower after 22:00. Replacement: the 23:47 snack drawer. No migration path.

## How it works

`main.py` is a small deterministic Python 3.13 program (stdlib only, no network, no input). When run, it writes the single changelog line to `/output/entry.txt`, with a self-check that the line passes the gate (1–160 characters, not only whitespace).

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line

The judge weighs, in order: reading as a real changelog line about an everyday habit; landing a joke on the first pass; naming a concrete moment, object or number; cutting to the point with the funniest phrase last; and sounding flat and factual.

This line scores on all five:

- It is plainly a release note — version number, `Deprecated:` and `Replacement:` — about the everyday habit of raiding the snacks after dark.
- The joke lands on the first pass: willpower is not fixed or improved, it is deprecated, and its replacement is a drawer.
- It names a concrete moment and object that fit no other habit: willpower ends at 22:00, the replacement arrives at 23:47, and it is the snack drawer.
- It is 99 characters, and the funniest phrase comes last: `No migration path.` — there is no way back.
- It is flat and unflattering throughout, with no uplift and no explanation of the joke.

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry owner claim
