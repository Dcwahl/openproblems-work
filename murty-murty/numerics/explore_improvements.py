"""Exploration for upper-bound.md, remark 8.3 (not part of any proof; the numbers are not claimed).

What K would become if the factor 4 on the hard range were replaced by almost-all-moduli Brun-Titchmarsh constants
f(theta), theta = delta/(delta + max(sigma, tau)): Deshouillers-Iwaniec min(4, 4/(3(1-theta))), and that combined with
two of Fouvry's bounds (as listed in R. Li, arXiv:2508.18285). K = B(zeta(2) - V_H + int_H f w).
"""
from mpmath import mp, mpf, quad, log, zeta
mp.dps=20
B=zeta(2)*zeta(3)/zeta(6); z2=zeta(2)
# H: delta > M=max(s,t); integrate 2 * region s>t; factor f(theta), theta=delta/(delta+s)
def vol(f):
    # inner t-integral closed form: int_0^{min(s,1-d-s)} dt/(d+t)
    def inner(d,s):
        T=min(s,1-d-s)
        if T<=0: return mpf(0)
        return f(d/(d+s))*log((d+T)/d)/(d+s)
    return 2*quad(lambda d: quad(lambda s: inner(d,s),[0,min(d,(1-d)/2),min(d,1-d)]),[0,mpf(1)/3,mpf(1)/2,1])
VH=vol(lambda th:1)
print('V(H)=',VH)
K4=B*(z2+3*VH); print('K (factor 4) =',K4, K4/(B*z2))
DI=lambda th: 4 if th>=mpf(2)/3 else 4/(3*(1-th))
def fouvry(th):
    c=4
    if mpf(4)/7<=th<=mpf(3)/5: c=min(c,10/(9-10*th))
    if mpf(3)/5<=th<=mpf(5)/7: c=min(c,8/(3-th))
    return min(c,DI(th))
for name,f in [('DI',DI),('DI+Fouvry',fouvry)]:
    I=vol(f); K=B*(z2-VH+I); print(name,'K=',K,K/(B*z2))
# volume split by theta
for th0 in [0.6,2/3,0.75]:
    print('vol theta<',th0, vol(lambda th: 1 if th<th0 else 0))
