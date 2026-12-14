"""The family W(p,j) = (p+j+2; p+j, 2^j, 1^4) (per 2p+2, vol 4p, a0 = p).  (6,8) = W(2,0).
For each (p, j) in range: certify via Theorem G (sharp onset) whether cap == H_p for ALL t >= 0
(equality on [0, t1 + vol) + both sides S + vol-periodic beyond t1), plus (R) and (Lt).
This is a statement about the (2.7)-capacity sequence of the weight vector; it is a statement about a
symplectic domain only when W(p,j) is realised by a convex toric domain (j <= p-4 monotone; (6,8) non-monotone)."""
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(_H, 'certify_q1_G.py')).read().split('out = []')[0]
__file__ = os.path.join(_H, 'certify_q1_G.py')
exec(compile(src, 'certify_q1_G', 'exec'))
import re, io, contextlib
res = {}
for p in range(2, 13):
    for j in range(0, 9):
        b, bs = p + j + 2, [p + j] + [2] * j + [1, 1, 1, 1]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ok = certify('W(%d,%d)' % (p, j), b, bs, p)
        line = buf.getvalue()
        m = re.search(r'cap=H_p at (\d+)/(\d+) t', line)
        eq = m.group(1) == m.group(2)
        res[(p, j)] = (ok, eq)
        print('W(%2d,%d) = (%d;%s): (L),(R),(Lt) %s; cap == H_p for all t: %s; %s'
              % (p, j, b, ','.join(map(str, bs)), 'CERTIFIED' if ok else 'not certified', eq,
                 line.split('C-m=')[1].split('(L)')[0].strip()), flush=True)
print('\nall certified:', all(v[0] for v in res.values()), '; cap == H_p identically for all:', all(v[1] for v in res.values()))
print('exceptions:', [k for k, v in res.items() if not (v[0] and v[1])])
