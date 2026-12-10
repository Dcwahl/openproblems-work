"""Shape search: Robin torsion function on domains of revolution in R^N vs the ball of equal volume.
For each shape, N and beta, reports (axi.rearr_compare):
  point = max_sigma psi_O^*(sigma)/psi_B^*(sigma) - 1     (pointwise comparison, OP1 for f = 1; > 0 means a violation)
  conc  = max_sigma int_0^sigma psi_O^* / int_0^sigma psi_B^* - 1   (Proposition 1 condition; > 0 means OP2 fails)
  maxratio = max psi_O / max psi_B
usage: search.py N1,N2,... n OUT.json"""
import numpy as np, json, sys
import axi
def ray(inside, c=(0.0, 0.0)):
    """R(theta) of a shape star-shaped about c, given inside(x, rho); the shape is shifted so that c is the origin"""
    def R(th):
        lo = np.zeros_like(th); hi = np.full_like(th, 10.0)
        for _ in range(60):
            mid = (lo + hi) / 2; ok = inside(c[0] + mid * np.cos(th), c[1] + mid * np.sin(th))
            lo = np.where(ok, mid, lo); hi = np.where(ok, hi, mid)
        return lo
    return R
def shapes():
    S = {}
    for a in (0.25, 0.4, 0.6, 0.8, 1.25, 1.7, 2.5, 4.0):
        S[f'spheroid{a}'] = ray(lambda x, r, a=a: (x / a) ** 2 + r ** 2 < 1)
    for h in (0.2, 0.4, 0.7, 1.0, 1.5, 2.5, 4.0):
        S[f'cyl{h}'] = ray(lambda x, r, h=h: (abs(x) < h) & (r < 1))
    for h in (0.4, 1.0, 2.0, 4.0):
        S[f'dcone{h}'] = ray(lambda x, r, h=h: abs(x) / h + r < 1)
    for p in (4, 8):
        S[f'supq{p}'] = ray(lambda x, r, p=p: x ** p + r ** p < 1)
    S['halfball'] = ray(lambda x, r: (x > 0) & (x * x + r * r < 1), c=(0.42, 0.0))
    S['cone'] = ray(lambda x, r: (x > 0) & (r < 1 - x), c=(0.25, 0.0))
    S['cap'] = ray(lambda x, r: (x > 0.5) & (x * x + r * r < 1), c=(0.7, 0.0))
    for a in (0.3, 0.6):
        S[f'peanut{a}'] = lambda th, a=a: 1 + a * np.cos(2 * th)
        S[f'pear{a}'] = lambda th, a=a: 1 + a * np.cos(3 * th) / 2
    return S
if __name__ == '__main__':
    Ns = [int(x) for x in sys.argv[1].split(',')]; n = int(sys.argv[2]); out = sys.argv[3]
    betas = np.geomspace(0.03, 30, 13); res = []
    for N in Ns:
        for name, Rf in shapes().items():
            rows = []
            for beta in betas:
                rows.append(dict(N=N, shape=name, beta=float(beta), **axi.rearr_compare(Rf, N, beta, n=n)))
            res += rows
            bp = max(rows, key=lambda r: r['point']); bc = max(rows, key=lambda r: r['conc']); bm = max(rows, key=lambda r: r['maxratio'])
            print('N=%2d %-12s point %+.2e (beta %.3g, sigma/V %.2f)  conc %+.2e (beta %.3g)  max-ratio %.4f (beta %.3g)'
                  % (N, name, bp['point'], bp['beta'], bp['arg_point'], bc['conc'], bc['beta'], bm['maxratio'], bm['beta']), flush=True)
    json.dump(res, open(out, 'w'), indent=0)
