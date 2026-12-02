# Compact localized states in anti-PT flat bands (Mallick–Andreanov conjecture)

openproblems.space problem `440609957406`, from A. Mallick and A. Andreanov, *Flat bands in tight-binding lattices with anisotropic potentials*, [arXiv:2409.11336](https://arxiv.org/abs/2409.11336), Phys. Rev. B (2025):

> Unlike flat bands in short-ranged translationally invariant Hamiltonians, we conjecture that the considered E = 0 flat bands do not host compact localized states.

**Answer.** It depends on where the flat band lives, and both readings can be settled with short arguments.

- **On the finite systems where the paper constructs the flat band, the conjecture is false.**
  - These are strips of odd width L in the potential direction. The paper's conclusion says: "a flat band emerges at E = 0 for odd lattice sizes along the potential direction".
  - For every odd L, the E = 0 flat band hosts compact localized states (Proposition 2). The smallest example has 5 sites, at L = 3.
- **In the thermodynamic limit, the conjecture is true, and more generally than stated.**
  - On a strip, every compact eigenstate of any energy stretches across the full width, up to m − 1 rows at each edge, where m is the longest hopping step in the potential direction (Proposition 3).
  - So no compact localized state of bounded size survives as L → ∞.
  - On the full lattice, no eigenstate of any energy has finite support, for any on-site potential at all (Proposition 1).

Every statement below assumes finite-range hopping, which covers all the paper's examples. The paper also allows "arbitrary range"; infinite-range hopping is not covered here. We do not claim the arguments are new: Proposition 2 is the one-dimensional case of Read, PRB 95, 115309 (2017), the paper's ref. [36], applied to the strip; Propositions 1 and 3 are elementary.

**Status:** written by Claude (an AI model). Checked by an exact computer-algebra script, and refereed by Gemini (an AI model), referee report in `review.md` (pending). Not checked by a person.

## Setting

- **Lattice and Hamiltonian.** Sites form a Bravais lattice Λ ≅ ℤ^d. The Hamiltonian is H = V − T:
  - V is an on-site potential;
  - (Tψ)(n) = Σ_{l ∈ S} t(l) ψ(n + l);
  - S is finite and nonempty, S = −S, 0 ∉ S, and t(l) ≠ 0 for l ∈ S.
- **Coordinates.** The paper uses coordinates (z, η), with z the potential direction and η along the equipotential lines. Here (z, η) ∈ ℤ²; for other Bravais lattices and d > 2, see paper App. A.
- **Strip and potential.** A strip of width L = 2h + 1 keeps the rows |z| ≤ h, with open boundary in z and no boundary in η. The potential depends only on z.
- **Flat band.** The paper's antisymmetry (V odd, hoppings constrained by its Eq. (7)) makes 0 an eigenvalue of the Bloch matrix H(k) for every k when L is odd. That is the E = 0 flat band.
- **Compact localized state (CLS).** A nonzero eigenvector of finite support.

## Proposition 1 (full lattice: no compact eigenstates at all)

For any on-site potential V : Λ → ℝ (anisotropic or not, odd or not) and any E, H has no CLS on Λ.

*Proof.*
1. Suppose ψ ≠ 0 has finite support and Hψ = Eψ.
2. Pick a linear functional θ that is injective on supp ψ and on S; a generic direction works, since it only has to avoid finitely many hyperplanes.
   - Since S = −S, injectivity gives θ(l) ≠ 0 for l ∈ S.
   - So min_S θ < 0.
3. Let s₀ be the site of supp ψ where θ is largest, l₀ the element of S where θ is smallest, and n* := s₀ − l₀.
   - Then θ(n*) > θ(s₀), so n* ∉ supp ψ, and (V − E)ψ vanishes at n*.
4. A term t(l)ψ(n* + l) is nonzero only if n* + l ∈ supp ψ. That requires θ(l) ≤ θ(l₀), so l = l₀ and n* + l = s₀.
5. Hence 0 = ((H − E)ψ)(n*) = −t(l₀)ψ(s₀) ≠ 0. Contradiction. ∎

The mechanism: with one site per unit cell, the outermost corner of the support always leaks into the site just beyond it, with nothing to cancel it. Flat bands of translation-invariant lattices escape this only because they have several sites per cell. This needs neither the antisymmetry nor the anisotropy, and extends the Wannier–Stark argument the paper points to (its ref. [28]).

## Proposition 2 (odd-width strips: the E = 0 flat band has compact localized states)

Let L be odd, and let the hopping be finite-range and satisfy the paper's conditions. Then the strip Hamiltonian has a CLS with E = 0. If the kernel of H(x) over ℂ(x) is one-dimensional, which holds in every case we computed, every E = 0 CLS is a finite combination of η-translates of one primitive CLS.

*Proof.*
1. Fourier transform in η, with x = e^{ik}. The Bloch matrix H(x) is L × L with entries in the Laurent polynomial ring ℂ[x, x⁻¹], because the hopping is finite-range.
2. By the paper's antisymmetry argument (Sec. III), det H(e^{ik}) = 0 for every real k.
3. A Laurent polynomial with infinitely many zeros is zero, so det H(x) = 0 identically.
4. Hence H(x)φ = 0 for some nonzero φ ∈ ℂ(x)^L. Multiplying by a common denominator gives φ ∈ ℂ[x, x⁻¹]^L.
5. The Laurent coefficients ψ(z, η) := [x^η] φ_z(x) give a finitely supported ψ with Hψ = 0.
6. For the second sentence: a one-dimensional kernel over ℂ(x) meets ℂ[x, x⁻¹]^L in a free module of rank one, generated by the vector whose entries have gcd 1. ∎

**Smallest example.** Take L = 3, direction (1,1) (paper Eq. (11)), V = (−1, 0, 1) on z = (−1, 0, 1). Then

ψ(−1, 0) = ψ(−1, 1) = −1, ψ(0, 1) = 1, ψ(1, 1) = ψ(1, 2) = 1, all other ψ = 0,

satisfies Hψ = 0. A hand check against Eq. (11) takes a minute, and `check_cls.py` verifies it.

The strip is a one-dimensional lattice with an L-site unit cell, translation-invariant along η. So this is the situation the paper itself describes as "translationally invariant Hamiltonians with a flat band host CLS".

## Proposition 3 (every compact eigenstate on a strip touches both edges)

On a strip of width L = 2h + 1, let m := max{l_z : l ∈ S}. Then for any E, every CLS ψ has

max{z : ψ(z, ·) ≠ 0} ≥ h − m + 1  and  min{z : ψ(z, ·) ≠ 0} ≤ −h + m − 1.

Its extent in z is therefore at least L − 2m + 1. For the paper's examples, m = 1 for direction (1,1), so every CLS spans the full width. For direction (3,1), m = 3, so every CLS reaches within two rows of each edge.

*Proof.*
1. Let z₁ be the top row of supp ψ, and suppose z₁ + m ≤ h.
2. At row z₁ + m, the potential and E terms vanish. The only hoppings that reach into the support are those with l_z = −m, and all of them land in row z₁.
3. So the eigenvalue equation there reads Σ_{l ∈ S, l_z = −m} t(l) ψ(z₁, η + l_η) = 0 for all η.
4. This is the η-convolution of two nonzero finitely supported sequences. Distinct l with the same l_z have distinct l_η, because (z, η) are coordinates.
5. Such a convolution has a nonzero extreme coefficient, a contradiction. The bottom edge is the same. ∎

So these flat bands do host CLS on every finite strip. But each CLS is pinned to both boundaries and grows with L, and none survives in the infinite system. That matches the paper's numerics, which see flat-band states localized along z in the bulk.

## Exact check

`check_cls.py` uses rational arithmetic only. For each case it:
1. builds H(x) over ℚ(x);
2. computes its kernel and the primitive CLS;
3. expands the CLS in real space and verifies Hψ = 0 directly, so the Fourier sign convention cannot hide an error;
4. checks Proposition 3 on the state;
5. separately, checks by an exact rank computation that no E = 0 state lives only in the interior rows |z| ≤ h − m (η-window of 6; L ≤ 15).

Cases: directions (1,1) and (3,1); L from 3 to 21; random odd rational potentials, the paper's Aubry–André potential (Eq. (17), λ = 5 and 8/5, rounded to 6 decimals, still exactly odd), and V = 0. Run with `uv run --with sympy python check_cls.py` (about 3 s); a GitHub check reruns it on every push.

| direction | L | potential | kernel dim over ℚ(x) | primitive CLS sites | z-range | η-range | Hψ = 0 | touches both edges | no interior state |
|---|---|---|---|---|---|---|---|---|---|
| (1,1) | 3 | random odd | 1 | 5 | −1..1 | 0..2 | yes | yes | yes |
| (1,1) | 9 | random odd | 1 | 41 | −4..4 | 0..8 | yes | yes | yes |
| (1,1) | 21 | random odd | 1 | 221 | −10..10 | 0..20 | yes | yes | not run |
| (1,1) | 21 | Aubry–André, λ = 5 | 1 | 221 | −10..10 | 0..20 | yes | yes | not run |
| (3,1) | 9 | random odd | 1 | 21 | −4..4 | 0..4 | yes | yes | yes |
| (3,1) | 21 | Aubry–André, λ = 8/5 | 1 | 111 | −10..10 | 0..10 | yes | yes | not run |

The full table, with 22 cases, is printed by the script.

**Observed but not proved:** the kernel over ℚ(x) is one-dimensional in every case, and the primitive CLS also grows along η. For direction (1,1) with a generic potential its η-extent is L − 1.
