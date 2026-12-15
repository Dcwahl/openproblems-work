"""Repo engine (copied to engine/) rates c+- = lambda+-/log rho for PROOF.md's A(y) of the ORIGINAL pair (block q),
to compare with thm2_check.py's c*+- from the Theorem 2 reduced system (block Mq, F*, eps)."""
import sys, os, json, signal
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))); sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')))  # repo engine: scripts/, scripts/experiments/symmetry/
from fractions import Fraction as Fr
import renorm
from certify import certify
cases = [(2, Fr(3, 8), Fr(1, 4)), (3, Fr(1, 3), Fr(1, 6)), (5, Fr(1, 4), Fr(1, 10)), (17, Fr(1, 4), Fr(1, 4)),
         (13, Fr(11, 6), Fr(1, 6)), (2, Fr(1, 4), Fr(1, 8)), (7, Fr(1, 4), Fr(1, 12)), (6, Fr(1, 4), Fr(1, 10)),
         (3, Fr(1, 4), Fr(1, 4)), (2, Fr(1, 6), Fr(1, 9)), (5, Fr(1, 3), Fr(1, 8)), (2, Fr(1, 3), Fr(1, 5))]
def al(*a): raise TimeoutError()
signal.signal(signal.SIGALRM, al)
for D, u, v in cases:
    t = (2 * u) % 1; p, q = t.numerator, t.denominator
    renorm.GEN = (D, u, v); signal.alarm(90)
    try:
        c = certify(p, q); signal.alarm(0)
        print(json.dumps(dict(D=D, u=str(u), v=str(v), n0=c['n0'], L=c['L'], lam=[c['lam_plus'], c['lam_minus']],
                              rho=c['rho'], c=[c['rate_plus'], c['rate_minus']], primitive=c['primitive'])), flush=True)
    except TimeoutError: print(json.dumps(dict(D=D, u=str(u), v=str(v), status='timeout')), flush=True)
