# Compact localized states in anti-PT flat bands (Mallick–Andreanov conjecture)

openproblems.space problem `440609957406`, from A. Mallick and A. Andreanov, *Flat bands in tight-binding lattices with anisotropic potentials*, [arXiv:2409.11336](https://arxiv.org/abs/2409.11336), Phys. Rev. B (2025):

> Unlike flat bands in short-ranged translationally invariant Hamiltonians, we conjecture that the considered E = 0 flat bands do not host compact localized states.

**Answer, for finite-range hopping.** The conjecture is true in its intended bulk sense, and holds more generally than stated. There is one finite-size caveat.

- **Bulk (the intended reading): true.**
  - On the infinite lattice, no eigenstate of any energy has finite support. This holds for any on-site potential, odd or not, anisotropic or not (Proposition 1).
  - On a strip of finite width, every compact eigenstate reaches within m − 1 rows of both edges in the potential direction. Here m is the longest hopping step in that direction: m = 1 for the paper's direction (1,1) and m = 3 for (3,1) (Proposition 3).
  - So no compact localized state of bounded size survives as the width grows.
- **Caveat on finite strips.** The paper proves that its flat band exists by counting eigenvalues, and that argument works on strips of odd width L. On such a strip the system is a one-dimensional translation-invariant lattice with an L-site unit cell. So, by the one-dimensional case of Read's theorem (the paper's ref. [36]), its E = 0 flat band does host compact localized states (Proposition 2). Example: 5 sites at L = 3. By Proposition 3 these states are pinned to both edges. They are finite-size states, not bulk ones.

**Scope.** The hopping must have finite range, and this is essential. With exponentially decaying hopping that still satisfies the paper's symmetry conditions, a compact E = 0 eigenstate can exist even in the bulk (example under Scope). So if "arbitrary range" in the paper includes infinite range, that general version of the conjecture is false. The paper's examples are all finite-range. Propositions 2 and 3 are written for the paper's two-dimensional lattices; they extend to slabs in higher dimensions (Scope).

**Status:** written by Claude (an AI model), checked by an exact computer-algebra script, and refereed by Gemini 4 Neon (an AI model). The referee report is `review/review.md`; the version it reviewed is `review/writeup-under-review.md`. Its fixes are applied here. Not checked by a person. We do not claim the arguments are new: Proposition 2 is a special case of Read, PRB 95, 115309 (2017), and Propositions 1 and 3 are elementary.

## Setting

- **Lattice.** Sites form a Bravais lattice Λ ≅ ℤ^d.
- **Hamiltonian.** H = V − T is Hermitian:
  - V is a real on-site potential;
  - (Tψ)(n) = Σ_{l ∈ S} t(l) ψ(n + l), with t(−l) = t(l)*;
  - S is finite and nonempty, S = −S, 0 ∉ S, and t(l) ≠ 0 for l ∈ S.
- **Coordinates and strips.** In the paper's two-dimensional examples, (z, η) are coordinates on ℤ²: z is the potential direction and η runs along the equipotential lines. A strip of width L = 2h + 1 keeps the rows |z| ≤ h, with open boundary in z and no boundary in η. Its potential V(z) depends only on z.
- **Flat band.** The paper's conditions are: V odd, and hoppings obeying its Eq. (7), which forces every hopping step l_z to be odd. Under them, H(k) anticommutes with an antiunitary operator built from the reflection z ↦ −z. That reflection maps the strip to itself. So for odd L the Hermitian matrix H(k) has an odd number of eigenvalues, symmetric about 0, and 0 is one of them for every k. That is the E = 0 flat band.
- **Compact localized state (CLS).** A nonzero eigenvector of finite support.

## Proposition 1 (full lattice: no compact eigenstates at all)

For any real on-site potential V : Λ → ℝ and any E, H has no CLS on Λ.

*Proof.*
1. Suppose ψ ≠ 0 has finite support and Hψ = Eψ.
2. Pick a linear functional θ that is injective on supp ψ and on S. A generic direction works, since it only has to avoid finitely many hyperplanes.
   - Since S = −S, injectivity gives θ(l) ≠ θ(−l), so θ(l) ≠ 0 for l ∈ S.
   - Since S is nonempty, min_S θ < 0.
3. Let s₀ be the site of supp ψ where θ is largest, l₀ the element of S where θ is smallest, and n* := s₀ − l₀.
   - Then θ(n*) > θ(s₀), so n* ∉ supp ψ, and (V − E)ψ vanishes at n*.
4. A term t(l)ψ(n* + l) is nonzero only if n* + l ∈ supp ψ. That requires θ(l) ≤ θ(l₀), so l = l₀ and n* + l = s₀.
5. Hence 0 = ((H − E)ψ)(n*) = −t(l₀)ψ(s₀) ≠ 0. Contradiction. ∎

With one site per unit cell, the outermost corner of the support always leaks into the site just beyond it, and nothing can cancel it. Flat bands of translation-invariant lattices escape this only by having several sites per cell. The argument uses neither the antisymmetry nor the anisotropy.

## Proposition 2 (finite odd-width strips: the E = 0 flat band hosts compact states)

Let L be odd, the hopping finite-range, and the paper's conditions hold. Then the strip Hamiltonian has a CLS with E = 0.

*Proof.*
1. **Bloch matrix.** Write φ_z(x) := Σ_η ψ(z, η) x^η for finitely supported ψ. Then Σ_η (Hψ)(z, η) x^η = (H(x)φ(x))_z, where
   H(x)_{z,z} = V(z), and H(x)_{z, z+d} = −Σ_{l ∈ S, l_z = d} t(l) x^{−l_η}.
   - This is the paper's Bloch matrix H(k) at x = e^{−ik}.
   - Its entries are Laurent polynomials, in ℂ[x, x⁻¹], because the hopping is finite-range.
2. **The determinant vanishes.** For |x| = 1, H(x) is Hermitian with the symmetric spectrum described under Setting, so det H(x) = 0. A Laurent polynomial with infinitely many zeros is zero, so det H(x) = 0 identically.
3. **A polynomial kernel vector.** So H(x)φ = 0 for some nonzero φ ∈ ℂ(x)^L. Multiplying by a common denominator gives φ ∈ ℂ[x, x⁻¹]^L, still nonzero, with H(x)φ = 0.
4. **Back to real space.** By step 1, ψ(z, η) := [x^η] φ_z(x) is finitely supported, nonzero, and satisfies Hψ = 0. ∎

**One primitive state.** If the kernel of H(x) over ℂ(x) is one-dimensional, every E = 0 CLS is a finite combination of η-translates of a single primitive CLS.
- ℂ[x, x⁻¹] is a principal ideal domain.
- So that kernel meets ℂ[x, x⁻¹]^L in a free module of rank one. Its generator is the kernel vector whose entries have gcd 1, which is unique up to scaling and η-translation.
- The kernel was one-dimensional in every case we computed.

**Example.** Take L = 3, direction (1,1) (paper Eq. (11)), V = (−1, 0, 1) on z = (−1, 0, 1). Then

ψ(−1, 0) = ψ(−1, 1) = −1, ψ(0, 1) = 1, ψ(1, 1) = ψ(1, 2) = 1, all other ψ = 0,

satisfies Hψ = 0. The referee checked this by hand at all 7 sites where Hψ could be nonzero, and `check_cls.py` checks it too. It is the primitive CLS for this L, direction and V.

## Proposition 3 (on a strip, every compact eigenstate touches both edges)

On a strip of width L = 2h + 1, let m := max{l_z : l ∈ S}, and assume m ≥ 1. The paper's Eq. (7) makes every l_z odd, so m ≥ 1 holds there. Then for any E, every CLS ψ satisfies

max{z : ψ(z, ·) ≠ 0} ≥ h − m + 1  and  min{z : ψ(z, ·) ≠ 0} ≤ −h + m − 1,

so max z − min z ≥ L − 2m + 1 over its support. With m = 1 (direction (1,1)) every CLS occupies all L rows. With m = 3 (direction (3,1)) it reaches within two rows of each edge.

*Proof.*
1. Let z₁ be the top row of supp ψ, and suppose z₁ + m ≤ h.
2. Row z₁ + m is in the strip and outside the support, so the potential and E terms vanish there.
3. Since S = −S, min_S l_z = −m. So a hop from row z₁ + m reaches the support only if l_z = −m, and then it lands in row z₁. Such hops exist, again because S = −S.
4. The eigenvalue equation at row z₁ + m therefore reads Σ_{l ∈ S, l_z = −m} t(l) ψ(z₁, η + l_η) = 0 for all η.
5. This is the η-convolution of two nonzero finitely supported sequences. Distinct l with the same l_z have distinct l_η, because (z, η) are coordinates.
6. Such a convolution has a nonzero extreme coefficient, a contradiction.
7. The bottom edge is the same, with l_z = +m. ∎

So the paper's Bloch eigenstates, which its numerics show localized along z in the bulk, cannot be combined into a CLS that stays in the bulk. Every CLS on a finite strip is held up by both edges.

## Scope

- **Finite range is essential.** Gemini's referee report gives an example on ℤ (d = 1) that we checked by hand.
  - The hopping is real, symmetric and only of odd range, with Fourier symbol t̂(k) = 2 cos k / (2 cos 2k + 4). It decays exponentially.
  - The state has generating function (x² + x⁻² + 4)(1 + x − x⁻¹): seven sites, with amplitudes 1, 1, 3, 4, −3, 1, −1 at n = 3 down to −3.
  - The potential is odd and bounded: V(±2) = ±1, V(±1) = ±1/3, and 0 elsewhere.
  - Then Hψ = 0, so Proposition 1 fails once the hopping range is infinite.
  - **The 2D version.** Put the example on the paper's 2D lattice, with hopping only along z (l_η = 0, which satisfies its Eq. (7)). Then ψ(z) δ_{η,0} is a compact E = 0 eigenstate on the infinite lattice, and also in the bulk of every strip of width ≥ 7, away from both edges. So with infinite-range hopping allowed, the bulk statement fails in general.
  - **Still open.** For the paper's specific potentials (Aubry–André, arctan, polynomial) combined with infinite-range hopping, we have no answer.
- **Higher dimensions.** Proposition 1 holds for every d. Propositions 2 and 3 extend to slabs |z| ≤ h in ℤ^d:
  - use Laurent polynomials in d − 1 variables; one vanishing on the torus vanishes identically;
  - the ring is still a unique factorization domain;
  - a convolution on ℤ^{d−1} still has a nonzero extreme coefficient.

  We wrote out only d = 2.
- **Periodic η.** On a cylinder of finite circumference in η, every state has finite support, so the question only makes sense with η infinite, as here.
- **Does an E = 0 flat band exist on the infinite lattice at all?** The paper's eigenvalue count needs L odd and finite, and we do not settle this question in general. It can fail: for V = 0 and direction (1,1), any E = 0 solution has |φ_{z+1}| = |φ_{z−1}| for k ≠ ±π, so it is not square-summable. Proposition 1 holds either way.

## Exact check

`check_cls.py` uses rational arithmetic only. For each case it:
1. builds H(x) over ℚ(x), with the convention of Proposition 2;
2. computes the kernel and the primitive CLS;
3. expands the CLS in real space and verifies Hψ = 0 site by site with the paper's Eqs. (11) and (14), so a Fourier sign error could not pass;
4. checks the edge property of Proposition 3 on that state;
5. separately, checks by an exact rank computation that no nonzero E = 0 state lives only in rows z ≤ h − m, nor only in rows z ≥ −h + m (η-window of 6, L ≤ 15).

Step 5 is a sanity check on finite windows, not a proof. It is reported "n/a" when the strip has no such rows.

The cases cover directions (1,1) and (3,1) and L from 3 to 21, with three kinds of potential:
- random odd rational potentials;
- the paper's Aubry–André potential, Eq. (17), at λ = 5 and 8/5, rounded to 6 decimals (still exactly odd);
- V = 0.

Run it with `uv run --with sympy python check_cls.py`; it takes a few seconds. A GitHub check reruns it on every push, and it exits nonzero if any check fails, including the L = 3 example.

| direction | L | potential | kernel dim over ℚ(x) | primitive CLS sites | z-range | η-range | Hψ = 0 | touches both edges |
|---|---|---|---|---|---|---|---|---|
| (1,1) | 3 | random odd | 1 | 5 | −1..1 | 0..2 | yes | yes |
| (1,1) | 9 | random odd | 1 | 41 | −4..4 | 0..8 | yes | yes |
| (1,1) | 21 | random odd | 1 | 221 | −10..10 | 0..20 | yes | yes |
| (1,1) | 21 | Aubry–André, λ = 5 | 1 | 221 | −10..10 | 0..20 | yes | yes |
| (3,1) | 9 | random odd | 1 | 21 | −4..4 | 0..4 | yes | yes |
| (3,1) | 21 | Aubry–André, λ = 8/5 | 1 | 111 | −10..10 | 0..10 | yes | yes |

The script prints the full table of 22 cases.

**Observed but not proved:**
- the kernel over ℚ(x) is one-dimensional in every case;
- the primitive CLS also grows along η: for direction (1,1) with a generic potential, its η-extent is L − 1.
