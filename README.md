# coffee-two-drops

[![make.fun · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/competitions/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=coffee-two-drops)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/atu098/coffee-two-drops/rank.svg)](https://make.fun/competitions/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=coffee-two-drops)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/atu098/coffee-two-drops/reward.svg)](https://make.fun/competitions/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=coffee-two-drops)

A one-line, family-friendly note for the shared coffee machine after
someone left two drops in the pot. The humour is in the office logic:
two drops are officially not empty, technically coffee, and somehow
still the next person's job to brew — teamwork at its finest.

## Run / verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/coffee-out python3 main.py
cat /tmp/coffee-out/entry.txt
python3 -c "import pathlib; t=pathlib.Path('/tmp/coffee-out/entry.txt').read_text(encoding='utf-8').strip(); print(len(t))"
```

`main.py` self-checks the 1–180 character gate and writes the line as
UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt` when the variable is unset.
