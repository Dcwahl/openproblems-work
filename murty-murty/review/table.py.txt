"""Recompute Fan-Pomerance's Table 1 (arXiv:2401.10427, Section 2) up to 10^K and compare.

M2(x) = (1/x) sum_{n<=x} w*(n)^2,  S2(x) = (1/x) #{(p,q): lcm(p-1,q-1) <= x},  w*(n) = #{p : p-1 | n}.
#{(p,q): lcm = n} = sum_{d|n} mu(n/d) w*(d)^2, so x*S2(x) = sum_{d<=x} w*(d)^2 * Mertens(x // d).
Also checks sum_{n<=10^5} w*(n)^2 = 2849314 by brute force (Fan-Pomerance print M2(10^5) = 28.49311).
Usage: python table.py K   (K <= 8 needs about 1.3 GB at K = 8)
"""
import sys
import numpy as np

FP = {  # Fan-Pomerance Table 1, as printed
    2: ("9.71", "2.42"), 3: ("15.530", "2.624"), 4: ("21.9128", "2.8175"), 5: ("28.49311", "2.88636"),
    6: ("35.261891", "2.950910"), 7: ("42.1296839", "2.9923851"), 8: ("49.07181351", "3.02166709"),
}

def main(K):
    X = 10 ** K
    isp = np.ones(X + 2, dtype=bool); isp[:2] = False
    for i in range(2, int((X + 1) ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    primes = np.nonzero(isp)[0]
    w = np.zeros(X + 1, dtype=np.uint16)
    for p in primes:
        w[p - 1::p - 1] += 1
    w[0] = 0
    mu = np.ones(X + 1, dtype=np.int8); mu[0] = 0
    for p in primes[primes <= X]:
        mu[p::p] *= -1
        if p * p <= X:
            mu[p * p::p * p] = 0
    mert = np.cumsum(mu, dtype=np.int64)
    w2 = w.astype(np.int64) ** 2
    cum = np.cumsum(w2)
    ok = True
    for k in range(2, K + 1):
        x = 10 ** k
        tot = 0
        for a in range(1, x + 1, 10 ** 7):
            d = np.arange(a, min(x, a + 10 ** 7 - 1) + 1, dtype=np.int64)
            tot += int((w2[d] * mert[x // d]).sum())
        m2, s2 = int(cum[x]), tot  # exact integers: x*M2(x), x*S2(x)
        fm, fs = FP[k]
        # compare to the printed number of decimals: round(m2/x, dec) must equal the printed value
        def agree(num, printed):
            dec = len(printed.split(".")[1])
            return round(num / x, dec) == float(printed)
        am, as_ = agree(m2, fm), agree(s2, fs)
        print(f"10^{k}: x*M2 = {m2}  M2 = {m2 / x:.10f} (FP {fm}: {'ok' if am else 'DIFFERS'})   "
              f"x*S2 = {s2}  S2 = {s2 / x:.10f} (FP {fs}: {'ok' if as_ else 'DIFFERS'})")
        if not as_ or (not am and k != 5):
            ok = False
        if k == 5:
            assert m2 == 2849314 and not am, "expected the known discrepancy at 10^5"
    # brute force at 10^5 straight from the definition
    x = 10 ** 5
    bf = 0
    for n in range(1, x + 1):
        c = 0
        d = 1
        while d * d <= n:
            if n % d == 0:
                c += isp[d + 1]
                if d * d != n:
                    c += isp[n // d + 1]
            d += 1
        bf += c * c
    print(f"brute force: sum_(n<=10^5) w*(n)^2 = {bf}")
    assert bf == 2849314
    assert ok
    print("ALL CHECKS PASSED (only M2(10^5) differs from the printed table: 28.49314 vs 28.49311)")

if __name__ == "__main__":
    main(int(sys.argv[1]))
