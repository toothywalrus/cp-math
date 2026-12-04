"""Lesson 10's method, written here because its code is not on this branch
yet: Legendre's formula, the exponent of a prime p in n! is
n//p + n//p^2 + n//p^3 + ..."""


def legendre(n, p):
    e = 0
    while n:
        n //= p
        e += n
    return e
