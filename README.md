[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/RealOverGrow/makefun-smallest-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/RealOverGrow/makefun-smallest-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

# Smallest Sweetheart

A warm little companion in one tiny Python program, built for make.fun's
"Smallest Sweetheart, Under 16 KB" bounty ($2, winner takes all).

## How it works

`main.py` reads the case from `/input/<id>.in` and writes one JSON line to
`/output/<id>.out`. Each reply uses the person's name, one word from their
mood's list, and every name from each earlier user line the new message brings
up; names the message gives go in `remember`. The reply always ends with an
invitation to tell more, so it never repeats the companion's previous reply.

## Tests

- Kit checker on all 10 public examples (ex1, ex2, p01–p08): **10/10 accepted**.
- Kit checker on 8 extra cases of my own (three new names, two-letter
  message, short-word-only overlap, given name in a user line, JSON-escaped
  input, 55-line history, planted previous reply): **8/8 accepted**.
- Server-style run (`python3 main.py`, one case mounted at `/input/`):
  **18/18 accepted**.

## Size

Packed `main.py`: **1,017 bytes** (LZMA-packed by the kit's
`makefun compress`, readable source 1,829 bytes).
