import numpy as np, sys
sys.path.insert(0, '.')
from offline import zeta_shift
from flint import acb, ctx
ctx.prec = 80
rng = np.random.default_rng(5)
ts = np.concatenate([[1000.5, 5000.25], rng.uniform(2000, 1.1e6, 30)])
for a in [0.35, 0.5, 0.8, 1.2]:
    z = zeta_shift(ts, complex(a)); worst = 0
    for i, t in enumerate(ts):
        ref = complex(acb(0.5 + a, float(t)).zeta()); worst = max(worst, abs(z[i] - ref) / abs(ref))
    print(f"a = {a}: max rel err over {len(ts)} heights = {worst:.2e}", flush=True)
