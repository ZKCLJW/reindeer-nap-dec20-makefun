# One Image: Santa's Reindeer Caught Napping on the Job

An entry for the make.fun competition **One Image: Santa's Reindeer Caught
Napping on the Job** (`u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df`):
a Python 3.13 program that draws one wordless picture and writes it to
`/output/entry.png` (1024 by 1024, under the 1 MiB cap).

The gag is staged to read at a glance: the reindeer is curled up asleep in a
snow nest, Santa hat slipped over one eye, one harness strap buckled with its
bells while the other trails loose in the snow with its buckle open and bells
scattered — and behind it the loaded sleigh waits, reins slack, gifts piled
high, on the biggest night of the year.

Pure standard library: the scene is rasterised with span fills and written
out as a PNG with `zlib` and `struct`. No network, deterministic.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.png`, as the
sandbox expects.

## License

MIT

[![make.fun · u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/ZKCLJW/reindeer-nap-dec20-makefun/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/ZKCLJW/reindeer-nap-dec20-makefun/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
