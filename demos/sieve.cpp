// Lesson 5: the sieve of Eratosthenes in C++. What the Python version cannot
// show: how much memory vector<bool>, vector<char> and bitset take, how fast
// each one sieves, and the int overflow in `j = i * i` when the outer loop
// runs to n.
//
//   c++ -std=c++20 -O2 demos/sieve.cpp -o /tmp/sieve && /tmp/sieve
//   /tmp/sieve --local-bitset     # the bitset on the stack instead
//   c++ -std=c++20 -fsanitize=undefined demos/sieve.cpp -o /tmp/sieve_ub && /tmp/sieve_ub --overflow 46349
#include <bitset>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <memory>
#include <vector>

// An allocator that adds up the bytes a container asks for.
static long long allocated = 0;
template <class T> struct Counting {
    using value_type = T;
    Counting() = default;
    template <class U> Counting(const Counting<U> &) {}
    T *allocate(std::size_t k) { allocated += k * sizeof(T); return std::allocator<T>().allocate(k); }
    void deallocate(T *p, std::size_t k) { std::allocator<T>().deallocate(p, k); }
    template <class U> bool operator==(const Counting<U> &) const { return true; }
};

const int N = 100000000;   // 10^8

// The sieve, the same loop for any table type: is_prime[i] for 0 <= i <= n.
template <class Table> int count_primes(Table &is_prime, int n) {
    for (int i = 0; i <= n; i++) is_prime[i] = i >= 2;
    for (int i = 2; i <= n / i; i++)            // i * i <= n, without overflow
        if (is_prime[i])
            for (int j = i * i; j <= n; j += i) is_prime[j] = false;
    int count = 0;
    for (int i = 0; i <= n; i++) count += is_prime[i];
    return count;
}

// The common bug: the outer loop runs to n, and i * i overflows once a
// prime i above 46340 is reached (46341 * 46341 > 2^31 - 1).
int count_primes_overflowing(int n) {
    std::vector<char> is_prime(n + 1, true);
    is_prime[0] = is_prime[1] = false;
    for (int i = 2; i <= n; i++)
        if (is_prime[i])
            for (int j = i * i; j <= n; j += i) is_prime[j] = false;
    int count = 0;
    for (int i = 0; i <= n; i++) count += is_prime[i];
    return count;
}

static std::bitset<N + 1> global_bits;   // static storage: not on the stack

// The same bitset as a local variable lives on the stack, 12.5 MB of it.
__attribute__((noinline)) int count_primes_local_bitset() {
    std::bitset<N + 1> bits;
    return count_primes(bits, N);
}

template <class F> void timed(const char *name, F f) {
    auto t0 = std::chrono::steady_clock::now();
    int c = f();
    double s = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::printf("%-14s pi(10^8) = %d  %.2f s\n", name, c, s);
}

int main(int argc, char **argv) {
    if (argc > 2 && std::strcmp(argv[1], "--overflow") == 0) {
        int n = std::atoi(argv[2]);
        std::printf("count_primes_overflowing(%d) = %d\n", n, count_primes_overflowing(n));
        return 0;
    }
    if (argc > 1 && std::strcmp(argv[1], "--local-bitset") == 0) {
        std::printf("pi(10^8) = %d\n", count_primes_local_bitset());
        return 0;
    }
    {
        allocated = 0;
        std::vector<bool, Counting<bool>> v(N + 1);
        std::printf("vector<bool>(10^8 + 1) allocates %lld bytes\n", allocated);
    }
    {
        allocated = 0;
        std::vector<char, Counting<char>> v(N + 1);
        std::printf("vector<char>(10^8 + 1) allocates %lld bytes\n", allocated);
    }
    std::printf("sizeof(bitset<10^8 + 1>) = %zu bytes\n", sizeof(global_bits));

    timed("vector<bool>", [] { std::vector<bool> t(N + 1); return count_primes(t, N); });
    timed("vector<char>", [] { std::vector<char> t(N + 1); return count_primes(t, N); });
    timed("bitset", [] { return count_primes(global_bits, N); });
    return 0;
}
