// Lesson 8: the segmented sieve in C++. Counts the primes up to 10^9 with
// one vector<char> of 10^9 + 1 entries and with windows of several sizes,
// timing each; counts the primes in a window above 10^12; and, with
// --overflow, runs an int version on a window that ends at INT_MAX.
//
//   c++ -std=c++20 -O2 demos/segmented.cpp -o /tmp/seg && /tmp/seg
//   c++ -std=c++20 -fsanitize=undefined demos/segmented.cpp -o /tmp/seg_ub && /tmp/seg_ub --overflow
#include <algorithm>
#include <chrono>
#include <climits>
#include <cstdio>
#include <cstring>
#include <vector>

// floor(sqrt(n)) for 0 <= n <= 10^18, in integers.
long long isqrt(long long n) {
    long long r = 0;
    for (long long step = 1LL << 30; step > 0; step >>= 1)
        if ((r + step) <= n / (r + step)) r += step;
    return r;
}

// The primes up to n, from a plain sieve of n + 1 bytes.
std::vector<int> primes_up_to(int n) {
    std::vector<char> is_prime(n + 1, 1);
    std::vector<int> primes;
    for (int i = 2; i <= n; i++)
        if (is_prime[i]) {
            primes.push_back(i);
            for (long long j = (long long)i * i; j <= n; j += i) is_prime[j] = 0;
        }
    return primes;
}

// pi(n) with one table of n + 1 bytes (lesson 5).
long long count_plain(long long n) {
    std::vector<char> is_prime(n + 1, 1);
    long long count = 0;
    for (long long i = 2; i <= n; i++)
        if (is_prime[i]) {
            count++;
            if (i <= n / i)
                for (long long j = i * i; j <= n; j += i) is_prime[j] = 0;
        }
    return count;
}

// is_prime for lo..hi into flags[0 .. hi - lo], with the base primes up to
// at least sqrt(hi).
void sieve_window(long long lo, long long hi, const std::vector<int>& base,
                  std::vector<char>& flags) {
    std::fill(flags.begin(), flags.begin() + (hi - lo + 1), 1);
    for (long long p : base) {
        if (p * p > hi) break;
        long long start = std::max(p * p, (lo + p - 1) / p * p);
        for (long long j = start; j <= hi; j += p) flags[j - lo] = 0;
    }
    for (long long m = lo; m < 2 && m <= hi; m++) flags[m - lo] = 0;
}

// pi(n) by windows of `block` numbers: memory for one window and the
// primes up to sqrt(n).
long long count_segmented(long long n, long long block, size_t* bytes) {
    std::vector<int> base = primes_up_to((int)isqrt(n));
    std::vector<char> flags(block);
    *bytes = flags.size() + base.capacity() * sizeof(int);
    long long count = 0;
    for (long long lo = 0; lo <= n; lo += block) {
        long long hi = std::min(lo + block - 1, n);
        sieve_window(lo, hi, base, flags);
        for (long long m = lo; m <= hi; m++) count += flags[m - lo];
    }
    return count;
}

// The same window in int. Safe while hi + sqrt(hi) fits in an int; a
// window that ends near INT_MAX makes j += p step past it and overflow.
int count_window_int(int lo, int hi) {
    std::vector<int> base = primes_up_to((int)isqrt(hi));
    std::vector<char> flags(hi - lo + 1, 1);
    for (int p : base) {
        int start = std::max(p * p, (lo + p - 1) / p * p);
        for (int j = start; j <= hi; j += p) flags[j - lo] = 0;
    }
    int count = 0;
    for (char f : flags) count += f;
    return count;
}

int main(int argc, char** argv) {
    if (argc > 1 && std::strcmp(argv[1], "--overflow") == 0) {
        int lo = INT_MAX - 100, hi = INT_MAX;
        std::printf("count_window_int(%d, %d) = %d\n", lo, hi, count_window_int(lo, hi));
        return 0;
    }
    using clock = std::chrono::steady_clock;
    const long long N = 1000000000;   // 10^9
    auto t0 = clock::now();
    long long c = count_plain(N);
    double s = std::chrono::duration<double>(clock::now() - t0).count();
    std::printf("plain      pi(10^9) = %lld  %.2f s  %lld bytes\n", c, s, N + 1);
    for (long long block : {1LL << 12, 1LL << 15, 1LL << 18, 1LL << 21, 1LL << 24}) {
        size_t bytes;
        t0 = clock::now();
        c = count_segmented(N, block, &bytes);
        s = std::chrono::duration<double>(clock::now() - t0).count();
        std::printf("block 2^%-2d pi(10^9) = %lld  %.2f s  %zu bytes\n",
                    __builtin_ctzll(block), c, s, bytes);
    }
    long long lo = 1000000000000LL, hi = lo + 1000000;
    std::vector<int> base = primes_up_to((int)isqrt(hi));
    std::vector<char> flags(hi - lo + 1);
    sieve_window(lo, hi, base, flags);
    long long w = 0;
    for (char f : flags) w += f;
    std::printf("primes in [10^12, 10^12 + 10^6]: %lld\n", w);
    std::printf("count_window_int(10^9 - 100, 10^9) = %d\n", count_window_int(999999900, 1000000000));
}
