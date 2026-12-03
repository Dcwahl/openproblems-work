import memguard
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.coset_table import CosetTable
CosetTable.coset_table_max_limit = 100000
F, t1, t2, t3, f1, f2, f3 = free_group('t1 t2 t3 f1 f2 f3')
T = [t1, t2, t3]; Fs = [f1, f2, f3]
rels = [g**2 for g in T + Fs]
rels += [(T[i] * T[j])**2 for i in range(3) for j in range(i + 1, 3)]
rels += [(Fs[i] * Fs[j])**2 for i in range(3) for j in range(i + 1, 3)]
rels += [(T[i] * Fs[i])**2 for i in range(3)]
W = FpGroup(F, rels)
H = [f2 * t1, f3 * t2, f1 * t3]           # g1, g2, g3
C = W.coset_enumeration(H)
C.compress(); C.standardize()
print('index [W:H] =', len(C.table))
