/* CERTIFICATE VERSION (tracks how each pivot row arises from the generators).
   The hit space of P_k^+ (monomials using all k variables) in degree N, above Singer's minimal spike, eliminated over
   F2 in C. Columns: the kept monomials (weight vector >= that of the minimal spike), sorted by (weight vector,
   exponent vector) exactly as in the repo's spike.py. Rows: Sq^r(x^z) for r = 1, 2, 4, ... (2r <= N) and z positive of
   degree N - r, restricted to the kept columns. The leading term of a row is its largest column; pivot rows are kept
   sparse (int32 arrays in an append-only arena); the row being reduced is a dense bitset whose nonzero words are tracked
   in a max-heap, so cancelling a pivot row costs its length times log. Pivot columns = leading terms of the row space:
   canonical, independent of the insertion order, and so are full normal forms. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

/* ---------------- arena ---------------- */
#define CHUNK (1LL << 26)
typedef struct { int32_t **chunks; int64_t nchunks, used; } Arena;
static int32_t *arena_put(Arena *A, const int32_t *src, int32_t n, int64_t *where) {
    if (A->nchunks == 0 || A->used + n > CHUNK) {
        A->chunks = realloc(A->chunks, (size_t)(A->nchunks + 1) * sizeof(int32_t *));
        A->chunks[A->nchunks++] = malloc((size_t)(n > CHUNK ? n : CHUNK) * sizeof(int32_t));
        A->used = 0;
    }
    int32_t *dst = A->chunks[A->nchunks - 1] + A->used;
    memcpy(dst, src, (size_t)n * sizeof(int32_t));
    *where = ((A->nchunks - 1) << 32) | A->used;
    A->used += n;
    return dst;
}
static inline int32_t *arena_get(Arena *A, int64_t where) { return A->chunks[where >> 32] + (where & 0xffffffffLL); }

/* ---------------- sparse echelon ---------------- */
typedef struct {
    int64_t ncols, nwords, rank, nnz, hn;
    int64_t *where; int32_t *len;
    Arena A;
    uint64_t *ws; uint8_t *inheap; int64_t *heap;
    int32_t *buf;
    /* tracking */
    int8_t *gr; int64_t *gz; int64_t *hw; int32_t *hl; Arena HA; int32_t *ord; int64_t nord, hist;
    int32_t *used; int64_t un, ucap;
} Space;
static void used_push(Space *S, int32_t L) {
    if (S->un == S->ucap) { S->ucap = S->ucap ? 2 * S->ucap : 1 << 16; S->used = realloc(S->used, (size_t)S->ucap * sizeof(int32_t)); }
    S->used[S->un++] = L;
}

static Space *sp_new(int64_t ncols) {
    Space *S = calloc(1, sizeof(Space));
    S->ncols = ncols;
    S->nwords = ncols / 64 + 2;
    S->where = calloc((size_t)(ncols + 1), sizeof(int64_t));
    S->len = calloc((size_t)(ncols + 1), sizeof(int32_t));
    S->ws = calloc((size_t)S->nwords, sizeof(uint64_t));
    S->inheap = calloc((size_t)S->nwords, 1);
    S->heap = malloc((size_t)S->nwords * sizeof(int64_t));
    S->buf = malloc((size_t)(ncols + 64) * sizeof(int32_t));
    S->gr = calloc((size_t)(ncols + 1), 1); S->gz = calloc((size_t)(ncols + 1), sizeof(int64_t));
    S->hw = calloc((size_t)(ncols + 1), sizeof(int64_t)); S->hl = calloc((size_t)(ncols + 1), sizeof(int32_t));
    S->ord = malloc((size_t)(ncols + 1) * sizeof(int32_t));
    return S;
}
static void sp_free(Space *S) {
    for (int64_t i = 0; i < S->A.nchunks; i++) free(S->A.chunks[i]);
    for (int64_t i = 0; i < S->HA.nchunks; i++) free(S->HA.chunks[i]);
    free(S->HA.chunks); free(S->gr); free(S->gz); free(S->hw); free(S->hl); free(S->ord); free(S->used);
    free(S->A.chunks); free(S->where); free(S->len); free(S->ws); free(S->inheap); free(S->heap); free(S->buf); free(S);
}
static inline void hpush(Space *S, int64_t w) {
    if (S->inheap[w]) return;
    S->inheap[w] = 1;
    int64_t i = S->hn++, *h = S->heap;
    h[i] = w;
    while (i > 0) { int64_t p = (i - 1) / 2; if (h[p] >= h[i]) break; int64_t t = h[p]; h[p] = h[i]; h[i] = t; i = p; }
}
static inline void hpop(Space *S) {
    int64_t *h = S->heap;
    S->inheap[h[0]] = 0;
    h[0] = h[--S->hn];
    int64_t i = 0, n = S->hn;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < n && h[l] > h[m]) m = l;
        if (r < n && h[r] > h[m]) m = r;
        if (m == i) break;
        int64_t t = h[m]; h[m] = h[i]; h[i] = t; i = m;
    }
}
static inline void flip(Space *S, int32_t c) { S->ws[c >> 6] ^= 1ULL << (c & 63); hpush(S, c >> 6); }
static inline int64_t lead(Space *S) {
    while (S->hn) {
        int64_t w = S->heap[0];
        if (S->ws[w]) return w * 64 + 63 - __builtin_clzll(S->ws[w]);
        hpop(S);
    }
    return -1;
}
static int sp_insert(Space *S, const int32_t *cols, int32_t n, int r, int64_t zc) {
    for (int32_t i = 0; i < n; i++) flip(S, cols[i]);
    S->un = 0;
    for (;;) {
        int64_t L = lead(S);
        if (L < 0) return 0;
        if (S->len[L] == 0) {
            S->gr[L] = (int8_t)r; S->gz[L] = zc;
            if (S->un) arena_put(&S->HA, S->used, (int32_t)S->un, &S->hw[L]);
            S->hl[L] = (int32_t)S->un; S->hist += S->un; S->ord[S->nord++] = (int32_t)L;
            int32_t m = 0;
            while (S->hn) {
                int64_t w = S->heap[0]; hpop(S);
                uint64_t x = S->ws[w];
                while (x) { int b = 63 - __builtin_clzll(x); S->buf[m++] = (int32_t)(w * 64 + b); x &= ~(1ULL << b); }
                S->ws[w] = 0;
            }
            arena_put(&S->A, S->buf, m, &S->where[L]);
            S->len[L] = m; S->rank++; S->nnz += m;
            return 1;
        }
        used_push(S, (int32_t)L);
        int32_t *p = arena_get(&S->A, S->where[L]);
        for (int32_t i = 0; i < S->len[L]; i++) flip(S, p[i]);
    }
}
static int32_t sp_nf(Space *S, const int32_t *cols, int32_t n, int32_t *out) {
    for (int32_t i = 0; i < n; i++) flip(S, cols[i]);
    int32_t no = 0;
    S->un = 0;
    for (;;) {
        int64_t L = lead(S);
        if (L < 0) return no;
        if (S->len[L] == 0) { out[no++] = (int32_t)L; flip(S, (int32_t)L); continue; }
        used_push(S, (int32_t)L);
        int32_t *p = arena_get(&S->A, S->where[L]);
        for (int32_t i = 0; i < S->len[L]; i++) flip(S, p[i]);
    }
}

/* ---------------- monomials ---------------- */
typedef struct {
    int k, N; int64_t B, ncols, hcap;
    int64_t *code;                 /* column -> code, e_0 most significant */
    int64_t *hkey; int32_t *hval;  /* code -> column */
    uint32_t wmin;
    Space *S;
    int64_t ngen;
} Hit;

static inline uint64_t mix(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31);
}
static inline int64_t lookup(Hit *H, int64_t code) {
    uint64_t i = mix((uint64_t)code) & (uint64_t)(H->hcap - 1);
    while (H->hkey[i] != -1) { if (H->hkey[i] == code) return H->hval[i]; i = (i + 1) & (uint64_t)(H->hcap - 1); }
    return -1;
}
static inline uint32_t wkey(const int *e, int k) {
    uint32_t key = 0;
    for (int j = 0; j < 8; j++) { int w = 0; for (int v = 0; v < k; v++) w += (e[v] >> j) & 1; key |= (uint32_t)w << (4 * (7 - j)); }
    return key;
}
typedef struct { uint32_t w; int64_t c; } WC;
static int cmp_wc(const void *a, const void *b) {
    const WC *x = a, *y = b;
    if (x->w != y->w) return x->w < y->w ? -1 : 1;
    return (x->c > y->c) - (x->c < y->c);
}
static WC *g_list; static int64_t g_n, g_cap;
static void comp_rec(Hit *H, int *e, int v, int rem) {
    int k = H->k;
    if (v == k - 1) {
        if (rem < 1) return;
        e[v] = rem;
        uint32_t w = wkey(e, k);
        if (w < H->wmin) return;
        int64_t c = 0; for (int u = 0; u < k; u++) c = c * H->B + e[u];
        if (g_n == g_cap) { g_cap = g_cap ? 2 * g_cap : 1 << 20; g_list = realloc(g_list, (size_t)g_cap * sizeof(WC)); }
        g_list[g_n].w = w; g_list[g_n].c = c; g_n++;
        return;
    }
    for (int a = 1; a <= rem - (k - 1 - v); a++) { e[v] = a; comp_rec(H, e, v + 1, rem - a); }
}

Hit *hs_new(int k, int N, uint32_t wmin) {
    Hit *H = calloc(1, sizeof(Hit));
    H->k = k; H->N = N; H->B = N + 1; H->wmin = wmin;
    int e[16];
    g_list = NULL; g_n = g_cap = 0;
    if (N >= k) comp_rec(H, e, 0, N);
    qsort(g_list, (size_t)g_n, sizeof(WC), cmp_wc);
    H->ncols = g_n;
    H->code = malloc((size_t)(g_n + 1) * sizeof(int64_t));
    for (int64_t i = 0; i < g_n; i++) H->code[i] = g_list[i].c;
    free(g_list); g_list = NULL;
    H->hcap = 1; while (H->hcap < 2 * (g_n + 1)) H->hcap <<= 1;
    H->hkey = malloc((size_t)H->hcap * sizeof(int64_t)); memset(H->hkey, 0xff, (size_t)H->hcap * sizeof(int64_t));
    H->hval = malloc((size_t)H->hcap * sizeof(int32_t));
    for (int64_t i = 0; i < g_n; i++) {
        uint64_t j = mix((uint64_t)H->code[i]) & (uint64_t)(H->hcap - 1);
        while (H->hkey[j] != -1) j = (j + 1) & (uint64_t)(H->hcap - 1);
        H->hkey[j] = H->code[i]; H->hval[j] = (int32_t)i;
    }
    H->S = sp_new(g_n);
    return H;
}
void hs_free(Hit *H) { sp_free(H->S); free(H->code); free(H->hkey); free(H->hval); free(H); }
int64_t hs_ncols(Hit *H) { return H->ncols; }
int64_t hs_rank(Hit *H) { return H->S->rank; }
int64_t hs_nnz(Hit *H) { return H->S->nnz; }
int64_t hs_code(Hit *H, int64_t c) { return H->code[c]; }
void hs_codes(Hit *H, int64_t *out) { memcpy(out, H->code, (size_t)H->ncols * sizeof(int64_t)); }
void hs_lookup(Hit *H, const int64_t *codes, int64_t n, int32_t *out) { for (int64_t i = 0; i < n; i++) out[i] = (int32_t)lookup(H, codes[i]); }
void hs_pivot_mask(Hit *H, uint8_t *m) { for (int64_t i = 0; i < H->ncols; i++) m[i] = H->S->len[i] > 0; }
int32_t hs_nf(Hit *H, const int32_t *cols, int32_t n, int32_t *out) { return sp_nf(H->S, cols, n, out); }
int64_t hs_hist(Hit *H) { return H->S->hist; }
/* after hs_nf: express (input - normal form) as a sum of generators Sq^r(x^z); returns their number,
   writing r and the code of z. Reverse insertion order is a topological order of the pivot dependencies. */
int64_t hs_cert(Hit *H, int8_t *out_r, int64_t *out_z) {
    Space *S = H->S;
    uint8_t *coef = calloc((size_t)S->ncols + 1, 1);
    for (int64_t i = 0; i < S->un; i++) coef[S->used[i]] ^= 1;
    int64_t no = 0;
    for (int64_t i = S->nord - 1; i >= 0; i--) {
        int32_t L = S->ord[i];
        if (!coef[L]) continue;
        out_r[no] = S->gr[L]; out_z[no] = S->gz[L]; no++;
        if (S->hl[L]) { int32_t *h = arena_get(&S->HA, S->hw[L]); for (int32_t j = 0; j < S->hl[L]; j++) coef[h[j]] ^= 1; }
    }
    free(coef);
    return no;
}
void hs_dual(Hit *H, int32_t c, uint8_t *f) {
    Space *S = H->S;
    memset(f, 0, (size_t)S->ncols);
    f[c] = 1;
    for (int64_t l = 0; l < S->ncols; l++) {
        if (!S->len[l]) continue;
        int32_t *p = arena_get(&S->A, S->where[l]);
        uint8_t par = 0;
        for (int32_t i = 1; i < S->len[l]; i++) par ^= f[p[i]];
        f[l] = par;
    }
}

/* rows Sq^r(x^z), z positive of degree N - r: terms x^(z+c), c_v a bitwise submask of z_v, sum c_v = r */
static Hit *G; static int g_z[16], g_t[16], g_suf[17]; static int32_t *g_row; static int64_t g_rn, g_rcap; static int g_r;
static void row_push(int32_t c) {
    if (g_rn == g_rcap) { g_rcap = g_rcap ? 2 * g_rcap : 1 << 16; g_row = realloc(g_row, (size_t)g_rcap * sizeof(int32_t)); }
    g_row[g_rn++] = c;
}
static void term_rec(int v, int rem) {
    int k = G->k;
    if (v == k) {
        if (rem) return;
        int64_t c = 0; for (int u = 0; u < k; u++) c = c * G->B + g_t[u];
        int64_t col = lookup(G, c);
        if (col >= 0) row_push((int32_t)col);
        return;
    }
    if (rem > g_suf[v]) return;
    int zv = g_z[v];
    int s = zv;                                   /* submasks of z_v, from largest to 0 */
    for (;;) {
        if (s <= rem) { g_t[v] = zv + s; term_rec(v + 1, rem - s); }
        if (s == 0) break;
        s = (s - 1) & zv;
    }
}
static void z_rec(int v, int rem) {
    int k = G->k;
    if (v == k - 1) {
        if (rem < 1) return;
        g_z[v] = rem;
        g_suf[k] = 0;
        for (int u = k - 1; u >= 0; u--) g_suf[u] = g_suf[u + 1] + g_z[u];
        g_rn = 0;
        term_rec(0, g_r);
        if (g_rn) {
            int64_t zc = 0; for (int u = 0; u < k; u++) zc = zc * G->B + g_z[u];
            G->ngen++; sp_insert(G->S, g_row, (int32_t)g_rn, g_r, zc);
        }
        return;
    }
    for (int a = 1; a <= rem - (k - 1 - v); a++) { g_z[v] = a; z_rec(v + 1, rem - a); }
}
int64_t hs_gen(Hit *H, int r) {
    G = H; g_r = r; H->ngen = 0;
    if (H->N - r >= H->k) z_rec(0, H->N - r);
    return H->ngen;
}
