// Lesson 11: arithmetic mod m in C++. Counting subarrays whose sum is
// divisible by k goes wrong when a negative running sum is used as a key,
// since C++'s % keeps the sign of the left operand; and residues mod
// 10^9 + 7 kept in int overflow in a product, or in a sum of three.
//
//   c++ -std=c++20 -O2 demos/modular.cpp -o /tmp/mod && /tmp/mod
//   c++ -std=c++20 -fsanitize=undefined demos/modular.cpp -o /tmp/mod_ub && /tmp/mod_ub --overflow
#include <cstdio>
#include <cstring>
#include <map>
#include <random>
#include <vector>

const int MOD = 1'000'000'007;

// Subarrays with sum divisible by k, keyed by C++'s remainder: a running
// sum of -1 gets the key -1, not k - 1, and is never matched with k - 1.
long long count_by_c_rem(const std::vector<long long>& a, long long k) {
    std::map<long long, long long> seen{{0, 1}};
    long long s = 0, count = 0;
    for (long long x : a) {
        s = (s + x) % k;
        count += seen[s]++;
    }
    return count;
}

// The same with the remainder moved into [0, k).
long long count_fixed(const std::vector<long long>& a, long long k) {
    std::map<long long, long long> seen{{0, 1}};
    long long s = 0, count = 0;
    for (long long x : a) {
        s = (s + x) % k;
        if (s < 0) s += k;
        count += seen[s]++;
    }
    return count;
}

long long count_brute(const std::vector<long long>& a, long long k) {
    long long count = 0;
    for (size_t l = 0; l < a.size(); l++) {
        long long s = 0;
        for (size_t r = l; r < a.size(); r++) {
            s += a[r];
            if (s % k == 0) count++;
        }
    }
    return count;
}

int main(int argc, char** argv) {
    if (argc > 1 && std::strcmp(argv[1], "--overflow") == 0) {
        volatile int a = MOD - 1, b = MOD - 2, c = MOD - 3;   // volatile: computed at run time
        std::printf("a = %d, b = %d, c = %d\n", (int)a, (int)b, (int)c);
        std::fflush(stdout);
        std::printf("(a + b) %% MOD in int: %d\n", (a + b) % MOD);
        std::fflush(stdout);
        std::printf("(a + b + c) %% MOD in int: %d\n", (a + b + c) % MOD);
        std::fflush(stdout);
        std::printf("((a + b) %% MOD + c) %% MOD in int: %d\n", ((a + b) % MOD + c) % MOD);
        std::fflush(stdout);
        std::printf("a * b %% MOD in int: %d\n", a * b % MOD);
        std::fflush(stdout);
        std::printf("(long long)a * b %% MOD: %lld\n", (long long)a * b % MOD);
        return 0;
    }

    std::vector<long long> a = {3, -8, 6, -1, 2, 4, -5};
    long long k = 4;
    std::printf("running sums %% %lld in C++:", k);
    long long s = 0;
    for (long long x : a) { s = (s + x) % k; std::printf(" %lld", s); }
    std::printf("\nsubarrays with sum divisible by %lld: by C++ remainder %lld, fixed %lld, brute force %lld\n",
                k, count_by_c_rem(a, k), count_fixed(a, k), count_brute(a, k));

    std::mt19937_64 rng(11);
    int trials = 10000, wrong_c = 0, wrong_fixed = 0;
    for (int t = 0; t < trials; t++) {
        std::vector<long long> v(1 + rng() % 30);
        for (auto& x : v) x = (long long)(rng() % 41) - 20;
        long long kk = 1 + rng() % 9, want = count_brute(v, kk);
        wrong_c += count_by_c_rem(v, kk) != want;
        wrong_fixed += count_fixed(v, kk) != want;
    }
    std::printf("%d random arrays of -20..20: by C++ remainder wrong on %d, fixed wrong on %d\n",
                trials, wrong_c, wrong_fixed);
}
