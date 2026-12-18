// Lesson 20: Lucas's theorem in C++. Tables of k! and 1/k! mod p = 1000003,
// then C(n, k) mod p for n up to 10^18, whose base-p numbers have at most
// three digits; and the largest prime whose residues can be multiplied in int.
//
//   c++ -std=c++20 -O2 demos/lucas.cpp -o /tmp/lucas && /tmp/lucas
#include <chrono>
#include <climits>
#include <cstdint>
#include <cstdio>
#include <vector>

typedef long long ll;

struct Lucas {
    int p;
    std::vector<int> fact, inv;                 // k! and 1/k! mod p, k < p

    explicit Lucas(int p) : p(p), fact(p, 1), inv(p, 1) {
        for (int k = 1; k < p; k++) fact[k] = (ll)fact[k - 1] * k % p;
        inv[p - 1] = p - 1;                     // (p-1)! = -1, its own inverse (Wilson)
        for (int k = p - 1; k > 0; k--) inv[k - 1] = (ll)inv[k] * k % p;
    }

    int C(ll n, ll k) const {                   // n, k up to the long long limit
        if (k < 0 || k > n) return 0;
        ll r = 1;
        for (; k; n /= p, k /= p) {
            int a = n % p, b = k % p;
            if (b > a) return 0;
            r = r * fact[a] % p * inv[b] % p * inv[a - b] % p;
        }
        return (int)r;
    }
};

static bool prime(ll n) {
    for (ll d = 2; d * d <= n; d++)
        if (n % d == 0) return false;
    return n > 1;
}

int main() {
    typedef std::chrono::steady_clock clock;
    auto secs = [](clock::time_point a) { return std::chrono::duration<double>(clock::now() - a).count(); };

    auto t0 = clock::now();
    Lucas L(1000003);
    printf("tables for p = %d: %.4f s, %.0f MB\n", L.p, secs(t0), 8.0 * L.p / 1e6);
    printf("C(10^18, 5 * 10^17) mod p = %d\n", L.C(1000000000000000000, 500000000000000000));

    // Pseudo-random n < 10^18 and k <= n (SplitMix64), summed as a check.
    uint64_t x = 20;
    auto next = [&] {
        uint64_t z = (x += 0x9e3779b97f4a7c15);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9;
        z = (z ^ (z >> 27)) * 0x94d049bb133111eb;
        return z ^ (z >> 31);
    };
    for (int queries : {100000, 10000000}) {
        x = 20;
        ll sum = 0, zero = 0;
        t0 = clock::now();
        for (int i = 0; i < queries; i++) {
            ll n = next() % 1000000000000000000ULL, k = next() % (n + 1);
            int c = L.C(n, k);
            sum += c;
            zero += c == 0;
        }
        printf("%d queries with n < 10^18: %.3f s; sum of results %lld, zeros %lld\n", queries, secs(t0), sum, zero);
    }

    ll p = 2, best = 2;
    for (; (p - 1) * (p - 1) <= INT_MAX; p++)
        if (prime(p)) best = p;
    while (!prime(p)) p++;
    printf("largest prime with (p-1)^2 in int: %lld, (p-1)^2 = %lld; the next prime %lld gives %lld\n",
           best, (best - 1) * (best - 1), p, (p - 1) * (p - 1));
}
