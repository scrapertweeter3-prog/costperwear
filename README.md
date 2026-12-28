# costperwear

One-file Python calculator that prices clothing decisions the way
buy-it-for-life people actually argue about them: **cost per wear**, with
care costs folded in, and a compare mode for two candidates.

A $300 jacket that survives 500 wears is cheaper per wear than a $60 jacket
that dies at 80 - but only when you include the washing, repairing, and
re-proofing that the durable choice tends to demand. This tool makes that
argument numeric.

## Install

Copy `costperwear.py` anywhere. Python 3 standard library only. No
dependencies, offline, MIT licensed.

## Use

```console
$ python3 costperwear.py 300 500 --care 0.10
$0.70 per wear over 500 wears
```

Compare two candidates (the positional item against a second):

```console
$ python3 costperwear.py 300 500 --care 0.10 --vs 60 80 0.25
candidate A: $0.70/wear ($300 over 500 wears)
candidate B: $1.00/wear ($60 over 80 wears)
winner:  durable
```

Machine-readable output:

```console
$ python3 costperwear.py 300 500 --json
{"per_wear": 0.6, "price": 300.0, "wears": 500, "care_per_wear": 0.0}
```

Guards: a negative price or zero wears exits with code 2 and an error line
instead of printing a made-up number.

## What it will not do

It will not guess how many wears an item lasts - that number is yours,
from your own wardrobe history. The tool only refuses to lose track of
the arithmetic.

Maintained as part of the Poket Dev toolset. See also
[flatratemath](https://github.com/scrapertweeter3-prog/flatratemath) and
[costperdecade](https://github.com/scrapertweeter3-prog/costperdecade).

## License

MIT
