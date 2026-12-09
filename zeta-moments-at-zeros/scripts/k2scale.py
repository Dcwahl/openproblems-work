import numpy as np, sys
sys.path.insert(0, '.')
from mainshift import pieces, M
D = np.load('shifts2M.npz'); g = D['gamma']
key = lambda a: f"{complex(a).real:+.2f}{complex(a).imag:+.2f}j"
W = 4000
cp = np.unique(np.geomspace(8000, len(g), 14).astype(int)) - 1
sets = [[-0.1, -0.2], [-0.15, -0.2], [0.1, -0.1], [0.2, -0.15], [0.1, 0.2], [-0.1, -0.15, -0.2], [0.1, 0.15, 0.2], [0.25, 0.1, -0.1], [-0.1, -0.15, 0.2, 0.25]]
for al in sets:
    v = np.prod([D[key(a)] for a in al], axis=0); S_ = np.cumsum(v); C0, K = pieces(al)
    E = S_ - v / 2 - M(g, al, C0, K, True)
    em = np.array([E[i - W:i + 1].mean() for i in cp]); x = g[cp] / 2 / np.pi
    lo = -sum(min(0, a) for a in al); lo1 = -min(al)
    cands = {'1/2': 0.5, f'1/2-min a ({0.5+lo1:.2f})': 0.5 + lo1, f'1/2-sum neg ({0.5+lo:.2f})': 0.5 + lo, f'1-sum neg ({1+lo:.2f})': 1 + lo}
    # fit |em| ~ x^p by least squares on log of a running max envelope
    env = np.maximum.accumulate(np.abs(em)); p_env = np.polyfit(np.log(x[3:]), np.log(env[3:]), 1)[0]
    print(f"\n{al}: envelope exponent of window-mean |E| = {p_env:.2f};  E/x^(1/2-sum neg) (Re,Im) at log-spaced T:")
    pp = 0.5 + lo
    print('   ' + ' '.join(f"{e.real/xx**pp:+.3f}{e.imag/xx**pp:+.3f}i" for e, xx in zip(em, x)))
