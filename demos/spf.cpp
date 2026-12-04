// Lesson 7: the smallest-prime-factor table in C++. A composite m has
// spf(m) <= sqrt(m), so below 2^32 it fits in 16 bits; storing 0 for the
// primes halves the table. The demo builds both tables up to 10^8, factors
// every number with each, and checks that they agree.
//
//   c++ -std=c++20 -O2 demos/spf.cpp -o /tmp/spf && /tmp/spf
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <vector>

const int N = 100000000;   // 10^8

// spf[m] for 2 <= m <= n: Eratosthenes, keeping the first prime to reach m.
std::vector<int> spf_int(int n) {
    std::vector<int> spf(n + 1, 0);
    for (int i = 2; i <= n; i++)
        if (spf[i] == 0) {
            spf[i] = i;
            if (i <= n / i)
                for (int j = i * i; j <= n; j += i)
                    if (spf[j] == 0) spf[j] = i;
        }
    return spf;
}

// The same in 16 bits: 0 for a prime, else its smallest prime factor,
// which is at most sqrt(n) < 65536 for n < 2^32.
std::vector<std::uint16_t> spf_u16(int n) {
    std::vector<std::uint16_t> spf(n + 1, 0);
    for (int i = 2; i <= n / i; i++)
        if (spf[i] == 0)
            for (int j = i * i; j <= n; j += i)
                if (spf[j] == 0) spf[j] = (std::uint16_t)i;
    return spf;
}

int main() {
    using clock = std::chrono::steady_clock;
    auto t0 = clock::now();
    std::vector<int> a = spf_int(N);
    double s1 = std::chrono::duration<double>(clock::now() - t0).count();
    t0 = clock::now();
    std::vector<std::uint16_t> b = spf_u16(N);
    double s2 = std::chrono::duration<double>(clock::now() - t0).count();
    std::printf("spf table to 10^8: int %zu bytes, %.2f s; uint16_t %zu bytes, %.2f s\n",
                a.size() * sizeof(int), s1, b.size() * sizeof(std::uint16_t), s2);

    // Factor every x <= 10^8 with each table; count the divisions.
    long long total = 0, total16 = 0;
    int most = 0, most_x = 0, largest_spf = 0;
    bool same = true;
    t0 = clock::now();
    for (int x = 2; x <= N; x++) {
        int y = x, k = 0;
        while (y > 1) { y /= a[y]; k++; }
        total += k;
        if (k > most) { most = k; most_x = x; }
        if (a[x] != x && a[x] > largest_spf) largest_spf = a[x];
    }
    double s3 = std::chrono::duration<double>(clock::now() - t0).count();
    for (int x = 2; x <= N; x++) {
        int y = x, k = 0;
        while (y > 1) {
            int p = b[y] ? b[y] : y;
            same = same && p == a[y];
            y /= p;
            k++;
        }
        total16 += k;
    }
    std::printf("factored every x <= 10^8 in %.2f s: %lld divisions in all, %.2f per number\n",
                s3, total, (double)total / (N - 1));
    std::printf("most divisions: %d, first at x = %d; largest spf of a composite: %d\n",
                most, most_x, largest_spf);
    std::printf("uint16_t table gives the same factors: %s (%lld divisions)\n",
                same && total == total16 ? "yes" : "NO", total16);
    return 0;
}
