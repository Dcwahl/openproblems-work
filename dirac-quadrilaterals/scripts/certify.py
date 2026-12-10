"""Certify the quadrilateral conjecture for ALL masses m >= 0 on given convex quadrilaterals (up to floating point).

E(m) = lambda_1(m)^2 - m^2 is nondecreasing in m (the domain D does not depend on m; the form ||grad u||^2 + m||u||^2_bdry
increases with m), E(m) <= lambda_D(Q) for every m (trial spinor (psi_D, 0)), and the bound f(m) is nondecreasing in m.
Certificate: masses 0 = m_0 < m_1 < ... < m_K with U(m_{k+1}) <= f(m_k) and U_D <= f(m_K), where U(m) >= E(m) and
U_D >= lambda_D are Rayleigh quotients of explicit conforming P2 trial functions. Then for m in [m_k, m_{k+1}]:
E(m) <= E(m_{k+1}) <= U(m_{k+1}) <= f(m_k) <= f(m), and for m >= m_K: E(m) <= lambda_D <= U_D <= f(m_K) <= f(m).
Usage: python certify.py SEED COUNT OUT.json   (random convex quadrilaterals of unit area)"""
import numpy as np, sys, json, time
from dirac import DiracFEM, dirichlet_upper, conj_bound, area_perimeter, is_convex_ccw

def certify(Q, n=24, nD=48, tol=1e-9, max_steps=400):
    fem = DiracFEM(Q, n); UD = dirichlet_upper(Q, nD)
    mk, steps = 0.0, [0.0]
    if fem.upper_E(0.0) > conj_bound(Q, 0.0) * (1 - tol): return False, 'not certified at m = 0', steps, UD
    for _ in range(max_steps):
        fk = conj_bound(Q, mk)
        if UD <= fk * (1 - tol): return True, 'certified for all m >= 0', steps, UD
        step, nxt = max(1.0, mk), None
        while step > 1e-3 * max(1.0, mk):
            if fem.upper_E(mk + step) <= fk * (1 - tol): nxt = mk + step; break
            step /= 2
        if nxt is None: return False, f'stuck at m = {mk:.4g}', steps, UD
        mk = nxt; steps.append(mk)
    return False, 'too many steps', steps, UD

def random_quads(seed):
    rng = np.random.default_rng(seed)
    while True:
        Q = rng.uniform(-1, 1, (4, 2)); c = Q.mean(0); Q = Q[np.argsort(np.arctan2(Q[:, 1] - c[1], Q[:, 0] - c[0]))]
        if not is_convex_ccw(Q, 1e-3): continue
        A, P = area_perimeter(Q); yield Q / np.sqrt(A)

if __name__ == '__main__':
    seed, count, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    res = []
    for Q in random_quads(seed):
        if len(res) >= count: break
        t = time.time(); ok, why, steps, UD = certify(Q)
        res.append(dict(Q=Q.tolist(), certified=bool(ok), status=why, masses=steps, dirichlet_upper=UD, seconds=round(time.time() - t, 2)))
        print(len(res), ok, why, f"{len(steps)} masses up to {steps[-1]:.4g}", flush=True)
        json.dump(res, open(out, 'w'), indent=0)
    print(f"{sum(r['certified'] for r in res)} of {len(res)} certified for all m >= 0")
