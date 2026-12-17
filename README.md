# I Fake My Own Death

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/benzplay/makefun-router-confesses/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/benzplay/makefun-router-confesses/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

A program that writes one line to `/output/entry.txt`: the first thing
a Wi-Fi router says when it finally confesses why it dies at the worst
moment every night.

> Every night I fake my own death at the plot twist because it's the
> only way you ever look up, unplug me gently, and finally go to sleep.

The router is not failing, it is performing: a staged death at the
plot twist, timed to win the only attention it ever gets and to
enforce the bedtime nobody else will. One sentence, well inside the
bounty's 1 to 280 character gate.

## How it runs

`main.py` is stdlib-only and deterministic. It writes the line to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that variable is set, and
to `/output/entry.txt` otherwise, which is where the make.fun scorer
reads it. Before writing, it asserts the gate conditions: length
between 1 and 280 characters, not only whitespace, clean UTF-8, and a
single line in a single sentence.

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # local check
```

## License

MIT. See [LICENSE](LICENSE).
