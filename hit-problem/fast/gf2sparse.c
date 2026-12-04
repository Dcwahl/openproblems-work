/* Sparse row echelon form over F2 with a dense work row. The leading term of a row is its LARGEST column. Pivot rows
   are stored as int32 arrays in decreasing order; the row being reduced lives in a dense bitset, so cancelling a
   pivot row costs only its length. The set of pivot columns is the set of leading columns of the row space, so it does
   not depend on the order of insertion; normal forms (full reduction) are canonical as well. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int32_t *c; int32_t n; } Row;
typedef struct {
    int32_t ncols;
    Row *piv;
    int64_t rank, nnz, nwords;
    uint64_t *ws;
    int32_t *buf; int64_t cap;
} Space;

static void ensure(Space *S, int64_t need) {
    if (need <= S->cap) return;
    int64_t cap = S->cap ? S->cap : 1024;
    while (cap < need) cap *= 2;
    S->buf = realloc(S->buf, (size_t)cap * sizeof(int32_t));
    S->cap = cap;
}

Space *sp_new(int32_t ncols) {
    Space *S = calloc(1, sizeof(Space));
    S->ncols = ncols;
    S->piv = calloc((size_t)(ncols > 0 ? ncols : 1), sizeof(Row));
    S->nwords = ((int64_t)ncols + 63) / 64 + 1;
    S->ws = calloc((size_t)S->nwords, sizeof(uint64_t));
    ensure(S, (int64_t)ncols + 64);
    return S;
}

void sp_free(Space *S) {
    for (int32_t i = 0; i < S->ncols; i++) free(S->piv[i].c);
    free(S->piv); free(S->ws); free(S->buf); free(S);
}

static inline void flip(uint64_t *ws, int32_t c) { ws[c >> 6] ^= 1ULL << (c & 63); }

/* load cols into the work row; return the word index of the highest possibly-set word (-1 if none) */
static int64_t load(Space *S, const int32_t *cols, int32_t n) {
    int32_t top = -1;
    for (int32_t i = 0; i < n; i++) { flip(S->ws, cols[i]); if (cols[i] > top) top = cols[i]; }
    return top < 0 ? -1 : (top >> 6);
}

/* returns 1 if the row is independent of the stored rows (and stores it), 0 otherwise */
int sp_insert(Space *S, const int32_t *cols, int32_t n) {
    uint64_t *ws = S->ws;
    int64_t w = load(S, cols, n);
    for (;;) {
        while (w >= 0 && ws[w] == 0) w--;
        if (w < 0) return 0;
        int32_t lead = (int32_t)(w * 64 + 63 - __builtin_clzll(ws[w]));
        Row *p = &S->piv[lead];
        if (p->n == 0) {
            int32_t m = 0;
            for (int64_t u = w; u >= 0; u--) {
                uint64_t x = ws[u];
                while (x) { int b = 63 - __builtin_clzll(x); S->buf[m++] = (int32_t)(u * 64 + b); x &= ~(1ULL << b); }
                ws[u] = 0;
            }
            p->c = malloc((size_t)m * sizeof(int32_t));
            memcpy(p->c, S->buf, (size_t)m * sizeof(int32_t));
            p->n = m; S->rank++; S->nnz += m;
            return 1;
        }
        for (int32_t i = 0; i < p->n; i++) flip(ws, p->c[i]);
    }
}

int64_t sp_insert_batch(Space *S, const int32_t *flat, const int64_t *offs, int64_t nrows) {
    int64_t new_ = 0;
    for (int64_t r = 0; r < nrows; r++) new_ += sp_insert(S, flat + offs[r], (int32_t)(offs[r + 1] - offs[r]));
    return new_;
}

/* full reduction: the surviving (non-pivot) columns of v + (row space), decreasing, written to out */
int32_t sp_normal_form(Space *S, const int32_t *cols, int32_t n, int32_t *out) {
    uint64_t *ws = S->ws;
    int64_t w = load(S, cols, n);
    int32_t no = 0;
    for (;;) {
        while (w >= 0 && ws[w] == 0) w--;
        if (w < 0) return no;
        int32_t lead = (int32_t)(w * 64 + 63 - __builtin_clzll(ws[w]));
        Row *p = &S->piv[lead];
        if (p->n == 0) { out[no++] = lead; flip(ws, lead); continue; }
        for (int32_t i = 0; i < p->n; i++) flip(ws, p->c[i]);
    }
}

int sp_is_pivot(Space *S, int32_t c) { return S->piv[c].n > 0; }
int64_t sp_rank(Space *S) { return S->rank; }
int64_t sp_nnz(Space *S) { return S->nnz; }
void sp_pivot_mask(Space *S, uint8_t *mask) { for (int32_t i = 0; i < S->ncols; i++) mask[i] = S->piv[i].n > 0; }
int32_t sp_row_len(Space *S, int32_t c) { return S->piv[c].n; }
void sp_get_row(Space *S, int32_t c, int32_t *out) { memcpy(out, S->piv[c].c, (size_t)S->piv[c].n * sizeof(int32_t)); }

/* the functional dual to the non-pivot column c: 1 on c, 0 on the other non-pivot columns, vanishing on every stored
   row (hence on the row space): pivots in increasing order, f(l) = sum of f over the other entries of row l */
void sp_dual(Space *S, int32_t c, uint8_t *f) {
    memset(f, 0, (size_t)S->ncols);
    f[c] = 1;
    for (int32_t l = 0; l < S->ncols; l++) {
        Row *p = &S->piv[l];
        if (!p->n) continue;
        uint8_t par = 0;
        for (int32_t i = 1; i < p->n; i++) par ^= f[p->c[i]];
        f[l] = par;
    }
}
