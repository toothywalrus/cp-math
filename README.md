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
python3 -m unittest                  # all tests (about a minute)
python3 -m cpmath.lesson01           # every number and output lesson 1 shows
python3 -m cpmath.euclid_trace 75 27 > trace-75-27.json   # lesson 1's figure
python3 -m cpmath.lesson02           # lesson 2 (add --scan for the 8-second float-sqrt search)
python3 -m cpmath.multiples_trace -9 13 4 > multiples-9-13-4.json   # lesson 2's figure
python3 -m cpmath.lesson03           # lesson 3
python3 -m cpmath.subarray_gcd_trace 3 24 36 12 8 6 9 30 > runs.json   # lesson 3's figure
python3 -m cpmath.lesson04           # lesson 4 (add --time for the timings)
python3 -m cpmath.factor_trace 8730 > factor-8730.json   # lesson 4's figure
python3 -m cpmath.lesson05           # lesson 5 (add --time for the timings)
python3 -m cpmath.sieve_trace 60 > sieve-60.json        # lesson 5's figure
python3 -m cpmath.lesson06           # lesson 6 (add --time for the timings)
python3 -m cpmath.linear_sieve_trace 50 > linear-50.json   # lesson 6's figure
python3 -m cpmath.lesson07           # lesson 7 (add --time for the timings)
python3 -m cpmath.spf_trace 100 90 > spf-100-90.json      # lesson 7's figure
python3 -m cpmath.lesson08           # lesson 8 (add --time for the timings)
python3 -m cpmath.segmented_trace 100 159 > segment-100-159.json   # lesson 8's figure
python3 -m cpmath.lesson09           # lesson 9 (add --time for the timings)
python3 -m cpmath.divisor_sieve_trace 30 > divisors-30.json   # lesson 9's figure
python3 -m cpmath.lesson10           # lesson 10 (add --time for the timings)
python3 -m cpmath.legendre_trace 50 2 5 > legendre-50.json   # lesson 10's figure
python3 -m cpmath.lesson11           # lesson 11 (add --time for the timings)
python3 -m cpmath.residues_trace -15 19 5 > residues-5.json   # lesson 11's figure
python3 -m cpmath.lesson12           # lesson 12 (add --time for the timings)
python3 -m cpmath.power_trace 7 45 1000 > pow-7-45-1000.json   # lesson 12's figure
python3 -m cpmath.lesson13           # lesson 13 (add --time for the timings)
python3 -m cpmath.inverse_trace euclid 17 60 > inverse-17-60.json   # lesson 13's figures
python3 -m cpmath.inverse_trace table 12 13 > inverses-13.json
python3 -m cpmath.lesson14           # lesson 14 (add --time for the timings)
python3 -m cpmath.totient_trace 30 > phi-30.json   # lesson 14's figure
python3 -m cpmath.lesson15           # lesson 15 (add --time for the timings)
python3 -m cpmath.congruence_trace 12 18 30 > congruence-12-18-30.json   # lesson 15's figure
python3 -m cpmath.lesson16           # lesson 16 (add --time for the timings)
python3 -m cpmath.crt_trace 2:3 3:5 2:7 5:6 > crt-2-3-5-7-6.json   # lesson 16's figure
python3 -m cpmath.lesson17           # lesson 17 (add --time for the timings)
python3 -m cpmath.bsgs_trace 5 6 23 > bsgs-5-6-23.json   # lesson 17's figure
python3 -m cpmath.lesson18           # lesson 18 (add --time for the timings)
python3 -m cpmath.factorial_trace 6 13 6 2 > factorials-6-13.json   # lesson 18's figure
python3 -m cpmath.lesson19           # lesson 19 (add --time for the timings)
python3 -m cpmath.pascal_trace 9 6 > pascal-9-mod-6.json   # lesson 19's figure
python3 -m cpmath.lesson20           # lesson 20 (add --time for the timings)
python3 -m cpmath.lucas_trace 7 2026 505 508 > lucas-2026-mod-7.json   # lesson 20's figure
python3 -m cpmath.lesson21           # lesson 21 (add --time for the timings)
python3 -m cpmath.inclusion_exclusion_trace 40 2 3 5 > coprime-40-2-3-5.json   # lesson 21's figure
python3 -m cpmath.lesson22           # lesson 22 (add --time for the timings)
python3 -m cpmath.mobius_trace 20 > invert-20.json   # lesson 22's figure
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
| 4. Primality and factoring by trial division | `cpmath/trial_division.py` | `is_prime`, `is_prime_wheel` (6k ± 1), `smallest_prime_factor`, `factorize`, `divisors`, `primes_by_trial`, `factorize_with_primes`, `count_trial_divisions` |
| 5. The sieve of Eratosthenes | `cpmath/sieve.py` | `sieve` (list of bools), `sieve_flags` (bytearray slices), `primes_up_to`, `count_primes`, `crossings` (the writes, counted) |
| 6. The linear sieve | `cpmath/linear_sieve.py` | `linear_sieve` (smallest prime factors and primes), `linear_sieve_counts`, `multiplicative` (any f from f(p^e)), `divisor_counts`, `divisor_sums`, `mobius_sieve`, `phi_sieve`, `omega_sieve` |
| 7. Smallest-prime-factor sieve | `cpmath/spf.py` | `spf_sieve` (list), `spf_table` (array, slice assignments), `factorize_spf`, `distinct_primes_spf`, `count_divisors_spf` |
| 8. The segmented sieve | `cpmath/segmented.py` | `first_multiple`, `segment` (plain loop), `segment_flags` (bytearray slices), `primes_in_range`, `count_primes_segmented` (windows of a fixed size), `segment_writes` |
| 9. Number and sum of divisors | `cpmath/divisors.py` | `num_divisors`, `sum_divisors`, `divisors_from_factors`, `divisor_count_sieve`, `divisor_sum_sieve`, `divisor_lists` (the harmonic-series sieve), `harmonic_steps`, `max_divisors` (most divisors up to a limit) |
| 10. Prime powers in factorials | `cpmath/factorial_primes.py` | `legendre`, `digit_sum`, `legendre_digits`, `factorial_factorization`, `trailing_zeros` (any base), `factorial_divisible`, `smallest_factorial_multiple`, `binomial_exponent`, `carries` (Kummer) |
| 11. Arithmetic mod m | `cpmath/modular.py` | `congruent`, `prod_mod`, `factorial_mod`, `poly_mod` (Horner), `decimal_mod` (a decimal string's residue), `count_subarrays_divisible` (prefix sums by residue), `count_pairs_divisible` |
| 12. Fast exponentiation | `cpmath/power.py` | `pow_mod` (square-and-multiply from the lowest bit), `pow_mod_left` (from the highest), `power` (any associative product), `mat_mul`, `mat_pow`, `fib_matrix`, `fib_doubling`, `linear_recurrence` (companion matrix), `pow_mod_digits` (exponent as a decimal string), `mul_mod` (by doubling) |
| 13. Modular inverses | `cpmath/inverse.py` | `inverse` (extended Euclid, any modulus), `inverse_fermat` (prime modulus), `div_mod`, `inverses_upto` (1..n mod a prime in linear time), `batch_inverses` (any list, one inversion) |
| 14. Euler's totient and Euler's theorem | `cpmath/totient.py` | `phi` (from the factorization), `totient_sieve` (every phi up to n), `euler_inverse`, `reduce_exponent` and `pow_mod_euler` (n % phi + phi, any base), `capped_power`, `tower_mod` (power towers mod m) |
| 15. Linear congruences | `cpmath/congruence.py` | `solve_congruence` (a x = b mod m: None or the class x0 mod m/g), `congruence_solutions` (all of them in [0, m)), `solve_congruence_bezout` (the same through `solve_linear`), `count_solutions_in_range`, `step_cycles` (the cycles of x -> x + a mod m) |
| 16. The Chinese remainder theorem | `cpmath/crt.py` | `crt_pair` (two congruences, any moduli: None or the class mod the lcm), `crt` (any number, merged one at a time), `crt_coprime` (the formula for pairwise coprime moduli), `crt_consistent` (the pairwise test) |
| 17. Orders, primitive roots and discrete logarithms | `cpmath/discrete_log.py` | `order_naive`, `order` (from the primes of phi(m)), `is_primitive_root`, `has_primitive_root`, `primitive_root` (the smallest), `discrete_log_coprime` (baby-step giant-step, the smallest x), `discrete_log` (any a and m, by taking out gcd(a, m) first) |
| 18. Factorials, inverse factorials and nCr | `cpmath/binomial.py` | `factorial_tables` (k! and 1/k! mod a prime p > n, one power), `Binomials` (`C`, `P`, `multinomial`, `inverse` in O(1) each) |
| 19. Binomial identities and Pascal's triangle | `cpmath/pascal.py` | `pascal_rows` and `pascal_row` (C(n, k) mod any m by Pascal's rule), `stars_and_bars`, `catalan` (exact), `catalan_mod_prime` (lesson 18's tables), `catalan_table` (the recurrence, mod any m) |
| 20. Lucas's theorem | `cpmath/lucas.py` | `base_digits`, `Lucas` (C(n, k) mod a prime p for any n, from tables to p - 1), `binomial_falling` and `binomial_lucas` (no tables, for a large p), `binomial_squarefree` (with the Chinese remainder theorem), `nonzero_in_row` |
| 21. Inclusion–exclusion | `cpmath/inclusion_exclusion.py` | `signed_products`, `count_coprime` (numbers coprime to n in a range), `count_divisible_by_any` (lcms, with pruning), `derangements`, `derangement_table` (mod any m), `surjections`, `bounded_sums` (stars and bars with an upper limit) |
| 22. The Möbius function and Möbius inversion | `cpmath/mobius.py` | `mobius`, `coprime_pairs` and `pairs_with_gcd` (in a grid), `sum_over_divisors`, `invert_divisor_sums`, `invert_multiple_sums`, `pairs_divisible`, `coprime_pairs_in` and `pairs_by_gcd` (in an array), `primitive_words` |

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

`demos/trial_division.cpp` (lesson 4) shows the `int` overflow in
`d * d <= n` and times trial division up to 10^18:

```sh
clang++ -std=c++17 -fsanitize=undefined demos/trial_division.cpp -o /tmp/td && /tmp/td
clang++ -std=c++17 -O2 demos/trial_division.cpp -o /tmp/td && /tmp/td --time
```

`demos/sieve.cpp` (lesson 5) measures the memory of `vector<bool>`,
`vector<char>` and `bitset` for a sieve up to 10^8, times each, and shows the
`int` overflow in `j = i * i` when the outer loop runs to n:

```sh
c++ -std=c++20 -O2 demos/sieve.cpp -o /tmp/sieve && /tmp/sieve
/tmp/sieve --local-bitset            # the bitset on the stack: crashes here
c++ -std=c++20 -fsanitize=undefined demos/sieve.cpp -o /tmp/sieve_ub && /tmp/sieve_ub --overflow 46349
```

`demos/linear_sieve.cpp` (lesson 6) times the linear sieve against the
`vector<char>` sieve of Eratosthenes at 10^7 and 10^8, with the memory of
each, and records the largest `i * p` it computes:

```sh
c++ -std=c++20 -O2 demos/linear_sieve.cpp -o /tmp/ls && /tmp/ls
c++ -std=c++20 -O2 -fsanitize=undefined demos/linear_sieve.cpp -o /tmp/ls_ub && /tmp/ls_ub
```

`demos/spf.cpp` (lesson 7) builds the smallest-prime-factor table up to
10^8 as `int` and as `uint16_t` (0 for a prime), factors every number with
each, and checks that they agree:

```sh
c++ -std=c++20 -O2 demos/spf.cpp -o /tmp/spf && /tmp/spf
```

`demos/segmented.cpp` (lesson 8) counts the primes up to 10^9 with one
table and with windows of five sizes, timing each, counts the primes in a
window above 10^12, and with `--overflow` runs an `int` window that ends at
`INT_MAX`:

```sh
c++ -std=c++20 -O2 demos/segmented.cpp -o /tmp/seg && /tmp/seg
c++ -std=c++20 -fsanitize=undefined demos/segmented.cpp -o /tmp/seg_ub && /tmp/seg_ub --overflow
```

`demos/divisors.cpp` (lesson 9) computes sigma(735134400) in `long long`
and, with `--overflow`, in `int`; runs the harmonic sieve of d and sigma to
10^7; and stores the divisors of every number up to 10^6 as a
`vector<vector<int>>` and as one array with offsets:

```sh
c++ -std=c++20 -O2 demos/divisors.cpp -o /tmp/div && /tmp/div
c++ -std=c++20 -fsanitize=undefined demos/divisors.cpp -o /tmp/div_ub && /tmp/div_ub --overflow
```

`demos/legendre.cpp` (lesson 10) computes the exponent of p in n! with a
running power of p and by repeated division; `--overflow` runs the two
cases where the running power overflows (the second one does not finish,
hence the `timeout`):

```sh
c++ -std=c++20 -O2 demos/legendre.cpp -o /tmp/leg && /tmp/leg
c++ -std=c++20 -fsanitize=undefined demos/legendre.cpp -o /tmp/leg_ub && timeout 10 /tmp/leg_ub --overflow
```

`demos/modular.cpp` (lesson 11) counts subarrays with a sum divisible by k
with a map keyed by C++'s `%` and by the corrected remainder, against brute
force; `--overflow` adds residues mod 10^9 + 7 and multiplies them in `int`:

```sh
c++ -std=c++20 -O2 demos/modular.cpp -o /tmp/mod && /tmp/mod
c++ -std=c++20 -fsanitize=undefined demos/modular.cpp -o /tmp/mod_ub && /tmp/mod_ub --overflow
```

`demos/power.cpp` (lesson 12) computes 3^(10^18) mod m with `long long`,
with `unsigned __int128` and with multiplication by doubling, for
m = 10^9 + 7 and m = 10^18 + 9 (where the `long long` product overflows);
`--time` times a loop of 10^9 modular multiplications and each power:

```sh
c++ -std=c++20 -O2 demos/power.cpp -o /tmp/pw && /tmp/pw && /tmp/pw --time
c++ -std=c++20 -fsanitize=undefined demos/power.cpp -o /tmp/pw_ub && /tmp/pw_ub
```

`demos/inverse.cpp` (lesson 13) turns extended Euclid's negative coefficient
into the inverse, and with `--time` computes the inverses of 1..10^7 mod
10^9 + 7 by the linear table, by Fermat and by extended Euclid; `--overflow`
builds the table with an `int` product:

```sh
c++ -std=c++20 -O2 demos/inverse.cpp -o /tmp/inv && /tmp/inv && /tmp/inv --time
c++ -std=c++20 -fsanitize=undefined demos/inverse.cpp -o /tmp/inv_ub && /tmp/inv_ub --overflow
```

`demos/totient.cpp` (lesson 14) computes phi(10^18 - 1) dividing before it
multiplies and multiplying first (which overflows), and runs the phi sieve to
10^7 in `int`:

```sh
c++ -std=c++20 -O2 demos/totient.cpp -o /tmp/tot && /tmp/tot
c++ -std=c++20 -fsanitize=undefined demos/totient.cpp -o /tmp/tot_ub && /tmp/tot_ub
```

`demos/congruence.cpp` (lesson 15) solves a x = b (mod 10^18) with the last
product in `long long` (it overflows) and in `unsigned __int128`, and checks
each answer against the congruence:

```sh
c++ -std=c++20 -O2 demos/congruence.cpp -o /tmp/cong && /tmp/cong
c++ -std=c++20 -fsanitize=undefined demos/congruence.cpp -o /tmp/cong_ub && /tmp/cong_ub
```

`demos/crt.cpp` (lesson 16) combines congruences whose lcm fits in
`long long`: the classical formula overflows where merging does not, and
merging needs a 128-bit product once a modulus is near 10^12:

```sh
c++ -std=c++20 -O2 demos/crt.cpp -o /tmp/crt && /tmp/crt
c++ -std=c++20 -fsanitize=undefined demos/crt.cpp -o /tmp/crt_ub && /tmp/crt_ub
```

`demos/discrete_log.cpp` (lesson 17) finds the smallest x with 5^x = b
(mod 10^9 + 7) by baby-step giant-step with `std::unordered_map` and by trying
every exponent, timing both:

```sh
c++ -std=c++20 -O2 demos/discrete_log.cpp -o /tmp/dlog && /tmp/dlog
```

`demos/binomial.cpp` (lesson 18) finds the last row of exact binomial
coefficients that fits in `long long` and where the multiplicative loop
overflows first, then builds the tables of k! and 1/k! mod 10^9 + 7 to 10^6
and 10^7; `--overflow` takes the factorial product in `int`:

```sh
c++ -std=c++20 -O2 demos/binomial.cpp -o /tmp/binom && /tmp/binom
c++ -std=c++20 -fsanitize=undefined demos/binomial.cpp -o /tmp/binom_ub && /tmp/binom_ub --overflow
```

`demos/pascal.cpp` (lesson 19) builds every row of Pascal's triangle to
5000 mod 10^9 as `int`, and finds the largest Catalan number in `long long`
by the recurrence and where the binomial formula's loop overflows first:

```sh
c++ -std=c++20 -O2 demos/pascal.cpp -o /tmp/pascal && /tmp/pascal
```

`demos/lucas.cpp` (lesson 20) builds the tables for p = 1000003, answers
10^5 and 10^7 random queries with n below 10^18 by Lucas's theorem, and finds
the largest prime whose residues can be multiplied in `int`:

```sh
c++ -std=c++20 -O2 demos/lucas.cpp -o /tmp/lucas && /tmp/lucas
```

`demos/inclusion_exclusion.cpp` (lesson 21) counts the numbers up to 10^18
coprime to the first 15 primes over all 2^15 subsets, and shows the wrong
answers an lcm that overflows gives in `count_any`:

```sh
c++ -std=c++20 -O2 demos/inclusion_exclusion.cpp -o /tmp/ie && /tmp/ie
```

`demos/mobius.cpp` (lesson 22) runs the Möbius sieve and the coprime-pair
count to 10^7 and counts the pairs of 10^6 random values by their gcd; with
`--overflow` it takes the products for N = 50000 in `int`:

```sh
c++ -std=c++20 -O2 demos/mobius.cpp -o /tmp/mob && /tmp/mob
c++ -std=c++20 -fsanitize=undefined demos/mobius.cpp -o /tmp/mob_ub && /tmp/mob_ub --overflow
```

## Licence

MIT, see `LICENSE`.
