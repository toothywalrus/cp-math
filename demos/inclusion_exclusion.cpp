// Lesson 21: inclusion-exclusion in C++. Numbers up to 10^18 coprime to the
// product of the first 15 primes, over all 2^15 subsets; and numbers up to
// 10^18 divisible by at least one of several divisors, where an lcm computed
// before it is compared with N overflows long long.
//
//   c++ -std=c++20 -O2 demos/inclusion_exclusion.cpp -o /tmp/ie && /tmp/ie
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <random>
#include <vector>

typedef long long ll;

// Numbers in 1..N divisible by none of the primes, whose product fits in ll.
ll count_coprime(ll N, const std::vector<ll>& primes) {
    ll total = 0;
    for (int mask = 0; mask < 1 << primes.size(); mask++) {
        ll d = 1;
        for (size_t i = 0; i < primes.size(); i++)
            if (mask >> i & 1) d *= primes[i];
        total += __builtin_popcount(mask) % 2 ? -(N / d) : N / d;
    }
    return total;
}

// Numbers in 1..N divisible by at least one of ds. The lcm l / g * d passes
// N exactly when l / g > N / d, and that test cannot overflow.
ll count_any(ll N, const std::vector<ll>& ds, size_t start = 0, ll l = 1) {
    ll total = 0;
    for (size_t i = start; i < ds.size(); i++) {
        ll q = l / std::gcd(l, ds[i]);
        if (q > N / ds[i]) continue;
        total += N / (q * ds[i]) - count_any(N, ds, i + 1, q * ds[i]);
    }
    return total;
}

// The same with the product taken first. It is computed unsigned and cast
// back, which is what the overflowing signed product gives on this machine.
ll count_any_wrapped(ll N, const std::vector<ll>& ds, size_t start = 0, ll l = 1) {
    ll total = 0;
    for (size_t i = start; i < ds.size(); i++) {
        ll m = (ll)((uint64_t)(l / std::gcd(l, ds[i])) * (uint64_t)ds[i]);
        if (m > N || m <= 0) continue;
        total += N / m - count_any_wrapped(N, ds, i + 1, m);
    }
    return total;
}

int main() {
    const ll N = 1000000000000000000;
    std::vector<ll> primes = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47};
    ll product = 1;
    for (ll p : primes) product *= p;
    auto t0 = std::chrono::steady_clock::now();
    ll c = count_coprime(N, primes);
    printf("1..10^18 coprime to %lld (15 primes, %d subsets): %lld, %.4f s\n", product, 1 << 15, c,
           std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count());

    std::mt19937_64 rng(21);
    int wrong = 0;
    for (int trial = 1; trial <= 100000; trial++) {
        std::vector<ll> ds;
        for (int i = 0; i < 4; i++) ds.push_back(1000000 + (ll)(rng() % 1000000000));
        ll good = count_any(N, ds), bad = count_any_wrapped(N, ds);
        if (good != bad && wrong++ == 0)
            printf("divisible by one of %lld, %lld, %lld, %lld: %lld; with a wrapped lcm: %lld\n",
                   ds[0], ds[1], ds[2], ds[3], good, bad);
    }
    printf("wrong answers with the wrapped lcm: %d of 100000 random sets of four\n", wrong);
}
