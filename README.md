# Missed the 9 AM Call? Best One-Line Excuse Wins

![make.fun bounty](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)
![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/khaliefk/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/khaliefk/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)

Entry for the make.fun bounty [Missed the 9 AM Call? Best One-Line Excuse Wins](https://make.fun/c/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09): one believable, funny line for missing a 9 AM call, with no alarm-clock or traffic cliché.

## How it works

`main.py` holds the final one-line excuse, checks it against the gate (UTF-8 text, 1 to 120 characters, a single line), and writes it exactly to `/output/entry.txt`. If `/output` is not writable, it falls back to `output/entry.txt` beside where it runs.

The line was picked from 18 candidates across different mechanisms (voice-assistant AM/PM, anonymous muted participant, parcel signed for in a towel, a 2FA code sent to an old number, a deleted calendar series, and more), run through a pairwise elimination tournament judged in order on sendability, believability, laugh, tightness, and avoiding worn standards. The anonymous-participant excuse won: anyone who has seen a participant list knows the shame of being a phone model, muted, finding unmute a second too late.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — writes and validates the entry.
- `README.md` — this file.
- `LICENSE` — MIT license.

## License

MIT. See [LICENSE](LICENSE).
