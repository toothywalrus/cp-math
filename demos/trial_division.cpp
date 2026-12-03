// Lesson 4: trial division in C++. Two things the Python version cannot
// show: the int overflow in `d * d <= n`, and how far trial division gets
// in a time limit. Build twice: with the sanitizer to see the overflow,
// and with -O2 for the timings.
//
//   clang++ -std=c++17 -fsanitize=undefined demos/trial_division.cpp -o /tmp/td && /tmp/td
//   clang++ -std=c++17 -O2 demos/trial_division.cpp -o /tmp/td && /tmp/td --time
#include <chrono>
#include <climits>
#include <cstdio>
#include <cstring>

// The common bug: for n near INT_MAX, d * d overflows before it exceeds n.
bool is_prime_overflowing(int n) {
    if (n < 2) return false;
    for (int d = 2; d * d <= n; d++)
        if (n % d == 0) return false;
    return true;
}

// Compare by division instead: d <= n / d never overflows.
bool is_prime(long long n) {
    if (n < 2) return false;
    if (n % 2 == 0) return n == 2;
    for (long long d = 3; d <= n / d; d += 2)
        if (n % d == 0) return false;
    return true;
}

long long largest_prime_below(long long m) {
    long long n = m - 1;
    while (!is_prime(n)) n--;
    return n;
}

int main(int argc, char **argv) {
    bool timing = argc > 1 && std::strcmp(argv[1], "--time") == 0;
    if (!timing) {
        int n = INT_MAX;   // 2147483647 = 2^31 - 1, a prime
        std::printf("is_prime(%lld) = %d\n", (long long)n, is_prime(n));
        std::printf("is_prime_overflowing(%d) = %d\n", n, is_prime_overflowing(n));
        return 0;
    }
    using clock = std::chrono::steady_clock;
    long long pow10 = 1000000000LL;   // 10^9
    for (int k = 9; k <= 18; k++, pow10 *= 10) {
        auto t0 = clock::now();
        long long p = largest_prime_below(pow10);
        double s = std::chrono::duration<double>(clock::now() - t0).count();
        std::printf("largest prime below 10^%d: %lld  (search %.3f s)\n", k, p, s);
    }
    long long p = largest_prime_below(1000000000LL), q = largest_prime_below(p);
    long long n = p * q;
    auto t0 = clock::now();
    bool r = is_prime(n);
    double s = std::chrono::duration<double>(clock::now() - t0).count();
    std::printf("%lld = %lld * %lld: is_prime = %d after %.3f s (found the factor %lld)\n",
                n, p, q, r, s, q);
    return 0;
}
