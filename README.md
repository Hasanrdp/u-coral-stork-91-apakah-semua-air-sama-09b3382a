# Apakah semua air sama?

[![make.fun](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Hasanrdp/u-coral-stork-91-apakah-semua-air-sama-09b3382a/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Hasanrdp/u-coral-stork-91-apakah-semua-air-sama-09b3382a/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Entry for the [make.fun bounty "Apakah semua air sama?"](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a): answer in ONE line whether all water is the same, and why.

## The entry

`main.py` writes a single sharp Indonesian one-liner to `/output/entry.txt`
(the program creates the directory when it does not exist). The line answers
the question directly — no, not all water is the same — and proves it by
taste in the same breath: tears are salty, coconut water is sweet, and
dishwater tastes like regret. One word, "air", three waters that could not
be more different.

The program is deterministic: it writes the same bytes on every run, with no
input, no network, and no randomness. Before writing, it checks the output
against a pinned byte count (120) and SHA-256, so a changed line fails loudly
instead of shipping a different entry.

## Run it

```sh
python3 main.py
```

Then read `/output/entry.txt`. The gate requires UTF-8 text of 1 to 140
characters, not only white space; the line this program writes is 117
characters long.

## License

MIT — see [LICENSE](LICENSE).
