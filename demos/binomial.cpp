// Lesson 18: binomial coefficients in C++. Exact values outgrow 64 bits
// past row 66, and the usual multiplicative loop overflows earlier than the
// value does. Mod the prime 10^9 + 7, tables of k! and 1/k! up to 10^7 fit
// in int (every residue is below 2^30) as long as each product is taken in
// 64 bits; --overflow builds the factorials with an int product.
//
//   c++ -std=c++20 -O2 demos/binomial.cpp -o /tmp/binom && /tmp/binom
//   c++ -std=c++20 -fsanitize=undefined demos/binomial.cpp -o /tmp/binom_ub && /tmp/binom_ub --overflow
#include <chrono>
#include <climits>
#include <cstdio>
#include <cstring>
#include <vector>

typedef long long ll;
typedef unsigned long long ull;
typedef __int128 i128;
const int MOD = 1000000007;

ll pow_mod(ll a, ll n, ll m) {
    ll r = 1 % m;
    a %= m;
    for (; n; n >>= 1, a = a * a % m)
        if (n & 1) r = r * a % m;
    return r;
}

// C(n, k) exactly, in 128 bits: C(n, i + 1) = C(n, i) * (n - i) / (i + 1),
// and the division is exact because C(n, i) * (n - i) = C(n, i + 1) * (i + 1).
i128 comb128(int n, int k) {
    i128 r = 1;
    for (int i = 0; i < k; i++) r = r * (n - i) / (i + 1);
    return r;
}

// The same loop in long long; returns false if a product overflowed.
bool comb_ll(int n, int k, ll& r) {
    r = 1;
    for (int i = 0; i < k; i++) {
        ll t;
        if (__builtin_mul_overflow(r, (ll)(n - i), &t)) return false;
        r = t / (i + 1);
    }
    return true;
}

// k! and 1/k! mod MOD for k <= n < MOD, stored as int, products in 64 bits.
void factorial_tables(int n, std::vector<int>& fact, std::vector<int>& inv) {
    fact.assign(n + 1, 1);
    inv.assign(n + 1, 1);
    for (int k = 1; k <= n; k++) fact[k] = (ll)fact[k - 1] * k % MOD;
    inv[n] = pow_mod(fact[n], MOD - 2, MOD);
    for (int k = n; k > 0; k--) inv[k - 1] = (ll)inv[k] * k % MOD;
}

int main(int argc, char** argv) {
    if (argc > 1 && !strcmp(argv[1], "--overflow")) {
        std::vector<int> fact(21, 1);
        for (int k = 1; k <= 20; k++) fact[k] = fact[k - 1] * k % MOD;   // int * int
        printf("13! mod p with an int product: %d (should be %lld)\n", fact[13], 6227020800LL % MOD);
        return 0;
    }
    int big = 0;
    for (int n = 1; n < 80; n++)
        if (comb128(n, n / 2) <= (i128)LLONG_MAX) big = n;
    printf("largest n with every C(n, k) in long long: %d; C(%d, %d) = %llu, C(%d, %d) = %llu\n",
           big, big, big / 2, (ull)comb128(big, big / 2), big + 1, (big + 1) / 2,
           (ull)comb128(big + 1, (big + 1) / 2));
    for (int n = 1; n <= big; n++) {
        ll r;
        if (!comb_ll(n, n / 2, r)) {
            printf("r = r * (n - i) / (i + 1) in long long first overflows at C(%d, %d) = %lld\n",
                   n, n / 2, (ll)comb128(n, n / 2));
            break;
        }
    }
    std::vector<int> fact, inv;
    for (int n : {1000000, 10000000}) {
        auto t0 = std::chrono::steady_clock::now();
        factorial_tables(n, fact, inv);
        auto t1 = std::chrono::steady_clock::now();
        int bad = 0;
        for (int k = 0; k <= n; k++) bad += (ll)fact[k] * inv[k] % MOD != 1;
        ll c = (ll)fact[n] * inv[n / 2] % MOD * inv[n - n / 2] % MOD;
        printf("tables to %d: %.3f s, %.0f MB, %d with k! * (1/k!) != 1; C(%d, %d) mod p = %lld\n",
               n, std::chrono::duration<double>(t1 - t0).count(),
               2.0 * (n + 1) * sizeof(int) / 1e6, bad, n, n / 2, c);
    }
}
