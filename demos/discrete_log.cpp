// Lesson 17: the smallest x with g^x == b (mod p) for p = 10^9 + 7, by
// trying x = 0, 1, 2, ... and by baby-step giant-step with a hash map.
// Every product is of two numbers below p < 2^30, so it fits in long long.
//
//   c++ -std=c++20 -O2 demos/discrete_log.cpp -o /tmp/dlog && /tmp/dlog
#include <chrono>
#include <cstdio>
#include <unordered_map>

typedef long long ll;

ll pow_mod(ll a, ll n, ll m) {
    ll r = 1 % m;
    a %= m;
    for (; n; n >>= 1, a = a * a % m)
        if (n & 1) r = r * a % m;
    return r;
}

// Try every exponent in order: as many multiplications as the answer.
ll log_brute(ll a, ll b, ll m) {
    ll v = 1 % m;
    for (ll x = 0; x < m; x++) {
        if (v == b) return x;
        v = v * a % m;
    }
    return -1;
}

// Baby-step giant-step for a prime m (so a^(-n) = a^(n (m - 2))): the
// smallest x = i n + j with a^j == b a^(-n i), or -1.
ll log_bsgs(ll a, ll b, ll m) {
    ll n = 1;
    while (n * n < m) n++;
    std::unordered_map<ll, ll> baby;
    baby.reserve(2 * n);
    ll x = 1 % m;
    for (ll j = 0; j < n; j++) {
        baby.emplace(x, j);                  // keeps the first j for a value
        x = x * a % m;
    }
    ll giant = pow_mod(pow_mod(a, n, m), m - 2, m);
    ll y = b % m;
    for (ll i = 0; i < n; i++) {
        auto it = baby.find(y);
        if (it != baby.end()) return i * n + it->second;
        y = y * giant % m;
    }
    return -1;
}

int main() {
    // 3 has order 3 mod 13, below n = 4: the baby steps are 1, 3, 9, 1, and
    // the table must keep j = 0 for the value 1 for the answer to be 0.
    printf("3^x == 1 (mod 13): bsgs x = %lld\n", log_bsgs(3, 1, 13));
    const ll p = 1000000007, g = 5;
    const ll bs[2] = {123456789, 2};
    for (ll b : bs) {
        ll x1 = -1;
        double s1 = 1e9;                     // best of three
        for (int r = 0; r < 3; r++) {
            auto t0 = std::chrono::steady_clock::now();
            x1 = log_bsgs(g, b, p);
            auto t1 = std::chrono::steady_clock::now();
            double s = std::chrono::duration<double>(t1 - t0).count();
            if (s < s1) s1 = s;
        }
        auto t1 = std::chrono::steady_clock::now();
        ll x2 = log_brute(g, b, p);           // one run
        auto t2 = std::chrono::steady_clock::now();
        double s2 = std::chrono::duration<double>(t2 - t1).count();
        printf("5^x == %lld (mod 10^9 + 7): bsgs x = %lld in %.4f s, brute force x = %lld in %.2f s; check %lld\n",
               b, x1, s1, x2, s2, pow_mod(g, x1, p));
    }
}
