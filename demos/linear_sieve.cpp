// Lesson 6: the linear sieve against the sieve of Eratosthenes in C++: time
// and memory, and a check that i * p stays inside int for n up to 10^8.
//
//   c++ -std=c++20 -O2 demos/linear_sieve.cpp -o /tmp/ls && /tmp/ls
//   c++ -std=c++20 -O2 -fsanitize=undefined demos/linear_sieve.cpp -o /tmp/ls_ub && /tmp/ls_ub
#include <chrono>
#include <cstdio>
#include <memory>
#include <vector>

static long long allocated = 0;
template <class T> struct Counting {
    using value_type = T;
    Counting() = default;
    template <class U> Counting(const Counting<U> &) {}
    T *allocate(std::size_t k) { allocated += k * sizeof(T); return std::allocator<T>().allocate(k); }
    void deallocate(T *p, std::size_t k) { std::allocator<T>().deallocate(p, k); }
    template <class U> bool operator==(const Counting<U> &) const { return true; }
};
template <class T> using vec = std::vector<T, Counting<T>>;

// Eratosthenes on bytes, as in lesson 5.
int eratosthenes(int n, vec<char> &is_prime) {
    is_prime.assign(n + 1, 1);
    is_prime[0] = is_prime[1] = 0;
    for (int i = 2; i <= n / i; i++)
        if (is_prime[i])
            for (int j = i * i; j <= n; j += i) is_prime[j] = 0;
    int count = 0;
    for (int i = 0; i <= n; i++) count += is_prime[i];
    return count;
}

// The linear sieve: lp[m] = smallest prime factor of m. The test p <= lp[i]
// comes first, so i * p is only computed for p <= lp[i]; the largest such
// product is recorded to check that it fits in an int.
long long largest_product = 0, lp_bytes = 0;
int linear(int n, vec<int> &lp, vec<int> &primes) {
    lp.assign(n + 1, 0);
    lp_bytes = allocated;
    primes.clear();
    for (int i = 2; i <= n; i++) {
        if (lp[i] == 0) { lp[i] = i; primes.push_back(i); }
        for (int p : primes) {
            if (p > lp[i]) break;
            if ((long long)i * p > largest_product) largest_product = (long long)i * p;
            if (i * p > n) break;
            lp[i * p] = p;
        }
    }
    return (int)primes.size();
}

int main() {
    using clock = std::chrono::steady_clock;
    for (int n : {10000000, 100000000}) {
        const char *name = n == 10000000 ? "10^7" : "10^8";
        vec<char> is_prime;
        allocated = 0;
        auto t0 = clock::now();
        int a = eratosthenes(n, is_prime);
        double s = std::chrono::duration<double>(clock::now() - t0).count();
        std::printf("n = %s  eratosthenes (vector<char>): pi = %d  %.2f s  %lld bytes\n",
                    name, a, s, allocated);
        vec<int> lp, primes;
        allocated = 0;
        largest_product = 0;
        t0 = clock::now();
        int b = linear(n, lp, primes);
        s = std::chrono::duration<double>(clock::now() - t0).count();
        std::printf("n = %s  linear (vector<int> lp):    pi = %d  %.2f s  %lld bytes for lp"
                    " (+ %lld allocated as primes grew)\n", name, b, s, lp_bytes, allocated - lp_bytes);
        bool same = a == b;
        for (int m = 2; m <= n; m++) same = same && ((lp[m] == m) == (bool)is_prime[m]);
        std::printf("n = %s  same primes: %s; largest i * p computed: %lld (2n = %lld)\n",
                    name, same ? "yes" : "NO", largest_product, 2LL * n);
    }
    return 0;
}
