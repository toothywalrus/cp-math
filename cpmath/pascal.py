"""Lesson 19: binomial identities and Pascal's triangle.

Pascal's rule, which needs only additions and so works mod any m, prime or
not; stars and bars; Catalan numbers, exactly, mod a prime from lesson 18's
tables, and mod any m by a recurrence without division.
"""
from math import comb

from cpmath.binomial import Binomials


def pascal_rows(n, m):
    """Rows 0..n of Pascal's triangle mod m >= 1: rows[i][k] = C(i, k) mod m.
    Each entry is the sum of the two above it (Pascal's rule), so no
    division is needed and m may be any modulus. O(n^2) time and memory."""
    rows = [[1 % m]]
    for i in range(1, n + 1):
        prev = rows[-1]
        row = [1 % m] * (i + 1)
        for k in range(1, i):
            row[k] = (prev[k - 1] + prev[k]) % m
        rows.append(row)
    return rows


def pascal_row(n, m):
    """Row n of Pascal's triangle mod m, keeping one row at a time: O(n^2)
    additions, O(n) memory. The row is updated from the right, so prev[k-1]
    is still the old value when row[k] needs it."""
    row = [1 % m]
    for i in range(1, n + 1):
        row.append(1 % m)
        for k in range(i - 1, 0, -1):
            row[k] = (row[k] + row[k - 1]) % m
    return row


def stars_and_bars(n, k):
    """The number of ways to write n >= 0 as an ordered sum of k >= 0
    non-negative integers: C(n + k - 1, k - 1) (n stars, k - 1 bars). With
    k = 0 there is one way to write 0 (the empty sum) and none otherwise."""
    if k == 0:
        return 1 if n == 0 else 0
    return comb(n + k - 1, k - 1)


def catalan(n):
    """The n-th Catalan number, exactly: C(2n, n) / (n + 1), which equals
    C(2n, n) - C(2n, n + 1) by the reflection argument."""
    return comb(2 * n, n) - comb(2 * n, n + 1)


def catalan_mod_prime(n, p):
    """The n-th Catalan number mod a prime p > 2n, from lesson 18's tables:
    C(2n, n) - C(2n, n + 1), no inverse of n + 1 needed."""
    B = Binomials(2 * n, p)
    return (B.C(2 * n, n) - B.C(2 * n, n + 1)) % p


def catalan_table(n, m):
    """[C_0, ..., C_n] mod any m >= 1 by the recurrence
    C_{i+1} = sum of C_j * C_{i-j} for j = 0..i: O(n^2), no division."""
    c = [1 % m] + [0] * n
    for i in range(n):
        c[i + 1] = sum(c[j] * c[i - j] for j in range(i + 1)) % m
    return c
