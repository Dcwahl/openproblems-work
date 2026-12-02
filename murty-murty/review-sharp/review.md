# Referee Report: *The sharp lower bound for the Murty–Murty second moment*

Reviewed files: [attempt-under-review.md](attempt-under-review.md), [P-proof.md](P-proof.md), [npos.c.txt](npos.c.txt), and the reference extracts in `refs/`.

---

## 1. Summary Table

| # | Item | Verdict | One-line reason |
|---|------|---------|-----------------|
| 1 | Lemma 1 & Lemma 2 | **GAP** | Lemma 1 is right (minor domain wording); Lemma 2's proof omits the empty-integer case $[\alpha,Y]\cap\mathbb Z=\emptyset$ and its statement asks for $f>0$ though Proposition 5 applies it to $f\ge 0$. |
| 2 | Lemma 3 | **CORRECT** | Multiplicative decomposition $g=1*h$, uniform bound $|h(k)|\le 2^{\omega(k)}/k$, error uniformity in $z$, and $B''_z\le B$ are all sound ($B''_z\to B$ is also true, though neither claimed nor needed). |
| 3 | Lemma 4 | **CORRECT** | Divisor splitting, dyadic Montgomery–Vaughan (BT), $i_1/i_0$ bounds ($k\le 4$ and $k\ge 5$), $\ell/\varphi(\ell)\le 2$, and Stieltjes integration by parts all hold uniformly in prime $\ell$ (and $\ell=1$) for $x\ge 3$. |
| 4 | (2.1)–(2.2) | **CORRECT** | Positivity in $n$, expansion of $\Psi$ and $\Xi$, [P, Lemma 1.1], and the auxiliary bounds on $\alpha_d, f_d$ are exact. |
| 5 | Proposition 5 | **GAP** | Core argument ($Q_2$, monotonicity of $f_d\phi_d$, $I(\delta)$, Stieltjes $d$-sum, $\int I=V_\eta$) is sound, but $Q_1$ drops $b\le x/(d\alpha_d)$ (making $\log(x/b)$ undefined for $b\ge x$ and leaving error truncation implicit) and applies Lemma 2 to $f_d\phi_d\ge 0$ without specifying finite $Y$. |
| 6 | Proposition 6 | **GAP** | Core argument (floor bound, $dab\le x$, [P, Lemma 2.1] with $F=G$, $\iint G/(\delta+\tau)=V'_\eta$, tail via Lemma 4) is sound; minor expositional gaps in omitting $db\le x/\alpha_d$ in $Q_3$ before summing errors, leaving $G(\delta,1)=0$ implicit at $\tau=1$, and not stating $db<x\implies m\le x$ in the tail. |
| 7 | §2.3 (Theorem A) | **CORRECT** | Combination $2BV'_\eta - B''_z V_\eta \ge B V_\eta$, absolute uniformity of $C_0$, limit order ($x\to\infty$, then $z\to\infty$, then $\eta\downarrow 0$), and monotone convergence $V_\eta\uparrow\zeta(2)$ are completely rigorous. |
| 8 | §3 (Corollary A.1) | **CORRECT** | Both directions follow cleanly from Theorem A and [P, Prop. 3.1, Lemma 1.2, §6] (note [P, §6, "Upper bound, part 2"]'s bound $M_2(x)\le U(x(\log x)^9)+o(1)$ is indeed unconditional). |
| 9 | §4 (What remains) | **GAP** | Conceptually accurate overall, but §4.3 has a missing $(\log(AD))^{-2}$ factor in the minor-arc target (using $\mathbf 1_P$ instead of $\Lambda$), §4.1 cuts $\mathcal H_\eta$ while stating a hypothesis only for $\mathcal H_0$ and understates the boundary $w$-volume as $O(\rho)$ instead of $O(\rho\log(1/\rho))$, plus minor caveats in §4.2 and §4.4. |
| 10 | Novelty | **CANNOT CHECK** | I know of no paper proving $\liminf M_2(x)/\log x\ge \zeta(2)^2\zeta(3)/\zeta(6)$ unconditionally or using this $n$-positivity Cramér–Granville model for $\omega^*$, though exhaustive verification up to Dec 2026 is not possible from memory. |
| 11 | §2.3 numerics & `npos.c.txt` | **CORRECT** | Code accurately implements $\omega^*(n)$ and $W(n)$ for $e\ge 1$ with no bugs or overflows; ratio and deficit are algebraically derived from its printed columns and cross-check consistently with Fan–Pomerance's exact $M_2(10^k)$ (cannot run to verify raw output directly). |

---

## 2. Detailed Analysis of Every GAP / WRONG (and Notes on Items 10–11)

### Item 1: Lemma 1 & Lemma 2 (**GAP** — minor, trivially fixable)

* **Step 1 ([attempt-under-review.md](attempt-under-review.md#L67-L72), Lemma 2 proof — empty integer interval):**
  The proof begins "Let $a_1\le a_2$ be the least and largest integers in $[\alpha,Y]$". When $1\le \alpha\le Y < \lceil\alpha\rceil$ (for instance $\alpha = 1.2, Y = 1.8$), no integer lies in $[\alpha, Y]$, so $a_1, a_2$ do not exist. This case actually occurs in Propositions 5 and 6 because $\alpha_d = x^\eta/d$ is generically non-integer.
  * **Fix:** Add one sentence: if $[\alpha, Y]\cap\mathbb Z = \emptyset$, then $Y-\alpha < 1$, the sum is $0$, and $0\le \int_\alpha^Y f(t)\,dt \le (Y-\alpha)f(\alpha)\le f(\alpha)$, giving error $\le K_z f(\alpha)\le (\mathcal P+1)K_z f(\alpha)$ (and $\le f(\alpha)$ when $\kappa\equiv\nu\equiv 1$).
* **Step 2 ([attempt-under-review.md](attempt-under-review.md#L61-L65), Lemma 2 statement — $f>0$ vs. $f\ge 0$, and $Y<\alpha$):**
  Lemma 2 assumes $f>0$ on $[\alpha,\infty)$, whereas Proposition 5 ([attempt-under-review.md](attempt-under-review.md#L138-L140)) applies it to $b\mapsto f_d(b)\phi_d(b)$, which is $\ge 0$ and vanishes for $b\ge x/(d\alpha_d)$. Also, when $Y<\alpha$, Propositions 5 and 6 tacitly rely on the error being literally $0$ (not merely $\le (\mathcal P+1)K_z f(\alpha)$) in order to truncate their outer error sums.
  * **Fix:** Change "$f>0$" to "$f\ge 0$" (every line of the proof already works verbatim for $f\ge 0$), and note explicitly that when $Y<\alpha$ both the sum and integral are $0$ (so the difference is $0$).
* **Minor wording nit ([attempt-under-review.md](attempt-under-review.md#L46-L53), Lemma 1):**
  $\kappa(e)$ is defined "For $e\ge 1$", while Lemma 1 says "every block $I$ of $\mathcal P$ consecutive integers". Specify *positive* integers (or extend $\kappa$ periodically to $\mathbb Z$).

---

### Item 5: Proposition 5 (**GAP** — minor, fixable)

* **Step 1 ([attempt-under-review.md](attempt-under-review.md#L134-L138), $b$-range in $Q_1$):**
  Line 134 writes $Q_1 = \sum_{d\le x}\frac{\varphi(d)}{d^2}\sum_{b\ge\alpha_d}\kappa(db)f_d(b)\sum_{\alpha_d\le a\le x/(db)}\kappa(da)f_d(a)$, dropping the upper constraint $b\le x/(d\alpha_d)$ from line 126. Two minor issues follow:
  1. On line 136, $\phi_d(b) = \left(\log\frac{\log(x/b)}{\log(d\alpha_d)}\right)_+$ is literally undefined for $b\ge x$ (where $\log(x/b)\le 0$).
  2. On line 137, the error terms $E_{d,b}$ are summed over "$b\le x$ and $d\le x$", which would diverge if the non-zero bound $|E_{d,b}|\le \frac{(\mathcal P+1)K_z}{\alpha_d\eta L}$ were summed over all $b\ge\alpha_d$; it only works because $E_{d,b}=0$ whenever $b > x/(d\alpha_d)$.
  * **Fix:** Retain the upper bound $b\le x/(d\alpha_d)$ in the $b$-sum on line 134 (which is forced by $a\ge\alpha_d$ and $ab\le x/d$). Since $d\alpha_d = \max(d, x^\eta) \ge x^\eta$, every $b$ in the sum satisfies $b\le x^{1-\eta}<x$, so $\log(x/b)\ge \eta L>0$ throughout (in fact $\phi_d(b) = \log\frac{\log(x/b)}{\log(d\alpha_d)}\ge 0$ without needing $(\cdot)_+$), and the error sum automatically runs only over $b\le x/(d\alpha_d)\le x$.
* **Step 2 ([attempt-under-review.md](attempt-under-review.md#L138-L140), second use of Lemma 2):**
  Lemma 2 is applied to $\sum_{b\ge\alpha_d}\kappa(db)f_d(b)\phi_d(b)$ with $f_d\phi_d\ge 0$ (not $>0$) and no finite upper limit $Y$ stated.
  * **Fix:** With Lemma 2 stated for $f\ge 0$, apply it with $Y = x/(d\alpha_d)$, noting $Y\ge\alpha_d$ for all $d\le x$ (if $d\ge x^\eta$, $\alpha_d=1$ and $Y=x/d\ge 1$; if $d<x^\eta$, $\alpha_d=x^\eta/d$ and $Y=x^{1-\eta}>x^\eta\ge\alpha_d$ since $\eta<1/10$).

Everything else in Proposition 5 ($Q_2$, monotonicity of $f_d\phi_d$, the change of variables for $I(\delta)$, continuity/piecewise monotonicity/total variation of $I$, Riemann–Stieltjes partial summation with Lemma 3 including the boundary at $t=1^-$, and $\int_0^1 I(\delta)\,d\delta = V_\eta$) has been verified and is completely solid.

---

### Item 6: Proposition 6 (**GAP** — very minor, expositional)

* **Step 1 ([attempt-under-review.md](attempt-under-review.md#L164-L168), range of $(d,b)$ in $Q_3$):**
  Line 164 writes $Q_3 = \sum_{d,b}\cdots$ with no upper constraint on $(d,b)$, line 165 replaces the inner sum by $\nu(d)G_d(b) + O(\frac{(\mathcal P+1)K_z}{\alpha_d\eta L})$, and line 168 equates $\sum_{d,b}\frac{\mathbf 1_P(db+1)}{db}$ to $\sum_{p\le x+1}\frac{\tau(p-1)}{p-1}$. That equality (and finiteness of the error sum) requires restricting the outer sum of $Q_3$ to $db\le x/\alpha_d$ (hence $db\le x$) before applying Lemma 2 (or noting that the error vanishes for $db>x/\alpha_d$).
  * **Fix:** Write $db\le x/\alpha_d$ (or $db\le x$) on the outer sum in line 164; then extending the main term to $1\le d,b\le x$ on line 170 is justified in one word since $G(\delta,\tau)=0$ for $db\ge x$.
* **Step 2 ([attempt-under-review.md](attempt-under-review.md#L166-L167), $G$ at $\tau=1$):**
  $G(\delta,\tau) = \left(\log\frac{1-\tau}{\max(\delta,\eta)}\right)_+$ has $\log 0$ at $\tau=1$. Because $\max(\delta,\eta)\ge\eta>0$, $G$ vanishes identically for $\tau\in[1-\eta,1)$, so extending by $G(\delta,1)=0$ makes $G$ genuinely continuous on $[0,1]^2$ and matches $G_d(x)=0$.
  * **Fix:** State explicitly "$G(\delta,1):=0$".
* **Step 3 ([attempt-under-review.md](attempt-under-review.md#L170-L176), range of $m$ in the tail):**
  Line 170 sums over $d,b\le x$ with $\ell\mid d$, and line 174 substitutes $d=\ell d'$, $m=d'b$ and writes $m\le x$. This holds because $G(\delta,\tau)=0$ for $db\ge x$ (line 167), so $db<x$ and hence $m = db/\ell < x/\ell < x$; otherwise $d,b\le x$ alone would only give $m\le x^2/\ell$.
  * **Fix:** Insert "(noting $db<x$ on the support of $G$, so $m=db/\ell<x$)" on line 174. (Also a harmless local symbol reuse: $h(d)$ on line 169 reuses $h$ from Lemma 3's proof.)

Everything substantive in Proposition 6 — the floor-error count $\le \tau(f)x/f$ and (TD), restriction to $dab\le x$, validity of [P, Lemma 2.1] for $F=G$, the exact identity $\iint_{[0,1]^2} G(\delta,\tau)/(\delta+\tau)\,d\delta\,d\tau = V'_\eta$, the product lower bound $\frac{\varphi(d)}{d}\nu(d)\ge 1-\sum_{\ell\mid d,\,\ell>z}1/\ell$, and the tail bound via Lemma 4 and $\sum_{n>z} n^{-2}\le 2/z$ for $z\ge 2$ — is completely correct. (In fact, an independent check confirms that the exact leading constant of $\Xi/(xL)$ is $B'_z V'_\eta$ with $B'_z = \prod_{\ell\le z}(1+\frac{1}{\ell(\ell-1)})$ on both sides $b>d$ and $d>b$, satisfying $B''_z < B'_z < B$ and $(B'_z)^2/B''_z < B$ as required by Cauchy–Schwarz, with $B-B'_z \ll 1/(z\log z)$ absorbed into the $O(1/z)$ tail.)

---

### Item 9: §4 (**GAP** — one concrete formula slip in §4.3, domain/volume slips in §4.1, and minor caveats)

1. **Missing $(\log(AD))^{-2}$ factor in §4.3 ([attempt-under-review.md](attempt-under-review.md#L237-L240)) — concrete error:**
   Line 237 defines $G_A(\alpha) = \sum_{a\sim A}\sum_{d\sim D}\mathbf 1_P(ad+1)e(d\alpha)$ with the prime indicator $\mathbf 1_P$ (not $\Lambda$), and line 238 claims "the minor arcs need $\int_{\mathfrak m}|G_A|^2 = o(A^2 D)$". With $\mathbf 1_P$, the main term of $\int_0^1 |G_A|^2 = \sum_{d\sim D}(\sum_{a\sim A}\mathbf 1_P(ad+1))^2$ is $\asymp A^2 D / (\log(AD))^2$, so $o(A^2 D)$ already holds trivially by Brun–Titchmarsh!
   * **Fix:** Either replace $\mathbf 1_P(ad+1)$ by $\Lambda(ad+1)$ in $G_A(\alpha)$ (so the main term is $\asymp A^2 D$), or replace $o(A^2 D)$ by $o(A^2 D / (\log(AD))^2)$.
   * Also on lines 239–240, the large sieve bound over all characters mod $d\sim D$ (with $N = AD = D^{1+s}$, $s<1$) gives $\asymp \frac{1}{D}(D^2+AD)\frac{AD}{\log(AD)} = \frac{AD^2}{\log(AD)}$ for $\mathbf 1_P$ (or $AD^2\log(AD)$ for $\Lambda$), which loses a factor $D^{1-s}\log(AD)$ (so $D^{1-s}$ up to a $\log$ factor) against the trivial bound. The exponent $D^{1-s}$ itself is exact, and the structural remarks about Balog/Mikawa/MRT and the circularity of the binary circle method in $d$ are accurate.
2. **Domain mismatch and boundary volume in §4.1 ([attempt-under-review.md](attempt-under-review.md#L215-L223)):**
   * Line 215 cuts $\mathcal H_\eta = \{\max(\sigma,\tau)\le \delta+\eta\}$ into boxes, yet the stated log-weighted variance hypothesis (line 220) assumes $0\le s_1<s_2\le t_1<t_2\le 1$, i.e. $\sigma,\tau\le \delta$, which covers interior boxes of $\mathcal H_0 = \{\max(\sigma,\tau)\le\delta\}$, not the part of $\mathcal H_\eta$ with $\delta<\max(\sigma,\tau)\le\delta+\eta$.
     * **Fix:** Cut $\mathcal H_0$ into boxes instead (and handle $\mathcal H_\eta\setminus\mathcal H_0$ away from the diagonal via [P, Prop. 3.1], or send $\eta\to 0$ using the boundary bound).
   * Line 218 asserts that the boxes meeting the boundary of $\mathcal H_\eta$ "have total volume $O(\rho)$ and are bounded by the two-form sieve as in [P, §6, Upper bound part 1]". Because $w(\delta,\sigma,\tau) = \frac{1}{(\delta+\sigma)(\delta+\tau)}$ blows up near $\delta=\sigma=0$ and $\delta=\tau=0$, the boundary strip $\sigma\in[0,\rho]$, $\delta\in[\rho,1]$, $\tau\in[0,\delta]$ has $w$-volume $\asymp \rho\log(1/\rho)$ (not $O(\rho)$), and the two-form sieve bound on the full boundary of $\mathcal H_0$ is likewise $O(\rho\log(1/\rho)L)$ (still $o(L)$ as $\rho\to 0$, though requiring a slightly broader singular-series average than [P, §6], which only treated the corner $a,b<x^\varepsilon$).
   * Minor precision points in §4.1: line 222 writes "(EH) implies it (this is [P, Theorem 2])" — [P, Theorem 2] proves $M_2\sim C\log x$ directly without stating this variance bound, though (EH) (for $a>x^\varepsilon$) combined with the two-form sieve (for $a\le x^\varepsilon$ when $s_1=0$) does imply it; and on line 223, $s_2\le t_1$ gives levels $\log d/\log(da)\in[\tfrac12,1)$ rather than $(\tfrac12,1)$.
3. **Minor caveats in §4.2 and §4.4:**
   * **§4.2 ([attempt-under-review.md](attempt-under-review.md#L225-L231)):** The calculation of the BV + 1-dim upper-bound sieve factor $4(\delta+\tau)/(\delta-\sigma)\ge 4$ and the Selberg parity barrier $\ge 2$ for one-dimensional upper-bound sieves are accurate. One minor nuance: using Bombieri–Friedlander–Iwaniec / well-factorable weights lowers the constant $4$ slightly (still $\ge 2$ by parity), and because $4(\delta+\tau)/(\delta-\sigma)$ blows up near $\sigma=\delta$, obtaining a finite $\kappa$ over all of $\mathcal H_0$ requires switching to a two-dimensional sieve near $\sigma\approx\delta$ (consistent with the parenthetical caveat on lines 230–231).
   * **§4.4 ([attempt-under-review.md](attempt-under-review.md#L242-L244)):** The equivalence between the conjecture and $\sum_{n\le x}(\omega^*-W)^2 = o(x\log x)$ holds in the iterated limit $z\to\infty$, $\eta\to 0$, as parenthetically noted. However, calling the numerical deficit $1.25x, 1.38x, 1.49x$ at fixed $z=30$ "consistent with a $\log\log x$ 'diagonal' term" without caveat is slightly misleading: at any *fixed* $z$, even under the Murty–Murty conjecture, $\frac1x\sum_{n\le x}(\omega^*-W)^2$ still grows linearly in $\log x$ with leading slope $(B - 2B'_z + B''_z)\zeta(2) \approx \zeta(2)B\sum_{\ell>z}\frac{1}{\ell^2(\ell-1)}$. At $z=30$ this slope is only $\approx 5\times 10^{-4}$ ($\approx 0.008$ at $x=10^7$), so it is simply masked by lower-order terms (including the $+0.5$ from odd $n$ where $\omega^*(n)=1, W(n)=0$) up to $x=10^7$.

---

### Notes on Items 8, 10, and 11

* **Item 8 (§3, Corollary A.1 — CORRECT):** One small expositional improvement: on line 202 ([attempt-under-review.md](attempt-under-review.md#L202)), add "(which is unconditional)" when citing [P, §6, "Upper bound, part 2"] for $M_2(x)\le U(x(\log x)^9)+o(1)$, since [P, §6] as a whole is the proof of the conditional Theorem 2 (only its final line uses EH).
* **Item 10 (Novelty — CANNOT CHECK):**
  * None of the papers in the Murty–Murty lineage in `refs/` — [murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt), [ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt), [fan-pomerance-2401.10427.txt](refs/fan-pomerance-2401.10427.txt), [kai-fan-2406.05217.txt](refs/kai-fan-2406.05217.txt), or [gabdullin-2505.24050.txt](refs/gabdullin-2505.24050.txt) (May 2025) — proves $\liminf M_2(x)/\log x\ge \zeta(2)^2\zeta(3)/\zeta(6)$, and I do **not** know of any paper proving this bound or applying this $n$-positivity Cramér–Granville divisor-model argument to $\omega^*$.
  * The general Hilbert-space positivity method $\|f\|^2\ge 2\langle f,W\rangle - \|W\|^2$ against a truncated Cramér–Granville local model is of course a classical principle in analytic number theory, though its combination here with [P, Lemma 2.1] (divisor switching in the cross term) to eliminate the lost corner appears genuinely new. As a terminology note ([attempt-under-review.md](attempt-under-review.md#L17)): calling it a "Turán–Kubilius-type inequality" is a slight misnomer, since $\omega^*$ is not additive and no Turán–Kubilius variance bound is used; "Cauchy–Schwarz / $L^2$-projection lower bound against a Cramér–Granville model" is more accurate.
* **Item 11 (§2.3 numerics & [npos.c.txt](npos.c.txt) — CORRECT):**
  * Line-by-line inspection confirms `npos.c.txt` correctly sieves primes up to $X+1$, computes $\omega^*(n)$ (`om[n]`) and $W(n) = \sum_{e\mid n,\,e\ge 1}\kappa_z(e)/\log(e+1)$ (`W[n]`, using `double` arithmetic with no integer-division bugs), and accumulates $A = \sum_{n\le X}\omega^*(n)^2$, $X_c = \Xi$, and $Y = \Psi$. `unsigned short` for `om` cannot overflow at $X\le 10^7$ ($\max_{n\le 10^8}\omega^*(n)=247\ll 65535$ by [fan-pomerance-2401.10427.txt](refs/fan-pomerance-2401.10427.txt#L303)).
  * Two minor points: (a) the code does not print the ratio $(2\Xi-\Psi)/A$ or the deficit $(A-2\Xi+Y)/X$ directly, but both are immediately derived from its first two printed columns `A/nl` and `(2*Xc-Y)/nl`; cross-checking the text's pairs $(0.956,1.25)$, $(0.961,1.38)$, $(0.965,1.49)$ against Fan–Pomerance's exact $M_2(10^5)=28.49314$, $M_2(10^6)=35.261891$, $M_2(10^7)=42.1296839$ confirms $1 - \text{deficit}/M_2 = 0.9561, 0.9609, 0.9646$, matching all reported digits; (b) the header comment mentions `e>=e0` although `e` starts at `1` (matching the text's "all $e\ge 1$").

---

## 3. Overall Judgement

* **Is Theorem A proved?** **Yes** (up to trivial, purely local boundary/hypothesis cleanups in Lemma 2 and Propositions 5–6). No step in the core argument fails, every constant and limit order is handled properly, and Corollary A.1 also holds unconditionally given [P]. The idea of shifting positivity from per-$d$ sums to $n$ using the truncated Cramér–Granville factor $\kappa_z$ is clean, self-contained, and genuinely removes the "lost corner" of [P].
* **Is it fit to post publicly, and after which fixes?** It is very close and will be **fit to post publicly** once the following fixes are applied:
  1. **Required proof fixes (quick, technical):**
     * **Lemma 1:** specify positive integers in $I$ (or extend $\kappa$ to $\mathbb Z$).
     * **Lemma 2:** relax $f>0$ to $f\ge 0$; add the one-sentence check for $[\alpha,Y]\cap\mathbb Z=\emptyset$; state explicitly that the error is $0$ when $Y<\alpha$.
     * **Proposition 5:** keep $b\le x/(d\alpha_d)$ on line 134 (making $\log(x/b)\ge \eta L>0$ everywhere and restricting the $E_{d,b}$ sum cleanly to $b\le x$), and specify $Y=x/(d\alpha_d)\ge\alpha_d$ in the second application of Lemma 2.
     * **Proposition 6:** keep $db\le x/\alpha_d$ (hence $db\le x$) in $Q_3$ on line 164 before summing Lemma 2 errors; define $G(\delta,1):=0$; note explicitly that $G=0$ for $db\ge x$ gives $m=d'b<x/\ell\le x$ in the tail.
  2. **Recommended §3–§4 and code fixes:**
     * **§4.3:** correct $\int_{\mathfrak m}|G_A|^2 = o(A^2 D)$ to $o(A^2 D/(\log(AD))^2)$ (or define $G_A$ with $\Lambda$ instead of $\mathbf 1_P$), and note the $\log(AD)$ factor in the large-sieve loss.
     * **§4.1:** apply the box decomposition to $\mathcal H_0$ rather than $\mathcal H_\eta$ (to match $s_2\le t_1$ in the variance hypothesis), change the boundary $w$-volume from $O(\rho)$ to $O(\rho\log(1/\rho))$, and clarify the relation to [P, Theorem 2] and the endpoint $\log d/\log(da)\in[\frac12,1)$.
     * **§3 / §4.4 / intro / `npos.c.txt`:** note that $M_2(x)\le U(x(\log x)^9)+o(1)$ in [P, §6] is unconditional; caveat that the fixed-$z$ variance at $z=30$ still has a tiny $\sim 5\times 10^{-4}x\log x$ term; drop "Turán–Kubilius-type"; clean up the stale `e>=e0` comment in `npos.c.txt` (and optionally print the ratio and deficit directly).
