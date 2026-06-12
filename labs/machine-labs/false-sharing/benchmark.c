#define _GNU_SOURCE
#include <pthread.h>
#include <sched.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef struct { volatile uint64_t value; } Packed;
typedef struct { volatile uint64_t value; char pad[64 - sizeof(uint64_t)]; } Padded;
typedef struct { int id; size_t iterations; void *counters; int padded; } Args;

static double seconds(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC_RAW, &t);
    return (double)t.tv_sec + (double)t.tv_nsec * 1e-9;
}

static void *worker(void *raw) {
    Args *a = raw;
    cpu_set_t set;
    CPU_ZERO(&set);
    CPU_SET(a->id, &set);
    pthread_setaffinity_np(pthread_self(), sizeof(set), &set);
    if (a->padded) {
        Padded *p = a->counters;
        for (size_t i = 0; i < a->iterations; ++i) p[a->id].value++;
    } else {
        Packed *p = a->counters;
        for (size_t i = 0; i < a->iterations; ++i) p[a->id].value++;
    }
    return NULL;
}

static double trial(int threads, int padded, size_t iterations) {
    pthread_t *ids = calloc((size_t)threads, sizeof(*ids));
    Args *args = calloc((size_t)threads, sizeof(*args));
    void *counters = padded ? aligned_alloc(64, (size_t)threads * sizeof(Padded))
                            : calloc((size_t)threads, sizeof(Packed));
    double start = seconds();
    for (int i = 0; i < threads; ++i) {
        args[i] = (Args){i, iterations, counters, padded};
        pthread_create(&ids[i], NULL, worker, &args[i]);
    }
    for (int i = 0; i < threads; ++i) pthread_join(ids[i], NULL);
    double elapsed = seconds() - start;
    free(counters); free(args); free(ids);
    return elapsed;
}

int main(void) {
    const int counts[] = {1, 2, 4, 8, 16};
    const size_t iterations = 5000000;
    puts("case,threads,updates_per_second");
    for (size_t i = 0; i < sizeof(counts) / sizeof(counts[0]); ++i) {
        int t = counts[i];
        double packed = trial(t, 0, iterations);
        double padded = trial(t, 1, iterations);
        printf("packed,%d,%.3f\n", t, t * iterations / packed);
        printf("padded,%d,%.3f\n", t, t * iterations / padded);
    }
    return 0;
}
