// Lesson 22: the Moebius function in C++. mu up to 10^7 by the linear sieve,
// coprime pairs in an N x N grid, the same for N = 50000 with an int product,
// and the pairs of an array by their gcd.
//
//   c++ -std=c++20 -O2 demos/mobius.cpp -o /tmp/mob && /tmp/mob
//   c++ -std=c++20 -fsanitize=undefined demos/mobius.cpp -o /tmp/mob_ub && /tmp/mob_ub --overflow
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <random>
#include <vector>

typedef long long ll;

std::vector<signed char> mobius_sieve(int n) {
    std::vector<signed char> mu(n + 1, 0);
    std::vector<bool> composite(n + 1, false);
    std::vector<int> primes;
    mu[1] = 1;
    for (int i = 2; i <= n; i++) {
        if (!composite[i]) { primes.push_back(i); mu[i] = -1; }
        for (int p : primes) {
            if ((ll)i * p > n) break;
            composite[i * p] = true;
            if (i % p == 0) break;              // p^2 divides i * p: mu stays 0
            mu[i * p] = -mu[i];
        }
    }
    return mu;
}

ll coprime_pairs(ll n, const std::vector<signed char>& mu) {
    ll total = 0;
    for (ll d = 1; d <= n; d++) total += mu[d] * (n / d) * (n / d);
    return total;
}

int main(int argc, char** argv) {
    if (argc > 1 && !strcmp(argv[1], "--overflow")) {
        auto mu = mobius_sieve(50000);
        int n = 50000;
        ll total = 0;
        for (int d = 1; d <= n; d++) total += mu[d] * (n / d) * (n / d);    // int * int
        printf("N = 50000 with int products: %lld (should be %lld)\n", total, coprime_pairs(n, mu));
        return 0;
    }
    typedef std::chrono::steady_clock clock;
    auto secs = [](clock::time_point a) { return std::chrono::duration<double>(clock::now() - a).count(); };

    const int N = 10000000;
    auto t0 = clock::now();
    auto mu = mobius_sieve(N);
    printf("mu to 10^7: %.3f s\n", secs(t0));
    t0 = clock::now();
    ll c = coprime_pairs(N, mu);
    printf("coprime pairs for N = 10^7: %lld, %.3f s\n", c, secs(t0));

    // 10^6 values up to 10^6: count the multiples of d, then from the top
    // down take the pairs with a larger gcd out.
    const int V = 1000000;
    std::mt19937_64 rng(22);
    std::vector<int> count(V + 1, 0);
    for (int i = 0; i < 1000000; i++) count[1 + rng() % V]++;
    t0 = clock::now();
    std::vector<ll> F(V + 1, 0);
    ll by_mu = 0, all = 0;
    for (int d = V; d >= 1; d--) {
        ll k = 0;
        for (int m = d; m <= V; m += d) { k += count[m]; F[d] -= F[m]; }
        ll pairs = k * (k - 1) / 2;
        F[d] += pairs;
        by_mu += mu[d] * pairs;
        all += F[d];
    }
    printf("10^6 random values up to 10^6: %lld pairs, %lld coprime (with mu: %lld), %.3f s\n",
           all, F[1], by_mu, secs(t0));
}
