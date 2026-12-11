"""Lesson 14: phi, its sieve, Euler's theorem, exponent reduction and power
towers, against gcd counts, lesson 6's linear sieve and exact integers."""
import math
import random
import unittest

from cpmath.inverse import inverse
from cpmath.linear_sieve import phi_sieve
from cpmath.totient import (capped_power, euler_inverse, phi, pow_mod_euler, reduce_exponent,
                            totient_sieve, tower_mod)
from cpmath.totient_trace import sieve_trace
from cpmath.trial_division import factorize

SEED = 20261214


def phi_by_gcd(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def max_exponent(m):
    return max((e for _, e in factorize(m)), default=0)


def exact_tower(bases, limit_bits=1 << 17):
    """The tower's exact value, or None if some exponent has more than
    limit_bits bits (too large to build)."""
    v = bases[-1]
    for a in reversed(bases[:-1]):
        if a > 1 and v * a.bit_length() > limit_bits:
            return None
        v = a ** v
    return v


class TestPhi(unittest.TestCase):
    def test_against_gcd_count(self):
        for n in range(1, 2001):
            self.assertEqual(phi(n), phi_by_gcd(n), n)

    def test_sieve(self):
        self.assertEqual(totient_sieve(0), [0])
        self.assertEqual(totient_sieve(1), [0, 1])
        self.assertEqual(totient_sieve(500)[1:], [phi_by_gcd(n) for n in range(1, 501)])
        self.assertEqual(totient_sieve(10 ** 5), phi_sieve(10 ** 5))

    def test_prime_powers(self):
        for p in (2, 3, 5, 7, 11, 13):
            for e in range(1, 8):
                self.assertEqual(phi(p ** e), p ** e - p ** (e - 1))

    def test_remainder_map(self):
        # for coprime m, n: k -> (k % m, k % n) is a bijection from [0, mn) onto
        # [0, m) x [0, n), and gcd(k, mn) = 1 exactly when both remainders are units
        for m in range(1, 31):
            for n in range(1, 31):
                if math.gcd(m, n) != 1:
                    continue
                pairs = {(k % m, k % n) for k in range(m * n)}
                self.assertEqual(len(pairs), m * n)
                for k in range(m * n):
                    self.assertEqual(math.gcd(k, m * n) == 1,
                                     math.gcd(k % m, m) == 1 and math.gcd(k % n, n) == 1)
                self.assertEqual(phi(m * n), phi(m) * phi(n))

    def test_multiplicative_random(self):
        rng = random.Random(SEED)
        for _ in range(300):
            a, b = rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 6)
            if math.gcd(a, b) == 1:
                self.assertEqual(phi(a * b), phi(a) * phi(b))

    def test_divisor_sum(self):
        # Gauss: the sum of phi(d) over the divisors d of n is n
        ph = totient_sieve(3000)
        for n in range(1, 3001):
            self.assertEqual(sum(ph[d] for d in range(1, n + 1) if n % d == 0), n)

    def test_reduced_fractions(self):
        # the fractions a/b with 0 < a < b <= n in lowest terms: phi(2) + ... + phi(n)
        ph = totient_sieve(60)
        for n in range(1, 61):
            count = sum(1 for b in range(2, n + 1) for a in range(1, b) if math.gcd(a, b) == 1)
            self.assertEqual(count, sum(ph[2:n + 1]))


class TestEuler(unittest.TestCase):
    def test_theorem(self):
        for m in range(1, 301):
            ph = phi(m)
            for a in range(m):
                if math.gcd(a, m) == 1:
                    self.assertEqual(pow(a, ph, m), 1 % m, (a, m))

    def test_inverse(self):
        for m in range(1, 201):
            for a in range(-20, 3 * m):
                if math.gcd(a, m) == 1:
                    self.assertEqual(euler_inverse(a, m), inverse(a, m), (a, m))
                else:
                    with self.assertRaises(ValueError):
                        euler_inverse(a, m)

    def test_reduce_exponent(self):
        # the + phi rule is right for every base, coprime or not
        for m in range(1, 61):
            ph = phi(m)
            for a in range(0, 61):
                for n in range(0, 151):
                    self.assertEqual(pow_mod_euler(a, n, m), pow(a, n, m), (a, n, m))
                    self.assertEqual(pow(a, reduce_exponent(n, ph), m), pow(a, n, m))

    def test_threshold(self):
        # sharper: n % phi + phi works from n = e (the largest exponent in m), and
        # phi(m) >= e, so "n >= phi(m)" is a safe test; below e it can fail
        for m in range(2, 5001):
            e, ph = max_exponent(m), phi(m)
            self.assertGreaterEqual(ph, e, m)
            self.assertLessEqual(e, m.bit_length() - 1)
        for m in range(2, 301):
            e, ph = max_exponent(m), phi(m)
            for a in range(0, 40):
                for n in range(e, e + 2 * ph + 3):
                    self.assertEqual(pow(a, n % ph + ph, m), pow(a, n, m), (a, n, m))
        self.assertNotEqual(pow(2, 1 % 4 + 4, 8), pow(2, 1, 8))

    def test_plain_reduction_needs_coprime(self):
        # n % phi(m) alone works for a coprime to m, and not always otherwise
        for m in range(2, 61):
            ph = phi(m)
            for a in range(m):
                if math.gcd(a, m) == 1:
                    for n in range(0, 3 * ph + 3):
                        self.assertEqual(pow(a, n % ph, m), pow(a, n, m), (a, n, m))
        self.assertEqual((pow(2, 4 % phi(12), 12), pow(2, 4, 12)), (1, 4))
        # mod a prime p, reducing mod p - 1 fails for the multiples of p
        self.assertNotEqual(pow(7, 6 % 6, 7), pow(7, 6, 7))

    def test_large(self):
        rng = random.Random(SEED)
        for _ in range(300):
            m = rng.randint(1, 10 ** 9)
            a = rng.randint(0, 10 ** 12)
            n = rng.randint(0, 10 ** 30)
            self.assertEqual(pow_mod_euler(a, n, m), pow(a, n, m), (a, n, m))


class TestTower(unittest.TestCase):
    def test_capped_power(self):
        for a in range(0, 8):
            for s in range(0, 70):
                v = a ** s
                self.assertEqual(capped_power(a, s, 64), v if v < 64 else None, (a, s))
        self.assertEqual(capped_power(0, None, 64), 0)
        self.assertEqual(capped_power(1, None, 64), 1)
        self.assertIsNone(capped_power(2, None, 64))

    def test_all_small_towers(self):
        # every tower of 1 to 4 bases from 0..4 that can be built, for m <= 120
        import itertools
        for k in range(1, 5):
            for bases in itertools.product(range(5), repeat=k):
                v = exact_tower(list(bases))
                if v is None:
                    continue
                for m in range(1, 121):
                    self.assertEqual(tower_mod(list(bases), m), v % m, (bases, m))

    def test_random_towers(self):
        rng = random.Random(SEED)
        done = 0
        while done < 3000:
            bases = [rng.choice([0, 1, 2, 2, 3, 5, 6, 10, 12, rng.randint(2, 40)])
                     for _ in range(rng.randint(1, 5))]
            v = exact_tower(bases)
            if v is None:
                continue
            m = rng.randint(1, 10 ** rng.randint(1, 12))
            self.assertEqual(tower_mod(bases, m), v % m, (bases, m))
            done += 1

    def test_tall_tower(self):
        # 2^3^4^5 is buildable as an exponent of 3^1024; compare a few moduli
        for m in (10 ** 6, 10 ** 9 + 7, 2 ** 40, 3 ** 20, 720720):
            self.assertEqual(tower_mod([2, 3, 4, 5], m), pow(2, 3 ** (4 ** 5), m))
        # six 2s: the top five levels are 2^65536, so the tower is 2^(2^65536)
        for m in (2 ** 20, 10 ** 6, 10 ** 9 + 7, 999999):
            self.assertEqual(tower_mod([2] * 6, m), pow(2, 2 ** 65536, m))


class TestTrace(unittest.TestCase):
    def test_trace_ends_with_phi(self):
        for n in (10, 30, 50):
            t = sieve_trace(n)
            last = t["frames"][-1]["labels"]
            self.assertEqual({int(k): int(v) for k, v in last.items()},
                             {m: totient_sieve(n)[m] for m in range(1, n + 1)})


if __name__ == "__main__":
    unittest.main()
