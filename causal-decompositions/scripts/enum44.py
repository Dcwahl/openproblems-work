# Enumerate relations G ⊆ A×B (|A|=|B|=4) up to row/col permutations; apply Lorenz–Barrett reductions R1–R4,
# require every output to have >=1 parent and every input >=1 child; report irreducible classes and C3-EP status.
import itertools
n=4; m=4
def canon(M):
    best=None
    for pr in itertools.permutations(range(n)):
        for pc in itertools.permutations(range(m)):
            t=tuple(tuple(M[pr[i]][pc[j]] for j in range(m)) for i in range(n))
            if best is None or t<best: best=t
    return best
def irreducible(M):
    rows=[tuple(r) for r in M]; cols=[tuple(M[i][j] for i in range(n)) for j in range(m)]
    if any(sum(r)==0 for r in rows) or any(sum(c)==0 for c in cols): return False
    if any(sum(c)==1 for c in cols): return False   # R1 single-parent output
    if any(sum(r)==1 for r in rows): return False   # R2 single-child input
    if len(set(cols))<m: return False               # R3 identical parental sets
    if len(set(rows))<n: return False               # R4 identical children sets
    return True
def c3ep(M):
    # C3 pattern: a1->{b1,b2}, a2->{b1,b2,b3}, a3->{b2,b3}, a1-/->b3, a3-/->b1
    for a in itertools.permutations(range(n),3):
        for b in itertools.permutations(range(m),3):
            a1,a2,a3=a; b1,b2,b3=b
            pat={(a1,b1):1,(a1,b2):1,(a1,b3):0,(a2,b1):1,(a2,b2):1,(a2,b3):1,(a3,b1):0,(a3,b2):1,(a3,b3):1}
            if all(M[i][j]==v for (i,j),v in pat.items()): return False
    return True
classes={}
for bits in range(1<<(n*m)):
    M=[[(bits>>(i*m+j))&1 for j in range(m)] for i in range(n)]
    if not irreducible(M): continue
    c=canon(M)
    classes[c]=1
# merge transposes (duality U <-> U^dagger)
out=[]
seen=set()
for c in sorted(classes):
    if c in seen: continue
    T=canon([[c[i][j] for i in range(n)] for j in range(m)])
    seen.add(c); seen.add(T)
    out.append((c,T))
print(len(classes),"irreducible classes up to perms;",len(out),"up to perms+duality")
def pa(c):  # parental sets of outputs
    return [ ''.join('1234'[i] for i in range(n) if c[i][j]) for j in range(m)]
for c,T in out:
    fullrow=any(all(r) for r in c); fullcol=any(all(c[i][j] for i in range(n)) for j in range(m))
    print(pa(c), "selfdual" if c==T else "", "C3-EP" if c3ep(c) else "fails-C3", "fullrow" if fullrow else "", "fullcol" if fullcol else "")
# checks used in lifting.md §3: 15 irreducible classes (Lorenz-Barrett Figs 25-39); exactly four with a full row and a
# full column (the G# shapes), namely the G# of the perfect matching, of #3, of the zigzag and of the crown.
assert len(classes) == 15, len(classes)
full = sorted(pa(c) for c, T in out if any(all(r) for r in c) and any(all(c[i][j] for i in range(n)) for j in range(m)))
assert full == sorted([['34', '24', '14', '1234'], ['34', '24', '134', '1234'], ['34', '234', '124', '1234'],
                       ['234', '134', '124', '1234']]), full
print('OK: 15 irreducible classes; the four G#-shaped ones are', full)
