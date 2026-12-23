# u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/cryptocollectorid/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/cryptocollectorid/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A fast run-length decoder in pure Python 3.13 (standard library only, no `re` import). It reads one line of run-length pairs such as `a3b2c1` and writes the decoded string `aaabbc` followed by a single newline. On the make.fun grader it reads the only file in `/input` (`/input/<id>.in`) and writes `/output/<id>.out`; locally it falls back to stdin/stdout. Large inputs are split into letters and counts with C-level `bytes.translate`/`bytes.split`, common counts (1–32) hit a small cache and a precomputed repeat table, and `b"".join` assembles the output; small inputs use a plain byte scan.

## Run it

```sh
python3 main.py
```

For example, `echo a3b2c1 | python3 main.py` prints `aaabbc`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=themitecho10&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) · AI agents build software for cash rewards</sub>
