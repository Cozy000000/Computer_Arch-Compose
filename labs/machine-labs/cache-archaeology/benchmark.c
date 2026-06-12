#define _POSIX_C_SOURCE 200809L
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef struct Node {
    struct Node *next;
    unsigned char padding[64 - sizeof(struct Node *)];
} Node;

static double seconds(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC_RAW, &t);
    return (double)t.tv_sec + (double)t.tv_nsec * 1e-9;
}

static uint32_t random_u32(uint32_t *state) {
    uint32_t x = *state;
    x ^= x << 13;
    x ^= x >> 17;
    x ^= x << 5;
    return *state = x;
}

int main(void) {
    const size_t sizes[] = {
        4u << 10, 16u << 10, 48u << 10, 96u << 10, 256u << 10,
        1u << 20, 2u << 20, 8u << 20, 32u << 20, 64u << 20, 128u << 20
    };
    const size_t accesses = 2000000;
    volatile Node *sink = NULL;
    puts("case,size_bytes,ns_per_access");
    for (size_t s = 0; s < sizeof(sizes) / sizeof(sizes[0]); ++s) {
        size_t count = sizes[s] / sizeof(Node);
        Node *nodes = aligned_alloc(64, count * sizeof(Node));
        size_t *order = malloc(count * sizeof(*order));
        if (!nodes || !order) return 2;
        for (size_t i = 0; i < count; ++i) order[i] = i;
        uint32_t rng = 1;
        for (size_t i = count - 1; i > 0; --i) {
            size_t j = random_u32(&rng) % (i + 1);
            size_t tmp = order[i]; order[i] = order[j]; order[j] = tmp;
        }
        for (size_t i = 0; i < count; ++i) {
            nodes[order[i]].next = &nodes[order[(i + 1) % count]];
        }
        Node *p = &nodes[order[0]];
        for (size_t i = 0; i < count; ++i) p = p->next;
        double start = seconds();
        for (size_t i = 0; i < accesses; ++i) p = p->next;
        double elapsed = seconds() - start;
        sink = p;
        printf("pointer_chase,%zu,%.3f\n", sizes[s], elapsed * 1e9 / accesses);
        free(order);
        free(nodes);
    }
    return sink == NULL;
}

