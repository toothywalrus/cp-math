"""Lesson 2: integer division, floors and ceilings.

Python's // is floor division and % takes the sign of the divisor. C and
C++ truncate the quotient toward zero instead. These functions give both
behaviours, ceiling division without floats, counts of multiples in a
range, and the integer square root.
"""


def ceil_div(a, b):
    """The ceiling of a / b, for any integers a and b != 0."""
    return -(-a // b)


def trunc_div(a, b):
    """a / b rounded toward zero, as C and C++ do (b != 0)."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def trunc_mod(a, b):
    """The remainder that goes with trunc_div: C and C++'s a % b.
    It has the sign of a, and a == trunc_div(a, b) * b + trunc_mod(a, b)."""
    return a - trunc_div(a, b) * b


def count_multiples(lo, hi, k):
    """How many multiples of k (k > 0) lie in [lo, hi]. Any signs."""
    if lo > hi:
        return 0
    return hi // k - (lo - 1) // k


def count_congruent(lo, hi, r, k):
    """How many x in [lo, hi] have x % k == r % k (k > 0)."""
    return count_multiples(lo - r, hi - r, k)


def isqrt(n):
    """The largest x with x*x <= n, for an integer n >= 0, by Newton's
    method on integers. Every step is exact, so this works for any size.

    It starts at a power of two that is at least sqrt(n). From any
    x >= isqrt(n) the next value never drops below isqrt(n), and it is
    strictly smaller while x > isqrt(n); so the loop stops exactly at
    isqrt(n).
    """
    if n < 0:
        raise ValueError("isqrt of a negative number")
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) // 2)    # n < 2**bits, so x > sqrt(n)
    y = (x + n // x) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def isqrt_steps(n):
    """The values isqrt's loop visits on the way to isqrt(n) (n >= 1)."""
    x = 1 << ((n.bit_length() + 1) // 2)
    xs = [x]
    y = (x + n // x) // 2
    while y < xs[-1]:
        xs.append(y)
        y = (y + n // y) // 2
    return xs


def ceil_sqrt(n):
    """The smallest x with x*x >= n, for n >= 0."""
    r = isqrt(n)
    return r if r * r == n else r + 1


def is_square(n):
    """True when n is a perfect square (0, 1, 4, 9, ...)."""
    return n >= 0 and isqrt(n) ** 2 == n
