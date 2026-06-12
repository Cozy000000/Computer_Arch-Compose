#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static double seconds(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC_RAW, &t);
    return (double)t.tv_sec + (double)t.tv_nsec * 1e-9;
}

int main(void) {
    const size_t bytes = 512u << 20;
    const size_t count = bytes / sizeof(uint64_t);
    uint64_t *data = aligned_alloc(64, bytes);
    if (!data) return 2;
    for (size_t i = 0; i < count; ++i) data[i] = i;
    volatile uint64_t sum = 0;
    double start = seconds();
    for (size_t i = 0; i < count; ++i) sum += data[i];
    double elapsed = seconds() - start;
    puts("case,bytes,seconds,useful_gbps");
    printf("sequential_read,%zu,%.6f,%.3f\n", bytes, elapsed, bytes / elapsed / 1e9);
    free(data);
    return sum == UINT64_MAX;
}

