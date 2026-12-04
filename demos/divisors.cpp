// Lesson 9: divisors in C++. sigma(n) from the factorization in int and in
// long long; d(m) and sigma(m) for every m up to 10^7 by the harmonic
// sieve; and the divisors of every m up to 10^6 stored two ways.
//
//   c++ -std=c++20 -O2 demos/divisors.cpp -o /tmp/div && /tmp/div
//   c++ -std=c++20 -fsanitize=undefined demos/divisors.cpp -o /tmp/div_ub && /tmp/div_ub --overflow
#include <chrono>
#include <cstdio>
#include <cstring>
#include <utility>
#include <vector>

// The factorization of n by trial division (lesson 4).
std::vector<std::pair<long long, int>> factorize(long long n) {
    std::vector<std::pair<long long, int>> f;
    for (long long d = 2; d <= n / d; d++)
        if (n % d == 0) {
            int e = 0;
            while (n % d == 0) { n /= d; e++; }
            f.push_back({d, e});
        }
    if (n > 1) f.push_back({n, 1});
    return f;
}

// sigma(n) = product of 1 + p + ... + p^e, in int: overflows once the
// result passes 2^31 - 1, which happens for some n below 10^9.
int sum_divisors_int(int n) {
    int total = 1;
    for (auto [p, e] : factorize(n)) {
        int term = 1, pk = 1;
        for (int i = 0; i < e; i++) { pk *= p; term += pk; }
        total *= term;
    }
    return total;
}

long long sum_divisors_ll(long long n) {
    long long total = 1;
    for (auto [p, e] : factorize(n)) {
        long long term = 1, pk = 1;
        for (int i = 0; i < e; i++) { pk *= p; term += pk; }
        total *= term;
    }
    return total;
}

double since(std::chrono::steady_clock::time_point t0) {
    return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
}

int main(int argc, char** argv) {
    const int X = 735134400;   // the n <= 10^9 with the most divisors
    if (argc > 1 && std::strcmp(argv[1], "--overflow") == 0) {
        std::printf("sum_divisors_int(%d) = %d\n", X, sum_divisors_int(X));
        return 0;
    }
    std::printf("sum_divisors_ll(%d) = %lld\n", X, sum_divisors_ll(X));

    using clock = std::chrono::steady_clock;
    const int N = 10000000;   // 10^7
    auto t0 = clock::now();
    std::vector<int> d(N + 1, 0), s(N + 1, 0);
    long long steps = 0;
    for (int i = 1; i <= N; i++)
        for (int m = i; m <= N; m += i) { d[m]++; s[m] += i; steps++; }
    double t = since(t0);
    int most = 0, most_m = 0, top = 0, top_m = 0;
    for (int m = 1; m <= N; m++) {
        if (d[m] > most) { most = d[m]; most_m = m; }
        if (s[m] > top) { top = s[m]; top_m = m; }
    }
    std::printf("harmonic sieve of d and sigma to 10^7: %.2f s, %lld steps\n", t, steps);
    std::printf("most divisors: d(%d) = %d; largest sigma: sigma(%d) = %d (int max %d)\n",
                most_m, most, top_m, top, 2147483647);

    // The divisors of every m <= 10^6: a vector per m, or one array with
    // offsets (counted first, then filled).
    const int M = 1000000;
    t0 = clock::now();
    std::vector<std::vector<int>> lists(M + 1);
    for (int i = 1; i <= M; i++)
        for (int m = i; m <= M; m += i) lists[m].push_back(i);
    double t1 = since(t0);
    size_t bytes1 = lists.capacity() * sizeof(std::vector<int>);
    for (auto& v : lists) bytes1 += v.capacity() * sizeof(int);

    t0 = clock::now();
    std::vector<int> start(M + 2, 0);
    for (int i = 1; i <= M; i++)
        for (int m = i; m <= M; m += i) start[m + 1]++;
    for (int m = 1; m <= M + 1; m++) start[m] += start[m - 1];
    std::vector<int> flat(start[M + 1]), next(start.begin(), start.end() - 1);
    for (int i = 1; i <= M; i++)
        for (int m = i; m <= M; m += i) flat[next[m]++] = i;
    double t2 = since(t0);
    size_t bytes2 = (start.size() + flat.size()) * sizeof(int);
    bool same = true;
    for (int m = 1; m <= M && same; m++)
        same = std::vector<int>(flat.begin() + start[m], flat.begin() + start[m + 1]) == lists[m];
    std::printf("divisors of every m <= 10^6: %d in all\n", start[M + 1]);
    std::printf("  vector<vector<int>>: %.2f s, %zu bytes\n", t1, bytes1);
    std::printf("  offsets + one array: %.2f s, %zu bytes; same lists: %s\n",
                t2, bytes2, same ? "yes" : "no");
}
