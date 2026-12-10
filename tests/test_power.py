"""Lesson 12: fast exponentiation against Python's pow, exact powers and
step-by-step loops."""
import random
import unittest

from cpmath.power import (fib_doubling, fib_matrix, identity, linear_recurrence, mat_mul,
                          mat_pow, mul_mod, pow_mod, pow_mod_digits, pow_mod_left, power)
from cpmath.power_trace import power_trace

SEED = 20261210


def fib_list(n, m):
    f = [0 % m, 1 % m]
    for _ in range(n):
        f.append((f[-1] + f[-2]) % m)
    return f


class TestPowMod(unittest.TestCase):
    def test_small_exhaustive(self):
        # every base -20..20, exponent 0..64, modulus 1..30, against the exact power
        for m in range(1, 31):
            for a in range(-20, 21):
                for n in range(0, 65):
                    want = a ** n % m
                    self.assertEqual(pow_mod(a, n, m), want, (a, n, m))
                    self.assertEqual(pow_mod_left(a, n, m), want, (a, n, m))

    def test_large_against_builtin(self):
        rng = random.Random(SEED)
        for _ in range(3000):
            a = rng.randint(-10 ** 40, 10 ** 40)
            n = rng.randint(0, 2 ** rng.randint(1, 200))
            m = rng.randint(1, 2 ** rng.randint(1, 128))
            self.assertEqual(pow_mod(a, n, m), pow(a, n, m), (a, n, m))
            self.assertEqual(pow_mod_left(a, n, m), pow(a, n, m), (a, n, m))

    def test_generic_power(self):
        # strings under concatenation: an associative product that is not commutative
        for n in range(0, 40):
            self.assertEqual(power("ab", n, lambda x, y: x + y, ""), "ab" * n)

    def test_mul_mod(self):
        rng = random.Random(SEED)
        for _ in range(5000):
            m = rng.randint(1, 2 ** 64)
            a, b = rng.randint(-2 ** 70, 2 ** 70), rng.randint(-2 ** 70, 2 ** 70)
            self.assertEqual(mul_mod(a, b, m), a * b % m, (a, b, m))

    def test_digits(self):
        rng = random.Random(SEED)
        for _ in range(500):
            s = str(rng.randint(0, 10 ** rng.randint(1, 300)))
            a, m = rng.randint(-10 ** 9, 10 ** 9), rng.randint(1, 10 ** 12)
            self.assertEqual(pow_mod_digits(a, s, m), pow(a, int(s), m), (a, s, m))


class TestMatrices(unittest.TestCase):
    def test_mat_pow_against_repeated_products(self):
        rng = random.Random(SEED)
        for _ in range(300):
            k = rng.randint(1, 4)
            m = rng.randint(1, 10 ** 9)
            A = [[rng.randint(-50, 50) for _ in range(k)] for _ in range(k)]
            P = [[x % m for x in row] for row in identity(k)]
            for n in range(0, 25):
                self.assertEqual(mat_pow(A, n, m), P, (A, n, m))
                P = mat_mul(P, A, m)

    def test_fibonacci(self):
        for m in (1, 2, 10, 1000, 10 ** 9 + 7, 2 ** 64):
            f = fib_list(2000, m)
            for n in range(0, 2001):
                self.assertEqual(fib_matrix(n, m), f[n], (n, m))
                self.assertEqual(fib_doubling(n, m), (f[n], f[n + 1]), (n, m))
        rng = random.Random(SEED)
        for _ in range(200):
            n, m = rng.randint(0, 10 ** 18), rng.randint(1, 10 ** 12)
            self.assertEqual(fib_matrix(n, m), fib_doubling(n, m)[0], (n, m))

    def test_linear_recurrence(self):
        rng = random.Random(SEED)
        for _ in range(300):
            k = rng.randint(1, 4)
            c = [rng.randint(-5, 5) for _ in range(k)]
            init = [rng.randint(-5, 5) for _ in range(k)]
            m = rng.randint(1, 10 ** 6)
            xs = list(init)
            while len(xs) < 60:
                xs.append(sum(c[j] * xs[-1 - j] for j in range(k)))
            for n in range(60):
                self.assertEqual(linear_recurrence(c, init, n, m), xs[n] % m, (c, init, n, m))


class TestTrace(unittest.TestCase):
    def test_figure(self):
        t = power_trace(7, 45, 1000)
        self.assertEqual(t["result"], pow(7, 45, 1000))
        self.assertEqual(len(t["frames"]), 2 + (45).bit_length())
        rows = t["frames"][-1]["blocks"][1]["table"]["rows"]
        self.assertEqual([r["v"][1] for r in rows], [1, 0, 1, 1, 0, 1])     # 45 from the lowest bit
        self.assertEqual([r["v"][2] for r in rows], [pow(7, 2 ** i, 1000) for i in range(6)])


if __name__ == "__main__":
    unittest.main()
