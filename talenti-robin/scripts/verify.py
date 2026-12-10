"""CI check for talenti-robin (a few minutes). Run from this directory: python verify.py"""
import subprocess, sys, time, numpy as np
def run(args):
    t = time.time(); r = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    out = '\n'.join(l for l in r.stdout.splitlines() if 'Transforming' not in l)
    print('$ python', ' '.join(args), '(%.0f s)' % (time.time() - t)); print(out)
    if r.returncode: print(r.stderr); sys.exit('FAILED: ' + ' '.join(args))
print('1. duality identity'); run(['duality.py'])
print('2. Proposition 2: symbolic sign'); run(['secvar.py'])
print('3. Proposition 2: finite-element check, N = 3 and 5'); run(['secvar.py', '3', '1.0', '70']); run(['secvar.py', '5', '0.5', '70'])
print('4. Remark 3: relaxed profiles'); run(['relax.py'])
print('5. exact shells and two-ball unions'); run(['exact_cases.py'])
print('6. a slice of the shape search (N = 3 and 6, five shapes, three beta)')
import axi
from search import shapes
S = shapes(); worst = -1; worstm = 0
for N in (3, 6):
    for name in ('spheroid0.6', 'cyl1.0', 'dcone2.0', 'halfball', 'peanut0.3'):
        for beta in (0.1, 1.0, 5.0):
            o = axi.rearr_compare(S[name], N, beta, n=30)
            worst = max(worst, o['conc']); worstm = max(worstm, o['maxratio'])
            print('  N=%d %-11s beta=%-4g conc %+.2e  max-ratio %.4f' % (N, name, beta, o['conc'], o['maxratio']))
assert worst < -1e-3 and worstm < 0.999, (worst, worstm)
print('ok: all checks passed')
