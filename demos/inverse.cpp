// Lesson 13: modular inverses in C++. Extended Euclid returns a coefficient
// that may be negative; the linear-time table overflows if its product is
// done in int; and the three ways to get the inverses of 1..n, timed.
//
//   c++ -std=c++20 -O2 demos/inverse.cpp -o /tmp/inv && /tmp/inv && /tmp/inv --time
//   c++ -std=c++20 -fsanitize=undefined demos/inverse.cpp -o /tmp/inv_ub && /tmp/inv_ub --overflow
#include <chrono>
#include <cstdio>
#include <cstring>
#include <vector>

typedef long long ll;
const ll MOD = 1000000007;

// x with a*x + m*y == gcd(a, m), as lesson 1's ext_gcd; x may be negative.
ll ext_gcd_x(ll a, ll m, ll& g) {
    ll old_r = a, r = m, old_x = 1, x = 0;
    while (r) {
        ll q = old_r / r, t;
        t = old_r - q * r; old_r = r; r = t;
        t = old_x - q * x; old_x = x; x = t;
    }
    g = old_r;
    return old_x;
}

ll inverse_euclid(ll a, ll m) {        // assumes gcd(a, m) == 1 and 0 <= a < m
    ll g, x = ext_gcd_x(a, m, g);
    return x < 0 ? x + m : x;          // |x| < m, so one addition is enough
}

ll pow_mod(ll a, ll n, ll m) {
    ll r = 1 % m;
    a %= m;
    for (; n; n >>= 1, a = a * a % m)
        if (n & 1) r = r * a % m;
    return r;
}

double seconds_since(std::chrono::steady_clock::time_point t0) {
    return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
}

int main(int argc, char** argv) {
    bool timing = argc > 1 && std::strcmp(argv[1], "--time") == 0;
    bool overflow = argc > 1 && std::strcmp(argv[1], "--overflow") == 0;
    if (overflow) {
        // The table's product (MOD - MOD / i) * inv[MOD % i] in int:
        // both factors are below MOD, so it can reach about 10^18.
        int n = 5;
        std::vector<int> inv(n + 1);
        inv[1] = 1;
        for (int i = 2; i <= n; i++) {
            int mod = (int)MOD;
            inv[i] = (mod - mod / i) * inv[mod % i] % mod;
            std::printf("int table: inv[%d] = %d, i * inv[i] %% MOD = %lld\n",
                        i, inv[i], (ll)i * inv[i] % MOD);
            std::fflush(stdout);
        }
        return 0;
    }
    if (!timing) {
        ll g, x = ext_gcd_x(17, 60, g);
        std::printf("ext_gcd(17, 60): gcd %lld, x = %lld; x %% 60 = %lld in C++; inverse_euclid = %lld\n",
                    g, x, x % 60, inverse_euclid(17, 60));
        std::printf("inverse_euclid(2, MOD) = %lld, pow_mod(2, MOD - 2, MOD) = %lld\n",
                    inverse_euclid(2, MOD), pow_mod(2, MOD - 2, MOD));
        return 0;
    }
    const int N = 10000000;
    auto t0 = std::chrono::steady_clock::now();
    std::vector<ll> inv(N + 1);
    inv[1] = 1;
    for (int i = 2; i <= N; i++) inv[i] = (MOD - MOD / i) * inv[MOD % i] % MOD;
    std::printf("linear table, 1..10^7: %.3f s\n", seconds_since(t0));
    ll bad = 0;
    t0 = std::chrono::steady_clock::now();
    for (int i = 1; i <= N; i++) bad += pow_mod(i, MOD - 2, MOD) != inv[i];
    std::printf("Fermat for each i <= 10^7: %.3f s, %lld differ from the table\n", seconds_since(t0), bad);
    bad = 0;
    t0 = std::chrono::steady_clock::now();
    for (int i = 1; i <= N; i++) bad += inverse_euclid(i, MOD) != inv[i];
    std::printf("extended Euclid for each i <= 10^7: %.3f s, %lld differ from the table\n", seconds_since(t0), bad);
}
