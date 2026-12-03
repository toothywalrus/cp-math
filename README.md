# cp-math

The code of the course *Number theory for competitive programming* at
<https://blog.toothywalrus.dev/lib/number-theory/>: one module per lesson,
each function tested against brute force.

Python 3.15, standard library only. Each lesson's state of the code is a tag
(`lesson-01`, `lesson-02`, ...); a lesson's excerpts are copied from its tag.
A fix to an earlier lesson's code gets a new tag (`lesson-01.1`), and old tags
never move.

## Run

```sh
python3 -m unittest                  # all tests (about a second)
python3 -m cpmath.lesson01           # every number and output lesson 1 shows
python3 -m cpmath.euclid_trace 75 27 > trace-75-27.json   # lesson 1's figure
```

The tests are property tests: each function is compared with a brute-force
version (or with the standard library) on every small input and on thousands
of random large ones. The random inputs come from a fixed seed, so a run is
reproducible.

## Contents

| Lesson | Module | What |
|---|---|---|
| 1. GCD, Euclid, and Bézout | `cpmath/gcd.py` | `gcd`, `lcm`, `ext_gcd`, `solve_linear` (ax + by = c), `euclid_steps`, `euclid_tiling` (the figure's geometry) |

`demos/lcm_overflow.cpp` shows the C++ overflow lesson 1 warns about:

```sh
clang++ -std=c++17 -fsanitize=undefined demos/lcm_overflow.cpp -o /tmp/lcm && /tmp/lcm
```

## Licence

Not chosen yet; to be decided before the repository is made public.
