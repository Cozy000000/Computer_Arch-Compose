#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static double seconds(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC_RAW, &t);
    return (double)t.tv_sec + (double)t.tv_nsec * 1e-9;
}

int main(void) {
    const size_t bytes_per_array = 256u << 20;
    const size_t n = bytes_per_array / sizeof(double);
    double *a = aligned_alloc(64, bytes_per_array);
    double *b = aligned_alloc(64, bytes_per_array);
    double *c = aligned_alloc(64, bytes_per_array);
    if (!a || !b || !c) return 2;
    for (size_t i = 0; i < n; ++i) { a[i] = 0; b[i] = i; c[i] = i + 1; }
    const double scalar = 3.0;
    double start = seconds();
    for (size_t i = 0; i < n; ++i) a[i] = b[i] + scalar * c[i];
    double elapsed = seconds() - start;
    volatile double sink = a[n / 2];
    double useful_bytes = (double)n * 3.0 * sizeof(double);
    double flops = (double)n * 2.0;
    puts("case,elements,seconds,useful_gbps,gflops,arithmetic_intensity");
    printf("triad,%zu,%.6f,%.3f,%.3f,%.6f\n",
           n, elapsed, useful_bytes / elapsed / 1e9, flops / elapsed / 1e9,
           flops / useful_bytes);
    free(a); free(b); free(c);
    return sink < 0;
}

