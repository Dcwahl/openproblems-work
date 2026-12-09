import numpy as np, sys, time, json
from math import factorial, pi
sys.path.insert(0, '.')
from mainterm import coeffs
J = np.load('jets2M.npz'); g = J['gamma']; d = {1: J['d1'], 2: J['d2'], 3: J['d3']}
def Mint(c, T):
    """(1/2pi) int_1^T sum_m c_m log(t/2pi)^m dt, with t = 2pi e^u."""
    def F(u):
        tot = 0
        for m, cm in enumerate(c):
            P = sum((-1)**j * factorial(m) / factorial(m - j) * u**(m - j) for j in range(m + 1))
            tot = tot + cm * P
        return np.exp(u) * tot
    return F(np.log(T / (2 * pi))) - F(np.log(1 / (2 * pi)))
moments = [(1,), (2,), (1, 1), (1, 2), (2, 2), (1, 1, 1), (1, 1, 2), (1, 1, 1, 1)]
checkpoints = [10**3, 10**4, 10**5, 10**6, len(g)]
res = {}
for n in moments:
    t0 = time.time()
    K = 16 if len(n) <= 3 else 12
    c = coeffs(list(n), K=K)
    vals = np.prod([d[x] for x in n], axis=0)
    S = np.cumsum(vals)
    M = Mint(c, g)
    E = S - M
    name = '*'.join(f"z{'\''*x}" for x in n)
    print(f"\n{name}: g(L) coeffs (L^0..): {np.round(c.real, 6)}  [imag {np.abs(c.imag).max():.0e}]  ({time.time()-t0:.0f}s)")
    for N in checkpoints:
        i = N - 1; T = g[i]
        print(f"  N={N:>8} T={T:>11.1f}  S={S[i].real:+.6e}{S[i].imag:+.2e}i  M={M[i]:+.6e}  E/M={E[i].real/M[i]:+.2e}  E/sqrt(T)={E[i].real/np.sqrt(T):+.2f}")
    # error size: RMS of Re E over dyadic blocks, slope vs log T
    blocks = [(2**a, 2**(a + 1)) for a in range(10, 21)]
    rms = [np.sqrt(np.mean(E[lo:min(hi, len(g))].real**2)) for lo, hi in blocks]
    Tm = [g[min(hi, len(g)) - 1] for lo, hi in blocks]
    slope = np.polyfit(np.log(Tm[3:]), np.log(rms[3:]), 1)[0]
    print(f"  RMS(Re E) by dyadic block of zeros: {['%.2g' % x for x in rms]};  growth exponent ~ {slope:.3f}")
    res[name] = dict(c=[[x.real, x.imag] for x in c], rms=rms, Tm=Tm, slope=slope, E_end=[E[-1].real, E[-1].imag], S_end=[S[-1].real, S[-1].imag])
json.dump(res, open('compare_results.json', 'w'), indent=1)
