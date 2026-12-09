# Proofs

Notation and standing assumptions:

- RH is assumed throughout. Conjecture 1.1 of Hughes–Pearce-Crump ([arXiv:2509.07792](https://arxiv.org/abs/2509.07792)) assumes it too.
- ρ = 1/2 + iγ runs over the nontrivial zeros, counted with multiplicity m_ρ.
- χ is the factor in ζ(s) = χ(s)ζ(1−s).

For a fixed shift α, set x = T/2π and define

- S_α(T) = Σ_{0<γ≤T} ζ(ρ+α);
- M_α(T) = x(log x − 1) + (ζ'/ζ)(1+α)·x − ζ(1−α)·x^{1−α}/(1−α);
- E_α(T) = S_α(T) − M_α(T).

M_α(T) is the k = 1 case of Conjecture 1.1, with the misprint X(T) corrected (erratum 2 in the README), up to O(1). For k = 1 the arithmetic factor A is identically 1. The conjecture asserts E_α(T) = O(T^{1/2+ε}) whenever |Re α| < 1/4.

## Theorem 1 (k = 1)

*Assume RH and let −1/2 < Re α < 0. Then for every θ < 1/2 − Re α, E_α(T) is not O(T^θ).*

Every α with −1/4 < Re α < 0 is allowed by Conjecture 1.1. Taking θ = 1/2 + ε with ε < |Re α| shows the conjecture is false for each such α.

The underlying reason is the term

P_α(T) = Σ_ρ ζ(ρ−α) x^{ρ−α}/(ρ−α),

which is of size x^{1/2−Re α}. It comes from the poles of ζ'/ζ(w+α) at w = ρ − α (see Step 4). The README shows numerically that E_α(T) ≈ P_α(T).

**Sharper form.** Gemini 4 Neon proved more in its Theorem 7, which we read and checked: E_α(T) = Ω(T^{1/2−Re α}) for every 0 < |Re α| < 1/2, with an explicit constant (its proof uses the Laplace transform at real λ and an absolutely convergent almost periodic series). The proof below is shorter and loses only the ε. It is also the version that carries over to the ratio integral in Theorem 3.

### Lemma 1 (an exact Laplace identity)

*Assume RH and fix α. For Re λ > 0 and |λ| ≤ 1/4, put z = −2πi(e^{iλ} − 1); then Re z > 0. Let*

*c_α(k) = Σ_{m|k} Λ(m) m^{−α},*

*so that −Σ_k c_α(k) k^{−w} = ζ(w)·(ζ'/ζ)(w+α). Then*

*F_α(λ) := Σ_{γ>0} m_ρ ζ(ρ+α) e^{−λγ} = (log(1/(2πλ)) − γ_E)/(2πλ) − e^{iλ(1/2−α)} Σ_{k≥2} c_α(k) e^{−kz} + R_α(λ),*

*where R_α is bounded on this region.*

This identity and its proof are from Gemini's report (its Lemma 1). We checked the proof. `check_zeta.py` §2 checks the identity numerically for three shifts and four values of λ, including a complex one: the remainder R_α is the same number (≈ 0.90 − 0.07i) at every λ, to 0.016. An independent run on 2,001,052 zeros at λ between 10⁻³ and 10⁻⁴ ([`results/laplace_check.log`](results/laplace_check.log)) gives the same, to 10⁻³.

**Proof outline.**

Step 1: residue theorem. Integrate (ζ'/ζ)(s)·ζ(s+α)·e^{iλ(s−1/2)} around the rectangle with corners 1−c+iT₀, c+iT₀, c+iT_m and 1−c+iT_m, where c = 2 + |Re α|. At s = ρ the factor e^{iλ(s−1/2)} equals e^{−λγ}.
- The heights T_m are chosen where ζ'/ζ ≪ log² T_m.
- The top edge tends to 0, because of the factor e^{−(Re λ)T_m}.
- The bottom edge is O(1).
- The right edge is a Dirichlet series with absolutely convergent coefficients. Integrated term by term, it gives Σ_n a(n) n^{−c−iT₀}/(λ + i log n) up to bounded factors, which is O(1).

Step 2: split the left edge. On it, use (ζ'/ζ)(s) = (χ'/χ)(s) − (ζ'/ζ)(1−s).

Step 3: the χ'/χ part. Here ζ(s+α) is analytic, so move this part back to Re s = c, where ζ(s+α) is a convergent Dirichlet series.
- The term n = 1 gives (1/2π)∫₀^∞ log(t/2π) e^{−λt} dt + O(1), which equals (log(1/(2πλ)) − γ_E)/(2πλ) + O(1).
- The terms n ≥ 2 are O(1) after two integrations by parts.

Step 4: the ζ'/ζ(1−s) part. Write ζ(s+α) = χ(s+α)ζ(1−s−α). The product (ζ'/ζ)(1−s)·ζ(1−s−α) equals −Σ c_α(k) k^{−(1−s)}, absolutely convergent on Re s = 1−c.
- For each k, write χ(1−u) = (2π)^{−u}(e^{iπu/2} + e^{−iπu/2})Γ(u). One of the two halves is exponentially small on the ray. The other can be completed to the whole vertical line at bounded cost, also by exponential decay.
- That completed integral is the Cahen–Mellin integral (1/2πi)∫Γ(w)Z^{−w}dw = e^{−Z}, with Z = kz − 2πik.
- Since e^{2πik} = 1, this gives e^{iλ(1/2−α)} e^{−kz} exactly. ∎

### Proof of Theorem 1

Suppose that |E_α(t)| ≤ C(1+t)^θ for all t ≥ 0, with 1/2 ≤ θ < 1/2 − Re α. Then θ > −Re α. We derive a contradiction in four steps.

*Step 1 (Abelian bound).* For Re λ > 0 we have λ∫₀^∞ S_α(t)e^{−λt}dt = F_α(λ). Also

λ∫₀^∞ M_α(t)e^{−λt}dt = (log(1/(2πλ)) − γ_E)/(2πλ) + (ζ'/ζ)(1+α)/(2πλ) − ζ(1−α)Γ(1−α)(2πλ)^{α−1}.

Hence λ∫₀^∞ E_α e^{−λt}dt equals F_α(λ) minus this, and its size is at most C|λ|Γ(1+θ)(Re λ)^{−1−θ}.

*Step 2 (make z real).* For small u > 0 let

λ(u) = −i log(1 + iu/2π) = arctan(u/2π) − (i/2) log(1 + u²/4π²).

Then z_{λ(u)} = u, Re λ ≍ u, |λ| ≍ u, 2πλ = u(1 + O(u)), and e^{iλ(1/2−α)} = 1 + O(u). Lemma 1 and Step 1 then give, as u → 0+,

H(u) := Σ_k c_α(k)e^{−ku} + (ζ'/ζ)(1+α)/u − ζ(1−α)Γ(1−α)u^{α−1} = O(u^{−θ}).

Replacing 2πλ by u, and dropping the factor e^{iλ(1/2−α)}, costs only O(1 + u^{Re α}). That is O(u^{−θ}) because −Re α < θ.

*Step 3 (Mellin transform).* For Re w large,

∫₀^∞ Σ_k c_α(k)e^{−ku} u^{w−1} du = Γ(w) Σ_k c_α(k) k^{−w} = −Γ(w)ζ(w)(ζ'/ζ)(w+α).

Split the integral at u = 1.
- The piece over [1, ∞) is entire, since c_α(1) = 0 and the sum is ≪ e^{−u} there.
- On (0, 1), substitute the definition of H. The two explicit terms integrate to −(ζ'/ζ)(1+α)/(w−1) + ζ(1−α)Γ(1−α)/(w−1+α).
- By Step 2, ∫₀¹ H(u)u^{w−1}du is analytic for Re w > θ.

So Γ(w)ζ(w)(ζ'/ζ)(w+α) continues meromorphically to Re w > θ, with poles at most at w = 1 and w = 1 − α.

*Step 4 (a pole that should not be there).* Take any zero ρ and set w₀ = ρ − α. Then Re w₀ = 1/2 − Re α, which lies in (θ, 1).
- (ζ'/ζ)(w+α) has a pole at w₀ with residue m_ρ ≥ 1.
- Γ(w₀) ≠ 0.
- ζ(w₀) ≠ 0, because 1/2 < Re w₀ < 1 and RH holds.
- w₀ ≠ 1 because Re w₀ < 1, and w₀ ≠ 1 − α because γ ≠ 0.

So the function has a pole at w₀, which Step 3 excludes. ∎

The argument needs no simplicity of zeros, no convergence of a sum over zeros, and no positivity. It is Landau's oscillation argument applied through Lemma 1.

## Proposition 2 (k ≥ 3: single jumps)

*Assume RH. Let α₁, …, α_k be fixed with every Re α_j ≠ 0, and set Σ₋ = Σ_j max(0, −Re α_j). Then for every ε > 0,*

*S_α(T) − M_α(T) = Ω(T^{Σ₋−ε})*

*for any continuous main term M_α. If k ≥ 3, Σ₋ can exceed 1/2 within |Re α_j| < 1/4, for example α = (−0.2, −0.2, −0.2) with Σ₋ = 0.6. There Conjecture 1.1 fails.*

This is Proposition 11(a) of Gemini's report; we checked it.

**Proof.** At a zero ρ with γ large, S_α jumps by m_ρ Π_j ζ(ρ+α_j).
- If Re α_j < 0, write ζ(ρ+α_j) = χ(ρ+α_j)ζ(1−ρ−α_j). Here |χ(ρ+α_j)| ≍ γ^{|Re α_j|}, and the remaining factor is ζ at real part 1/2 + |Re α_j| > 1/2.
- Under RH, |ζ(σ+it)|^{−1} ≪_ε t^ε for any fixed σ > 1/2 (Titchmarsh, §14.2).
- So the jump is ≫ γ^{Σ₋−ε}. Since M_α is continuous, |E| ≥ (jump)/2 just before or at γ. ∎

For k = 2 a single jump is only of size T^{Σ₋} ≤ T^{1/2}, so this argument gives nothing there. k = 2 with negative shifts remains open; see the README.

## Theorem 3 (the simplest ratio integral)

*Assume RH. Let b and g be real, with g > 0 and −1/2 < b + g < 0, and put*

*I(T) = ∫₁^T ζ(1/2−it+b)/ζ(1/2+it+g) dt.*

*Then for every θ < 1/2 − b − g, I(T) − T/ζ(1+b+g) is not O(T^θ).*

### Lemma 3

*Assume RH and g > 0. For Re λ > 0 and |λ| ≤ 1/4, put z′ = 2πi(e^{−iλ} − 1); then Re z′ > 0. Let B(n) = Σ_{d|n} μ(d) d^{−b−g}, the coefficients of ζ(w)/ζ(w+b+g). Then*

*L(λ) := ∫₁^∞ ζ(1/2−it+b)/ζ(1/2+it+g) e^{−λt} dt = 2π e^{iλ(b−1/2)} Σ_n B(n) e^{−nz′} + R(λ),*

*where R is bounded on this region.*

**Proof.** Step 1: rewrite the integrand. Put s = 1/2 + it. On the critical line ζ(1−s+b) = χ(1−s+b)ζ(s−b), so the integrand is Φ(s)e^{iλ(s−1/2)} with

Φ(s) = χ(1−s+b)ζ(s−b)/ζ(s+g).

Φ is analytic in the region Re s ≥ 1/2, Im s ≥ 1. Under RH, ζ(s+g) has no zeros there. The pole of ζ(s−b) is at height 0, outside the region.

Step 2: move to Re s = 3. The top edge vanishes in the limit:
- Φ grows at most polynomially (under RH, 1/ζ(σ+g+it) ≪ t^ε for σ ≥ 1/2).
- The factor e^{−(Re λ)t} decays exponentially.

The horizontal segment at height 1 is O(1).

Step 3: expand and evaluate. On Re s = 3, ζ(s−b)/ζ(s+g) = Σ_n n^b B(n) n^{−s}. Keep the half (2π)^{−u}e^{−iπu/2}Γ(u) of χ(1−u), where u = s − b. The other half is O(e^{−πt}) on the ray. Complete the kept half to the full line; for t < 0 it decays like e^{−(π−Re λ)|t|}. Substituting w = s − b, term n becomes

2π B(n) e^{iλ(b−1/2)} · (1/2πi)∫Γ(w) Z^{−w} dw, with Z = 2πin e^{−iλ}.

By Cahen–Mellin this equals 2π B(n) e^{iλ(b−1/2)} e^{−Z}, and e^{−Z} = e^{−nz′}. ∎

`check_zeta.py` §4 checks the identity by quadrature up to t = 2000, with b = −0.2 and g = 0.05: the remainder is the same at four values of λ to 0.007. [`results/ratio_laplace.log`](results/ratio_laplace.log) gives the same remainder (0.24 + 0.28i) from a quadrature up to t = 200,000, at λ from 2·10⁻³ to 3·10⁻⁴.

### Proof of Theorem 3

The argument is the same as for Theorem 1.

Suppose I(t) − (t−1)/ζ(1+b+g) = O(t^θ) with 1/2 ≤ θ < 1/2 − b − g. Then:

- λ∫₁^∞ I(t)e^{−λt}dt = L(λ), and λ∫₁^∞ (t−1)e^{−λt}dt = e^{−λ}/λ.
- With λ(u) = i log(1 − iu/2π) we get z′ = u. Lemma 3 then gives

  H(u) := Σ_n B(n)e^{−nu} − 1/(ζ(1+b+g)·u) = O(u^{−θ}).

- Taking Mellin transforms, Γ(w)ζ(w)/ζ(w+b+g) − 1/(ζ(1+b+g)(w−1)) is analytic in Re w > θ.

But w₀ = ρ − b − g is a pole:
- it is a zero of ζ(w+b+g), of any multiplicity;
- Re w₀ = 1/2 − b − g lies in (θ, 1);
- Γ(w₀) ≠ 0, and ζ(w₀) ≠ 0 by RH. ∎

Expanding the poles gives the oscillating term

P(T) = 2π Σ_ρ ζ(ρ−b−g) x^{ρ−b−g}/((ρ−b−g) ζ'(ρ)),

for simple zeros, of size x^{1/2−b−g}. The README compares it with the data.

### Corollary 4 (the ratios conjecture's error term)

Take the ratios conjecture of Conrey–Farmer–Zirnbauer ([arXiv:0711.0718](https://arxiv.org/abs/0711.0718), §5, the conjecture for ζ; Conjecture 5 in the arXiv version) in the case K = 0, L = Q = 1, R = 0, with their α₁ = −b and γ₁ = g. Its hypotheses are Re γ₁ > 0 and Re α₁ > −1/2. Here Y_U A = 1/ζ(1+b+g), so the conjecture asserts

I(T) = T/ζ(1+b+g) + O(T^{1/2+ε}).

By Theorem 3 this is false whenever b + g < 0. Take for example b = −0.2 and g = 0.05:
- Both of their shifts, 0.2 and 0.05, have positive real part.
- The shifts are inside Conrey–Snaith's ranges ([math/0509480](https://arxiv.org/abs/math/0509480), §2): |Re α| < 1/4 for numerator shifts and 1/log T ≪ Re γ < 1/4 for denominator shifts. In those ranges the error term is "believed to be uniform".
- The true error is at least T^{0.65−ε}.

Two remarks:
- The extra term has size T^{1/2+Re(α₁−γ₁)}. It is harmless when the shifts are ≪ 1/log T, which is the usual regime in applications. A weaker error term O(T^{1−δ}) is also consistent with it.
- CFZ say plainly that they have no objective evidence for the square-root error term, and that they did not specify the allowed range of shifts. This corollary marks one boundary of that range.

## Theorem 5 (the leading main terms, any k)

*Assume RH. Let k ≥ 1 and let α₁, …, α_k satisfy 0 < μ := min_j Re α_j ≤ 1. Put*

*d_α(n) = Σ_{n₁⋯n_k=n} Π_j n_j^{−α_j}.*

*Then*

*S_α(T) = Σ_{0<γ≤T} Π_j ζ(ρ+α_j) = (T/2π)(log(T/2π) − 1) + C₀(α)·T/2π + O(T^{1−μ+ε}),*

*where*

*C₀(α) = Σ_j (ζ'/ζ)(1+α_j) + ∂_δ log A_α(δ)|_{δ=0} = −Σ_n Λ(n) d_α(n)/n.*

So when every shift has positive real part, the zero-swap part of Conjecture 1.1 holds for every k. That includes the arithmetic factor A and the corrected X(T). The error term is the size of the largest one-swap term, T^{1−μ}, so this theorem does not reach the one-swap terms themselves.

This is Theorem 1(a) of a second Gemini 4 Neon report; we checked every estimate. Its idea is to approximate F(s) = Π_j ζ(s+α_j) on the left edge by a smoothed Dirichlet series of length T/2π, without applying the functional equation to F. The same report also found the k = 1 Ω result (its Proposition 8) independently.

**Proof.**

(i) *Contour.* Put η = 1/log T and σ₀ = 1/2 − η. Choose heights t₁ ≍ (log T)² and T' ∈ [T, T+1] where ζ'/ζ ≪ log² T. Integrate (ζ'/ζ)(s)F(s) around the rectangle [σ₀, 2] × [t₁, T'].
- The right edge is O(1): the Dirichlet series has no constant term.
- The horizontal edges are O(T^ε): this uses the Lindelöf bound, which follows from RH.
- On the left edge, write (ζ'/ζ)(s) = (χ'/χ)(s) − (ζ'/ζ)(1−s). The χ'/χ part, moved to Re s = 2, gives N₀(T) + O(T^ε).

Hence S_α(T) = N₀(T) + I + O(T^ε), where

I = (1/2πi)∫_{σ₀+it₁}^{σ₀+iT'} (ζ'/ζ)(1−s) F(s) ds.

(ii) *Smoothing.* Let X = T/2π and D(s) = Σ_n d_α(n) n^{−s} e^{−n/X}. By the Cahen–Mellin integral,

D(s) = (1/2πi)∫_{(2)} F(s+z)Γ(z)X^z dz.

Move this to Re z = c₀ = −μ + ε₁. Here ε₁ ∈ (ε/4, ε/2) is fixed so that the line avoids the poles of F by a fixed distance.
- The pole at z = 0 gives F(s).
- The poles of F(s+z) at z = 1 − α_ℓ − s have |Im z| ≥ (log T)², so the factor Γ(z) makes them O(T^{−9}).
- On Re z = c₀, every factor ζ(s+z+α_j) has real part at least 1/2 + ε₁/2. Lindelöf therefore bounds the product by T^{ε/4}.

So F(s) − D(s) ≪ X^{−μ+ε₁}T^{ε/4} on the left edge. Under RH, |(ζ'/ζ)(1/2+η+it)| ≪ log² T, since every zero is at distance ≥ η from that line. So the contribution of F − D to I is ≪ T^{1−μ+ε}.

(iii) *The main term.* D is entire, and (ζ'/ζ)(1−s) is analytic for Re(1−s) > 1/2. So move ∫(ζ'/ζ)(1−s)D(s)ds to Re s = −η.
- The horizontal pieces are ≪ log² T · Σ_n d_k(n) n^{−μ+η} e^{−n/X} ≪ T^{1−μ+ε}.
- On Re s = −η both factors are absolutely convergent Dirichlet series: −Σ_m Λ(m) m^{−1−η+it} and Σ_n d_α(n) n^{η−it} e^{−n/X}. Integrate term by term.
- The diagonal m = n gives −(T/2π) Σ_n Λ(n) d_α(n) e^{−n/X}/n = C₀(α)X + O(T^{1−μ+ε}).
- For the off-diagonal terms, use |∫(m/n)^{it}dt| ≤ 2/|log(m/n)|. Their total is ≪ (log T) Σ_n d_k(n) n^{−μ+η} log²(2n) e^{−n/X} ≪ T^{1−μ+ε}.

(iv) *The constant.* Put x_j = p^{−1−α_j} and P = Π_j(1 − x_j). Grouping n by prime powers gives Σ_e d_α(p^e)p^{−e} = 1/P, so

−Σ_n Λ(n)d_α(n)/n = −Σ_p log p (1/P − 1).

Split this as −Σ_j Σ_p log p · x_j/(1−x_j), which equals Σ_j (ζ'/ζ)(1+α_j), plus −Σ_p log p (1/P − 1 − Σ_j x_j/(1−x_j)), which equals ∂_δ log A_α(0). ∎

Numerically, with these constants (and the one-swap terms) the leftover |E(T)|/(T/2π) at T = 1.13·10⁶ is below 0.005 for the five k = 2 sets with positive shifts, and 0.01 to 0.06 for the three k = 3 sets ([`results/test_shift.log`](results/test_shift.log)). Dropping A moves it by 0.3 to 1.1 for k = 2 and by 0.5 to 2.2 for k = 3. At k = 4 the data are noisier: leftovers 0.1 and 0.7, against 0.6 and 7 without A.

The same report also claims an extraction of the leading one-swap term for k ≥ 2 in a narrow range of shifts (under RH, or RH and GRH, via additive twists and Dirichlet characters). We have not checked that part, and it is not used here.
