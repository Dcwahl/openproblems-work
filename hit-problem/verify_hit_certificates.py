"""Stand-alone check of two kinds of degree-108 statements about N. Sum, arXiv:2408.06669v3.

1. Each of his polynomials p_1, ..., p_14 (Subsection 5.2) is hit. The certificate lists pairs (r, z) with

       p_j + sum Sq^r(x^z)  =  (monomials whose weight vector is below (4,4,4,2,2,1)).

2. None of his candidates a_1457, ..., a_1470 (Section 5.1) is admissible. The certificate lists pairs (r, z) with

       a_t + sum Sq^r(x^z)  =  (monomials below (4,4,4,2,2,1)) + (monomials smaller than a_t),

   where "smaller" is the order used by Kameko and Sum: first by weight vector, then by exponent vector, both
   compared left to right. So a_t is congruent, modulo hit elements, to a sum of smaller monomials.

The leftover monomials below (4,4,4,2,2,1) are hit by Singer's criterion, because (4,4,4,2,2,1) is the weight vector of
the minimal spike x1^63 x2^31 x3^7 x4^7 of degree 108.

This file shares no code with the rest of the folder. Sq^r is expanded by the Cartan formula,
Sq^r(x1^z1 ... x5^z5) = sum over r1 + ... + r5 = r of prod_i binom(z_i, r_i) x_i^(z_i + r_i), with the binomial
coefficients taken mod 2 directly.
Usage: python verify_hit_certificates.py   (reads data/sum108_p.txt, data/sum108_a.txt, data/sum108_certificates.txt)"""
from math import comb
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SPIKE_WEIGHT = (4, 4, 4, 2, 2, 1, 0, 0)

def weight(e):
    return tuple(sum((a >> j) & 1 for a in e) for j in range(8))

def sq(r, z):
    """the set of monomials of Sq^r(x^z), mod 2"""
    out = set()
    def rec(i, rem, acc):
        if i == len(z) - 1:
            if rem <= z[i] and comb(z[i], rem) % 2: out.symmetric_difference_update({acc + (z[i] + rem,)})
            return
        for ri in range(min(rem, z[i]) + 1):
            if comb(z[i], ri) % 2: rec(i + 1, rem - ri, acc + (z[i] + ri,))
    rec(0, r, ())
    return out

def read_blocks(name):
    blocks, cur = {}, None
    for line in open(os.path.join(HERE, "data", name)):
        line = line.split("#")[0].strip()
        if not line: continue
        if line[:2] in ("p_", "a_"): cur = blocks.setdefault(line, []); continue
        cur.append(tuple(int(x) for x in line.split()))
    return blocks

def apply(start, cert):
    total = set(start)
    for r, *z in cert:
        assert r & (r - 1) == 0 and sum(z) + r == 108
        total ^= sq(r, tuple(z))
    assert all(sum(e) == 108 for e in total)
    return total

polys = read_blocks("sum108_p.txt")
a = [tuple(int(x) for x in l.split()) for l in open(os.path.join(HERE, "data", "sum108_a.txt"))
     if l.strip() and not l.startswith("#")]
certs = read_blocks("sum108_certificates.txt")

for j in range(1, 15):
    p = polys[f"p_{j}"]
    assert len(set(p)) == len(p) and all(sum(e) == 108 for e in p)
    left = apply(p, certs[f"p_{j}"])
    ok = all(weight(e) < SPIKE_WEIGHT for e in left)
    print(f"p_{j}: {len(p)} terms + {len(certs[f'p_{j}'])} terms Sq^r(x^z) leave {len(left)} monomials, "
          f"all below the spike weight: {ok}")
    assert ok

for t in range(1457, 1471):
    x = a[t - 1]
    left = apply([x], certs[f"a_{t}"])
    key = (weight(x), x)
    ok = x not in left and all(weight(e) < SPIKE_WEIGHT or (weight(e), e) < key for e in left)
    print(f"a_{t} = x^{x}: + {len(certs[f'a_{t}'])} terms Sq^r(x^z) leave {len(left)} monomials, "
          f"all below the spike weight or smaller than a_{t}: {ok}")
    assert ok
print("OK: every p_j is hit, and none of a_1457, ..., a_1470 is admissible")
