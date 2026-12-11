// Lesson 16: the Chinese remainder theorem in C++ with 64-bit moduli whose
// lcm still fits in long long. The classical formula sum a_i M_i y_i builds
// terms near M * m_i and overflows; merging one congruence at a time keeps
// every value below the lcm, except the product inside the lesson-15 step,
// which needs 128 bits once a modulus passes about 3 * 10^9.
//
//   c++ -std=c++20 -O2 demos/crt.cpp -o /tmp/crt && /tmp/crt
//   c++ -std=c++20 -fsanitize=undefined demos/crt.cpp -o /tmp/crt_ub && /tmp/crt_ub
#include <cstdio>

typedef long long ll;
typedef unsigned __int128 u128;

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

// Pairwise coprime moduli: x = sum a_i * M_i * (M_i^-1 mod m_i) mod M, in long long.
ll crt_formula(const ll* a, const ll* m, int k) {
    ll M = 1, x = 0, g;
    for (int i = 0; i < k; i++) M *= m[i];
    for (int i = 0; i < k; i++) {
        ll Mi = M / m[i];
        ll y = ext_gcd_x(Mi % m[i], m[i], g);
        if (y < 0) y += m[i];
        x = (x + a[i] * Mi % M * y) % M;      // the product with y reaches M * m_i
    }
    return x;
}

// Merge x == a (mod m) with x == b (mod n), 0 <= a < m, 0 <= b < n, lcm < 2^63.
// Returns false if there is no solution. wide = do the lesson-15 product in 128 bits.
bool crt_pair(ll& a, ll& m, ll b, ll n, bool wide) {
    ll g, inv = ext_gcd_x(m % n, n, g);      // m * inv == g (mod n)
    ll d = b - a;                             // m t == d (mod n)
    if (d % g) return false;
    ll step = n / g;
    inv %= step;
    if (inv < 0) inv += step;
    ll r = (d / g) % step;
    if (r < 0) r += step;
    ll t = wide ? (ll)((u128)r * (u128)inv % (u128)step) : r * inv % step;
    a += m * t;                               // a + m t < m * step = lcm: fits
    m *= step;
    return true;
}

int main() {
    const ll x = 123456789012345678LL;
    {
        ll m[3] = {999983, 999979, 999961}, a[3];
        for (int i = 0; i < 3; i++) a[i] = x % m[i];
        ll A = 0, M = 1;
        for (int i = 0; i < 3; i++) crt_pair(A, M, a[i], m[i], false);
        printf("moduli 999983, 999979, 999961 (product %lld):\n", M);
        printf("  merging, long long: x = %lld\n", A);
        printf("  formula, long long: x = %lld\n", crt_formula(a, m, 3));
    }
    {
        ll m[2] = {1000003, 999999999989LL}, a[2];
        for (int i = 0; i < 2; i++) a[i] = x % m[i];
        printf("moduli 1000003, 999999999989:\n");
        ll A = 0, M = 1;
        for (int i = 0; i < 2; i++) crt_pair(A, M, a[i], m[i], true);
        printf("  merging, 128-bit product: x = %lld (mod %lld)\n", A, M);
        A = 0, M = 1;
        for (int i = 0; i < 2; i++) crt_pair(A, M, a[i], m[i], false);
        printf("  merging, long long product: x = %lld (mod %lld)\n", A, M);
    }
    {
        ll A = 3, M = 4;
        bool ok = crt_pair(A, M, 4, 6, true);
        printf("x == 3 (mod 4), x == 4 (mod 6): %s\n", ok ? "solvable" : "no solution");
    }
}
