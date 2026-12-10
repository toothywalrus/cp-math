// Lesson 12: square-and-multiply in C++. With a modulus above about 3.04e9,
// base * base no longer fits in a long long; unsigned __int128 (GCC and
// Clang) or multiplying by doubling keeps every product in range.
//
//   c++ -std=c++20 -O2 demos/power.cpp -o /tmp/pw && /tmp/pw && /tmp/pw --time
//   c++ -std=c++20 -fsanitize=undefined demos/power.cpp -o /tmp/pw_ub && /tmp/pw_ub
#include <chrono>
#include <cstdio>
#include <cstring>

typedef long long ll;
typedef unsigned long long ull;

// a^n mod m in long long: correct while (m - 1)^2 fits, m <= 3037000500.
ll pow_ll(ll a, ll n, ll m) {
    ll result = 1 % m, base = a % m;
    while (n) {
        if (n & 1) result = result * base % m;
        base = base * base % m;
        n >>= 1;
    }
    return result;
}

// The same with each product in 128 bits: any m < 2^64.
ull pow_128(ull a, ull n, ull m) {
    ull result = 1 % m, base = a % m;
    while (n) {
        if (n & 1) result = (unsigned __int128)result * base % m;
        base = (unsigned __int128)base * base % m;
        n >>= 1;
    }
    return result;
}

// a * b mod m by doubling: every value stays below 2m, so m < 2^62 is safe.
ll mul_mod(ll a, ll b, ll m) {
    ll result = 0;
    a %= m;
    while (b) {
        if (b & 1) result = (result + a) % m;
        a = (a + a) % m;
        b >>= 1;
    }
    return result;
}

ll pow_doubling(ll a, ll n, ll m) {
    ll result = 1 % m, base = a % m;
    while (n) {
        if (n & 1) result = mul_mod(result, base, m);
        base = mul_mod(base, base, m);
        n >>= 1;
    }
    return result;
}

double seconds_since(std::chrono::steady_clock::time_point t0) {
    return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
}

int main(int argc, char** argv) {
    bool timing = argc > 1 && std::strcmp(argv[1], "--time") == 0;
    if (!timing) {
        struct { ll a, n, m; } cases[] = {
            {3, 1000000000000000000LL, 1000000007LL},
            {3, 1000000000000000000LL, 1000000000000000009LL}};
        for (auto [a, n, m] : cases) {
            std::printf("3^(10^18) mod %lld:\n", m);
            std::printf("  __int128 %llu, doubling %lld\n", pow_128(a, n, m), pow_doubling(a, n, m));
            std::fflush(stdout);
            std::printf("  long long %lld\n", pow_ll(a, n, m));
            std::fflush(stdout);
        }
        return 0;
    }
    const ll MOD = 1000000007;
    volatile ll seed = 3;                       // volatile: not folded at compile time
    ll a = seed, r = 1;
    auto t0 = std::chrono::steady_clock::now();
    for (ll i = 0; i < 1000000000LL; i++) r = r * a % MOD;
    double s = seconds_since(t0);
    std::printf("naive loop, 10^9 multiplications: %.2f s (result %lld); 10^18 would take %.0f years\n",
                s, r, s * 1e9 / 3.156e7);
    ll sum = 0;
    t0 = std::chrono::steady_clock::now();
    for (ll i = 0; i < 1000000; i++) sum += pow_ll(a + i, 1000000000000000000LL, MOD);
    std::printf("pow_ll(x, 10^18, MOD) for 10^6 values of x: %.3f s (checksum %lld)\n", seconds_since(t0), sum % MOD);
    const ll BIG = 1000000000000000009LL;
    ull usum = 0;
    t0 = std::chrono::steady_clock::now();
    for (ll i = 0; i < 1000000; i++) usum += pow_128(a + i, 1000000000000000000ULL, BIG);
    std::printf("pow_128 with m = 10^18 + 9, 10^6 calls: %.3f s (checksum %llu)\n", seconds_since(t0), usum % BIG);
    sum = 0;
    t0 = std::chrono::steady_clock::now();
    for (ll i = 0; i < 100000; i++) sum = (sum + pow_doubling(a + i, 1000000000000000000LL, BIG)) % BIG;
    std::printf("pow_doubling with m = 10^18 + 9, 10^5 calls: %.3f s (checksum %lld)\n", seconds_since(t0), sum);
}
