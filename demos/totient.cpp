// Lesson 14: Euler's phi in C++. phi(n) for a 64-bit n by trial division,
// with the factor (1 - 1/p) applied as result * (p - 1) / p (overflows) and
// as result / p * (p - 1) (exact, never above n); and the phi sieve to 10^7
// in int, timed and checked against phi(n) at a few points.
//
//   c++ -std=c++20 -O2 demos/totient.cpp -o /tmp/tot && /tmp/tot
//   c++ -std=c++20 -fsanitize=undefined demos/totient.cpp -o /tmp/tot_ub && /tmp/tot_ub
#include <chrono>
#include <cstdio>
#include <vector>

typedef long long ll;

// phi(n), multiplying before dividing: result * (p - 1) can pass 2^63.
ll phi_mul_first(ll n) {
    ll result = n;
    for (ll p = 2; p * p <= n; p++) {
        if (n % p == 0) {
            while (n % p == 0) n /= p;
            result = result * (p - 1) / p;
        }
    }
    if (n > 1) result = result * (n - 1) / n;
    return result;
}

// phi(n), dividing first: p divides result exactly, and the value never grows.
ll phi(ll n) {
    ll result = n;
    for (ll p = 2; p * p <= n; p++) {
        if (n % p == 0) {
            while (n % p == 0) n /= p;
            result -= result / p;
        }
    }
    if (n > 1) result -= result / n;
    return result;
}

int main() {
    const ll n = 999999999999999999LL;          // 10^18 - 1
    printf("phi(%lld):\n", n);
    printf("  divide first:   %lld\n", phi(n));
    printf("  multiply first: %lld\n", phi_mul_first(n));

    const int N = 10000000;
    auto t0 = std::chrono::steady_clock::now();
    std::vector<int> ph(N + 1);
    for (int i = 0; i <= N; i++) ph[i] = i;
    for (int p = 2; p <= N; p++)
        if (ph[p] == p)
            for (int m = p; m <= N; m += p) ph[m] -= ph[m] / p;
    double s = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    long long sum = 0;
    for (int i = 1; i <= N; i++) sum += ph[i];
    int bad = 0;
    for (int m : {1, 2, 36, 9699690, 9999991, 10000000}) bad += ph[m] != phi(m);
    printf("phi sieve to 10^7: %.3f s, sum of phi(1..10^7) = %lld, %d differ from phi(n)\n", s, sum, bad);
}
