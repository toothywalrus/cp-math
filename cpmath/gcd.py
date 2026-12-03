"""Lesson 1: gcd, lcm, extended Euclid, and ax + by = c.

Every function takes any Python ints (negative and zero included) unless its
docstring says otherwise. The results follow math.gcd and math.lcm: a gcd is
never negative, gcd(0, 0) == 0, and an lcm with a zero argument is 0.
"""


def gcd(a, b):
    """Greatest common divisor by Euclid's algorithm, iterative."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Least common multiple. Divides before it multiplies, so in a
    fixed-width language the intermediate value never exceeds the result."""
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd(a, b) * b)


def ext_gcd(a, b):
    """Return (g, x, y) with a*x + b*y == g == gcd(a, b) and g >= 0.

    Keeps two rows (r, x, y) with a*x + b*y == r and replaces the older one
    by older - q*newer, which is the remainder step of Euclid applied to the
    whole row.
    """
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    if old_r < 0:  # possible only when an input is negative
        old_r, old_x, old_y = -old_r, -old_x, -old_y
    return old_r, old_x, old_y


def ext_gcd_rows(a, b):
    """The rows ext_gcd goes through, for a, b >= 0: a list of
    (q, r, x, y) with a*x + b*y == r. The first two rows are (a, 1, 0) and
    (b, 0, 1) with q None; the last row has r == 0."""
    if a < 0 or b < 0:
        raise ValueError("ext_gcd_rows takes a, b >= 0")
    rows = [(None, a, 1, 0), (None, b, 0, 1)]
    while rows[-1][1]:
        _, r0, x0, y0 = rows[-2]
        _, r1, x1, y1 = rows[-1]
        q = r0 // r1
        rows.append((q, r0 - q * r1, x0 - q * x1, y0 - q * y1))
    return rows


def solve_linear(a, b, c):
    """All integer solutions of a*x + b*y == c, for (a, b) != (0, 0).

    Returns None when there are none. Otherwise (x0, y0, dx, dy): the
    solutions are exactly x = x0 + k*dx, y = y0 - k*dy for integer k, with
    dx = b // g and dy = a // g. When b != 0, x0 is the smallest solution
    x >= 0 (0 <= x0 < |dx|).
    """
    if a == 0 and b == 0:
        raise ValueError("a and b are both 0")
    g, x, y = ext_gcd(a, b)
    if c % g:
        return None
    k = c // g
    x0, y0 = x * k, y * k
    dx, dy = b // g, a // g
    if dx:
        # move k = t steps along the solutions so that x0 lands in [0, |dx|)
        t = (x0 - x0 % abs(dx)) // dx
        x0, y0 = x0 - t * dx, y0 + t * dy
    return x0, y0, dx, dy


def euclid_steps(a, b):
    """The division steps of Euclid's algorithm on |a|, |b|: a list of
    (a, b, q, r) with a == q*b + r and 0 <= r < b. If |a| < |b| the first
    step has q == 0 and only swaps the two."""
    a, b = abs(a), abs(b)
    steps = []
    while b:
        q, r = divmod(a, b)
        steps.append((a, b, q, r))
        a, b = b, r
    return steps


def fib(n):
    """F(n) with F(0) = 0, F(1) = F(2) = 1."""
    x, y = 0, 1
    for _ in range(n):
        x, y = y, x + y
    return x


def euclid_tiling(a, b):
    """Euclid as cutting squares off an a-by-b rectangle (a >= b >= 1).

    Returns a trace for the nt-euclid widget: the rectangle is a wide and b
    high, y grows downwards. Each division step a_i = q_i*b_i + r_i cuts
    q_i squares of side b_i off the long side of the rectangle that is left.
    A frame lists every square cut so far as [x, y, side, step] and the
    rectangle still left as [x, y, w, h] (None once nothing is left).
    """
    if not a >= b >= 1:
        raise ValueError("need a >= b >= 1")
    times = "×"
    squares = []
    rest = [0, 0, a, b]
    frames = [{
        "step": 0,
        "squares": [],
        "rest": list(rest),
        "caption": f"A {a} {times} {b} rectangle. The largest square that tiles it "
                   f"exactly has side gcd({a}, {b}).",
    }]
    for i, (big, small, q, r) in enumerate(euclid_steps(a, b), start=1):
        x, y, w, h = rest
        for _ in range(q):
            squares.append([x, y, small, i])
            if w >= h:
                x += small
            else:
                y += small
        if w >= h:
            rest = [x, y, w - q * small, h]
        else:
            rest = [x, y, w, h - q * small]
        word = "square" if q == 1 else "squares"
        eq = f"{big} = {q}·{small} + {r}"
        if r:
            left = f"a {rest[2]} {times} {rest[3]} rectangle is left."
        else:
            left = f"nothing is left, so gcd({a}, {b}) = {small}."
        frames.append({
            "step": i,
            "squares": [list(s) for s in squares],
            "rest": list(rest) if r else None,
            "caption": f"{eq}: {q} {word} of side {small}; {left}",
        })
    return {"a": a, "b": b, "frames": frames}
