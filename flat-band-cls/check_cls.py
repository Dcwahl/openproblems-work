"""Exact check: compact localized states in the E = 0 flat band of
Mallick & Andreanov, "Flat bands in tight-binding lattices with anisotropic
potentials", arXiv:2409.11336 (Phys. Rev. B, 2025).

The model, in the paper's (z, eta) coordinates, on a strip of odd width L
(|z| <= h = (L-1)/2, open boundary in z, infinite in eta):

    (H psi)(z, eta) = V(z) psi(z, eta) - sum_{(dz, de) in HOPS} psi(z + dz, eta + de)

with V odd, V(-z) = -V(z).
  direction (1,1), paper Eq. (11): HOPS = (+1,0) (-1,0) (+1,+1) (-1,-1)
  direction (3,1), paper Eq. (14): HOPS = (+1,0) (-1,0) (+3,+1) (-3,-1)

Checked here, exactly (rational arithmetic, no floating point):
  A. For every L tried, H psi = 0 has a nonzero finitely supported solution
     (a compact localized state, CLS). It is built from the kernel of the
     Bloch matrix H(x) over Q(x), x = e^{ik}, then verified directly in real
     space, so the Fourier convention cannot hide an error.
  B. Every such CLS reaches row z >= h - (m-1) and row z <= -h + (m-1),
     where m = max |dz|. Checked on the CLS found, and separately by showing
     that no nonzero E = 0 state lives only in rows z <= h - m, or only in
     rows z >= -h + m, inside a finite eta-window (exact rank computation;
     a sanity check, not a proof).

Exit status is nonzero if any check fails.
Run: uv run --with sympy python check_cls.py
"""
from fractions import Fraction
import math
import random
import sys

import sympy as sp
from sympy import QQ
from sympy.polys.matrices import DomainMatrix

x = sp.symbols("x")
K = QQ.frac_field(x)

HOPS = {
    "(1,1)": [(1, 0), (-1, 0), (1, 1), (-1, -1)],
    "(3,1)": [(1, 0), (-1, 0), (3, 1), (-3, -1)],
}


def odd_potential_random(h, rng):
    v = {0: Fraction(0)}
    for z in range(1, h + 1):
        v[z] = Fraction(rng.choice([a for a in range(-6, 7) if a != 0]), rng.choice([1, 2, 3]))
        v[-z] = -v[z]
    return v


def odd_potential_aa(h, lam):
    """Aubry-Andre potential of the paper, Eq. (17), rounded to 6 decimals (still exactly odd)."""
    beta = (1 + 5 ** 0.5) / 2
    v = {0: Fraction(0)}
    for z in range(1, h + 1):
        v[z] = Fraction(round(lam * math.sin(2 * math.pi * beta * z) * 10**6), 10**6)
        v[-z] = -v[z]
    return v


def bloch_matrix(L, V, hops):
    """H(x)[z, z+dz] = -x^(-de), so that (H(x) phi)(z) is the generating function of (H psi)(z, .)
    when phi(z, x) = sum_eta psi(z, eta) x^eta."""
    h = (L - 1) // 2
    idx = {z: i for i, z in enumerate(range(-h, h + 1))}
    rows = [[K.zero] * L for _ in range(L)]
    for z, i in idx.items():
        rows[i][i] = K.convert(sp.Rational(V[z].numerator, V[z].denominator))
        for dz, de in hops:
            if z + dz in idx:
                rows[i][idx[z + dz]] += K.convert(-(x ** (-de)))
    return DomainMatrix(rows, (L, L), K), idx


def cls_from_kernel(L, V, hops):
    H, idx = bloch_matrix(L, V, hops)
    null = H.nullspace()  # rows span the kernel over Q(x)
    dim = null.shape[0]
    if dim == 0:
        return None, 0
    vec = [K.to_sympy(e) for e in null.to_Matrix().row(0)]
    vec = [sp.together(sp.cancel(e)) for e in vec]
    dens = [sp.fraction(e)[1] for e in vec]
    lcm = sp.lcm_list(dens)
    polys = [sp.expand(sp.cancel(e * lcm)) for e in vec]
    # Divide by the gcd of the entries: the result is the primitive CLS. When the kernel over Q(x)
    # is one-dimensional, every CLS is a finite combination of eta-translates of this one.
    g = sp.gcd_list([p for p in polys if p != 0])
    polys = [sp.expand(sp.cancel(p / g)) for p in polys]
    psi = {}
    for z, i in idx.items():
        p = sp.Poly(sp.expand(polys[i] * x ** (4 * L)), x)  # shift so all powers are >= 0
        for (deg,), c in p.terms():
            if c != 0:
                psi[(z, deg - 4 * L)] = Fraction(int(sp.numer(c)), int(sp.denom(c)))
    # make coefficients coprime integers, for readability
    den = math.lcm(*[c.denominator for c in psi.values()])
    psi = {k: c * den for k, c in psi.items()}
    g = math.gcd(*[int(c) for c in psi.values()])
    psi = {k: Fraction(int(c) // g) for k, c in psi.items()}
    return psi, dim


def apply_H(psi, L, V, hops):
    """Real-space H psi on the strip, at every site that could be nonzero."""
    h = (L - 1) // 2
    etas = [e for (_, e) in psi]
    spread = max(abs(de) for _, de in hops)
    out = {}
    for z in range(-h, h + 1):
        for e in range(min(etas) - spread - 1, max(etas) + spread + 2):
            s = V[z] * psi.get((z, e), 0)
            for dz, de in hops:
                if -h <= z + dz <= h:
                    s -= psi.get((z + dz, e + de), 0)
            if s != 0:
                out[(z, e)] = s
    return out


def no_one_sided_state(L, V, hops, window):
    """Claim B, independently, on a finite eta-window: no nonzero E = 0 state supported in rows
    z <= h - m (away from the top edge), and none in rows z >= -h + m (away from the bottom edge).
    Returns None when the strip has no such rows (nothing to test)."""
    h = (L - 1) // 2
    m = max(abs(dz) for dz, _ in hops)
    spread = max(abs(de) for _, de in hops)
    results = []
    for rows_in in ([z for z in range(-h, h + 1) if z <= h - m], [z for z in range(-h, h + 1) if z >= -h + m]):
        if not rows_in:
            return None
        unknowns = [(z, e) for z in rows_in for e in range(window)]
        col = {s: j for j, s in enumerate(unknowns)}
        eqs = []
        for z in range(-h, h + 1):
            for e in range(-spread - 1, window + spread + 1):
                row = [QQ(0)] * len(unknowns)
                if (z, e) in col:
                    row[col[(z, e)]] += QQ(V[z].numerator, V[z].denominator)
                for dz, de in hops:
                    if (z + dz, e + de) in col:
                        row[col[(z + dz, e + de)]] -= QQ(1)
                if any(row):
                    eqs.append(row)
        rank = DomainMatrix(eqs, (len(eqs), len(unknowns)), QQ).rank()
        results.append(rank == len(unknowns))
    return all(results)


def main():
    rng = random.Random(20261202)
    cases = []
    for name in HOPS:
        for L in (3, 5, 7, 9, 11, 15, 21):
            cases.append((name, L, "random odd", odd_potential_random((L - 1) // 2, rng)))
        lam = 5 if name == "(1,1)" else Fraction(8, 5)
        for L in (7, 15, 21):
            cases.append((name, L, f"Aubry-Andre, lambda={lam}", odd_potential_aa((L - 1) // 2, float(lam))))
        cases.append((name, 9, "V = 0", {z: Fraction(0) for z in range(-4, 5)}))

    ok = True
    print("| direction | L | potential | kernel dim over Q(x) | primitive CLS sites | z-range | eta-range | H psi = 0 | touches both z-edges | no one-sided state (window 6) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for name, L, label, V in cases:
        hops = HOPS[name]
        h = (L - 1) // 2
        m = max(abs(dz) for dz, _ in hops)
        psi, dim = cls_from_kernel(L, V, hops)
        if psi is None:
            print(f"| {name} | {L} | {label} | 0 | - | - | - | FAIL: no kernel | - | - |")
            ok = False
            continue
        assert psi and all(c != 0 for c in psi.values()), "empty or zero CLS"
        residual = apply_H(psi, L, V, hops)
        zs = [z for z, _ in psi]
        es = [e for _, e in psi]
        edges = max(zs) >= h - (m - 1) and min(zs) <= -h + (m - 1)
        interior = no_one_sided_state(L, V, hops, window=6) if L <= 15 else "not run"
        good = (not residual) and edges and interior is not False
        ok &= good
        print(f"| {name} | {L} | {label} | {dim} | {len(psi)} | {min(zs)}..{max(zs)} | {min(es)}..{max(es)} | "
              f"{'yes' if not residual else 'NO'} | {'yes' if edges else 'NO'} | "
              f"{ {True: 'yes', False: 'NO', None: 'n/a (no such rows)', 'not run': 'not run'}[interior] } |")

    # The smallest example, printed in full.
    V3 = {-1: Fraction(-1), 0: Fraction(0), 1: Fraction(1)}
    psi3, _ = cls_from_kernel(3, V3, HOPS["(1,1)"])
    print("\nL = 3, direction (1,1), V = (-1, 0, 1): CLS amplitudes psi(z, eta):")
    for (z, e), c in sorted(psi3.items()):
        print(f"  psi({z:+d}, {e:+d}) = {c}")
    expected = {(-1, 0): -1, (-1, 1): -1, (0, 1): 1, (1, 1): 1, (1, 2): 1}
    ok3 = (not apply_H(psi3, 3, V3, HOPS["(1,1)"])) and (psi3 == {k: Fraction(v) for k, v in expected.items()}
                                                       or psi3 == {k: Fraction(-v) for k, v in expected.items()})
    print("  H psi = 0 in real space, and equal to the README example:", ok3)
    ok &= ok3

    print("\nALL CHECKS PASSED" if ok else "\nSOME CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
