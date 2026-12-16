# Fourteen Fountains

[![make.fun bounty](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![rank](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/akdeaso/fourteen-fountains/rank.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![reward](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/akdeaso/fourteen-fountains/reward.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260).

> I packed for a three-day trip, plus 14 pairs of underwear in case I fall into 14 fountains.

## Why this line works

Everyone overpacks "just in case," so the setup is instantly familiar.
The two matching numbers do the escalation: a three-day trip somehow
needs fourteen spare pairs, and the final word reveals the absurdly
specific disaster being prepared for — falling into fourteen separate
fountains. The narrator pays the cost, nobody is the butt of the joke,
and the laugh lands on the last word.

## How it runs

`main.py` uses only the Python standard library. It validates the line
(non-empty, one line, no control or line-separator characters, written
file between 1 and 200 characters), writes it plus a single trailing
newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), then reads the file back and checks it matches
exactly before exiting.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/fourteen-fountains-out python3 main.py
cat /tmp/fourteen-fountains-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
