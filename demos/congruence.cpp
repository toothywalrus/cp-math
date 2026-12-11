// Lesson 15: solving a x == b (mod m) in C++ for a 60-bit m. Extended Euclid
// stays in range, but the last step, (b / g) times the inverse of a / g mod
// m / g, multiplies two numbers below m / g: in long long it overflows, with
// unsigned __int128 it is exact. Both are checked against the congruence.
//
//   c++ -std=c++20 -O2 demos/congruence.cpp -o /tmp/cong && /tmp/cong
//   c++ -std=c++20 -fsanitize=undefined demos/congruence.cpp -o /tmp/cong_ub && /tmp/cong_ub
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

// a*x == b (mod m) for 0 <= a, b < m: false if there is no solution, else
// x0 in [0, step) with step = m / gcd(a, m). The product is done in long long.
bool solve_ll(ll a, ll b, ll m, ll& x0, ll& step) {
    ll g, inv = ext_gcd_x(a, m, g);
    if (b % g) return false;
    step = m / g;
    inv %= step;
    if (inv < 0) inv += step;
    x0 = (b / g) % step * inv % step;          // two numbers below step: can overflow
    return true;
}

// The same with the product in 128 bits: exact for any m < 2^63.
bool solve_congruence(ll a, ll b, ll m, ll& x0, ll& step) {
    ll g, inv = ext_gcd_x(a, m, g);
    if (b % g) return false;
    step = m / g;
    inv %= step;
    if (inv < 0) inv += step;
    x0 = (ll)((u128)((b / g) % step) * (u128)inv % (u128)step);
    return true;
}

// a*x - b is a multiple of m, checked in 128 bits.
bool check(ll a, ll b, ll m, ll x) {
    return ((u128)a * (u128)x) % (u128)m == (u128)b % (u128)m;
}

int main() {
    const ll a = 600000000000000006LL, b = 999999999999999998LL, m = 1000000000000000000LL;
    ll x0, step;
    printf("%lld x == %lld (mod %lld)\n", a, b, m);
    solve_ll(a, b, m, x0, step);
    printf("  long long: x0 = %lld, step %lld, check %s\n", x0, step, check(a, b, m, x0) ? "ok" : "WRONG");
    solve_congruence(a, b, m, x0, step);
    printf("  __int128:  x0 = %lld, step %lld, check %s\n", x0, step, check(a, b, m, x0) ? "ok" : "WRONG");
    printf("12 x == 20 (mod 30): %s\n", solve_congruence(12, 20, 30, x0, step) ? "solvable" : "no solution");
    solve_congruence(12, 18, 30, x0, step);
    printf("12 x == 18 (mod 30): x0 = %lld, step %lld\n", x0, step);
}
