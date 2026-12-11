// Lesson 19: Pascal's triangle mod a composite modulus, and Catalan numbers
// in long long. The triangle needs only additions, so it works mod 10^9
// (where 2! and 5! have no inverse); a table of all rows to 5000 has 12.5
// million entries. Exact Catalan numbers by the recurrence fit in long long
// up to C_35; through the binomial formula with the multiplicative loop,
// the products overflow from C_31.
//
//   c++ -std=c++20 -O2 demos/pascal.cpp -o /tmp/pascal && /tmp/pascal
#include <chrono>
#include <climits>
#include <cstdio>
#include <vector>

typedef long long ll;

int main() {
    const int N = 5000, M = 1000000000;
    auto t0 = std::chrono::steady_clock::now();
    std::vector<std::vector<int>> row(N + 1);
    for (int n = 0; n <= N; n++) {
        row[n].assign(n + 1, 1);
        for (int k = 1; k < n; k++) {
            int s = row[n - 1][k - 1] + row[n - 1][k];    // both below 10^9: the sum fits in int
            row[n][k] = s >= M ? s - M : s;
        }
    }
    auto t1 = std::chrono::steady_clock::now();
    ll entries = (ll)(N + 1) * (N + 2) / 2;
    printf("rows 0..%d mod 10^9: %lld entries, %.0f MB as int, %.3f s; C(%d, %d) mod 10^9 = %d\n",
           N, entries, entries * 4.0 / 1e6, std::chrono::duration<double>(t1 - t0).count(),
           N, N / 2, row[N][N / 2]);

    // Catalan numbers: C_0 = 1, C_{n+1} = sum C_j C_{n-j}; stop when a value
    // would pass LLONG_MAX. Each product is at most the sum, so it fits too.
    std::vector<ll> c = {1};
    for (int n = 0;; n++) {
        ll s = 0, t;
        bool over = false;
        for (int j = 0; j <= n && !over; j++)
            over = __builtin_mul_overflow(c[j], c[n - j], &t) || __builtin_add_overflow(s, t, &s);
        if (over) {
            printf("recurrence: largest Catalan number in long long is C_%d = %lld\n", n, c[n]);
            break;
        }
        c.push_back(s);
    }
    // C(2n, n) / (n + 1) with r = r * (2n - i) / (i + 1): first overflow.
    for (int n = 1; n <= 35; n++) {
        ll r = 1, t;
        bool over = false;
        for (int i = 0; i < n && !over; i++) {
            over = __builtin_mul_overflow(r, (ll)(2 * n - i), &t);
            r = t / (i + 1);
        }
        if (over) {
            printf("formula C(2n, n) / (n + 1): the loop overflows first at n = %d, though C_%d = %lld fits\n",
                   n, n, c[n]);
            break;
        }
    }
}
