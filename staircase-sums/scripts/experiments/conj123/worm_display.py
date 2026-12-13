"""Wormleighton Thm 5.11 first display 'cap(i + lam x) = ehr_Omega(x) + gamma_i' (lam = Omega-perimeter = 2*area)
vs the (club) display. Literal reading: cap(i + lam x) - ehr(x) should be constant in x for each i."""
from fractions import Fraction as Fr
from ech import per_vol, convex_weights, ech_convex, cap_from_seq
from genweights import general_weights, cap_lower_bound
for name, V in {'P(1,1)': [(0, 1), (1, 1), (1, 0)], 'E(3,4)': [(0, 3), (4, 0)]}.items():
    per, vol = per_vol(V); b, bs = convex_weights(V); lam = vol
    c = ech_convex(b, bs, 6000, slack=4); cap = cap_from_seq(c, int(c[-1]) - 1)
    A = Fr(vol, 2)
    ehr = lambda x: A * x * x + Fr(per, 2) * x + 1
    for i in range(min(lam, 3)):
        diffs = [cap[i + lam * x] - ehr(x) for x in range(5, 10)]
        print(name, 'i =', i, ' cap(i+lam x) - ehr(x) for x=5..9:', [str(d) for d in diffs])
# elementary lower bound: LB - S(T) at two far-apart windows (should agree => periodic, bounded)
for name, P in {'E(3,4)': [(0, 0), (4, 0), (0, 3)], 'per6vol8': [(0, 0), (2, 0), (4, 2), (0, 1)]}.items():
    b, bs = general_weights(P); per = 3 * b - sum(bs); vol = b * b - sum(w * w for w in bs)
    for k0 in (6, 40):
        vals = [Fr(cap_lower_bound(b, bs, T, span=2)) - Fr(T * T + per * T, 2 * vol) for T in range(k0 * vol, (k0 + 1) * vol)]
        print(name, f'window T in [{k0}vol,{k0+1}vol): LB - S =', [str(v) for v in vals])
