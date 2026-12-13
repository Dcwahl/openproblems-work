# Referee report: PROOF_integer.md (Opus subagent, 2026-12-13)

Saved by the main session from the agent's final message. Issue 7(b) was then resolved: the one-sided form of (6.4) needed here is Lemma E in PROOF_rational.md, which a second referee supplied. It is derived from CGHMP (2.7) and holds for every rational convex toric domain. Wormleighton's Theorem 5.11 gives all of (6.4), but only for domains with a non-increasing boundary.

**Verdict: correct, with a few small gaps that are easy to fix. No fatal or major issue.**

Re-derived by hand: Lemmas I.1, I.2, III.1. Checked every step citing PROOF.md. Independent exact numerics (exact_d.py and lemma31.py are in scripts/experiments; lemmaI2.py, discont.py, lemma31_all.py and bigrun.py were not kept) all match.

Issues (all minor):
1. PROOF.md Step 1 assumes right-continuous F; F_j has left-continuous jumps (exactly half). Use the right-continuous version F_j^+; it agrees with F_j on the forward orbit of 0 for 1 <= j < per (F_j continuous at 0).
2. "Orbit of 0 never meets X_j" is false for j = 0 ({eta - i/a - delta} = {(i-1)a}); harmless since F_0 = 0 off X_0 and d(n per) is identically 0. State for 1 <= j <= per - 1.
3. Statement (6): add that lambda = 0 (the N = 0 path has weight 0) before concluding boundedness.
4. Lemma III.1 step 3: endpoint terms +-P(X)/2 cancel because k starts at 0 and l at 1; k = 0 line weight differs by O(1) per point. Result correct.
5. Mean zero: use unique ergodicity (Weyl) for Riemann-integrable F_j, and d(T) = o(T) (CLS Lemma 2.1) suffices.
6. Cite forward-sum Gottschalk-Hedlund precisely (Katok-Hasselblatt Thm 2.9.4) or give the skew-product proof; note F^(0+) = F_j(0).
7. Corollary: say Pick and Theorem 3 are applied at the lattice scaling where (6.4) is used (Theorem 3 needs only per in N). (6.4) caveat matches CGHMP; check Wormleighton Thm 8 for the linear term. The u + v not in N scoping sentence is right.
8. Cosmetic: K used for three things; "Lemma 4 below" means PROOF.md (4); "lattice-realisable" means Pick-admissible; say psi(lv) = -psi(lu) gives the minus sign.

Numerics: Lemma I.2 exact for all j, n < 120 on 8 pairs (4 with per > 30) with independent Q(sqrt D) arithmetic; R(X)/X for Lemma III.1 in narrow bands for X in [1e3, 3e6] on 6 pairs; A_u(K), A_u(L) each drift like log X but their difference stays <= 2.8; exact d(T) to 1e7: (35,49) min -8.59 max 12.12, (6,4) min -3.875 max 5.125, slope consistent with certified rate; beta in N controls bounded; audit of int_table30.jsonl: all 36 pairs, 544 non-flat certified, flat iff j beta in Z, lam- = -lam+, lam-^(1) < 0 for all pairs.
