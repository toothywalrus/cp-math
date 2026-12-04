"""Lesson 9's method, written here because its code is not on this branch
yet: the number and the sum of the divisors from the prime factorization,
d(n) = prod (e + 1) and sigma(n) = prod (p^(e+1) - 1) / (p - 1)."""
from cpmath.trial_division import factorize


def divisor_count(n):
    count = 1
    for _, e in factorize(n):
        count *= e + 1
    return count


def divisor_sum(n):
    total = 1
    for p, e in factorize(n):
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total
