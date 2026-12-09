import numpy as np, sys, json
sys.path.insert(0, '.')
from mainshift import pieces, M
D = np.load('shifts2M.npz'); g = D['gamma']
key = lambda a: f"{complex(a).real:+.2f}{complex(a).imag:+.2f}j"
TESTS = [[0.2], [-0.2], [0.1 + 0.3j], [-0.15], [0.25],
         [0.1, 0.2], [0.15, 0.25], [-0.1, -0.2], [-0.15, -0.2], [0.2, -0.15], [0.1, -0.1],
         [0.1 + 0.3j, 0.1 - 0.3j], [0.2 + 0.5j, 0.2 - 0.5j], [-0.1 + 0.4j, -0.1 - 0.4j], [0.15 + 1j, 0.1],
         [0.1, 0.15, 0.2], [0.15, 0.2, 0.25], [-0.1, -0.15, -0.2], [0.1 + 0.3j, 0.1 - 0.3j, 0.2], [0.25, 0.1, -0.1],
         [0.1, 0.15, 0.2, 0.25], [0.1 + 0.3j, 0.1 - 0.3j, 0.2 + 0.5j, 0.2 - 0.5j], [-0.1, -0.15, 0.2, 0.25]]
edges = np.unique(np.geomspace(3000, len(g), 41).astype(int)) - 1
res = []
for al in TESTS:
    vals = np.prod([D[key(a)] for a in al], axis=0); S = np.cumsum(vals)
    C0, K = pieces(al); C0n, Kn = pieces(al, noA=True)
    variants = {'printed': M(g, al, C0, K, corrected=False), 'corrected': M(g, al, C0, K, True), 'corrected, A=1': M(g, al, C0n, Kn, True)}
    print(f"\nshifts {al}:  C0 = {C0.real:+.5f}{C0.imag:+.5f}j   K = {[complex(round(x.real,5), round(x.imag,5)) for x in K]}")
    T = g[-1]
    for name, Mv in variants.items():
        E = S - Mv
        rms = [np.sqrt(np.mean(np.abs(E[a:b])**2)) for a, b in zip(edges[:-1:8], edges[8::8])]
        print(f"   {name:15s}: E(T_end)/(T/2pi) = {E[-1]/(T/2/np.pi):+.5f}   |E|/sqrt(T) at end {abs(E[-1])/np.sqrt(T):8.2f};  RMS|E| over blocks {['%.3g' % r for r in rms]}")
    # free fit (corrected variant): E ~ dC0 * T/2pi + sum_j dK_j * (-(T/2pi)^{1-a_j}/(1-a_j)), complex coefficients, block increments
    E = S - variants['corrected']
    Tb = g[edges]
    cols = [Tb / (2 * np.pi)] + [-(Tb / (2 * np.pi))**(1 - complex(a)) / (1 - complex(a)) for a in al]
    X = np.stack([np.diff(c) for c in cols], 1); y = np.diff(E[edges])
    w = np.array([np.var(vals[a + 1:b + 1]) * (b - a) for a, b in zip(edges[:-1], edges[1:])]); Wi = 1 / w
    F = X.conj().T @ (X * Wi[:, None]); beta = np.linalg.solve(F, X.conj().T @ (y * Wi)); cov = np.linalg.inv(F)
    chi2 = np.sum(np.abs(y - X @ beta)**2 * Wi) / max(1, len(y) - len(cols))
    se = np.sqrt(np.abs(np.diag(cov)) * max(chi2, 1))
    labels = ['dC0'] + [f'dK{j+1}' for j in range(len(al))]
    print('   free fit of leftover (corrected): ' + ', '.join(f"{l} = {b.real:+.4f}{b.imag:+.4f}j +- {s:.4f}" for l, b, s in zip(labels, beta, se)) + f"   chi2/dof {chi2:.2f}")
    print('   for scale: A-factor effect on C0 = %.4f, on K = %s' % (abs(C0 - C0n), ['%.4f' % abs(a - b) for a, b in zip(K, Kn)]))
    res.append(dict(shifts=[str(a) for a in al], C0=[C0.real, C0.imag], K=[[x.real, x.imag] for x in K],
                    fit=[[b.real, b.imag, s] for b, s in zip(beta, se)], chi2=chi2,
                    E_end={n: [complex(S[-1] - v[-1]).real, complex(S[-1] - v[-1]).imag] for n, v in variants.items()}))
json.dump(res, open('test_shift_results.json', 'w'), indent=1)
