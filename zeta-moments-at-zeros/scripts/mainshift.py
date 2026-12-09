"""Conjectured main term (Hughes--Pearce-Crump Conj. 1.1) for S(T) = sum_{0<gamma<=T} prod_j zeta(rho + alpha_j), closed form:
M(T) = X(T) + C0 (T-1)/(2pi) - sum_j K_j [(t/2pi)^{1-alpha_j}/(1-alpha_j)]_{t=1}^{T}
  C0  = sum_j zeta'/zeta(1+alpha_j) + d/d delta log A_alpha(delta)|_0
  K_j = zeta(1-alpha_j) prod_{i!=j} zeta(1+alpha_i-alpha_j)/zeta(1+alpha_i) * A_{alpha with alpha_j -> 0}(-alpha_j)
  (the swap term's d/d delta acts only on 1/zeta(1-delta) = -delta + O(delta^2))
  X(T) = (T/2pi) log(T/2pi) as printed, or (T/2pi)(log(T/2pi) - 1) = (1/2pi) int_1^T log(t/2pi) dt + O(1).
A_a(d) = prod_p [y - 1 + prod_i (1 - x_i y)] / [y prod_i (1 - x_i)],  x_i = p^{-1-a_i}, y = p^{-d}  (paper eq. (1.2), rewritten).
Euler products: primes <= 1e7, with the leading p^-2 pair factors summed exactly via zeta(2+.) / zeta'/zeta(2+.)."""
import numpy as np, mpmath as mp, itertools
mp.mp.dps = 25
def _primes(P):
    s = np.ones(P + 1, bool); s[:2] = False
    for i in range(2, int(P**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].astype(np.float64)
PR = _primes(10**7); LP = np.log(PR)
Z = lambda s: complex(mp.zeta(s))
ZLD = lambda s: complex(mp.zeta(s, derivative=1) / mp.zeta(s))

def logA(a, d):
    a = [complex(x) for x in a]; d = complex(d); k = len(a)
    pairs = list(itertools.combinations(range(k), 2))
    out = sum(np.log(Z(2 + a[i] + a[j])) - np.log(Z(2 + a[i] + a[j] + d)) for i, j in pairs) if pairs else 0j
    tot = 0j
    for c0 in range(0, len(PR), 200000):
        l = LP[c0:c0 + 200000]
        x = [np.exp(-(1 + ai) * l) for ai in a]; y = np.exp(-d * l)
        pxy = np.ones_like(y); px = np.ones_like(y)
        for xi in x: pxy *= (1 - xi * y); px *= (1 - xi)
        f = np.log((y - 1 + pxy) / (y * px))
        for i, j in pairs:
            q = x[i] * x[j]; f -= np.log(1 - q * y) - np.log(1 - q)
        tot += f.sum()
    return out + tot

def dlogA0(a):
    """d/d delta log A_a(delta) at 0 = -sum_p log p [1/P - 1 - sum_j x_j/(1-x_j)],  P = prod (1-x_j)."""
    a = [complex(x) for x in a]; k = len(a); pairs = list(itertools.combinations(range(k), 2))
    out = sum(ZLD(2 + a[i] + a[j]) for i, j in pairs) if pairs else 0j   # = -sum_p log p q/(1-q)
    tot = 0j
    for c0 in range(0, len(PR), 200000):
        l = LP[c0:c0 + 200000]
        x = [np.exp(-(1 + ai) * l) for ai in a]
        P = np.ones_like(x[0])
        for xi in x: P *= (1 - xi)
        br = 1 / P - 1 - sum(xi / (1 - xi) for xi in x)
        for i, j in pairs:
            q = x[i] * x[j]; br -= q / (1 - q)
        tot += -(l * br).sum()
    return out + tot

def pieces(alphas, noA=False):
    al = [complex(x) for x in alphas]; k = len(al)
    C0 = sum(ZLD(1 + x) for x in al) + (0 if noA else dlogA0(al))
    K = []
    for j in range(k):
        Kj = Z(1 - al[j])
        for i in range(k):
            if i != j: Kj *= Z(1 + al[i] - al[j]) / Z(1 + al[i])
        if not noA:
            Kj *= np.exp(logA([0 if i == j else al[i] for i in range(k)], -al[j]))
        K.append(Kj)
    return C0, K

def M(T, alphas, C0, K, corrected=True):
    T = np.asarray(T, float); L = np.log(T / (2 * np.pi))
    X = T / (2 * np.pi) * (L - 1 if corrected else L)
    out = X + C0 * (T - 1) / (2 * np.pi)
    for a, Kj in zip(alphas, K):
        a = complex(a); out = out - Kj * ((T / (2 * np.pi))**(1 - a) - (1 / (2 * np.pi))**(1 - a)) / (1 - a)
    return out
