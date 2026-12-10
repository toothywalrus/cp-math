"""Lesson 11: arithmetic mod m.

Congruences, reducing early, the residue of a long decimal string, and
counting with residues (prefix sums and pairs). Python's % already returns
the residue in [0, m) for m > 0, whatever the sign of the left operand;
C and C++ do not (lesson 2), and the functions here never rely on it.
"""
from collections import Counter

MOD = 10 ** 9 + 7


def congruent(a, b, m):
    """a == b (mod m): m divides a - b (m >= 1)."""
    return (a - b) % m == 0


def prod_mod(xs, m):
    """The product of xs mod m, reduced after every multiplication, so no
    intermediate value reaches m * m."""
    r = 1 % m
    for x in xs:
        r = r * x % m
    return r


def factorial_mod(n, m):
    """n! mod m, one reduced multiplication per factor."""
    return prod_mod(range(2, n + 1), m)


def poly_mod(coeffs, x, m):
    """c[0] * x**d + c[1] * x**(d - 1) + ... + c[d], mod m, by Horner's rule
    with a reduction after each step."""
    r = 0
    for c in coeffs:
        r = (r * x + c) % m
    return r


def decimal_mod(digits, m):
    """The residue mod m of the number written by the decimal string digits:
    Horner's rule in base 10, never forming the whole number."""
    r = 0
    for ch in digits:
        r = (r * 10 + int(ch)) % m
    return r


def count_subarrays_divisible(nums, k):
    """How many non-empty subarrays of nums have a sum divisible by k (k >= 1).
    nums[l:r] sums to P[r] - P[l] for the prefix sums P, so it is divisible
    by k exactly when P[l] and P[r] are congruent mod k: count the pairs of
    prefix sums in each residue class."""
    seen = Counter({0: 1})              # P[0] = 0
    total = count = 0
    for x in nums:
        total = (total + x) % k         # in [0, k) even when x < 0
        count += seen[total]
        seen[total] += 1
    return count


def count_pairs_divisible(nums, k):
    """How many pairs i < j have nums[i] + nums[j] divisible by k (k >= 1):
    a value with residue r pairs with those of residue (k - r) % k."""
    seen = Counter()
    count = 0
    for x in nums:
        r = x % k
        count += seen[(k - r) % k]
        seen[r] += 1
    return count
