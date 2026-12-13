"""Exact arithmetic in Q(sqrt D): x = a + b*sqrt(D), a, b Fractions."""
from fractions import Fraction as Fr
from math import isqrt, floor
class QD:
    D = None
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): o = o if isinstance(o, QD) else QD(o); return QD(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return QD(-s.a, -s.b)
    def __sub__(s, o): return s + (-(o if isinstance(o, QD) else QD(o)))
    def __rsub__(s, o): return QD(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, QD) else QD(o); return QD(s.a * o.a + s.b * o.b * QD.D, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, QD) else QD(o); n = o.a * o.a - o.b * o.b * QD.D
        return s * QD(o.a / n, -o.b / n)
    def sign(s):
        a, b = s.a, s.b
        if b == 0: return (a > 0) - (a < 0)
        if a == 0: return (b > 0) - (b < 0)
        if a > 0 and b > 0: return 1
        if a < 0 and b < 0: return -1
        t = a * a - b * b * QD.D          # a, b opposite signs
        return (1 if a > 0 else -1) * ((t > 0) - (t < 0))
    def __lt__(s, o): return (s - o).sign() < 0
    def __le__(s, o): return (s - o).sign() <= 0
    def __gt__(s, o): return (s - o).sign() > 0
    def __ge__(s, o): return (s - o).sign() >= 0
    def __eq__(s, o): return (s - o).sign() == 0
    def __hash__(s): return hash((s.a, s.b))
    def __float__(s): return float(s.a) + float(s.b) * QD.D ** .5
    def floor(s):
        f = floor(float(s))
        while QD(f) > s: f -= 1
        while QD(f + 1) <= s: f += 1
        return f
    def frac(s): return s - s.floor()
    def key(s): return (s.a, s.b)
    def __repr__(s): return '%s%s%s*r%d' % (s.a, '+' if s.b >= 0 else '', s.b, QD.D)
