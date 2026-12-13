"""Exact certificates for d(n per + j) along each residue class j, for every lattice-realisable (per, vol) with per <= N,
r = per^2/vol - 2 an integer >= 3 and beta = per/vol not an integer. usage (from scripts/experiments): python int_table.py 30 ../../results/int_table30.jsonl"""
import sys, json, signal
sys.path.insert(0, '..')
from fractions import Fraction as Fr
import renorm, certify, mean_drift
from qd import QD
from intcase import setupF
certify.watchdog(3000)
class TO(Exception): pass
def al(*a): raise TO()
signal.signal(signal.SIGALRM, al)
def pairs(maxper):
    for per in range(3, maxper + 1):
        for vol in range(max(per - 2, 1), per * per // 5 + 1):
            if (vol - per) % 2 or (per * per) % vol: continue
            r = per * per // vol - 2
            if r < 3 or per % vol == 0: continue
            yield per, vol, r
out = open(sys.argv[2] if len(sys.argv) > 2 else 'int_table.jsonl', 'a')
for per, vol, r in pairs(int(sys.argv[1])):
    r_, a, delta, beta, Fj = setupF(per, vol)
    res = []
    for j in range(1, per):
        F, pts, vals, mean, jumps = Fj(j)
        if not jumps: res.append(dict(j=j, flat=True)); continue
        renorm.GEN2 = (QD.D, delta, [(x, w) for x, w in jumps])
        try:
            signal.alarm(120)
            c = certify.certify(0, 1)
            mu = mean_drift.drift(0, 1)
            signal.alarm(0)
            res.append(dict(j=j, lp=c.get('lam_plus'), lm=c.get('lam_minus'), mu=round(mu, 9), rho=c.get('rho'), cells=c.get('cells'), status=c.get('status'),
                            rm=c.get('rate_minus'), rp=c.get('rate_plus')))
        except TO: res.append(dict(j=j, timeout=True))
        except Exception as e: signal.alarm(0); res.append(dict(j=j, err=repr(e)[:120]))
        finally: renorm.GEN2 = None
    lms = [Fr(x['lm']) for x in res if x.get('lm') is not None]
    best = min(lms) if lms else None
    row = dict(per=per, vol=vol, r=r, beta=str(beta), min_lam_minus=str(best) if best is not None else None,
               unbounded_below=(best is not None and best < 0), res=res)
    out.write(json.dumps(row) + '\n'); out.flush()
    print('per %2d vol %3d r %2d beta %-5s  min lam- over j = %-6s  %s  | j: %s' % (per, vol, r, beta, row['min_lam_minus'], 'UNBOUNDED BELOW' if row['unbounded_below'] else '--',
          ' '.join('%d:%s/%s mu%+.2f' % (x['j'], x.get('lm'), x.get('lp'), x.get('mu', 0)) if 'lm' in x else '%d:%s' % (x['j'], 'flat' if x.get('flat') else ('TO' if x.get('timeout') else 'err')) for x in res)), flush=True)
