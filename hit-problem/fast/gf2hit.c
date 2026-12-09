/* The hit space of P_k^+ (monomials using all k variables) in degree N, above Singer's minimal spike, eliminated over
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
} Space;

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
    return S;
}
static void sp_free(Space *S) {
    for (int64_t i = 0; i < S->A.nchunks; i++) free(S->A.chunks[i]);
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
static int sp_insert(Space *S, const int32_t *cols, int32_t n) {
    for (int32_t i = 0; i < n; i++) flip(S, cols[i]);
    for (;;) {
        int64_t L = lead(S);
        if (L < 0) return 0;
        if (S->len[L] == 0) {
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
        int32_t *p = arena_get(&S->A, S->where[L]);
        for (int32_t i = 0; i < S->len[L]; i++) flip(S, p[i]);
    }
}
static int32_t sp_nf(Space *S, const int32_t *cols, int32_t n, int32_t *out) {
    for (int32_t i = 0; i < n; i++) flip(S, cols[i]);
    int32_t no = 0;
    for (;;) {
        int64_t L = lead(S);
        if (L < 0) return no;
        if (S->len[L] == 0) { out[no++] = (int32_t)L; flip(S, (int32_t)L); continue; }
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
int hs_insert(Hit *H, const int32_t *cols, int32_t n) { return sp_insert(H->S, cols, n); }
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

/* checkpoints: the pivot rows (column order) and where a stage stands, so a long run can stop and resume. The file
   holds k, N, the minimal weight, the number of columns, rank, nnz, the stage r, the prefix position lo and the rows
   done in the stage, then len[] and the rows. It is written to PATH.tmp and renamed, so a crash mid-write keeps the
   previous checkpoint. Pivots are canonical, so a resumed run ends with the same pivots and normal forms. */
#include <stdio.h>
#include <unistd.h>
static const char CK_MAGIC[8] = "GF2HIT1";
int hs_save(Hit *H, const char *path, int64_t r, int64_t lo, int64_t done) {
    Space *S = H->S;
    size_t pl = strlen(path);
    char *tmp = malloc(pl + 5); memcpy(tmp, path, pl); memcpy(tmp + pl, ".tmp", 5);
    FILE *f = fopen(tmp, "wb");
    if (!f) { free(tmp); return 0; }
    setvbuf(f, NULL, _IOFBF, 1 << 24);
    int64_t hd[9] = {H->k, H->N, H->wmin, H->ncols, S->rank, S->nnz, r, lo, done};
    int ok = fwrite(CK_MAGIC, 1, 8, f) == 8 && fwrite(hd, sizeof hd, 1, f) == 1
          && fwrite(S->len, sizeof(int32_t), (size_t)S->ncols, f) == (size_t)S->ncols;
    for (int64_t l = 0; ok && l < S->ncols; l++)
        if (S->len[l]) ok = fwrite(arena_get(&S->A, S->where[l]), sizeof(int32_t), (size_t)S->len[l], f) == (size_t)S->len[l];
    ok = ok && fflush(f) == 0 && fsync(fileno(f)) == 0;
    ok = (fclose(f) == 0) && ok;
    ok = ok && rename(tmp, path) == 0;
    if (!ok) remove(tmp);
    free(tmp);
    return ok;
}
/* load a checkpoint into a fresh H (no rows inserted yet); meta gets r, lo, done. Returns 1, or 0 if the file does
   not match H (other k, N, weight or columns) or is cut short. */
int hs_load(Hit *H, const char *path, int64_t *meta) {
    Space *S = H->S;
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    setvbuf(f, NULL, _IOFBF, 1 << 24);
    char mg[8]; int64_t hd[9];
    int ok = fread(mg, 1, 8, f) == 8 && !memcmp(mg, CK_MAGIC, 8) && fread(hd, sizeof hd, 1, f) == 1
          && hd[0] == H->k && hd[1] == H->N && hd[2] == (int64_t)H->wmin && hd[3] == H->ncols && S->rank == 0
          && fread(S->len, sizeof(int32_t), (size_t)S->ncols, f) == (size_t)S->ncols;
    int64_t rank = 0, nnz = 0;
    for (int64_t l = 0; ok && l < S->ncols; l++) {
        if (!S->len[l]) continue;
        ok = fread(S->buf, sizeof(int32_t), (size_t)S->len[l], f) == (size_t)S->len[l];
        if (ok) { arena_put(&S->A, S->buf, S->len[l], &S->where[l]); rank++; nnz += S->len[l]; }
    }
    ok = ok && rank == hd[4] && nnz == hd[5] && fgetc(f) == EOF;
    fclose(f);
    if (!ok) {                                       /* leave H empty again */
        for (int64_t i = 0; i < S->A.nchunks; i++) free(S->A.chunks[i]);
        free(S->A.chunks); S->A.chunks = NULL; S->A.nchunks = S->A.used = 0;
        memset(S->len, 0, (size_t)(S->ncols + 1) * sizeof(int32_t));
        S->rank = S->nnz = 0;
        return 0;
    }
    S->rank = rank; S->nnz = nnz;
    meta[0] = hd[6]; meta[1] = hd[7]; meta[2] = hd[8];
    return 1;
}
static double g_ck_age;                              /* seconds since the last checkpoint, when hs_gen_par2 returned */
double hs_ckpt_age(void) { return g_ck_age; }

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
        if (g_rn) { G->ngen++; sp_insert(G->S, g_row, (int32_t)g_rn); }
        return;
    }
    for (int a = 1; a <= rem - (k - 1 - v); a++) { g_z[v] = a; z_rec(v + 1, rem - a); }
}
int64_t hs_gen(Hit *H, int r) {
    G = H; g_r = r; H->ngen = 0;
    if (H->N - r >= H->k) z_rec(0, H->N - r);
    return H->ngen;
}

/* generic exported interface to the heap-tracked sparse elimination (any column set) */
void *gsp_new(int64_t ncols) { return sp_new(ncols); }
void gsp_free(void *S) { sp_free((Space *)S); }
int gsp_insert(void *S, const int32_t *cols, int32_t n) { return sp_insert((Space *)S, cols, n); }
int64_t gsp_rank(void *S) { return ((Space *)S)->rank; }
int64_t gsp_nnz(void *S) { return ((Space *)S)->nnz; }
int32_t gsp_nf(void *S, const int32_t *cols, int32_t n, int32_t *out) { return sp_nf((Space *)S, cols, n, out); }

/* ---------------- parallel generation (hs_gen_par) ----------------
   The rows of one stage r are grouped by the prefix (z_0, z_1, z_2) of z (z_0, z_1 when k = 3). A batch of prefixes
   is processed in two phases:
   (A) in parallel, every thread takes prefixes from the batch, generates their rows and reduces each one against the
   pivot rows inserted so far (read-only), keeping the nonzero remainders, prefix by prefix; (B) one thread inserts the
   remainders in prefix order with sp_insert. A remainder differs from its row by a sum of pivot rows, so the row space,
   its pivot columns and the normal forms are the same as with hs_gen; only the stored pivot rows (and nnz) can differ.
   With progress != 0 a line goes to stderr at most every `progress` seconds: stage, rows done of the stage's total,
   rank, stored entries, seconds in the stage and a linear estimate of the seconds left in the stage. The remainders of
   a batch wait in memory until they are settled and can be long, so the batch shrinks (down to one prefix per thread)
   while they exceed a budget of `budget` megabytes and grows again when they are far below it. */
#include <pthread.h>
#include <stdio.h>
#include <time.h>

static double wall(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }

typedef struct { int32_t *a; int64_t n, cap; } Buf;
static void buf_put(Buf *b, int32_t x) {
    if (b->n == b->cap) { b->cap = b->cap ? 2 * b->cap : 1024; b->a = realloc(b->a, (size_t)b->cap * sizeof(int32_t)); }
    b->a[b->n++] = x;
}

typedef struct {                       /* per-thread workspace */
    Hit *H; int r, k;
    int z[16], t[16], suf[17];
    Buf row;
    uint64_t *ws; uint8_t *inheap; int64_t *heap, hn;
    int32_t *rem;
    Buf *out;                          /* remainders of the current prefix: length, then the columns */
    int64_t nz;                        /* z processed by this thread in this batch */
} Work;

static inline void w_push(Work *W, int64_t w) {
    if (W->inheap[w]) return;
    W->inheap[w] = 1;
    int64_t i = W->hn++, *h = W->heap;
    h[i] = w;
    while (i > 0) { int64_t p = (i - 1) / 2; if (h[p] >= h[i]) break; int64_t t = h[p]; h[p] = h[i]; h[i] = t; i = p; }
}
static inline void w_pop(Work *W) {
    int64_t *h = W->heap;
    W->inheap[h[0]] = 0;
    h[0] = h[--W->hn];
    int64_t i = 0, n = W->hn;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < n && h[l] > h[m]) m = l;
        if (r < n && h[r] > h[m]) m = r;
        if (m == i) break;
        int64_t t = h[m]; h[m] = h[i]; h[i] = t; i = m;
    }
}
static inline void w_flip(Work *W, int32_t c) { W->ws[c >> 6] ^= 1ULL << (c & 63); w_push(W, c >> 6); }
static inline int64_t w_lead(Work *W) {
    while (W->hn) {
        int64_t w = W->heap[0];
        if (W->ws[w]) return w * 64 + 63 - __builtin_clzll(W->ws[w]);
        w_pop(W);
    }
    return -1;
}
/* reduce the row against the pivot rows of S (read-only) until its leading column is not a pivot; return the length of
   the remainder (written to W->rem) or 0 */
static int32_t w_reduce(Space *S, Work *W, const int32_t *cols, int64_t n) {
    for (int64_t i = 0; i < n; i++) w_flip(W, cols[i]);
    for (;;) {
        int64_t L = w_lead(W);
        if (L < 0) return 0;
        if (S->len[L] == 0) {
            int32_t m = 0;
            while (W->hn) {
                int64_t w = W->heap[0]; w_pop(W);
                uint64_t x = W->ws[w];
                while (x) { int b = 63 - __builtin_clzll(x); W->rem[m++] = (int32_t)(w * 64 + b); x &= ~(1ULL << b); }
                W->ws[w] = 0;
            }
            return m;
        }
        int32_t *p = arena_get(&S->A, S->where[L]);
        for (int32_t i = 0; i < S->len[L]; i++) w_flip(W, p[i]);
    }
}
static void w_term(Work *W, int v, int rem) {
    int k = W->k;
    if (v == k) {
        if (rem) return;
        int64_t c = 0; for (int u = 0; u < k; u++) c = c * W->H->B + W->t[u];
        int64_t col = lookup(W->H, c);
        if (col >= 0) buf_put(&W->row, (int32_t)col);
        return;
    }
    if (rem > W->suf[v]) return;
    int zv = W->z[v], s = zv;
    for (;;) {
        if (s <= rem) { W->t[v] = zv + s; w_term(W, v + 1, rem - s); }
        if (s == 0) break;
        s = (s - 1) & zv;
    }
}
static void w_z(Work *W, int v, int rem) {
    int k = W->k;
    if (v == k - 1) {
        if (rem < 1) return;
        W->z[v] = rem;
        W->suf[k] = 0;
        for (int u = k - 1; u >= 0; u--) W->suf[u] = W->suf[u + 1] + W->z[u];
        W->row.n = 0;
        W->nz++;
        w_term(W, 0, W->r);
        if (W->row.n) {
            int32_t m = w_reduce(W->H->S, W, W->row.a, W->row.n);
            if (m) { buf_put(W->out, m); for (int32_t i = 0; i < m; i++) buf_put(W->out, W->rem[i]); }
        }
        return;
    }
    for (int a = 1; a <= rem - (k - 1 - v); a++) { W->z[v] = a; w_z(W, v + 1, rem - a); }
}

typedef struct {
    Work *W; int nth;
    int (*pre)[3]; int plen; int64_t npre, lo, hi;   /* this batch: prefixes lo..hi-1 of length plen */
    int64_t next; pthread_mutex_t mu;
    Buf *outs;                          /* where the workers write: bouts (mode 0) or routs (mode 1) */
    Buf *bouts, *routs;                 /* one per prefix of the batch; one per chunk of pending remainders */
    int mode;                           /* 0: generate the rows of prefixes; 1: reduce pending remainders again */
    Buf pend; int64_t *poff, npend;     /* pending remainders: poff[i] indexes pend.a (length, then columns) */
    int64_t chunk;
} Pool;
static Pool *g_pool;
static void *worker(void *arg) {
    Work *W = arg; Pool *P = g_pool;
    for (;;) {
        pthread_mutex_lock(&P->mu);
        int64_t i = P->next < P->hi ? P->next++ : -1;
        pthread_mutex_unlock(&P->mu);
        if (i < 0) return NULL;
        W->out = &P->outs[i - P->lo];
        if (P->mode == 0) {
            int rest = W->H->N - W->r;
            for (int j = 0; j < P->plen; j++) { W->z[j] = P->pre[i][j]; rest -= W->z[j]; }
            w_z(W, P->plen, rest);
        } else {
            int64_t a = i * P->chunk, b = a + P->chunk < P->npend ? a + P->chunk : P->npend;
            for (int64_t j = a; j < b; j++) {
                int32_t *x = P->pend.a + P->poff[j];
                int32_t m = w_reduce(W->H->S, W, x + 1, x[0]);
                if (m) { buf_put(W->out, m); for (int32_t t = 0; t < m; t++) buf_put(W->out, W->rem[t]); }
            }
        }
    }
}
static void run_pool(Pool *P, pthread_t *th) {
    P->next = P->lo;
    for (int t = 0; t < P->nth; t++) pthread_create(&th[t], NULL, worker, &P->W[t]);
    for (int t = 0; t < P->nth; t++) pthread_join(th[t], NULL);
}
/* insert, in order, every remainder of outs[0..n) (from position *pi, *pj on) whose leading column (its first entry)
   is not yet a pivot; the others still reduce against a pivot row inserted in this step and are appended to *next for
   another parallel round. With stop > 0, return 0 (and the position reached) as soon as *next holds `stop` entries;
   with stop = 0 go to the end, and reduce here with sp_insert any row that would take *next past `hard` entries.
   Returns 1 when outs[0..n) is used up. */
static int settle(Space *S, Buf *outs, int64_t n, int64_t *pi, int64_t *pj, Buf *next, int64_t *nnext, double stop, double hard) {
    for (int64_t i = *pi; i < n; i++) {
        Buf *b = &outs[i];
        for (int64_t j = (i == *pi ? *pj : 0); j < b->n; j += 1 + b->a[j]) {
            int32_t m = b->a[j], *x = b->a + j + 1;
            if (S->len[x[0]] == 0 || (stop == 0 && next->n + m > hard)) sp_insert(S, x, m);
            else {
                buf_put(next, m); for (int32_t t = 0; t < m; t++) buf_put(next, x[t]); (*nnext)++;
                if (stop > 0 && next->n >= stop) { *pi = i; *pj = j + 1 + m; return 0; }
            }
        }
        b->n = 0;
        if (b->cap > (1 << 14)) { free(b->a); b->a = NULL; b->cap = 0; }
    }
    *pi = n; *pj = 0;
    return 1;
}
int64_t hs_gen_par2(Hit *H, int r, int nth, double progress, double budget, const char *ckpt, double every,
                    double age, int64_t lo0, int64_t rows_done0);
static int64_t binom(int64_t n, int64_t r) {
    if (r < 0 || n < r) return 0;
    int64_t b = 1;
    for (int64_t i = 1; i <= r; i++) b = b * (n - r + i) / i;
    return b;
}
int64_t hs_gen_par(Hit *H, int r, int nth, double progress, double budget) {
    return hs_gen_par2(H, r, nth, progress, budget, NULL, 0, 0, 0, 0);
}
/* hs_gen_par that starts at prefix `lo0` of the stage (rows_done0 rows already in) and, with ckpt != NULL, writes a
   checkpoint (hs_save) after a batch whenever `every` seconds have passed since the last one (`age` seconds had
   passed when the call began). */
int64_t hs_gen_par2(Hit *H, int r, int nth, double progress, double budget, const char *ckpt, double every,
                    double age, int64_t lo0, int64_t rows_done0) {
    int k = H->k, n = H->N - r;
    g_ck_age = age;
    if (k < 3 || nth < 1) return hs_gen(H, r);
    H->ngen = 0;
    if (n < k) return 0;
    Space *S = H->S;
    Pool P = {0};
    P.nth = nth; pthread_mutex_init(&P.mu, NULL);
    P.plen = k >= 4 ? 3 : 2;
    P.pre = malloc((size_t)n * n * (P.plen == 3 ? n : 1) * sizeof(int[3]));
    for (int a = 1; a <= n - (k - 1); a++)
        for (int b = 1; a + b <= n - (k - 2); b++) {
            if (P.plen == 2) { P.pre[P.npre][0] = a; P.pre[P.npre][1] = b; P.npre++; continue; }
            for (int c = 1; a + b + c <= n - (k - 3); c++) { P.pre[P.npre][0] = a; P.pre[P.npre][1] = b; P.pre[P.npre][2] = c; P.npre++; }
        }
    int64_t rows_total = binom(n - 1, k - 1);
    P.W = calloc((size_t)nth, sizeof(Work));
    for (int t = 0; t < nth; t++) {
        Work *W = &P.W[t];
        W->H = H; W->r = r; W->k = k;
        W->ws = calloc((size_t)S->nwords, sizeof(uint64_t));
        W->inheap = calloc((size_t)S->nwords, 1);
        W->heap = malloc((size_t)S->nwords * sizeof(int64_t));
        W->rem = malloc((size_t)(S->ncols + 64) * sizeof(int32_t));
    }
    int64_t maxbatch = 64 * nth, batch = 4 * nth, nouts = maxbatch;
    double cap = (budget > 0 ? budget : 256) * 1e6 / sizeof(int32_t);   /* budget in int32 entries */
    P.bouts = calloc((size_t)nouts, sizeof(Buf));
    P.routs = calloc((size_t)nouts, sizeof(Buf));
    pthread_t *th = malloc((size_t)nth * sizeof(pthread_t));
    double t0 = wall(), last = t0, tA = 0, tB = 0;
    int64_t done = rows_done0, rounds = 0;
    double lastck = t0 - age;
    Buf next = {0};
    g_pool = &P;
    int64_t bhi = 0;
    for (int64_t lo = lo0; lo < P.npre; lo = bhi) {
        double ta = wall();
        bhi = lo + batch < P.npre ? lo + batch : P.npre;
        P.mode = 0; P.lo = lo; P.hi = bhi; P.outs = P.bouts;
        for (int t = 0; t < nth; t++) P.W[t].nz = 0;
        run_pool(&P, th);
        for (int t = 0; t < nth; t++) done += P.W[t].nz;
        double tb = wall(); tA += tb - ta;
        double held = 0;
        for (int64_t i = 0; i < P.hi - P.lo; i++) held += P.outs[i].n;
        if (held > cap && batch > nth) batch = batch / 2 > nth ? batch / 2 : nth;
        else if (held < cap / 4 && batch < maxbatch) batch = 2 * batch < maxbatch ? 2 * batch : maxbatch;
        int64_t nb = bhi - lo, pi = 0, pj = 0;
        for (int fin = 0; !fin; ) {     /* settle the batch; whenever the queue is full, empty it in parallel rounds */
            int64_t npend = 0; next.n = 0;
            tb = wall();
            fin = settle(S, P.bouts, nb, &pi, &pj, &next, &npend, cap / 2, 0);
            tB += wall() - tb;
            while (npend) {             /* a round: reduce the queued remainders in parallel, then settle them */
                rounds++;
                Buf cur = next; next = (Buf){0};
                P.pend = cur; P.npend = npend;
                P.poff = malloc((size_t)npend * sizeof(int64_t));
                for (int64_t j = 0, o = 0; j < npend; j++) { P.poff[j] = o; o += 1 + cur.a[o]; }
                P.chunk = (npend + nouts - 1) / nouts;
                int64_t nch = (npend + P.chunk - 1) / P.chunk, ri = 0, rj = 0;
                ta = wall();
                P.mode = 1; P.lo = 0; P.hi = nch; P.outs = P.routs;
                run_pool(&P, th);
                free(P.poff); free(cur.a);
                tb = wall(); tA += tb - ta;
                npend = 0;
                settle(S, P.routs, nch, &ri, &rj, &next, &npend, 0, cap / 2);
                tB += wall() - tb;
            }
        }
        double now = wall();
        if (ckpt && bhi < P.npre && now - lastck >= every) {
            if (!hs_save(H, ckpt, r, bhi, done)) fprintf(stderr, "  checkpoint to %s FAILED\n", ckpt);
            else if (progress > 0) fprintf(stderr, "  [Sq^%d] checkpoint: %.0f s to write %lld entries\n", r, wall() - now, (long long)S->nnz);
            now = lastck = wall();
        }
        if (progress > 0 && (now - last >= progress || bhi == P.npre)) {
            double el = now - t0, f = rows_total ? (double)(done - rows_done0) / (rows_total - rows_done0 > 0 ? rows_total - rows_done0 : 1) : 1;
            fprintf(stderr, "  [Sq^%d, %d threads] rows %lld of %lld (%.1f%%), rank %lld, stored entries %lld, %.0f s in this stage, about %.0f s left in it\n",
                    r, nth, (long long)done, (long long)rows_total, rows_total ? 100.0 * done / rows_total : 100.0, (long long)S->rank, (long long)S->nnz, el,
                    f > 0 ? el * (1 - f) / f : -1.0);
            fflush(stderr);
            last = now;
        }
    }
    H->ngen = done;
    g_ck_age = wall() - lastck;
    if (progress > 0) fprintf(stderr, "  [Sq^%d] parallel %.1f s, serial %.1f s, %lld extra rounds\n", r, tA, tB, (long long)rounds);
    for (int t = 0; t < nth; t++) { Work *W = &P.W[t]; free(W->ws); free(W->inheap); free(W->heap); free(W->rem); free(W->row.a); }
    for (int64_t i = 0; i < nouts; i++) { free(P.bouts[i].a); free(P.routs[i].a); }
    free(next.a); free(P.bouts); free(P.routs); free(P.W); free(P.pre); free(th);
    pthread_mutex_destroy(&P.mu);
    return H->ngen;
}
