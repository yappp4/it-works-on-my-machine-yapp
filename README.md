# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/yappp4/it-works-on-my-machine-yapp/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/yappp4/it-works-on-my-machine-yapp/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One line, at most 200 characters: the excuse right after "it works on my
machine" when it very clearly does not work anywhere else.

## The line

> It works on my machine — DEBUG=true is still on, the 03:12 deploy hit the
> cache Sara cleared at lunch, and it died in front of the CTO.

One mechanism (a stale cache behind a local-only env flag), two exact
checkable details (the `DEBUG=true` flag and the 03:12 deploy hour, plus Sara
and the CTO watching), no "because", no list, no hedging.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## License

MIT — see [LICENSE](LICENSE).
