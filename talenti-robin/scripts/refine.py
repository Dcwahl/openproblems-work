"""The only positive 'point' values in the n = 40 search are near-ball shapes at large beta, at the bottom levels
(sigma/V > 0.95). The exact ball shows the same discretisation excess on the same mesh, and refining the mesh removes it."""
import numpy as np, json, sys, axi
from search import shapes
res = json.load(open(sys.argv[1]))
flag = sorted({(r['N'], r['shape'], r['beta']) for r in res if r['point'] > 0})
print('flagged at n = 40:', len(flag), 'of', len(res), 'runs:', flag)
for N, shape, beta in flag:
    for n in (40, 80, 140):
        o = axi.rearr_compare(shapes()[shape], N, beta, n=n); b = axi.rearr_compare(lambda th: np.ones_like(th), N, beta, n=n)
        print('N=%2d %s beta=%.3g n=%3d  shape point %+.2e (sigma/V %.3f)  | exact ball on same mesh: point %+.2e' % (N, shape, beta, n, o['point'], o['arg_point'], b['point']), flush=True)
