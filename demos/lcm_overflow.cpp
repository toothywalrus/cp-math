// Lesson 1: what changes in C++. Build and run with the undefined-behaviour
// sanitizer so that signed overflow is reported instead of silently wrapping:
//
//   clang++ -std=c++17 -fsanitize=undefined demos/lcm_overflow.cpp -o /tmp/lcm && /tmp/lcm
#include <cstdio>
#include <numeric>

int main() {
    long long a = 3000000000LL, b = 4000000000LL;
    long long g = std::gcd(a, b);
    long long good = a / g * b;   // divide first: never larger than the lcm
    std::printf("gcd = %lld\n", g);
    std::printf("a / g * b = %lld\n", good);
    long long bad = a * b / g;    // a * b = 1.2e19 > 2^63 - 1: overflow (UB)
    std::printf("a * b / g = %lld\n", bad);

    std::printf("-7 %% 3 = %d, -7 / 3 = %d\n", -7 % 3, -7 / 3);
    std::printf("std::gcd(-12, 18) = %d, std::lcm(-4, 6) = %d\n", std::gcd(-12, 18), std::lcm(-4, 6));
    return 0;
}
