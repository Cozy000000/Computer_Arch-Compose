#define _POSIX_C_SOURCE 200809L
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static double seconds(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC_RAW, &t);
    return (double)t.tv_sec + (double)t.tv_nsec * 1e-9;
}

static inline uint64_t step(uint64_t x) {
    return x * 6364136223846793005ULL + 1442695040888963407ULL;
}

__attribute__((noinline, optimize("no-if-conversion,no-tree-vectorize")))
static uint64_t predictable_branch(size_t n) {
    uint64_t sum = 0;
    for (size_t i = 0; i < n; ++i)
        if ((i & 1023u) != 0) sum += i;
    return sum;
}

__attribute__((noinline, optimize("no-if-conversion,no-tree-vectorize")))
static uint64_t random_branch(const unsigned char *bits, size_t n) {
    uint64_t sum = 0;
    for (size_t i = 0; i < n; ++i)
        if (bits[i]) sum += i;
    return sum;
}

int main(void) {
    const size_t n = 30000000;
    volatile uint64_t sink = 0;
    double start = seconds();
    uint64_t a = 1;
    for (size_t i = 0; i < n; ++i) a = step(a);
    double dep = seconds() - start;
    sink ^= a;

    start = seconds();
    uint64_t b = 2, c = 3, d = 4;
    a = 1;
    for (size_t i = 0; i < n / 4; ++i) {
        a = step(a); b = step(b); c = step(c); d = step(d);
    }
    double indep = seconds() - start;
    sink ^= a ^ b ^ c ^ d;

    unsigned char *bits = malloc(n);
    if (!bits) return 2;
    uint32_t r = 1;
    for (size_t i = 0; i < n; ++i) {
        r = r * 1664525u + 1013904223u;
        bits[i] = (unsigned char)(r >> 31);
    }
    start = seconds();
    uint64_t sum = predictable_branch(n);
    double predictable = seconds() - start;
    sink ^= sum;
    start = seconds();
    sum = random_branch(bits, n);
    double random = seconds() - start;
    sink ^= sum;
    free(bits);

    puts("case,iterations,ns_per_iteration");
    printf("dependent,%zu,%.3f\n", n, dep * 1e9 / n);
    printf("independent4,%zu,%.3f\n", n, indep * 1e9 / n);
    printf("predictable_branch,%zu,%.3f\n", n, predictable * 1e9 / n);
    printf("random_branch,%zu,%.3f\n", n, random * 1e9 / n);
    return sink == 0xdeadbeef;
}
