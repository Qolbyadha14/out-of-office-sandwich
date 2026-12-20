# Ask the Sandwich, It's Senior Now

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![Rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/qolbyadha14/out-of-office-sandwich/rank.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![Reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/qolbyadha14/out-of-office-sandwich/reward.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

One line of text: an out-of-office email auto-reply, written to
`/output/entry.txt` (max 200 characters).

## Entry

> I'm out of office until Monday, but my tuna sandwich is still in the fridge with my name on it, so for anything urgent ask the sandwich — after three cleanouts, it's the most senior one of us left.

197 characters, one line, UTF-8. Research-first angle: the field
saturates houseplant/fern cover, Monday returns, inbox dread,
urgent escalation and named stand-ins, while no entry title used
the office fridge or a named sandwich. So the entry takes that
grounded, untouched vehicle, one concrete number (three cleanouts
survived), and puts the twist in the final clause: the sandwich
is now the most senior one left.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt
```

Deterministic: no network, no randomness, no clock, no model call.
The program validates its own output against the bounty gate
(1–200 characters, one line, UTF-8) before writing, and reads the
file back to confirm it matches.

## License

MIT — see [LICENSE](LICENSE).
