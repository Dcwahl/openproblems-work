# Compare cap functions from (2.7) (via Prop G1 dual, brute force) for different weight expansions
# of the same polygon, and against a direct lattice-polygon count (Lemma F) for small t.
import itertools, sys
from fractions import Fraction

def cap_weights(A, tmax):
    b = A[0]; bs = A[1:]
    # cap(t) = max{ Tri(D) - sum tau(e_i) : D,e>=0, bD - sum b_i e_i <= t }
    # brute force with bounds: e_i <= E, D <= (t + sum b_i e_i)/b
    E = 3*tmax//max(1,min(bs)) + 5 if bs else 0
    E = min(E, 40)
    res = []
    for t in range(tmax+1):
        best = 0
        for e in itertools.product(range(E+1), repeat=len(bs)):
            s = sum(bi*ei for bi,ei in zip(bs,e))
            D = (t + s)//b
            if D < 0: continue
            Q = (D+1)*(D+2)//2 - sum(ei*(ei+1)//2 for ei in e)
            best = max(best, Q)
        res.append(best)
    return res

def support(P, nu):
    return max(nu[0]*x + nu[1]*y for x,y in P)

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2: return pts
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];
    for p in pts:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(pts):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]

from math import gcd
def ellOmega(Lam, Om):
    H = hull(Lam)
    if len(H) == 1: return 0
    if len(H) == 2:
        (x0,y0),(x1,y1) = H
        dx,dy = x1-x0,y1-y0; g = gcd(abs(dx),abs(dy))
        nu = (dy//g, -dx//g)
        return g*(support(Om,nu)+support(Om,(-nu[0],-nu[1])))
    tot = 0
    n = len(H)
    for i in range(n):
        (x0,y0),(x1,y1) = H[i],H[(i+1)%n]
        dx,dy = x1-x0,y1-y0; g = gcd(abs(dx),abs(dy))
        nu = (dy//g, -dx//g)  # outer normal for ccw hull
        tot += g*support(Om,nu)
    return tot

def count_pts(Lam):
    H = hull(Lam)
    xs=[p[0] for p in H]; ys=[p[1] for p in H]
    def inside(x,y):
        if len(H)==1: return (x,y)==H[0]
        if len(H)==2:
            (x0,y0),(x1,y1)=H
            if (x1-x0)*(y-y0)-(y1-y0)*(x-x0)!=0: return False
            return min(x0,x1)<=x<=max(x0,x1) and min(y0,y1)<=y<=max(y0,y1)
        n=len(H)
        for i in range(n):
            (ax,ay),(bx,by)=H[i],H[(i+1)%n]
            if (bx-ax)*(y-ay)-(by-ay)*(x-ax) < 0: return False
        return True
    return sum(1 for x in range(min(xs),max(xs)+1) for y in range(min(ys),max(ys)+1) if inside(x,y))

def cap_lattice(Om, tmax, box):
    # cap(t) = max{|Lam cap Z^2| : ell_Om(Lam) <= t}, Lam = hull of lattice subsets of the box.
    # enumerate polygons as hulls of subsets is too big; instead enumerate lattice polygons
    # as intersections of half-planes? Use: for each Lam, hull of its own lattice points.
    # Brute: enumerate all subsets of up to 6 vertices in box (small box only).
    pts = [(x,y) for x in range(box) for y in range(box)]
    best = [1]*(tmax+1)
    seen=set()
    for k in range(1,5):
        for S in itertools.combinations(pts,k):
            if S[0] != (0,0) and k>1:  # translation invariance: anchor min point at origin
                pass
            H = tuple(hull(list(S)))
            if H in seen: continue
            seen.add(H)
            if len(H) < len(set(S)): continue
            l = ellOmega(list(H), Om)
            if l <= tmax:
                c = count_pts(list(H))
                for t in range(l, tmax+1):
                    if c > best[t]: best[t] = c
    return best

if __name__ == '__main__':
    T = int(sys.argv[1]) if len(sys.argv)>1 else 12
    cases = {
      'quad (0,0),(1,0),(2,1),(0,1)': ([(0,0),(1,0),(2,1),(0,1)], [(2,1),(3,2,1,1)]),
      'hexagon nonmono': ([(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)], [(3,1,1,1),(4,2,2,1,1)]),
    }
    for name,(Om,As) in cases.items():
        print(name)
        for A in As:
            print(' ', A, cap_weights(A, T))
        print('  lattice', cap_lattice(Om, T, 5))
