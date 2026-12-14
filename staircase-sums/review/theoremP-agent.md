# Theorem P (pivot argument for q = 1 residual classes): agent report, 2026-12-13

Main session checked Lemma A line by line: OK.

## Setup
- p ≥ 2. X = X_Ω, with Ω a primitive monotone lattice convex domain, per = 2p + 2, vol = 4p, so a0 = p.
- ehr_z(t) = #{(m,n) : 4p(m + nz) ≤ t(z + p)}.
- ehr_p(t) = #{2m + 2pn ≤ t}.
- d(t) = [t even]·ceil(t/4p).
- δ(t) = [t even and 0 < t mod 4p < 2p].
- H_p = ehr_p − d + δ.
- S(t) = (t^2 + (2p+2)t)/(8p).

## Lemmas
- **Lemma A (pivot), PROVED.** ehr_z(t) ≥ H_p(t) for every integer t ≥ 0 and every real z > p.
  - Rows n < t/4p gain g(n) − [x_p ∈ Z]; rows n > t/4p lose ℓ(n).
  - The pairing φ(y0) = floor(t/2p) − y0 gives ℓ(y0) ≤ g(φ(y0)). The parity cases are handled separately.
  - Exactly one height is unpaired, when 0 < t mod 4p < 2p. It has g ≥ 1 when t is even.
- **Lemma A′, PROVED.** Equality ehr_z(t) = H_p(t) holds for z ∈ (p, p + ε_t). So (L) below is also necessary.
- **Lemma B, PROVED.** H_p(t + 4p) − H_p(t) = S(t + 4p) − S(t).
- **Lemma C, PROVED.** If ehr_z ≥ cap_X on the integers, then c_X(z) ≤ (z + p)/(4p). Uses CG1 sharpness, concave into convex.
- **Lemma D, PROVED.** N_{3p+1}(z) = z + p for z in [p, p + 1/2].

## Theorem P
Hypotheses:
- (L) cap_X(t) ≤ H_p(t) for all integers t ≥ 0.
- (R) c_{3p+1}(X) ≤ 4p.
- (Lt) The Proposition 5(a) tight index condition holds at some m.

Conclusions:
- (L) gives c_X(z) ≤ (z + p)/(4p) for all z > p, and c_X(p) = 1/2.
- With (R), c_X(z) = (z + p)/(4p) on [p, p + 1/2].
- With (Lt), X has no staircase.

## Corollary P′ (finite check)
(L) only needs checking for 0 ≤ t < x0 + 4p, where x0 is Wormleighton's Thm 5.11 onset, which applies to monotone domains. The check uses the doubled-vol reading as well, so both readings are covered.

## Proposition Q (computer-assisted)
(L), (R) and (Lt) hold for:
- all 27 monotone q = 1 classes with per ≤ 20, including the controls E(3,4)-class (4;1,1,1,1) and 5·H_{1/5} = (5;1);
- the 24 such classes with per 22–26.

So none of these 51 classes has a staircase.
- The BHM control reproduces onset 42 and the whole Claim 97 table.
- Exact capacities come from the convex-lattice-path DP (scripts/experiments/residual/lp.py), which agrees with (2.7).

## Still open
- **(6,8)**, non-monotone, p = 2: (L), (R) and (Lt) hold numerically up to t = 196. Not proved: there is no Wormleighton onset for non-monotone domains, and sharpness/lattice-path needs the CGHMP framework.
- **(11;7,2,2,2,2)**, q = 2: out of scope, since the pivot needs modification.
- **Conjecture:** every primitive monotone q = 1 residual class satisfies (L), (R), (Lt). For p ≥ 10 the classes found are (p+j+2; p+j, 2^j, 1^4) with 0 ≤ j ≤ p − 4, a natural target for a uniform proof.

## Files
pivot_lemma.py, certify_q1.py, certify_ext.py, global_check.py, bhm_control.py, nonmono68.py, each with its .log.
