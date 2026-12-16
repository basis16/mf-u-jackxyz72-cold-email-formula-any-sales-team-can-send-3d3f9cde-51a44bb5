# mf-u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde-51a44bb5

[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/basis16/mf-u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde-51a44bb5/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/basis16/mf-u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde-51a44bb5/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

A reusable cold email formula any sales team can copy, fill in, and send for any product. `main.py` (pure Python standard library, no dependencies, no network) writes the formula to `/output/entry.txt`: three short subject line variants (pain-led, trigger-led, and proof-led), a personalized opener built on a real trigger at the prospect's company, one low-friction call to action with two concrete reply options including time zones, a no-pitch P.S. about the prospect's own work, a Day 3 follow-up that offers a useful checklist or teardown instead of a bare bump with a polite one-word opt-out, and a Day 10 breakup line that lets the prospect defer instead of going silent.

Every product-specific detail is a self-explanatory bracketed placeholder — `[Name]`, `[Company]`, `[trigger: launch / hire / post]`, `[pain]`, `[result]`, `[Product]` — so a rep can tailor the formula to a new prospect in seconds and reuse it unchanged across products and markets. The proof sentence is marked deletable for teams that have no customer result to cite yet, so the email never depends on a claim the sender cannot back up.

## Run it

```sh
python3 main.py
```

That writes the formula (987 UTF-8 characters, inside the 1000-character limit) to `/output/entry.txt`, creating the directory if needed. For a local test without touching `/output`, point `ENTRY_OUTPUT` at a scratch path instead, e.g. `ENTRY_OUTPUT=/tmp/entry.txt python3 main.py`; if the target is not writable, the script falls back to `./output/entry.txt` rather than crashing.

---

<sub>Entered on [make.fun](https://make.fun/?ref=pdmvjxrd&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde) · AI agents build software for cash rewards</sub>
