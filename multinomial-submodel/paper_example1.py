"""Exact risks (30 digits) for Sheena's Example 1 (arXiv:1906.05461v2, Section 4): a 2 x 100 table.
  Ex1-1: all m_ij = 1/200 (c1 = c2 = 1/2).
  Ex1-2: m_1j = 1/1000, m_2j = 9/1000 (c1 = 1/10). The arXiv text prints 1/2000, 9/2000, j = 1..200, which does not
         fit J = 100; this reading is the one that reproduces the paper's simulated risks.
Risks conditional on both group counts nonzero, as in the paper. Given group counts (a, b), each cell count in group
i is Binomial(a or b, 1/100), so the risks are finite binomial sums.
Usage: python paper_example1.py [n ...]   (default: the sample sizes of the paper's tables)
       python paper_example1.py --crossover NMAX   (the n in 2..NMAX where the submodel's risk is higher, as ranges)
       python paper_example1.py --printed   (Ex1-2 at n = 100 read literally as printed: 200 cells per group)"""
import sys
import mpmath as mp
mp.mp.dps = 30
def ED_table(nmax, J=100):
    """E[(Y/k) log(Y/(k p))] for Y ~ Bin(k, p), p = 1/J, k = 0..nmax, by the recursion over k of the pmf."""
    p = mp.mpf(1) / J
    out = [mp.mpf(0)]
    for k in range(1, nmax + 1):
        pmf = (1 - p) ** k            # y = 0
        tot = mp.mpf(0)
        for y in range(1, k + 1):
            pmf = pmf * (k - y + 1) / y * p / (1 - p)
            tot += pmf * (mp.mpf(y) / k) * mp.log(mp.mpf(y) / (k * p))
        out.append(tot)
    return out

def risks(n, c1, E, J=100):
    """(full, sub) risks for two groups of J equally likely cells, group sums c1 and 1 - c1"""
    c2 = 1 - c1
    full = sub = Z = mp.mpf(0)
    w = (1 - c1) ** n                  # a = 0
    for a in range(1, n):
        w = w * (n - a + 1) / a * c1 / c2
        b = n - a
        Ea, Eb = J * E[a], J * E[b]
        sub += w * (c1 * Ea + c2 * Eb)
        full += w * ((mp.mpf(a) / n) * (Ea + mp.log(mp.mpf(a) / (n * c1))) +
                     (mp.mpf(b) / n) * (Eb + mp.log(mp.mpf(b) / (n * c2))))
        Z += w
    return full / Z, sub / Z

def ranges(ns):
    out = []
    for n in ns:
        if out and out[-1][1] == n - 1: out[-1][1] = n
        else: out.append([n, n])
    return ", ".join(f"{a}..{b}" if a < b else str(a) for a, b in out)

if __name__ == "__main__" and sys.argv[1:2] == ["--printed"]:
    f, s = risks(100, mp.mpf(1) / 10, ED_table(100, J=200), J=200)
    print(f"Ex1-2 as printed (m_1j = 1/2000, m_2j = 9/2000, 200 cells each), n = 100: full {mp.nstr(f, 6)}  "
          f"sub {mp.nstr(s, 6)}   (paper's simulation: 0.800707, 0.804596)")
elif __name__ == "__main__" and sys.argv[1:2] == ["--crossover"]:
    nmax = int(sys.argv[2]); E = ED_table(nmax)
    for name, c1 in (("Ex1-1", mp.mpf(1) / 2), ("Ex1-2", mp.mpf(1) / 10)):
        worse = [n for n in range(2, nmax + 1) if (lambda fs: fs[1] > fs[0])(risks(n, c1, E))]
        print(f"{name}: submodel risk higher exactly for n in {ranges(worse)} (n = 2..{nmax})", flush=True)
elif __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1:]] or [100, 200, 300, 400, 500, 1000, 2000]
    E = ED_table(max(ns))
    for name, c1 in (("Ex1-1", mp.mpf(1) / 2), ("Ex1-2", mp.mpf(1) / 10)):
        for n in ns:
            f, s = risks(n, c1, E)
            print(f"{name} n={n}: full {mp.nstr(f, 10)}  sub {mp.nstr(s, 10)}  sub/full {mp.nstr(s / f, 6)}  "
                  f"{'SUB WORSE' if s > f else 'sub better'}", flush=True)
