"""Lesson 12: fast exponentiation.

Square-and-multiply for a**n mod m, the same scheme for any associative
product (matrices, so linear recurrences and Fibonacci numbers), exponents
given as decimal strings, and multiplication mod m by doubling, the scheme
with + in place of *.
"""


def pow_mod(a, n, m):
    """a**n mod m for n >= 0 and m >= 1, by square-and-multiply over the bits
    of n from the lowest. Before each step, result * base**n is congruent to
    the original a**n; the loop ends with n == 0, so result is the answer."""
    result = 1 % m
    base = a % m
    while n:
        if n & 1:                       # this bit of n is set: take base once
            result = result * base % m
        base = base * base % m          # a**(2**(i + 1)) from a**(2**i)
        n >>= 1
    return result


def pow_mod_left(a, n, m):
    """The same, over the bits of n from the highest: square for every bit,
    then multiply by a if the bit is set (CPython's order for small n)."""
    result = 1 % m
    a %= m
    for bit in bin(n)[2:]:
        result = result * result % m
        if bit == "1":
            result = result * a % m
    return result


def power(x, n, mul, one):
    """x**n for n >= 0 under any associative product mul with identity one,
    by the same loop as pow_mod."""
    result = one
    while n:
        if n & 1:
            result = mul(result, x)
        x = mul(x, x)
        n >>= 1
    return result


def mat_mul(A, B, m):
    """The product of the matrices A (p x q) and B (q x r), entries mod m."""
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col)) % m for col in Bt] for row in A]


def identity(k):
    return [[int(i == j) for j in range(k)] for i in range(k)]


def mat_pow(A, n, m):
    """A**n for a square matrix A, entries mod m (m >= 1)."""
    return power([[x % m for x in row] for row in A], n,
                 lambda X, Y: mat_mul(X, Y, m), [[x % m for x in row] for row in identity(len(A))])


def fib_matrix(n, m):
    """F(n) mod m, from [[1, 1], [1, 0]]**n = [[F(n+1), F(n)], [F(n), F(n-1)]]."""
    return mat_pow([[1, 1], [1, 0]], n, m)[0][1]


def fib_doubling(n, m):
    """(F(n), F(n+1)) mod m by fast doubling:
    F(2k) = F(k) * (2 F(k+1) - F(k)) and F(2k+1) = F(k)**2 + F(k+1)**2."""
    if n == 0:
        return 0, 1 % m
    f, g = fib_doubling(n >> 1, m)      # F(k), F(k+1) with k = n // 2
    even = f * (2 * g - f) % m          # F(2k)
    odd = (f * f + g * g) % m           # F(2k+1)
    return (odd, (even + odd) % m) if n & 1 else (even, odd)


def linear_recurrence(coeffs, init, n, m):
    """x(n) mod m for x(i) = c[0] x(i-1) + c[1] x(i-2) + ... + c[k-1] x(i-k),
    given x(0), ..., x(k-1) in init: the vector (x(i+k-1), ..., x(i)) is
    multiplied by the k x k companion matrix once per step, so x(n) comes
    from its (n - k + 1)-th power."""
    k = len(coeffs)
    if n < k:
        return init[n] % m
    C = [list(coeffs)] + [[int(j == i) for j in range(k)] for i in range(k - 1)]
    P = mat_pow(C, n - k + 1, m)
    state = [[x] for x in reversed(init)]           # x(k-1), ..., x(0) as a column
    return mat_mul(P, state, m)[0][0]


def pow_mod_digits(a, digits, m):
    """a**N mod m where N is given by its decimal digits (a string), too long
    to convert: a**(10 q + d) = (a**q)**10 * a**d, digit by digit."""
    result = 1 % m
    for ch in digits:
        result = pow_mod(result, 10, m) * pow_mod(a, int(ch), m) % m
    return result


def mul_mod(a, b, m):
    """a * b mod m by doubling, the scheme of pow_mod with + in place of *:
    every intermediate value is below 2 m. In C++ this multiplies mod m
    without overflow when a * b would not fit in 64 bits, for m < 2**62."""
    result = 0
    a, b = a % m, b % m
    while b:
        if b & 1:
            result = (result + a) % m
        a = (a + a) % m
        b >>= 1
    return result
