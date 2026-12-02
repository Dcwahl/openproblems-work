# Referee Report: An Explicit Unconditional Upper Bound for the Murty–Murty Second Moment

Reviewed files: [attempt-under-review.md](attempt-under-review.md), [P-proof.md](P-proof.md), [theorem-A.md](theorem-A.md), [constants_K.py.txt](constants_K.py.txt), [check_lemmas.py.txt](check_lemmas.py.txt), and the extracted reference texts in `refs/`.

---

## 1. Summary Table

| # | Item | Verdict | One-line reason |
|---|------|---------|-----------------|
| 1 | Lemma 1 (Selberg weights) | **CORRECT** | $|\rho_m|\le1$, $G(\xi)\ge\log\xi$, identity (1.1), the inner Möbius sum (valid for squarefree $u$), the bijection $n=ku$ (valid for all $d\ge1$), and $Q_d\le (d/\varphi(d))/G(\xi)$ are all completely rigorous. |
| 2 | Lemma 2 (reciprocals in a progression) | **CORRECT** | $X_1\le c_0<X_1+q$ and the integral comparisons hold for all real $0<X_1<X_2$ (including $X_1<1$ and empty sum $J=0$); only a tiny wording nit about $c_{J-1}$ when $J=0$. |
| 3 | Lemma 3 (mean square of remainder) | **CORRECT** | Periodicity/mean zero, Farey expansion, $s=-\bar d$ reduction, lift count $\varphi(m)/\varphi(q)$, both $q\ge B_1$ and $q<B_1$ (with $X_1=B_1/e>0$), weighted Cauchy–Schwarz, Mertens bound, and dual large sieve (LS*) with Gallagher's $\pi N+Q^2$ are all valid. |
| 4 | Proposition 4 (box bound) | **CORRECT** | Level $\xi^2=(D_1B_1)^{1/2}x^{-\varepsilon}\in[1,x]$, $X_d\le L+1$, dyadic Cauchy–Schwarz + Lemma 3 giving $T_3\ll L^{29}(x^{-\tau_1/2}+x^{-\varepsilon})=o(1)$ (fixed $\tau_1,\varepsilon>0$ beat $(2L)^{51}$), and [P, Lemma 2.1] give $4(\tau_2-\tau_1)/(\delta_1+\tau_1)$. |
| 5 | Lemma 5 & Proposition 6 (hard range) | **CORRECT** | Closed $R\subset[0,1)^3$ is covered by half-open cubes with $\tau_1\ge\kappa/2>0$; (S1)–(S4) partition $U_{H_\eta}$; positivity, $a\leftrightarrow b$ symmetry, $V(R')\le\nu(\kappa)$, and limit order ($x\to\infty$, $\varepsilon\to0$, $n\to\infty$, $\kappa\to0$, $\eta\to0$) are all sound. |
| 6 | Closed form for $V_H$ (Lemma 7) & `constants_K.py` | **CORRECT** | Lemma 7's derivation and value ($V_H=0.267652639\ldots$, $K=4.757714138\ldots$) are right and verified by hand; minor presentation nits in line 25 (`4.75772\ldots = 1.4882\,C`) and non-interval `mpf` tail endpoints in `constants_K.py`. |
| 7 | §7 (assembly of Theorem B) | **CORRECT** | Combining [P, Prop. 3.1] and Prop. 6, sending $\eta\downarrow0$ by dominated convergence, and transferring via unconditional [P, §6 part 2] ($M_2(x)\le U(x(\log x)^9)+o(1)$) is airtight. |
| 8 | §8–9 (discussion of what remains) | **GAP** | Core diagnosis, dispersion heuristic ($Q^3/B^2$), and BFI III quote are sound, but the parity-floor claim ("no argument that sieves one prime... $<1.163\,C$") overstates the Type I barrier and is contradicted by Harman's sieve (used in Li arXiv:2508.18285). |
| 9 | Novelty (first explicit $K$) | **CANNOT CHECK** | I know of no paper giving an explicit unconditional $K$ for $\limsup M_2(x)/\log x\le K$ (consistent with `refs/`), but cannot exhaustively rule out very recent or unindexed literature. |
| 10 | Citations | **GAP** | Murty–Murty Thm. 1.2, Fan–Pomerance eq. (9), Gallagher 1967, Vaughan §5, and Hardy–Wright Thm. 429 are accurate, but Gabdullin Thm. 1.1 does *not* reprove $k=2$, and $N-1+Q^2$ is misattributed solely to Montgomery–Vaughan 1973. |
| 11 | `check_lemmas.py.txt` | **GAP** | Sound sanity checks overall, but the prose overstates what the code asserts (7 values of $\xi\le31$ rather than all $\xi\le31$, `1e-9` assert rather than $10^{-15}$, pre-Mertens $\Xi$ rather than $(2L)^{51}$). |

---

## 2. Detailed Notes on Every GAP, CANNOT CHECK, and Minor Nit

### Item 8 — §8–9: Discussion of what remains (**GAP**)

1. **Overstatement of the parity barrier ([attempt-under-review.md](attempt-under-review.md#L384-L385), [L426](attempt-under-review.md#L426))**
   - **What fails:** Line 385 states *"So no argument that sieves one of the two primes and keeps the other can give less than $1.163\,C$,"* and line 426 states *"Sieve methods are capped at factor $2$ by parity (remark 8.1)."* Both are false as stated. The factor-$2$ parity floor applies only to **classical (purely Type I / combinatorial / Selberg) one-dimensional upper-bound sieves**.
   - **Counterexample (from the paper's own cited reference):** Harman's alternative sieve combines Type I and bilinear Type II arithmetic information to break the factor-$2$ barrier for almost-all-moduli Brun–Titchmarsh bounds. Already Fouvry (1985) obtains $1 + (\text{sieve integrals}) < 2$ for $\theta$ near $1/2$ ([li-2508.18285.txt](refs/li-2508.18285.txt#L184-L195)), and Baker–Harman (1996, 1998) and Li (2025) obtain $C(\theta)\to 1^+$ as $\theta\to (1/2)^+$ (e.g., $C_1(0.501)\le 1.00001$ and $C_1(25/49)\le 1.02079$ in [li-2508.18285.txt](refs/li-2508.18285.txt#L1205-L1212)), staying below $2$ on a positive-measure portion of the hard range. Applied to one prime ($db+1$) while keeping $da+1$, a sieve with Type II input is not floored at $2$ (and with full Type I + Type II up to level $1$ gives factor $1$).
   - **Fix:** Qualify lines 385 and 426 to *purely Type I (classical linear/Selberg) one-dimensional upper-bound sieves*, and note that Harman's sieve with Type II input breaks factor $2$ near $\theta=1/2$ (while still yielding constants $>1$ for fixed $\theta>1/2$, hence still falling short of the asymptotic).

2. **Minor technical/clarity slips in §8.2, §8.3, and §9**
   - **§8.2 ([L391](attempt-under-review.md#L391)):** Says *"drop the prime $da+1$ from the remainder by Cauchy–Schwarz ($X_d\le L+1$)."* In fact $X_d$ is removed from the remainder by the *trivial pointwise bound* $0\le X_d\le L+1$; Cauchy–Schwarz is applied afterward to $\sum_{d\sim Y}|R(d)|/d$.
   - **§8.3 ([L400-L407](attempt-under-review.md#L400-L407)):**
     - Deshouillers–Iwaniec's bound $4/(3(1-\theta))$ beats $4$ **only for $\theta < 2/3$** (it exceeds $4$ for $\theta>2/3$ and blows up as $\theta\to1$). One must take $\min(4, 4/(3(1-\theta)))$.
     - The exploratory numbers `4.5168` and `4.4565` (explicitly marked as unclaimed) also implicitly require choosing the larger cofactor $\max(a,b)$ to sieve, i.e., $\theta=\min(\delta/(\delta+\sigma), \delta/(\delta+\tau))$ rather than simply $\theta=\delta/(\delta+\tau)$ (with $\theta=\delta/(\delta+\tau)$ alone, $\min(4, 4/(3(1-\theta)))$ would only give $\approx 4.60$).
     - The list of results from Li omits Fouvry's $(1/2, 3/5)$ branches and Baker–Harman / Li's Harman-sieve bounds (which are sharper near $\theta=1/2$).
     - On line 406, note that partial summation on $\sum_{B_1\le b<B_2}\mathbf 1_P(db+1)/b = \left.\frac{d\pi(t;d,1)}{t-1}\right|_{dB_1}^{dB_2} + d\int_{dB_1}^{dB_2}\frac{\pi(t;d,1)}{(t-1)^2}\,dt$ actually shows that upper bounds on $\pi(t;d,1)$ at $O(L^2)$ geometric grid points $t$ (with $O(D/L^A)$ exceptions, $A>4$) already suffice, without needing primes in short intervals $(dB_1, dB_2]$.
   - **§9 ([L411-L416](attempt-under-review.md#L411-L416)):** In the equivalence $\sum_d\frac{\varphi(d)}{d^2}X_d^2 \iff \sum_d\frac{\varphi(d)}{d^2}(X_d-m_d)^2=o(L)$ on $\mathcal H_\eta\cap\{d<x^{1/3-\eta}\}$, a lower cutoff $d\ge x^{\eta'}$ (as in [P, Prop. 4.1](P-proof.md#L175) and [theorem-A.md](theorem-A.md#L234)) is needed so that $m_d$ is bounded when evaluating the cross term via [P, Lemma 2.1] (the small-$d$ part is $O((\eta'+\eta)L)$ as in (S2)).
   - Everything else in §8–9 is accurate: the factor $4=2/\vartheta$ explanation, the dispersion + Weil heuristic ($Q^3/B^2$ against $N$, beating the large sieve iff $B>N$), and the quotation/analysis of Bombieri–Friedlander–Iwaniec III from [fiorilli-1108.0439.txt](refs/fiorilli-1108.0439.txt#L45-L56) (Theorem 1.2) check out cleanly.

---

### Item 9 — Novelty (**CANNOT CHECK**)

- I do **not** know for sure of any paper giving an explicit unconditional constant $K$ with $\limsup_{x\to\infty} M_2(x)/\log x \le K$.
- All references in `refs/` match §10's summary: Murty–Murty (2021, Thm. 1.2) gives $O(x\log x)$ with no explicit constant; Ding (2023), Fan–Pomerance (2024), Kai Fan (2024), and Gabdullin (2025) quote that upper bound or give unspecified $O$-constants; Ding–Guo–Zhang (2023) is conditional on EH (and inherits Murty–Murty's flawed (4.8)).
- Because I cannot exhaustively verify the entire current literature beyond `refs/` and my training knowledge, the verdict is **CANNOT CHECK**, while noting that the manuscript's cautious phrasing (*"I found no explicit upper constant in the literature"*) is entirely appropriate and consistent with what I know.

---

### Item 10 — Citations (**GAP**)

1. **Gabdullin, Theorem 1.1 ([attempt-under-review.md](attempt-under-review.md#L64-L65))**
   - **What fails:** The text states *"Gabdullin (arXiv:2505.24050, Theorem 1.1 with $k=2$) reproves the order of magnitude."* While Gabdullin's Theorem 1.1 is stated for all integers $k\ge 2$, he does **not** reprove $k=2$: on p. 4 ([gabdullin-2505.24050.txt](refs/gabdullin-2505.24050.txt#L170-L171)) he explicitly writes *"Since the cases $k = 2$ and $k = 3$ of Theorem 1.1 were established in the previous works, we will focus on the case $k \ge 4$,"* and §4 proves the upper bound by induction starting at $k\ge 4$ ([gabdullin-2505.24050.txt](refs/gabdullin-2505.24050.txt#L985)).
   - **Fix:** Replace *"reproves the order of magnitude"* with *"establishes the order of magnitude for all $k\ge 4$ (stating Theorem 1.1 for $k\ge 2$ while citing earlier works for $k=2,3$), with unspecified constants."* (Does not affect the proof, which relies on Murty–Murty Theorem 1.2.)

2. **Large sieve attribution for $N-1+Q^2$ ([attempt-under-review.md](attempt-under-review.md#L69-L73))**
   - **What fails:** Line 70 attributes the sharp bound $N-1+Q^2$ specifically to Montgomery–Vaughan, *Mathematika* 20 (1973) 119–134. In fact, Montgomery–Vaughan (1973) proved $N+\delta^{-1}$ (and $N+\frac32\delta_r^{-1}$ in the weighted form); the sharp $N-1+\delta^{-1}$ required Montgomery–Vaughan (1974, *Hilbert's inequality*) together with Paul Cohen's (1977) refinement, or Selberg's proof — exactly as Vaughan's own notes state ([vaughan-large-sieve-notes.txt](refs/vaughan-large-sieve-notes.txt#L148-L152)).
   - **Fix:** Adjust the parenthetical remark to cite Montgomery–Vaughan (1973) for $N+Q^2$ (and MV 1974 + Cohen / Selberg, or Iwaniec–Kowalski Thm. 7.11, for $N-1+Q^2$). The inequality actually *used* in Lemma 3 is Gallagher (1967)'s $\pi N+Q^2$, which is accurately cited (and Vaughan's notes Theorem 3 even gives a self-contained proof of $\ll N+Q^2$, which suffices).

3. **Other citations verified as accurate:**
   - **Murty–Murty Theorem 1.2** ([murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt#L77-L79)): exact match.
   - **Fan–Pomerance eq. (9)** ([fan-pomerance-2401.10427.txt](refs/fan-pomerance-2401.10427.txt#L62-L63)): exact match.
   - **Hardy–Wright Theorem 429**: exact match ($\prod_{p\le x}(1-1/p)\sim e^{-\gamma}/\log x$).
   - **Kai Fan Conjecture 4.1** ([kai-fan-2406.05217.txt](refs/kai-fan-2406.05217.txt#L2412-L2418)), **Fiorilli Theorem 1.2** ([fiorilli-1108.0439.txt](refs/fiorilli-1108.0439.txt#L45-L56)), and all references to **[P]** and **`theorem-A.md`**: exact matches.

---

### Item 11 — `check_lemmas.py.txt` (**GAP**)

The script is clean and mathematically faithful to the lemmas, and it explicitly is not part of the proof, but there are three discrepancies between the prose claims in [attempt-under-review.md](attempt-under-review.md) and what [check_lemmas.py.txt](check_lemmas.py.txt) actually asserts:

1. **Lemma 1 scope and exactness ([attempt-under-review.md](attempt-under-review.md#L146-L147) vs. [check_lemmas.py.txt](check_lemmas.py.txt#L41-L59)):** The text claims exact rational verification of Lemma 1(a)–(c) *"for $\xi\le 31$, $d\le 120$."* The script only tests 7 selected values `xi in [2, 3, 5, 7.5, 10, 20, 31]` (not all integers $\xi\le 31$, omitting $\xi=1$), omits testing $|\lambda_m|\le 3^{\omega(m)}$ and the equality $\sum_{(m,d)=1}\lambda_m/m = Q_d$, and tests $G(\xi)\ge\log\xi$ against floating-point `log(xi) - 1e-12` rather than an exact bound.
2. **Fourier-expansion tolerance ([attempt-under-review.md](attempt-under-review.md#L231) vs. [check_lemmas.py.txt](check_lemmas.py.txt#L96-L120)):** The text says the expansion (ii) is checked *"numerically to $10^{-15}$,"* whereas line 120 only asserts `maxdev < 1e-9` (even if the printed value happened to be $\sim 10^{-15}$, the assertion only enforces $10^{-9}$). Note positively that `rhat` in line 96 is computed via step (iii)'s reduced formula, so comparing `Rd` against `Rf` simultaneously tests both steps (ii) and (iii).
3. **Pre-Mertens $\Xi$ and tighter $E_1$ ([attempt-under-review.md](attempt-under-review.md#L231-L232), [L475-L476](attempt-under-review.md#L475-L476) vs. [check_lemmas.py.txt](check_lemmas.py.txt#L99-L117)):** Line 100 defines `Xi = 4 * (lp + 1) ** 2 * P(3) * P(12) * P(36)` (the intermediate pre-Mertens bound from line 225, since the script takes no ambient $x$), rather than Lemma 3's final $\Xi = 4(\ell_I+1)^2(2L)^{51}$. Likewise, `E1` in line 114 sums $|\lambda_m|2^{\omega(m)}/(\varphi(m)B_1)$ instead of the text's looser $6^{\omega(m)}$ / $(2L)^6$ bound (making the assertion stronger than the text's $E_1$, though the Mertens step is untested). Also line 98 has an unused variable `Xi_terms = {}`.
- **Fix:** Align the prose in lines 146, 231, and 474–476 with what the script tests (state the 7 values of $\xi$, note the `1e-9` assert / printed precision, and note the pre-Mertens $\Xi$), and optionally tighten the assertions in `check_lemmas.py` (e.g., assert `maxdev < 1e-12`, include $\xi=1$, check $\lambda_m$).

---

### Minor Nits on Otherwise CORRECT Items

- **Item 2 (Lemma 2, [L158](attempt-under-review.md#L158)):** In the upper bound, `c_{J-1}` is undefined when $J=0$; rephrase slightly to state the $J=0$ case ($0\le q/X_1+\log(X_2/X_1)$) before writing $\log(c_{J-1}/c_0)$.
- **Item 6 (Statements [L25](attempt-under-review.md#L25) & [constants_K.py.txt](constants_K.py.txt#L6), [L46](constants_K.py.txt#L46), [L52](constants_K.py.txt#L52)):**
  - Line 25 writes `4.75772\ldots = 1.4882\,C`. Since $K=4.757714138\ldots < 4.75772$ and $1.4882\,C \approx 4.75791 \neq 4.75772$, the ellipsis `\ldots` and `=` are misleading; write `\le K < 4.75772 < 1.4882\,C` (or `= 4.757714\ldots = 1.48814\ldots\,C`).
  - In [constants_K.py.txt](constants_K.py.txt#L6), the docstring refers to `attempt.md Lemma 6` instead of `Lemma 7`.
  - In [constants_K.py.txt](constants_K.py.txt#L46) and [L52](constants_K.py.txt#L52), the tail-bound endpoints for `li2_third` and `zeta3` are computed using round-to-nearest `mpf` before wrapping into `iv.mpf([...])`. Although at 40 digits the `mpf` rounding error ($\sim 10^{-40}$ relative) is over 35 orders of magnitude smaller than the analytical slack in both tail inequalities (so the reported enclosure $[4.75771413776, 4.75771413826]$ — whose width $5.0\times 10^{-10}$ matches $K/(\zeta(3)M^3)\approx 4.95\times 10^{-10}$ — is mathematically valid), a strictly rigorous interval script should construct those endpoints directly in outward-rounded `iv.mpf` arithmetic.

---

## 3. Overall Judgement

- **Is Theorem B (and Theorem B′) proved?** **Yes.** Taking the previously refereed results of [P] (Lemma 1.1, Lemma 2.1, Proposition 3.1, and §6) as given — all of which are applied strictly within their hypotheses — the proofs of Lemmas 1–3, Proposition 4, Lemma 5, Proposition 6 (Theorem B′), Lemma 7, and Theorem B (§7) are **complete, rigorous, and free of mathematical errors**. The proof of Lemma 1(c)'s exact bound $Q_d\le(d/\varphi(d))/G(\xi)$, the Fourier reduction in Lemma 3(iii)–(iv) down to variance over $(\mathbb Z/q\mathbb Z)^*$, and the uniform factor-$4$ box bound via the dual Farey large sieve in Proposition 4 are notably clean.
- **Is it fit to post publicly, and after which fixes?** **Yes, after a short set of editorial, citation, and discussion fixes** (none touching the proof of Theorem B or B′):
  1. **Must fix before posting:**
     - Qualify the parity-floor statements in §8.1 ([L385](attempt-under-review.md#L385)) and §9 ([L426](attempt-under-review.md#L426)) so they apply specifically to classical (Type I) one-dimensional upper-bound sieves, not all sieve methods (acknowledging Harman's sieve with Type II input).
     - Fix the Gabdullin citation ([L64-L65](attempt-under-review.md#L64-L65)) so it does not claim he reproves $k=2$.
     - Fix the display slip `4.75772\ldots = 1.4882\,C` ([L25](attempt-under-review.md#L25)).
     - Align the descriptions of `check_lemmas.py` ([L146](attempt-under-review.md#L146), [L231](attempt-under-review.md#L231), [L474-L476](attempt-under-review.md#L474-L476)) with what the script actually asserts.
  2. **Recommended polish:**
     - Refine the Montgomery–Vaughan (1973) attribution ([L70](attempt-under-review.md#L70)).
     - Tighten the small details in §8.2 (pointwise $X_d\le L+1$ vs. Cauchy–Schwarz), §8.3 ($\theta<2/3$ condition for Deshouillers–Iwaniec, $\theta=\min(\theta_a,\theta_b)$), and §9 ($d\ge x^{\eta'}$ cutoff).
     - Compute the tail bounds in [constants_K.py.txt](constants_K.py.txt#L46) and [L52](constants_K.py.txt#L52) directly in `iv.mpf`, and update its docstring from `Lemma 6` to `Lemma 7`.
