"""Least-squares fit of smoothed E/x^0.7 against the separate conductor pieces of the explicit term (alpha = (-0.2, a2)).
Each fitted coefficient should be ~1 if the formula (including its normalisation) is right."""
import numpy as np, sys
sys.argv = [sys.argv[0]]
exec(open('bsweep.py').read().split("print(\"reference coefficients")[0])
for a2 in [1.2, 0.8]:
    v = getz(a1) * getz(a2); cum = np.cumsum(v)
    M = x * (np.log(x) - 1) + C0(a1, a2) * x - K1(a1, a2) * x ** (1 - a1) / (1 - a1)
    e = sm((cum[idx] - M) / x ** pw)[win]
    c, gg, qq, par = coeffs(a2)
    groups = [(1, 1), (3, 3), (4, 4), (5, 5), (7, 8), (9, 12)]
    cols = []
    for lo, hi in groups:
        P = np.zeros(len(T), complex)
        for ch in range(0, len(c), 400):
            cc, gc, qc = c[ch:ch+400], gg[ch:ch+400], qq[ch:ch+400]
            terms = cc[None, :] * np.exp(np.outer(np.log(x), 0.5 + 1j * gc - a1)) / x[:, None] ** pw
            w = np.where(qc == 1, 2.0, 1.0) * ((qc >= lo) & (qc <= hi)); Pz = terms * w[None, :]
            P += np.where(qc[None, :] == 1, Pz.real, Pz).sum(1)
        cols.append(sm(P)[win])
    A = np.array(cols).T
    # fit Re and Im jointly with real coefficients (one per group) plus complex constant
    Ar = np.vstack([np.hstack([A.real, np.ones((len(e), 1)), np.zeros((len(e), 1))]),
                    np.hstack([A.imag, np.zeros((len(e), 1)), np.ones((len(e), 1))])])
    y = np.concatenate([e.real, e.imag])
    coef, *_ = np.linalg.lstsq(Ar, y, rcond=None)
    res = y - Ar @ coef
    print(f"alpha = (-0.2, {a2}): fitted scale per conductor group " + ", ".join(f"q0 {lo}-{hi}: {b:+.2f}" for (lo, hi), b in zip(groups, coef[:len(groups)]))
          + f";  rms {np.sqrt(np.mean((y - y.mean())**2)):.4f} -> {np.sqrt(np.mean(res**2)):.4f}")
