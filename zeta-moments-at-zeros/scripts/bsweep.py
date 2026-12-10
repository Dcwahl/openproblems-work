"""k = 2, case B: alpha = (a1, a2), a1 = -0.2 < 0 < a2.  Test Gemini's heuristic explicit term
  P(T) = zeta(1-a1+a2) sum_{q0} 1/phi(q0) sum*_{psi mod q0} tau(conj psi) sum_{rho_psi} q0^{rho_psi-1-a2} E_psi(rho_psi-a1) L(rho_psi-a1,psi) x^{rho_psi-a1}/(rho_psi-a1),
  E_psi(rho-a1) = prod_{p !| q0} (1 - (conj psi(p) p^{rho-1-a2} - p^{-1+a1-a2})/(p-1)),
against E(T) = S(T) - M(T), smoothed in log T (Gaussian, width 0.02), normalised by x^{1/2-a1}.  Re E <-> even psi, Im E <-> odd psi."""
import numpy as np, mpmath as mp, sys
from math import gcd
from flint import acb, ctx
ctx.prec = 64
a1 = -0.2; Hz = 100.0; sig = 0.02
D = np.load('shifts2M.npz'); D2 = np.load('shifts2M_b.npz'); g = D['gamma']
key = lambda a: f"{a:+.2f}+0.00j"
getz = lambda a: D[key(a)] if key(a) in D.files else D2[key(a)]
LZ = np.load(sys.argv[1] if len(sys.argv) > 1 else 'lzeros_Q12_H100.npz')
Lq, Ll, Lpar, Lg, LL, Ltau = LZ['q0'], LZ['l'], LZ['parity'], LZ['gamma'], LZ['L'], LZ['tau']
tabs = {tuple(k): v for k, v in zip(LZ['tab_keys'], LZ['tab_vals'])}
phi = lambda n: sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)
def primes(K):
    s = np.ones(K + 1, bool); s[:2] = False
    for i in range(2, int(K**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
PR7 = primes(10**7).astype(float); LP7 = np.log(PR7)
PR = primes(10**5); LPR = np.log(PR.astype(float))
zf = lambda s: complex(mp.zeta(s)); zld = lambda s: complex(mp.zeta(s, derivative=1) / mp.zeta(s))
def C0(b1, b2):
    x1, x2 = PR7 ** (-1 - b1), PR7 ** (-1 - b2)
    return zld(1 + b1) + zld(1 + b2) - (LP7 * x1 * x2 / ((1 - x1) * (1 - x2))).sum()
def K1(b1, b2):
    p = PR7
    return zf(1 - b1) * zf(1 - b1 + b2) / zf(1 + b2) * np.exp(np.log((1 - 1/p - p**(-1-b2) + p**(-2+b1-b2)) / ((1 - 1/p) * (1 - p**(-1-b2)))).sum())
# zeta zeros up to Hz (gamma > 0); with conjugates they give 2 Re
zg = g[g <= Hz]
def coeffs(a2):
    """all (psi, rho_psi) coefficients c and ordinates; zeta part listed for gamma > 0 only, flagged."""
    cs, gs, qs, pars = [], [], [], []
    zr = zf(1 - a1 + a2)
    # q0 = 1
    rho = 0.5 + 1j * zg
    E = np.exp(np.log(1 - (np.exp(np.outer(rho - 1 - a2, LPR)) - PR ** (-1.0 + a1 - a2)) / (PR - 1)).sum(1))
    Lv = np.array([complex(acb(0.5 - a1, t).zeta()) for t in zg])
    cs.append(zr * E * Lv / (rho - a1)); gs.append(zg); qs.append(np.ones(len(zg), int)); pars.append(np.zeros(len(zg), int))
    for q0 in np.unique(Lq):
        sel = Lq == q0; ph = phi(int(q0)); mask = PR % q0 != 0; p = PR[mask]; lp = LPR[mask]
        for l in np.unique(Ll[sel]):
            s2 = sel & (Ll == l); tab = tabs[(int(q0), int(l))]
            cb = np.conj(tab[p % q0])
            rho = 0.5 + 1j * Lg[s2]
            E = np.exp(np.log(1 - (cb[None, :] * np.exp(np.outer(rho - 1 - a2, lp)) - p ** (-1.0 + a1 - a2)) / (p - 1)).sum(1))
            c = zr * Ltau[s2] / ph * np.exp((rho - 1 - a2) * np.log(q0)) * E * LL[s2] / (rho - a1)
            cs.append(c); gs.append(Lg[s2]); qs.append(Lq[s2]); pars.append(Lpar[s2])
    return [np.concatenate(z) for z in (cs, gs, qs, pars)]

lT = np.linspace(np.log(1500), np.log(g[-1]), 8000); T = np.exp(lT); x = T / (2 * np.pi); dl = lT[1] - lT[0]
idx = np.searchsorted(g, T, 'right') - 1
kh = int(4 * sig / dl); ker = np.exp(-0.5 * (np.arange(-kh, kh + 1) * dl / sig) ** 2); ker /= ker.sum()
sm = lambda f: np.convolve(f, ker, 'valid')
lTv = lT[kh:-kh]; win = lTv >= np.log(3000)
pw = 0.5 - a1
def report(name, e, p):
    out = []
    for part in (np.real, np.imag):
        ee, pp = part(e)[win], part(p)[win]; ee = ee - ee.mean(); pp = pp - pp.mean()
        corr = (ee @ pp) / np.sqrt((ee @ ee) * (pp @ pp)); beta = (ee @ pp) / (pp @ pp)
        out.append(f"corr {corr:+.3f} rms {np.sqrt(np.mean(ee**2)):.4f}->{np.sqrt(np.mean((ee - pp)**2)):.4f} fit {beta:+.2f}")
    print(f"   {name:8s} Re: {out[0]}   |   Im: {out[1]}")

print("reference coefficients at alpha = (-0.2, 0.2) [Gemini: zeta 0.0291-0.0946i, chi_-3 -0.0445+0.0563i, chi_-4 -0.0497+0.0496i, chi_5 -0.0351+0.0298i]")
c, gg, qq, pp_ = coeffs(0.2)
for q0, g1 in [(1, 14.134725), (3, 8.039737), (4, 6.020949), (5, 6.648453)]:
    i = np.argmin(np.abs(gg - g1) + 100 * (qq != q0)); print(f"   q0 = {q0}, gamma = {gg[i]:.6f}: c = {c[i]:.4f}")
for a2 in [1.2, 0.8, 0.5, 0.35, 0.25, 0.2]:
    v = getz(a1) * getz(a2); cum = np.cumsum(v)
    M = x * (np.log(x) - 1) + C0(a1, a2) * x - K1(a1, a2) * x ** (1 - a1) / (1 - a1)
    if a2 < 0.75: M = M - K1(a2, a1) * x ** (1 - a2) / (1 - a2)
    e = sm((cum[idx] - M) / x ** pw)
    c, gg, qq, par = coeffs(a2)
    print(f"alpha = ({a1}, {a2}):  C0 = {C0(a1, a2).real:+.5f}, K1 = {K1(a1, a2).real:+.5f};  smoothed E/x^{pw:.1f}: mean Re {e[win].real.mean():+.4f}, Im {e[win].imag.mean():+.4f}")
    for Qc in [1, 4, 8, 12]:
        P = np.zeros(len(T), complex)
        for ch in range(0, len(c), 400):
            cc, gc, qc = c[ch:ch+400], gg[ch:ch+400], qq[ch:ch+400]
            terms = cc[None, :] * np.exp(np.outer(np.log(x), 0.5 + 1j * gc - a1)) / x[:, None] ** pw
            w = np.where(qc == 1, 2.0, 1.0) * (qc <= Qc)          # zeta zeros: gamma>0 only, counted twice via Re
            Pz = (terms * w[None, :])
            P += np.where(qc[None, :] == 1, Pz.real, Pz).sum(1)
        report(f"q0<={Qc}", e, sm(P))
