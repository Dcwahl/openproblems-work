"""Exact checks for the multinomial m-aggregation submodel (Sheena, Information Geometry 2025; arXiv:1906.05461).

Risk = E D[m_hat : m] with D[q : m] = sum_i q_i log(q_i / m_i) (Sheena's convention), conditional on every group
count being nonzero (Sheena's convention), unless stated otherwise.
  full model:  m_hat_ij = X_ij / n
  submodel:    m_hat_ij = c_i X_ij / X_i.   (c_i = m_i. known)

Example A: four cells in two groups of two, all m_ij = 1/4, n = 3. Exact enumeration (sympy).
Example B: ten cells in two groups of five, all m_ij = 1/10, n = 10. Exact enumeration of all 92378 outcomes (mpmath,
50 digits), cross-checked by binomial sums, plus a bound that makes the comparison hold for ANY choice of the
submodel estimate when a group is empty.
"""
import itertools
import sympy as sp
import mpmath as mpm

def compositions(n, k):
    """All k-tuples of nonnegative integers summing to n."""
    for cuts in itertools.combinations(range(n + k - 1), k - 1):
        prev, out = -1, []
        for c in cuts:
            out.append(c - prev - 1); prev = c
        out.append(n + k - 2 - prev)
        yield tuple(out)

def risks_exact(n, groups, m, D, pmf, zero, num, conditional=True):
    """Return (full, sub, P(all groups nonempty)), summing over all outcomes x of Multinomial(n, m)."""
    k = sum(groups)
    c = []; s = 0
    for g in groups:
        c.append(sum(m[s:s + g])); s += g
    full = sub = Z = zero
    for x in compositions(n, k):
        tot, s = [], 0
        for g in groups:
            tot.append(sum(x[s:s + g])); s += g
        if conditional and min(tot) == 0:
            continue
        w = pmf(x)
        q_full = [num(xi) / n for xi in x]
        q_sub, s = [], 0
        for gi, g in enumerate(groups):
            q_sub += [c[gi] * num(xi) / tot[gi] for xi in x[s:s + g]]; s += g
        full += w * D(q_full); sub += w * D(q_sub); Z += w
    return full / Z, sub / Z, Z

# ---------------- Example A (exact, symbolic) ----------------
mA = [sp.Rational(1, 4)] * 4
def D_sym(q):
    return sum(qi * sp.log(qi / mi) for qi, mi in zip(q, mA) if qi != 0)
def pmf_sym(x):
    return sp.factorial(3) / sp.prod([sp.factorial(xi) for xi in x]) * sp.prod([mi**xi for mi, xi in zip(mA, x)])
def risksA():
    full = sub = Z = sp.Integer(0)
    for x in compositions(3, 4):
        t1, t2 = x[0] + x[1], x[2] + x[3]
        if t1 == 0 or t2 == 0:
            continue
        w = pmf_sym(x)
        q_full = [sp.Rational(xi, 3) for xi in x]
        q_sub = [sp.Rational(1, 2) * sp.Rational(xi, t1) for xi in x[:2]] + \
                [sp.Rational(1, 2) * sp.Rational(xi, t2) for xi in x[2:]]
        full += w * D_sym(q_full); sub += w * D_sym(q_sub); Z += w
    return sp.simplify(sp.expand_log(full / Z, force=True)), sp.simplify(sp.expand_log(sub / Z, force=True)), Z
fA, sA, ZA = risksA()
l2, l3 = sp.log(2), sp.log(3)
assert ZA == sp.Rational(3, 4)
assert sp.simplify(fA - (sp.Rational(7, 3) * l2 - l3)) == 0, fA
assert sp.simplify(sA - sp.Rational(3, 4) * l2) == 0, sA
# sub - full = log 3 - (19/12) log 2 > 0  <=>  3^12 > 2^19
assert 3**12 == 531441 and 2**19 == 524288 and 3**12 > 2**19
print(f"Example A: full risk = (7/3) log 2 - log 3 = {float(fA):.9f}; sub risk = (3/4) log 2 = {float(sA):.9f}; "
      f"sub/full = {float(sA / fA):.6f}. Sub is worse because 3^12 = 531441 > 2^19 = 524288.")

# ---------------- Example B (exact enumeration, 50 digits) ----------------
mpm.mp.dps = 50
mB = [mpm.mpf(1) / 10] * 10
logfact = [mpm.log(mpm.factorial(i)) for i in range(11)]
def D_mp(q):
    return mpm.fsum(qi * mpm.log(qi / mi) for qi, mi in zip(q, mB) if qi != 0)
def pmf_mp(x):
    return mpm.exp(logfact[10] - mpm.fsum(logfact[xi] for xi in x) + sum(x) * mpm.log(mpm.mpf(1) / 10))
fB, sB, ZB = risks_exact(10, (5, 5), mB, D_mp, pmf_mp, mpm.mpf(0), mpm.mpf)
assert abs(ZB - (1 - mpm.mpf(2) ** -9)) < mpm.mpf(10) ** -40

# cross-check by binomial sums: given group counts (a, b), each cell count in a group is Binomial(a, 1/5)
def ED_cell(k, p):
    return mpm.fsum(mpm.binomial(k, y) * p**y * (1 - p)**(k - y) * (mpm.mpf(y) / k) * mpm.log(mpm.mpf(y) / (k * p))
                    for y in range(1, k + 1))
num_f = num_s = Zs = mpm.mpf(0)
for a in range(1, 10):
    b = 10 - a
    w = mpm.binomial(10, a) / mpm.mpf(2) ** 10
    Ea, Eb = 5 * ED_cell(a, mpm.mpf(1) / 5), 5 * ED_cell(b, mpm.mpf(1) / 5)
    num_s += w * (Ea + Eb) / 2
    num_f += w * ((mpm.mpf(a) / 10) * (Ea + mpm.log(mpm.mpf(a) / 5)) + (mpm.mpf(b) / 10) * (Eb + mpm.log(mpm.mpf(b) / 5)))
    Zs += w
assert abs(num_f / Zs - fB) < mpm.mpf(10) ** -40 and abs(num_s / Zs - sB) < mpm.mpf(10) ** -40

# Convention-free: whatever the submodel does when a group is empty, its unconditional risk is >= ZB*sB (D >= 0),
# while the full model's is <= ZB*fB + (1 - ZB)*log(10), since D[q : m] <= log(1/min m) = log 10.
margin = ZB * (sB - fB) - (1 - ZB) * mpm.log(10)
assert margin > mpm.mpf('0.002')
print(f"Example B: full risk = {mpm.nstr(fB, 12)}; sub risk = {mpm.nstr(sB, 12)}; sub/full = {mpm.nstr(sB / fB, 7)}; "
      f"P(a group is empty) = 2^-9. Unconditional margin, for any rule on empty groups: >= {mpm.nstr(margin, 6)} > 0.")
print("OK")
