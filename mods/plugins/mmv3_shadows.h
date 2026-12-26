/* HD shadows of the objects on the tracks: the arithmetic, apart from the engine (mmv3_shadows.c). */
#ifndef MMV3_SHADOWS_H
#define MMV3_SHADOWS_H
#include <stdint.h>
#include <string.h>

enum { SH_CELL = 64, SH_HD = 256, SH_WORDS = 16 * SH_CELL };

/* One 4-bit picture holds four silhouettes, one per bit. */
typedef struct {
    uint8_t px[SH_HD * SH_HD];   /* the index of every HD pixel */
    uint16_t words[SH_WORDS];    /* the picture as the game last uploaded it */
    int cells;                   /* silhouettes read since the picture was begun */
} ShadowPicture;

/* The game's own picture, enlarged without smoothing, for the bits of `mask`. */
static inline void shadow_native_bits(ShadowPicture *s, unsigned mask) {
    for (int y = 0; y < SH_HD; ++y)
        for (int x = 0; x < SH_HD; ++x) {
            const int u = x * SH_CELL / SH_HD, v = y * SH_CELL / SH_HD;
            const unsigned n = (s->words[v * 16 + u / 4] >> ((u & 3) * 4)) & 15u;
            uint8_t *p = &s->px[y * SH_HD + x];
            *p = (uint8_t)((*p & ~mask) | (n & mask));
        }
}

/* The drawing the game shrinks into this cell, ow x oh pixels read from the renderer: any colour is shadow. */
static inline void shadow_hd_bit(ShadowPicture *s, int bit, const uint32_t *argb, int ow, int oh) {
    for (int y = 0; y < SH_HD; ++y) {
        const uint32_t *row = argb + (size_t)((2 * y + 1) * oh / (2 * SH_HD)) * (size_t)ow;
        for (int x = 0; x < SH_HD; ++x) {
            const unsigned on = (row[(2 * x + 1) * ow / (2 * SH_HD)] & 0xFFFFFFu) != 0;
            uint8_t *p = &s->px[y * SH_HD + x];
            *p = (uint8_t)((*p & ~(1u << bit)) | (on << bit));
        }
    }
}

/* Share of the game's own 64x64 pixels that the HD silhouette shows alike, in thousandths. */
static inline int shadow_agree(const ShadowPicture *s, int bit) {
    int same = 0;
    for (int v = 0; v < SH_CELL; ++v)
        for (int u = 0; u < SH_CELL; ++u) {
            const int k = SH_HD / SH_CELL, n = (s->words[v * 16 + u / 4] >> ((u & 3) * 4 + bit)) & 1;
            int on = 0;
            for (int j = 0; j < k; ++j) for (int i = 0; i < k; ++i) on += (s->px[(v * k + j) * SH_HD + u * k + i] >> bit) & 1;
            same += (on * 2 >= k * k) == n;
        }
    return same * 1000 / (SH_CELL * SH_CELL);
}
#endif
