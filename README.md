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
python3 -m cpmath.lesson02           # lesson 2 (add --scan for the 8-second float-sqrt search)
python3 -m cpmath.multiples_trace -9 13 4 > multiples-9-13-4.json   # lesson 2's figure
python3 -m cpmath.lesson03           # lesson 3
python3 -m cpmath.subarray_gcd_trace 3 24 36 12 8 6 9 30 > runs.json   # lesson 3's figure
```

The tests are property tests: each function is compared with a brute-force
version (or with the standard library) on every small input and on thousands
of random large ones. The random inputs come from a fixed seed, so a run is
reproducible.

## Contents

| Lesson | Module | What |
|---|---|---|
| 1. GCD, Euclid, and Bézout | `cpmath/gcd.py` | `gcd`, `lcm`, `ext_gcd`, `solve_linear` (ax + by = c), `euclid_steps`, `euclid_tiling` (the figure's geometry) |
| 2. Integer division, floors and ceilings | `cpmath/division.py` | `ceil_div`, `trunc_div` and `trunc_mod` (C's rounding), `count_multiples`, `count_congruent`, `isqrt` (Newton), `ceil_sqrt`, `is_square` |
| 3. GCD over arrays and subarrays | `cpmath/gcd_arrays.py` | `gcd_all`, `prefix_gcds`, `suffix_gcds`, `gcd_without_each`, `shifted_gcd` (through differences), `subarray_gcd_runs`, `count_subarrays_with_gcd`, `subarray_gcd_counts`, `shortest_subarray_with_gcd_1` |

`demos/lcm_overflow.cpp` shows the C++ overflow lesson 1 warns about:

```sh
clang++ -std=c++17 -fsanitize=undefined demos/lcm_overflow.cpp -o /tmp/lcm && /tmp/lcm
```

`demos/division.cpp` (lesson 2) shows C++'s truncating `/` and `%`, floor and
ceiling division for any signs, the float square-root failures and a
corrected integer square root, each checked against brute force:

```sh
clang++ -std=c++17 -fsanitize=undefined demos/division.cpp -o /tmp/division && /tmp/division
```

## Licence

Not chosen yet; to be decided before the repository is made public.
