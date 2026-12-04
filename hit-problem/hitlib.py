"""Exact GF(2) linear algebra for the Peterson hit problem.

P_k = F2[x1..xk], |x_i| = 1. The hit subspace A^+ P_k in degree N is spanned by Sq^(2^j)(m) over monomials m of
degree N - 2^j (the Sq^(2^j) generate the Steenrod algebra A). By the Cartan formula and Lucas' theorem,
Sq^r(x^b) = sum of x^(b+c) over vectors c with |c| = r and c_i a bitwise submask of b_i.

Vectors are Python ints used as bitsets over a fixed column order. Elimination keeps one row per leading (highest)
bit, so with columns sorted by ascending weight vector the non-pivot columns of each weight count dim QP_k(omega),
the weight-graded pieces of Kameko and Sum, and the non-pivot columns overall count dim (QP_k)_N."""
from itertools import combinations

def monomials(k, N, positive):
    """exponent vectors of length k summing to N (all entries >= 1 if positive)"""
    lo = 1 if positive else 0
    M = N - k * lo
    if M < 0: return
    for cuts in combinations(range(M + k - 1), k - 1):
        prev, out = -1, []
        for c in cuts:
            out.append(c - prev - 1 + lo); prev = c
        out.append(M + k - 2 - prev + lo)
        yield tuple(out)

def sq_terms(b, r):
    """all c with sum r and c_i a submask of b_i, i.e. the monomials x^(b+c) of Sq^r(x^b)"""
    out, s = [], len(b)
    def rec(i, rem, acc):
        if i == s - 1:
            if rem & ~b[i] == 0: out.append(acc + (rem,))
            return
        sub = b[i]
        while True:
            if sub <= rem: rec(i + 1, rem - sub, acc + (sub,))
            if sub == 0: break
            sub = (sub - 1) & b[i]
    rec(0, r, ())
    return out

def weight(e, length=8):
    """Kameko-Sum weight vector: omega_j = number of exponents with binary digit j-1 equal to 1"""
    return tuple(sum((a >> j) & 1 for a in e) for j in range(length))

class HitSpace:
    """the hit subspace of P_k (or of P_k^+, all exponents >= 1) in degree N, eliminated in a chosen column order"""
    def __init__(self, k, N, positive=False, order="weight"):
        self.k, self.N = k, N
        mons = list(monomials(k, N, positive))
        if order == "weight": mons.sort(key=lambda e: (weight(e), e))
        self.mons = mons
        self.col = {e: i for i, e in enumerate(mons)}
        self.piv = {}
        j = 0
        while 2 * (1 << j) <= N:
            r = 1 << j
            for b in monomials(k, N - r, positive):
                row = 0
                for c in sq_terms(b, r):
                    row ^= 1 << self.col[tuple(x + y for x, y in zip(b, c))]
                self._insert(row)
            j += 1

    def _insert(self, row):
        piv = self.piv
        while row:
            lead = row.bit_length() - 1
            p = piv.get(lead)
            if p is None:
                piv[lead] = row; return True
            row ^= p
        return False

    def dim_Q(self):
        return len(self.mons) - len(self.piv)

    def nonpivots(self):
        return [i for i in range(len(self.mons)) if i not in self.piv]

    def vec(self, terms):
        v = 0
        for e in terms: v ^= 1 << self.col[tuple(e)]
        return v

    def normal_form(self, v, stop=0):
        """reduce all pivot bits >= stop; the result is the canonical representative of v mod hit (+ columns < stop)"""
        out = 0
        while v:
            lead = v.bit_length() - 1
            if lead < stop: break
            if lead in self.piv: v ^= self.piv[lead]
            else: out |= 1 << lead; v ^= 1 << lead
        return out

# ---- the action of GL_k(F2) on P_k, by linear substitutions of the variables ----
def gl_generators(H):
    """three maps (monomial -> bitset) generating GL_k(F2): the transposition (1 2), the cycle (1 2 ... k) and the
    transvection x1 -> x1 + x2. Transpositions and the k-cycle generate S_k; adding one transvection gives GL_k(F2)."""
    k = H.k
    def perm(p):
        def g(e):
            out = [0] * k
            for i, a in enumerate(e): out[p[i]] += a
            return 1 << H.col[tuple(out)]
        return g
    def transvection(e):              # (x1 + x2)^a = sum over bitwise submasks c of a of x1^c x2^(a - c)  (Lucas)
        a1, v, c = e[0], 0, e[0]
        while True:
            v ^= 1 << H.col[(c, e[1] + a1 - c) + tuple(e[2:])]
            if c == 0: break
            c = (c - 1) & a1
        return v
    return [perm((1, 0) + tuple(range(2, k))), perm(tuple(range(1, k)) + (0,)), transvection]

def act(H, g, v):
    """apply a substitution g (given on monomials) to the bitset v"""
    out, i = 0, 0
    while v:
        if v & 1: out ^= g(H.mons[i])
        v >>= 1; i += 1
    return out

def read_poly(path):
    return [tuple(int(x) for x in line.split()) for line in open(path) if line.strip() and not line.startswith("#")]
