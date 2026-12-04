// Lesson 10: Legendre's formula in C++. Summing n / p^k with a running
// power q = p^k overflows when the next power passes LLONG_MAX; dividing n
// by p repeatedly never forms a power.
//
//   c++ -std=c++20 -O2 demos/legendre.cpp -o /tmp/leg && /tmp/leg
//   c++ -std=c++20 -fsanitize=undefined demos/legendre.cpp -o /tmp/leg_ub && timeout 10 /tmp/leg_ub --overflow
#include <climits>
#include <cstdio>
#include <cstring>

// The exponent of p in n!, with a running power: q *= p overflows when
// q <= n < q * p and q * p > LLONG_MAX.
long long legendre_powers(long long n, long long p) {
    long long e = 0;
    for (long long q = p; q <= n; q *= p) e += n / q;
    return e;
}

// The same by repeated division: n / p^(k+1) = (n / p^k) / p.
long long legendre_div(long long n, long long p) {
    long long e = 0;
    while (n) { n /= p; e += n; }
    return e;
}

int main(int argc, char** argv) {
    struct { long long n, p; } cases[] = {
        {1000000000000000000LL, 5}, {1000000000000000000LL, 2},
        {1000000000000000000LL, 999999937}, {LLONG_MAX, 2}};
    bool overflow = argc > 1 && std::strcmp(argv[1], "--overflow") == 0;
    for (auto [n, p] : cases) {
        bool risky = p == 999999937 || n == LLONG_MAX;
        if (risky != overflow) continue;
        std::printf("n = %lld, p = %lld: by division %lld\n", n, p, legendre_div(n, p));
        std::fflush(stdout);
        std::printf("  by powers %lld\n", legendre_powers(n, p));
    }
}
