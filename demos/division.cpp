// Lesson 2: integer division in C++, next to the Python the lesson shows.
// Build and run with the undefined-behaviour sanitizer, so that the one
// overflow at the end is reported instead of silently doing something:
//
//   clang++ -std=c++17 -fsanitize=undefined demos/division.cpp -o /tmp/division && /tmp/division
#include <cfloat>
#include <climits>
#include <cmath>
#include <cstdio>

// Floor and ceiling of a / b for any signs (b != 0). C++'s / truncates
// toward zero, which is the floor when the true quotient is >= 0 or exact,
// and one more than the floor when it is negative and not exact.
long long floor_div(long long a, long long b) {
    long long q = a / b;
    if (a % b != 0 && ((a < 0) != (b < 0))) q--;
    return q;
}
long long ceil_div(long long a, long long b) {
    long long q = a / b;
    if (a % b != 0 && ((a < 0) == (b < 0))) q++;
    return q;
}
// The remainder Python's % gives: 0 <= r < b for b > 0.
long long floor_mod(long long a, long long b) {
    long long r = a % b;
    if (r != 0 && ((r < 0) != (b < 0))) r += b;
    return r;
}

// floor(sqrt(n)) for 0 <= n <= LLONG_MAX: a floating-point guess, then
// corrected. The comparisons divide instead of squaring, so (r + 1)^2
// never has to fit in a long long.
long long isqrt(long long n) {
    long long r = (long long)std::sqrt((double)n);
    while (r > 0 && r > n / r) r--;              // r*r > n
    while (r + 1 <= n / (r + 1)) r++;            // (r+1)*(r+1) <= n
    return r;
}

int main() {
    std::printf("C++ / and %% on every sign:\n");
    int pairs[4][2] = {{7, 3}, {-7, 3}, {7, -3}, {-7, -3}};
    for (auto &p : pairs)
        std::printf("  %2d / %2d = %2d   %2d %% %2d = %2d\n", p[0], p[1], p[0] / p[1], p[0], p[1], p[0] % p[1]);

    // Check the helpers against a search on every small pair.
    long long bad = 0, checked = 0;
    for (long long a = -60; a <= 60; a++)
        for (long long b = -60; b <= 60; b++) {
            if (b == 0) continue;
            long long fl = -1000;   // largest q with q <= a/b
            for (long long q = -100; q <= 100; q++)
                if (b > 0 ? q * b <= a : q * b >= a) fl = q;
            long long ce = (fl * b == a) ? fl : fl + 1;
            checked++;
            if (floor_div(a, b) != fl || ceil_div(a, b) != ce || floor_mod(a, b) != a - fl * b) bad++;
        }
    std::printf("floor_div, ceil_div, floor_mod: %lld pairs checked, %lld wrong\n", checked, bad);
    std::printf("floor_div(-7, 3) = %lld, ceil_div(-7, 3) = %lld, floor_mod(-7, 3) = %lld\n",
                floor_div(-7, 3), ceil_div(-7, 3), floor_mod(-7, 3));
    std::printf("(a + b - 1) / b with a = -7, b = 3: %d (the ceiling is -2)\n", (-7 + 3 - 1) / 3);

    long long lo = -9, hi = 13, k = 4;
    std::printf("multiples of 4 in [-9, 13]: hi / k - (lo - 1) / k = %lld, with floor_div: %lld\n",
                hi / k - (lo - 1) / k, floor_div(hi, k) - floor_div(lo - 1, k));

    std::printf("sizeof(double) = %zu, sizeof(long double) = %zu, LDBL_MANT_DIG = %d\n",
                sizeof(double), sizeof(long double), LDBL_MANT_DIG);
    long long ns[3] = {999999999999999999LL, 4503599761588224LL, LLONG_MAX};
    for (long long n : ns)
        std::printf("n = %lld: (long long)sqrt(n) = %lld, (long long)sqrtl(n) = %lld, isqrt(n) = %lld\n",
                    n, (long long)std::sqrt((double)n), (long long)sqrtl((long double)n), isqrt(n));

    // isqrt around many squares: every k up to 2*10^6, every 9973rd k after
    // that, and the last 1000 k up to the largest square in a long long.
    long long isq_checked = 0, isq_bad = 0;
    auto check = [&](long long kk) {
        for (int d = -1; d <= 1; d++) {
            __int128 n128 = (__int128)kk * kk + d;
            if (n128 < 0 || n128 > LLONG_MAX) continue;
            long long n = (long long)n128, r = isqrt(n);
            isq_checked++;
            if (!((__int128)r * r <= n && (__int128)(r + 1) * (r + 1) > n)) isq_bad++;
        }
    };
    for (long long kk = 0; kk <= 2000000; kk++) check(kk);
    for (long long kk = 2000001; kk < 3036999500LL; kk += 9973) check(kk);
    for (long long kk = 3036999500LL; kk <= 3037000500LL; kk++) check(kk);
    std::printf("isqrt: %lld values checked, %lld wrong\n", isq_checked, isq_bad);

    volatile int x = INT_MIN, y = -1;   // volatile: computed at run time
    int z = x / y;                      // INT_MIN / -1 does not fit: undefined
    std::printf("INT_MIN / -1 = %d\n", z);
    return 0;
}
