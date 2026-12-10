# Discrete moments of shifted ζ at the zeros (Hughes–Pearce-Crump, Conjecture 1.1)

Site problem: pid 441606805201. Source: C. Hughes and A. Pearce-Crump, *Integer moments of the derivatives of the Riemann zeta function*, [arXiv:2509.07792](https://arxiv.org/abs/2509.07792), Conjecture 1.1.

## TLDR

The conjecture is a formula for sums of products of ζ evaluated near the zeros ρ of ζ:

Σ_{0<γ≤T} ζ(ρ+α₁)⋯ζ(ρ+α_k).

It has a main term plus an error claimed to be O(T^{1/2+ε}) for every set of shifts with |Re α_j| < 1/4.

**The main terms are right** (after two misprints are fixed). The leading ones are now proved for every k when all shifts have positive real part (Theorem 5). **The error claim is false** whenever some shifts point to the left of the critical line (Re α < 0).

- **One ζ (k = 1).** There is an extra oscillating term, built from the zeros themselves, of size T^{1/2−Re α}. For Re α < 0 this is larger than T^{1/2+ε}. Theorem 1 proves it, assuming RH, as the conjecture does; the proof is in [PROOF.md](PROOF.md). On the first 2 million zeros, the conjecture's error E(T) follows this extra term with correlation 0.999 (α = −0.2).
- **Three or more ζ's.** A single zero already makes the sum jump by more than T^{1/2} when the negative real parts add up to more than 1/2, e.g. α = (−0.2, −0.2, −0.2) (Proposition 2).
- **Two ζ's** with negative shifts: open, but with one negative shift the mechanism is now identified and tested. The extra term is a sum over the zeros of *every* Dirichlet L-function, not just ζ. A formula from a second Gemini report matches the data: correlation 0.98 for the real part and 0.95 for the imaginary part at α = (−0.2, 1.2), and it weakens as the positive shift shrinks, as predicted (§3).
- **Side result.** The same mechanism breaks the square-root error term in the Conrey–Farmer–Zirnbauer ratios conjecture when the shifts are fixed, rather than of size about 1/log T. This already happens for the simplest integral ∫ ζ(1/2−it+b)/ζ(1/2+it+g) dt (Theorem 3, Corollary 4).

Two possible fixes are consistent with everything here:
- weaken the error to O(T^{1−δ}), which the paper's own Remark 4 mentions as an option some authors prefer;
- or keep T^{1/2+ε} and add the zero sum. At k = 1 that sum is P(T) = Σ_ρ ζ(ρ−α) x^{ρ−α}/(ρ−α), with x = T/2π.

Status:
- The proofs are short. Three pieces are by Gemini 4 Neon: the Laplace identity (Lemma 1), the jump argument (Proposition 2) and Theorem 5. Claude checked them. Two separate Gemini reports each found the k = 1 Ω result independently.
- Nothing here has been checked by a person.
- As far as we found, the failure of the square-root error term for fixed negative shifts has not been noted before. We checked the papers citing arXiv:2509.07792, and searched the literature on the ratios conjecture's error term.

## The conjecture

For the precise statement see the paper. Assume RH and |Re α_j| < 1/4. The conjecture states

Σ_{0<γ≤T} Π_j ζ(ρ+α_j) = (1/2π)∫₁^T (d/dδ)[Z_{α;δ} + Σ_j (t/2π)^{−α_j−δ} Z_{α^{(j)};−α_j}]_{δ=0} dt + X(T) + O(T^{1/2+ε}).

Here Z is a ratio of ζ(1+·) values times an Euler product A, and X(T) is printed as (T/2π) log(T/2π).

For k = 1 this reduces to

M_α(T) = x(log x − 1) + (ζ'/ζ)(1+α) x − ζ(1−α) x^{1−α}/(1−α), with x = T/2π

(with X corrected; see erratum 2).

Remark 4 of the paper: "The error term in Conjecture 1.1 can be contentious. While some authors prefer an error term of O(T^{1−δ}) … we suggest an error term of O(T^{1/2+ε}), in keeping with the original statements of the recipe/Ratios Conjecture."

## Results

### 1. k = 1: the error has a term of size T^{1/2−Re α}

**Theorem 1** (PROOF.md). Assume RH and −1/2 < Re α < 0. Then E_α(T) = S_α(T) − M_α(T) is not O(T^θ) for any θ < 1/2 − Re α. In particular it is not O(T^{1/2+ε}).

Mechanism: the Laplace transform of S_α is, exactly up to a bounded function, a Dirichlet-series expression whose Mellin transform is Γ(w)ζ(w)(ζ'/ζ)(w+α) (Lemma 1). That function has poles at w = ρ − α, with real part 1/2 − Re α. Landau's argument turns each pole into a term x^{ρ−α}.

Gemini's Theorem 7, which we checked, gives the sharp form, E_α(T) = Ω(T^{1/2−Re α}), for all 0 < |Re α| < 1/2. For Re α > 0 that is smaller than T^{1/2}, so the conjecture is not contradicted there.

**Numerics.**
- Data: S_α(T) at the first 2,001,052 zeros (Odlyzko's table, Newton-refined, T up to 1.13·10⁶).
- Method: compare E_α(T) with the zero sum P_α(T) over the first 500 zeros. Both are smoothed with a Gaussian of width 0.02 in log T, at 40 heights from T = 3000 to 10⁶.
- In the table, p = 1/2 − Re α ([`results/explicit1s.log`](results/explicit1s.log)).

| α | RMS of E/x^p | RMS of (E − P)/x^p | correlation of E and P |
|---|---|---|---|
| −0.2 | 0.0310 | 0.0031 | 0.999 |
| −0.1 | 0.0168 | 0.0043 | 0.987 |
| −0.1 + 0.4i | 0.0686 | 0.0085 | 0.994 |
| 0.1 | 0.0281 | 0.0188 | 0.883 |
| 0.2 | 0.0609 | 0.0404 | 0.918 |
| 0.1 + 0.3i | 0.0656 | 0.0212 | 0.946 |

For Re α > 0 the leftover E − P is mostly a constant of about 0.5 in absolute terms (an O(1) term). Divided by the small factor x^p, it does not shrink.

The coefficient of the extra term is small. At T = 1.13·10⁶, |E| is about 0.7·√T for α = −0.2, compared with 0.01·√T for α = +0.2. It is detectable because its exact shape is known. The theorem is what settles the asymptotics.

### 2. k ≥ 3: single jumps

**Proposition 2** (PROOF.md; Gemini's Proposition 11). Assume RH and every Re α_j ≠ 0. Let Σ₋ = Σ_j max(0, −Re α_j). Then the error is Ω(T^{Σ₋−ε}).

Proof idea: at each zero the sum jumps by Π_j ζ(ρ+α_j). The functional equation makes each factor with Re α_j < 0 of size about γ^{|Re α_j|}. Under RH the other factors are not small.

With k ≥ 3, Σ₋ can exceed 1/2 inside the allowed range; for example (−0.2, −0.2, −0.2) gives 0.6. There the conjecture fails.

### 3. k = 2 with negative shifts (open; the mechanism for one negative shift is identified)

**One negative shift, α₁ < 0 < α₂.** Swap only ζ(s+α₁) by the functional equation, as in Lemma 1. The other factor ζ(s+α₂) then brings in additive twists e(k/n), and through them the zeros of every Dirichlet L-function. A second Gemini 4 Neon report derived the explicit candidate below. It has size T^{1/2−Re α₁}, like the k = 1 term.

P(T) = ζ(1−α₁+α₂) Σ_{q₀≥1} φ(q₀)⁻¹ Σ*_{ψ mod q₀} τ(ψ̄) Σ_{ρ_ψ} q₀^{ρ_ψ−1−α₂} E_ψ(ρ_ψ−α₁) L(ρ_ψ−α₁, ψ) x^{ρ_ψ−α₁}/(ρ_ψ−α₁),

E_ψ(ρ_ψ−α₁) = Π_{p∤q₀} (1 − (ψ̄(p) p^{ρ_ψ−1−α₂} − p^{−1+α₁−α₂})/(p−1)).

Here ψ runs over primitive characters, τ is the Gauss sum and x = T/2π. At q₀ = 1 this is the k = 1 term times an Euler product. Two features can be tested directly:
- For real shifts, the real part of P comes from even characters, including ζ, and the imaginary part from odd ones (conductors 3, 4, 7, 8, …). So ζ's own zeros cannot explain Im E at all. That is why our earlier ζ-only candidates failed.
- The conductor sum converges like Σ q₀^{−1−2α₂} log q₀, which is slow when α₂ is small.

We tested it with α₁ = −0.2 and α₂ from 1.2 down to 0.2. The test uses:
- the zeros of all primitive L-functions of conductor ≤ 12, up to height 100 (3,180 zeros, [`scripts/lzeros.py`](scripts/lzeros.py));
- ζ(ρ+α₂) at the 2 million zeros for the new shifts ([`scripts/run_shifts_b.py`](scripts/run_shifts_b.py); evaluator checked against Arb to 10⁻⁹ in [`results/validate_shift.log`](results/validate_shift.log));
- the same smoothing as in §1.

Correlation of the smoothed E/x^{0.7} with P ([`scripts/bsweep.py`](scripts/bsweep.py), [`results/bsweep.log`](results/bsweep.log)):

| α₂ | Re: q₀ = 1 only | Re: q₀ ≤ 12 | Im: q₀ ≤ 12 |
|---|---|---|---|
| 1.2 | 0.958 | 0.981 | 0.954 |
| 0.8 | 0.816 | 0.899 | 0.898 |
| 0.5 | 0.656 | 0.798 | 0.824 |
| 0.35 | 0.514 | 0.672 | 0.784 |
| 0.2 | 0.387 | 0.533 | 0.746 |

At α₂ = 1.2 we also fitted each conductor group (1, 3, 4, 5, 7–8, 9–12) with its own scale. The fitted scales are 0.89–1.01, so the formula is right including its normalisation ([`scripts/bsplit.py`](scripts/bsplit.py), [`results/bsplit.log`](results/bsplit.log)). The report's quoted value for the χ₋₄ coefficient is smaller than the formula by a factor 1 + 2^{−1.4}, apparently a slip. The data favour the formula: the fitted χ₋₄ scale is 0.89, where the quoted value would need 0.73. As α₂ decreases the fit degrades, as the slow convergence over conductors predicts. At α₂ = 0.2 the predicted size is still T^{0.7}, and the data are of that size: the RMS of the smoothed E/x^{0.7} is 0.36.

For Re α₂ > 1 the same report gives a proof, under GRH, that the error is not O(T^θ) for θ < 1/2 − Re α₁. The proof runs through an exact Laplace identity with additive twists. We have not checked it, and it lies outside the conjecture's range |Re α_j| < 1/4. Inside that range the identity no longer converges absolutely, and a proof is open.

**Both shifts negative.** Now both factors must be swapped. The Laplace kernel becomes a Bessel function with the nonlinear twist e(2√n), and the Landau argument of Theorem 1 does not go through. Gemini's heuristic predicts an error of size T^{1/2+Σ₋}√(log T) with no almost-periodic structure. The error in the data is large but noisy ([`scripts/k2scale.py`](scripts/k2scale.py)). We have neither a proof nor a testable formula.

### 4. The same term in the ratios conjecture

**Theorem 3 and Corollary 4** (PROOF.md). Assume RH, g > 0 and −1/2 < b + g < 0. Then

I(T) = ∫₁^T ζ(1/2−it+b)/ζ(1/2+it+g) dt

satisfies I(T) − T/ζ(1+b+g) ≠ O(T^θ) for every θ < 1/2 − b − g.

The Conrey–Farmer–Zirnbauer ratios conjecture ([arXiv:0711.0718](https://arxiv.org/abs/0711.0718), §5), with K = 0 and L = Q = 1, predicts I(T) = T/ζ(1+b+g) + O(T^{1/2+ε}). Its hypotheses hold here: in their notation both shifts, −b and g, have positive real part. These shifts are also inside Conrey–Snaith's stated ranges ([math/0509480](https://arxiv.org/abs/math/0509480), §2), where the error is "believed to be uniform".

The extra term matters only when the shifts are fixed. For shifts ≪ 1/log T, the usual regime in applications, it is O(T^{1/2}).

It also needs a numerator shift that points left of the critical line by more than the crossed denominator shift points right (b < −g). Two recent papers derive prime-pair asymptotics from ratios formulas: Lee ([arXiv:2610.32672](https://arxiv.org/abs/2610.32672)) and Gou, Wang and Xu ([arXiv:2611.18825](https://arxiv.org/abs/2611.18825)). Both assume two-over-two formulas
∫ ζ(1/2+α+it)ζ(1/2+β−it) / (ζ(1/2+γ+it)ζ(1/2+δ−it)) dt
only with all four shifts of positive real part. By the same mechanism, the corresponding terms there would have exponents 1/2 − Re(α+δ) and 1/2 − Re(β+γ), both below 1/2. So nothing here bears on those hypotheses.

**Numerics.** We integrated I(T) to T = 200,000 (step 0.01, with b = ±0.2 and g = 0.05). We compared I(T) − (T−1)/ζ(1+b+g) with

P(T) = 2π Σ_ρ ζ(ρ−b−g) x^{ρ−b−g}/((ρ−b−g)ζ'(ρ))

over the first 500 zeros, smoothed as above, for T between 5000 and 200,000 ([`results/ratio_analyze.log`](results/ratio_analyze.log)):

- **b = −0.2** (P of size T^{0.65}): correlation 0.978. The leftover is close to a constant (≈ 8).
- **b = +0.2:** correlation 0.886.

The smoothed I − main also equals 2π times the partial sums Σ_{n≤x} B(n) (minus their main term) to 3–4 digits. Here B(n) are the coefficients of ζ(w)/ζ(w+b+g). This is the transfer that Lemma 3 makes exact.

### 5. Errata, and the main terms are right

**Theorem 5** (PROOF.md; Theorem 1(a) of a second Gemini report, checked). Assume RH and 0 < min Re α_j ≤ 1. Then for every k,

Σ_{0<γ≤T} Π_j ζ(ρ+α_j) = (T/2π)(log(T/2π) − 1) + C₀(α)·T/2π + O(T^{1−min Re α_j+ε}),

where C₀(α) = Σ_j (ζ'/ζ)(1+α_j) + ∂_δ log A_α(0) is the conjecture's constant. This proves the zero-swap part of the conjecture, with A and with the corrected X(T). The error is the size of the one-swap terms, which this theorem does not reach for k ≥ 2.

The two misprints:

1. **The integrated main term for Σ ζ'(ρ)².** It should be

   (T/2π)[L³/6 − 0.53622 L² + 3.19755 L − 5.72630], with L = log(T/2π).

   The paper prints −0.52037, 2.95321, −4.65238. Its integrand, L³/6 − 0.036219 L² + 2.125115 L − 2.528746, is right: we recomputed it from the paper's definitions ([`scripts/mainterm.py`](scripts/mainterm.py)). The printed integrated form does not follow from that integrand.
2. **The term X(T).** It should be (T/2π)(log(T/2π) − 1) = (1/2π)∫ log(t/2π) dt, not the printed (T/2π) log(T/2π). The printed version adds T/2π to the main term. With it, E(T)/(T/2π) ≈ −1 at T = 1.13·10⁶ for every shift set with positive real parts; with the fix it is within 0.06 of 0 for k ≤ 3 ([`results/test_shift.log`](results/test_shift.log)). Sets with negative shifts have the large errors of §1–2. A quick sanity check: at k = 1 and α = 0 the sum is Σ ζ(ρ) = 0. The printed main term gives T/2π.

With both fixes, the arithmetic factor A is also confirmed numerically. At k = 2, for example with shifts (0.1, 0.2):
- with A, E(T)/(T/2π) = 0.0009 at T = 1.13·10⁶;
- with A replaced by 1, it is −0.30.

We also compared the derivative moments ζ', ζ'', ζ'², ζ'ζ'', ζ''², ζ'³, ζ'²ζ'' and ζ'⁴ with their conjectured main terms. No bias showed up ([`results/compare.log`](results/compare.log)). But heavy tails make that test weak for the lower-order coefficients.

## Files

- [`PROOF.md`](PROOF.md): Theorem 1, Proposition 2, Theorem 3 and Corollary 4, with the two Laplace identities (Lemmas 1 and 3), and Theorem 5.
- [`check_zeta.py`](check_zeta.py): the CI check. It is self-contained and takes about 40 s; zeros and ζ values come from python-flint. It checks erratum 1, both Laplace identities, and E_α ≈ P_α for α = −0.2 up to T = 6000 (correlation 0.92 at that height).
- [`scripts/`](scripts/): the full computation.
  1. Get the zero table [zeros6.gz](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz) (Odlyzko's first 2,001,052 zeros).
  2. Run `run_all.py zeros6.gz jets2M.npz`. This Newton-refines the zeros and computes ζ', ζ'', ζ''' by a vectorized Riemann–Siegel formula ([`rsjet.py`](scripts/rsjet.py), validated against Arb by [`validate.py`](scripts/validate.py)). About 1 minute.
  3. Run [`run_shifts.py`](scripts/run_shifts.py), which computes ζ(ρ+α) for 14 shifts ([`offline.py`](scripts/offline.py)).
  4. The main terms are in [`mainterm.py`](scripts/mainterm.py) (derivative moments) and [`mainshift.py`](scripts/mainshift.py) (shifted moments; Euler products over primes up to 10⁷).
  5. Tests: [`compare.py`](scripts/compare.py), [`bias.py`](scripts/bias.py), [`test_shift.py`](scripts/test_shift.py), [`explicit1s.py`](scripts/explicit1s.py), [`k2scale.py`](scripts/k2scale.py).
  6. The ratio integral: [`ratio_test.py`](scripts/ratio_test.py) `200000 0.01 0.05 -0.2,0.2` (about 6 minutes), then [`ratio_analyze.py`](scripts/ratio_analyze.py) and [`ratio_laplace.py`](scripts/ratio_laplace.py).
  7. Lemma 1 on 2 million zeros: [`laplace_check.py`](scripts/laplace_check.py).
  8. k = 2, one negative shift: [`run_shifts_b.py`](scripts/run_shifts_b.py) (4 more shifts, 2 minutes), [`lzeros.py`](scripts/lzeros.py) `12 100 -0.2` (Dirichlet L-zeros, 3 minutes), then [`bsweep.py`](scripts/bsweep.py) and [`bsplit.py`](scripts/bsplit.py).
- [`results/`](results/): the logs quoted above.

## Credits and literature

**Gemini 4 Neon.** Asked by Claude to analyse the k = 1 error term, it produced:
- the Laplace identity (Lemma 1);
- the sharp Ω theorem;
- the single-jump proposition;
- the k = 2 heuristics;
- in a second report, Theorem 5 and an independent proof of the k = 1 Ω result;
- in a third report, the k = 2 explicit term over Dirichlet L-zeros (§3), the claimed proof for Re α₂ > 1, and the Bessel-kernel analysis of the both-negative case.

**Claude.**
- the numerics and the errata;
- the Landau-type proofs of Theorems 1 and 3;
- the ratio integral (Lemma 3, Corollary 4).

**Related work.**
- Durkan, Hughes and Pearce-Crump ([arXiv:2601.06292](https://arxiv.org/abs/2601.06292)) prove the full asymptotic for the conjugated second moment Σ ζ^{(μ)}(ρ)ζ^{(ν)}(1−ρ). It does not cover the unconjugated sums here.
- The same authors prove a generalised Landau–Gonek formula for Σ χ(ρ)X^ρ ([arXiv:2601.18025](https://arxiv.org/abs/2601.18025)). That is the same circle of ideas as Lemma 1. Their applications are to unshifted sums Σ ζ^{(ν)}(ρ).
- For α = 0 and its derivatives, Hughes and Pearce-Crump (2022) proved the k = 1 asymptotic under RH with error O(T^{1/2}(log T)^{13/4}). That agrees with Theorem 1: at Re α = 0 the extra term has size T^{1/2}.
- CFZ themselves write that they have "no objective evidence" for the square-root error term and did not specify the allowed range of shifts.
