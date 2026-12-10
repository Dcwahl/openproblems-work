"""Quick checks for CI (about a minute)."""
import numpy as np
from dirac import DiracFEM, E_upper, dirichlet_upper, conj_bound, af_bound, nu1
import parallelogram, certify

# 1. ||Hu||^2 = ||grad u||^2 + m^2 ||u||^2 + m ||u||^2_boundary on the trial spaces of non-rectangular quadrilaterals
for Q in ([[0, 0], [1.3, 0.1], [0.9, 1.2], [-0.2, 0.7]], [[0, 0], [2, 0], [1.2, 0.5], [0.3, 0.6]]):
    for m in (0.0, 2.5):
        for grade in (False, True):
            d = DiracFEM(Q, 8, grade).identity_defect(m); assert d < 1e-12, d
print("1. quadratic-form identity holds on the trial spaces (relative defect < 1e-12)")

# 2. nu1 solves tan(nu)/nu = -1/t, increases from pi/2 towards pi
ts = [0, 0.1, 1, 10, 100, 1e4]; vs = [nu1(t) for t in ts]
assert all(abs(np.tan(v) / v + 1 / t) < 1e-9 for t, v in zip(ts[1:], vs[1:])) and np.all(np.diff(vs) > 0) and vs[-1] < np.pi
print("2. nu1:", np.round(vs, 6))

# 3. E(m) is nondecreasing in m, stays below lambda_D, and approaches it (Robin-Dirichlet sandwich)
Q = np.array([[0, 0], [1.3, 0.1], [0.9, 1.2], [-0.2, 0.7]]); fem = DiracFEM(Q, 24); lD = dirichlet_upper(Q, 48)
Es = [fem.upper_E(m) for m in (0, 1, 10, 100, 1000)]
assert np.all(np.diff(Es) > 0) and Es[-1] < lD and Es[-1] > 0.99 * lD
print("3. E(m) for m = 0, 1, 10, 100, 1000:", np.round(Es, 4), " lambda_D <=", round(lD, 4))

# 4. square: graded P2 values decrease with the mesh; E(0) and E(5) for the unit square
sq = [[0, 0], [1, 0], [1, 1], [0, 1]]
for m in (0.0, 5.0):
    v = [E_upper(sq, m, n) for n in (8, 16, 32)]; assert v[0] > v[1] > v[2]
    print(f"4. unit square, m={m}: E <= {v[-1]:.6f} (n = 8, 16, 32: {np.round(v, 6)}), bound {conj_bound(sq, m):.6f}")

# 5. parallelogram lemma
for (l, h, th, m) in [(1.0, 1.0, np.pi / 3, 1.0), (2.0, 0.7, 1.0, 0.0), (1.0, 2.0, 0.5, 5.0)]:
    quot, term, E, lem = parallelogram.check(l, h, th, m)
    assert abs(quot[-1] - term) < 1e-5 * term and E <= lem
print("5. parallelogram lemma: trial quotients match the formula; FEM eigenvalues below it")

# 6. all-mass certificates for a few random quadrilaterals
gen = certify.random_quads(7); oks = []
for _ in range(4):
    ok, why, steps, UD = certify.certify(next(gen)); oks.append(ok); print("6.", why, f"({len(steps)} masses up to {steps[-1]:.3g})")
assert all(oks)

# 7. Ingredients of Corollary 3 (parallelograms with w <= h/4)
ts = np.geomspace(1e-3, 1e4, 300); nus = np.array([nu1(t) for t in ts])
nup = 2 * np.sin(nus) ** 2 / (2 * nus - np.sin(2 * nus))                       # nu1' from implicit differentiation
fd = np.array([(nu1(t * (1 + 1e-6)) - nu1(t * (1 - 1e-6))) / (2e-6 * t) for t in ts])
assert np.max(np.abs(nup - fd) / nup) < 1e-5
psi = nus * nup / ts; y = np.pi - nus
assert np.allclose(psi, 2 * np.sin(y) ** 2 * np.tan(y) / (2 * np.pi - 2 * y + np.sin(2 * y))) and np.all(np.diff(psi) < 0)
xs = np.geomspace(1e-3, 1e3, 200)
for m in (0.0, 0.5, 5.0, 500.0):
    assert np.all(np.diff([(np.pi ** 2 - nu1(m * x) ** 2) / x ** 2 for x in xs]) < 0)    # K_m decreasing
rng = np.random.default_rng(0)
for _ in range(1000):                                                            # the m = 0 inequality, before and after clearing denominators
    r, sig = rng.uniform(0.01, 0.25), rng.uniform(0.01, 1.0); u = 1 / sig
    b = ((1 + r) * u - np.sqrt((1 + r) ** 2 * u * u - 4 * r * u)) / 2; a = r * u / b
    assert abs((3 + 8 * r) * b * b - 8 * r * (1 + r) * b + 5 * r * r - (b - r) * ((3 + 8 * r) * b - 5 * r)) < 1e-12
    assert 1 / (4 * b * b) - 1 / (4 * r * r) >= 1 - 1 / (a * a) - 1e-9 * (1 / (b * b))
print("7. Corollary 3 ingredients: nu1' formula, psi nonincreasing, K_m decreasing, m = 0 inequality for r <= 1/4")

# 8. Antunes-Freitas ratio: rectangles are strict local maxima (square)
import subprocess, sys
subprocess.run([sys.executable, "hessian.py", "1", "2"], check=True)
print("all checks passed")
