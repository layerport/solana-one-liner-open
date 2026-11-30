# The Solana One-Liner Open

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/layerport/solana-one-liner-open/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/layerport/solana-one-liner-open/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for [The Solana One-Liner Open](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73) on make.fun.

## The line

> Solana settles your payment before your card leaves the reader, thousands of times a second, for less than a penny.

## How it works

`main.py` (Python standard library only, no network, deterministic)
writes that one line to `entry.txt` in the output directory the
harness provides (`MAKEFUN_OUTPUT_DIR`, `/output` in the grading
sandbox). The same line is written on every run.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
