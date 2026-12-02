# Referee Report: Partial Results on the Murty–Murty Second-Moment Conjecture

Reviewed materials: [proof-under-review.md](proof-under-review.md), [constants.py.txt](constants.py.txt), [table.py.txt](table.py.txt), and the reference texts in `refs/`.

---

## 1. Summary Verdict Table

| Item | Verdict | One-line reason |
| :--- | :--- | :--- |
| **1. Lemma 1.1 / 1.2** | **CORRECT** | Divisor identity and triple-inclusion preserve multiplicity 1 per $(p,q,d)$, giving $U(y)\le \sum_{\ell\le y}1/\ell$ and $M_2(x)\ge(1-1/T)U(x/T)$. |
| **2. Lemma 2.1** | **GAP** | Core BV + divisor-switching + BT proof is sound, but needs: $d,a\le x$ domain & boundary edges, origin cutoff in step-function sandwiching against $1/(\delta+\sigma)$, upper limit on dyadic $j$ & $A>1$, and $\eta'$-uniformity vs. §0. |
| **3. Proposition 3.1** | **CORRECT** | Inclusion–exclusion, $\ell(d,a)=\log\frac{1-\sigma}{2\delta+\eta}$, BV range, and volume identification with $V(\mathcal A_\eta)$ all check out (modulo implicit $A>2$, $2^{j+1}\le 4x$, and summing $O(x^{-\eta})$). |
| **4. Proposition 4.1** | **GAP** | Positivity/cancellation mechanism and Lemma 2.1 invocation are genuinely sound, but omitting $d\le x$ in the second sum makes $\sum_{d\ge x^{\eta'}}m_\eta(\delta)^2/\varphi(d)$ literally diverge. |
| **5. Section 5** | **CORRECT** | Simplex integral $\int_\Delta w=\zeta(2)$, limits $\eta'\to 0$ then $\eta\to 0$, region partition, $V_{\mathrm{lost}}$ formula, and numerical value $c_0\approx 3.12461$ all check out (one benign unsorted-breakpoint quirk in `constants.py.txt`). |
| **6. Theorem 2** | **GAP** | Core EH, sieve, Lemma 6.1, and $U\to M_2$ transfer arguments work, but the non-coprime singular-series average $\sum_{a\ne b\le A}\mathfrak S(a,b)/(ab)\ll(\log A)^2$ and several inputs are unproved/uncited, $\varepsilon$-uniformity conflicts with §0, and the homogeneity bound skips dropping the simplex wall. |
| **7. Section 7** | **GAP** | Line 230 correctly identifies the genuinely open fixed-class mean-square obstacle, but line 228 is off by a factor of $L$ ($o(L)$ vs. $o(1)$ per dyadic $D$), overstates what Theorem 1 uses, ignores the lost corner in the displayed variance, and cites two unverified arXiv IDs. |
| **8. Novelty & DGZ** | **GAP** | No paper known to me proves Theorem 1 or Theorem 2 (though exhaustive novelty cannot be certified beyond known refs), and the DGZ summary omits that their false identity came verbatim from Murty–Murty (4.10) and that their argument evaluates $\sum_{p,q\le x}1/[p-1,q-1]\sim 2B\log x$. |

---

## 2. Detailed Analysis of Every GAP (and Minor Notes on CORRECT Items)

### Item 1: Lemma 1.1 / 1.2 — **CORRECT**
* In [proof-under-review.md](proof-under-review.md#L54-L68), $\frac{1}{[p-1,q-1]}=\frac{(p-1,q-1)}{(p-1)(q-1)}=\sum_{d\mid(p-1,q-1)}\frac{\varphi(d)}{(p-1)(q-1)}$ is exact for all primes $p,q$ (including $p=2$ and $p=q$). (Note: this identity already appears in [murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt#L403-L407) eq. (4.9) as well as [fan-pomerance-2401.10427.txt](refs/fan-pomerance-2401.10427.txt#L973-L978).)
* Multiplicity check: writing $p-1=da$, $q-1=db$ gives a bijection between triples $(d,a,b)\in\mathbb Z_{\ge 1}^3$ with $da+1,db+1$ prime and triples $(d,p,q)$ with $d\mid(p-1,q-1)$. Since $d\mid(p-1,q-1)$ implies $d\le (p-1,q-1)$, the condition $dab=(p-1)(q-1)/d\le y$ implies $[p-1,q-1]=(p-1)(q-1)/(p-1,q-1)\le y$. Every term is positive and occurs with multiplicity $1$ per triple $(d,p,q)$ on both sides, so $U(y)\le \sum_{[p-1,q-1]\le y}\frac{1}{[p-1,q-1]}$ is exact.
* For $\ell\le x/T$ ($T\ge 1$), $\lfloor x/\ell\rfloor \ge x/\ell - 1 \ge (1-1/T)x/\ell$, yielding $M_2(x)\ge (1-1/T)U(x/T)$.

---

### Item 2: Lemma 2.1 — **GAP** (fixable)

The core analytic proof of Lemma 2.1 in [proof-under-review.md](proof-under-review.md#L77-L110) — using (TD) for $d\le x^{2\eta'}$, (BT) + (Lan) on dyadic intervals in the diagonal band $d>x^{2\eta'}$, Stieltjes integration + (BV) in step (iii), and exact $(d,a)$-symmetry (divisor switching with singular factor $a/\varphi(a)$) in step (iv) — is **mathematically sound**. Four fixable gaps need to be closed:

1. **Missing summation cutoff and boundary edges** ([proof-under-review.md](proof-under-review.md#L78-L82)):
   * *What fails:* $\Sigma_F(x)$ is written $\sum_{d,a\ge 1}$ while $F$ is only defined on $[0,1]^2$ (leaving $F(\frac{\log d}{L},\frac{\log a}{L})$ undefined for $d>x$ or $a>x$). Moreover, reducing $[0,1]^2$ to half-open rectangles $R=[\delta_1,\delta_2)\times[\sigma_1,\sigma_2)$ omits the upper boundary edges $\delta=1$ and $\sigma=1$ (i.e., $d=x$ or $a=x$ when $x\in\mathbb N$).
   * *Fix:* State explicitly $\sum_{1\le d,a\le x}$ (or extend $F$ by $0$ outside $[0,1]^2$) and note that $d=x$ or $a=x$ contributes at most $2\|F\|_\infty \frac{1}{x}\sum_{n\le x}\frac{1}{n}\ll \|F\|_\infty L/x = o(1)$.

2. **Step-function sandwiching against the singular weight $1/(\delta+\sigma)$** ([proof-under-review.md](proof-under-review.md#L80-L82)):
   * *What fails:* Merely noting that "$1/(\delta+\sigma)$ is integrable on $[0,1]^2$" does not by itself imply that Riemann upper/lower step functions $F_-\le F\le F_+$ with $\iint (F_+-F_-)\,d\delta\,d\sigma<\varepsilon$ make $\iint\frac{F_+-F_-}{\delta+\sigma}\,d\delta\,d\sigma$ small, because $1/(\delta+\sigma)$ is unbounded near $(0,0)$.
   * *Fix:* Let $M=\|F\|_\infty$. For any $\rho\in(0,1)$, choose Riemann step functions with $-M\le F_-\le F\le F_+\le M$ (by truncating $F_\pm$ to $[-M,M]$, which preserves step functions) and $\iint_{[0,1]^2}(F_+-F_-)\,d\delta\,d\sigma<\rho^2$. Splitting $[0,1]^2 = [0,\rho)^2 \cup ([0,1]^2\setminus [0,\rho)^2)$ gives
     $$\iint_{[0,1]^2}\frac{F_+-F_-}{\delta+\sigma}\,d\delta\,d\sigma \le 2M\iint_{[0,\rho)^2}\frac{d\delta\,d\sigma}{\delta+\sigma} + \frac{1}{\rho}\iint_{[0,1]^2}(F_+-F_-)\,d\delta\,d\sigma \le (4M\log 2+1)\rho,$$
     which tends to $0$ as $\rho\to 0$.

3. **Blanket implied-constant convention contradicts letting $\eta'\to 0$** ([proof-under-review.md](proof-under-review.md#L40-L41), [L86-L91](proof-under-review.md#L86-L91)):
   * *What fails:* Section 0 states that *"All implied constants may depend on the fixed parameters $\eta,\eta',\varepsilon,A$"*. If the implied constant in the (band) bound $\ll\eta'\log(1/\eta')L$ depended on $\eta'$, letting $\eta'\to 0$ on line 108 would be invalid.
   * *Fix:* Clarify in §0 that the implied constants in the (band) estimate (and in the $\varepsilon$-bounds of §6) are **absolute** (valid for $x\ge x_0(\eta')$), while only the $o(L)$ and $O_{\eta',A}(1)$ error terms depend on $\eta',A$. (In fact the proof in lines 86–91 already produces an absolute constant for the $\eta'\log(1/\eta')L$ term plus $O(1)$ from Landau's remainder.)

4. **Implicit upper bound on dyadic $j$, choice of $A$, and summing $O(x^{-\eta'})$ in step (iii)** ([proof-under-review.md](proof-under-review.md#L96-L100)):
   * *What fails:* The dyadic sum writes only $j:2^{j+1}\ge d^2x^{\eta'}$ with no upper bound on $j$, whereas the upper bound $2^j \le d x^{\sigma_2}+1 \le x^2+1$ (so $Y=2^{j+1}\le 4x^2$) is needed both to ensure $\log Y \le 2L+O(1)$ (hence $Y^{1/2}x^{-\eta'/2}\le Y^{1/2}(\log Y)^{-B_0(A)}$ for $x\ge x_0(\eta',A)$) and to ensure there are $\ll L$ values of $j$. Also, $L\cdot(\eta'L)^{-A}=o(1)$ requires choosing $A>1$ (e.g., $A=2$), and the $O(x^{-\eta'})$ approximation error from replacing $\frac{dt}{(t-1)\log t}$ with $\frac{ds}{s\log(ds)}$ should be explicitly multiplied by $1/d$ and summed over $d\le x$ (giving $O(L x^{-\eta'})=o(1)$). Finally, note $|f'(t)|=d/(t-1)^2\le 2d/t^2$ holds for $t\ge 2+\sqrt 2$, which is guaranteed by $t\ge d^2x^{\eta'}+1$ for large $x$.
   * *Fix:* Add the upper cutoff $2^j\le x^2+1$ (so $x^{\eta'}\le Y\le 4x^2$), fix $A=2$, and record $\sum_{d\le x} d^{-1}O(x^{-\eta'})=O(L x^{-\eta'})=o(1)$.

*(Verified clean: Landau partial summation works down to $\delta_1=0$ since $G(\delta)$ is continuous, bounded by $\log(2/\eta')$, and monotonically non-increasing on $[0,1]$, with $S(1^-)=0$ and $G(0)\log 1=0$; step (iv) is an exact $d\leftrightarrow a$ symmetry of $\sum \frac{\mathbf 1_P(da+1)}{da}\mathbf 1_R$.)*

---

### Item 3: Proposition 3.1 — **CORRECT**
* In [proof-under-review.md](proof-under-review.md#L116-L143), $\mathcal A$ and $\mathcal S$ are disjoint, $dab<d c(d)^2\le x$ on $\mathcal S$, and $U_{\mathcal A}=2U_{\mathcal A_b}-U_{\mathcal A_a\cap\mathcal A_b}$ by symmetry.
* The integral $\ell(d,a)=\int_{dx^\eta}^{x/(da)}\frac{ds}{s\log(ds)}=\log\frac{\log(x/a)}{\log(d^2x^\eta)}=\log\frac{1-\sigma}{2\delta+\eta}$ is exact on $\mathcal D=\{2\delta+\sigma\le 1-\eta\}$, bounded by $\log(1/\eta)$, and Riemann integrable; integrating $w$ over $\tau\in[\delta+\eta,1-\delta-\sigma]$ matches $\ell(d,a)/(\delta+\sigma)$ identically.
* Minor implicit details (same type as Lemma 2.1): state the upper limit $2^{j+1}\le 4x$ on $j$, fix $A>2$ (e.g., $A=3$) so $L^2(\eta L)^{-A}=o(1)$, and note that the $O(x^{-\eta})$ term (inside $\frac{d}{\varphi(d)}(\ell(d,a)+O(x^{-\eta}))$, valid because $\frac{1}{\varphi(d)dx^\eta}=\frac{d}{\varphi(d)}\frac{1}{d^2x^\eta}\le \frac{d}{\varphi(d)}x^{-\eta}$) sums to $O(L^2 x^{-\eta})=o(1)$.

---

### Item 4: Proposition 4.1 — **GAP** (trivial fix)

* *What fails:* In [proof-under-review.md](proof-under-review.md#L151-L156), the sum over $d$ is written $\sum_{d\ge x^{\eta'}}$ with **no upper limit $d\le x$**. In line 151 this is harmless because $c(d)\le\sqrt{x/d}\le 1$ forces $S_d=0$ for $d\ge x$. However, in line 155,
  $$U_{\mathcal S}\ge 2\sum_{d\ge x^{\eta'}}\frac{m_\eta(\delta)}{d}\,S_d - \sum_{d\ge x^{\eta'}}\frac{m_\eta(\delta)^2}{\varphi(d)},$$
  for $d>x$ we have $\delta>1$ and $m_\eta(\delta)=\log\frac{1+\delta}{2\delta}\to -\log 2\ne 0$, so the second sum literally **diverges to $+\infty$** (contradicting line 156's claim that it equals $BL\int_{\eta'}^1 m_\eta^2+O(1)$).
* *Fix:* Restrict $d$ explicitly to $x^{\eta'}\le d\le x$ (or $x^{\eta'}\le d<x$, since $S_x=0$ and $m_\eta(1)=0$) in lines 151 and 155.
* *Everything else in Proposition 4.1 checks out:*
  * $U_{\mathcal S}(x)=\sum_{d<x}\frac{\varphi(d)}{d^2}S_d^2$ is exact because $\max(a,b)<c(d)$ is a product condition and implies $dab<x$.
  * For $x^{\eta'}\le d<x$, $\log c(d)=L\kappa_\eta(\delta)>0$, and $\int_1^{c(d)}\frac{dt}{t\log(dt)}=\log\frac{\delta+\kappa_\eta(\delta)}{\delta}=m_\eta(\delta)$ is exact.
  * Crucially, $M_d=\frac{d}{\varphi(d)}m_\eta(\delta)$ cancels $\varphi(d)$ in $2\frac{\varphi(d)}{d^2}M_d S_d = 2\frac{m_\eta(\delta)}{d}S_d$, turning the first moment into $2\Sigma_F(x)$ with $F(\delta,\sigma)=m_\eta(\delta)\mathbf 1_{\{\delta\ge\eta'\}}\mathbf 1_{\{\sigma<\kappa_\eta(\delta)\}}$. This **is** genuinely covered by Lemma 2.1 even though $d>\sqrt{p}$ (i.e., $a<d$) occurs here: Lemma 2.1 handles the range $d>ax^{\eta''}$ unconditionally by switching to the modulus $a$ in step (iv).
  * On $[\eta',1]$, $m_\eta(\delta)$ is continuous, bounded, and strictly decreasing on both $[\eta',\frac{1-2\eta}{3}]$ and $[\frac{1-2\eta}{3},1]$, so partial summation with (Lan) and $2\cdot(\text{cross})-(\text{square})=BL\int_{\eta'}^1 m_\eta^2-o(L)$ are completely valid.

---

### Item 5: Section 5 & `constants.py.txt` — **CORRECT**
* **Simplex integral:** Changing to $(\delta,\sigma,\tau)=(ux,uy,u(1-x-y))$ (Jacobian $u^2$) cancels $u^{-2}$ in $w$, giving $\int_\Delta w = \iint_{x,y\ge 0, x+y\le 1}\frac{dx\,dy}{(x+y)(1-y)} = \int_0^1 \frac{-2\log\gamma}{1+\gamma}\,d\gamma = 2\sum_{n=1}^\infty\frac{(-1)^{n-1}}{n^2} = \zeta(2)$ (matching [proof-under-review.md](proof-under-review.md#L74-L75)).
* **Limits and disjointness:** As $\delta\to 0^+$, $m_\eta(\delta)\sim \log(1/\delta)$, whose square is integrable at $0$, so $\eta'\to 0$ gives $\int_0^1 m_\eta(\delta)^2\,d\delta = V(\{\max(\sigma,\tau)<\kappa_\eta(\delta)\})$ (which lies inside $\Delta$ since $\delta+2\kappa_\eta(\delta)\le 1$). As $\eta\downarrow 0$, $\mathcal A_\eta$ increases to $\{\max(\sigma,\tau)>\delta\}$ (monotone convergence) and $\{\max(\sigma,\tau)<\kappa_\eta(\delta)\}$ decreases to $\{\max(\sigma,\tau)\le\min(\delta,\frac{1-\delta}{2})\}$ (dominated convergence against $w\in L^1(\Delta)$). Their limits are disjoint (up to null boundaries) and their complement in $\Delta$ is $R_{\mathrm{lost}}=\{\frac{1-\delta}{2}\le \max(\sigma,\tau)<\delta\}$, nonempty only for $\delta>1/3$. For $\sigma>\tau$ in $R_{\mathrm{lost}}$, $\sigma\ge\frac{1-\delta}{2}$ forces $1-\delta-\sigma\le\sigma$, so integrating $\tau\in[0,1-\delta-\sigma]$ gives the exact formula in [proof-under-review.md](proof-under-review.md#L20).
* **Numerical check & `constants.py.txt`:** Hand evaluation via composite Simpson's rule on $I(\delta)=\int_{(1-\delta)/2}^{\min(\delta,1-\delta)}\frac{\log((1-\sigma)/\delta)}{\delta+\sigma}\,d\sigma$ (using $I(1/3)=I(1)=0$, $I(3/8)\approx 0.0488$, $I(5/12)\approx 0.0714$, $I(11/24)\approx 0.0752$, $I(1/2)\approx 0.06502$, $I(5/8)\approx 0.02937$, $I(3/4)\approx 0.01079$, $I(7/8)\approx 0.00228$) yields $V_{\mathrm{lost}} \approx 0.0373$, $V(\mathrm{hard})\approx 0.2676$, and with $B=\zeta(2)\zeta(3)/\zeta(6)\approx 1.9435964$, $c_0=B(\zeta(2)-V_{\mathrm{lost}})\approx 3.12461$, confirming the printed figures.
* *Two tiny blemishes (non-fatal):*
  1. In [constants.py.txt](constants.py.txt#L23-L24), `hard` passes breakpoints `[0, (1 - d) / 2, min(d, 1 - d)]`, which is **unsorted** when $d<1/3$ (since $(1-d)/2>d$). Because the integrand is smooth on $[0,(1-d)/2]$ (where $\min(s,1-d-s)=s$), `mpmath.quad` integrates $\int_0^{(1-d)/2}+\int_{(1-d)/2}^d=\int_0^d$ and cancels cleanly, and `lost1`, `lost2`, `c0` are unaffected; still, it should be `[0, min(d, (1-d)/2), min(d, 1-d)]` (or split the outer $d$-integral at $1/3$).
  2. In [proof-under-review.md](proof-under-review.md#L180), `$C=3.197088\ldots$` puts `\ldots` after a rounded digit (exact value is $3.1970879911\ldots$, as in [kai-fan-2406.05217.txt](refs/kai-fan-2406.05217.txt#L2416) and line 12's truncated `3.19708\ldots`).

---

### Item 6: Theorem 2 (Section 6) — **GAP** (fixable)

The proof of Theorem 2 in [proof-under-review.md](proof-under-review.md#L182-L220) is **fundamentally sound** (every claimed bound is true, including the (EH) range $d\le(dx^\varepsilon)^{1-\varepsilon/2}$ for $d\le x$, the parenthetical fixed-$y\Rightarrow\max_{y\le Y}$ remark for (EH) in §0, the $d\le x^\varepsilon$ bound via Murty–Murty, Lemma 6.1's $\tau^3$ argument, and the transfer $M_2(x)\le U(x(\log x)^8)+o(1)$). However, several steps are stated without proof or citation, or conflict with §0's uniformity convention:

1. **Unproved/uncited sieve bound and non-coprime singular-series average** ([proof-under-review.md](proof-under-review.md#L197-L201)):
   * *What fails:* Bullet 2 invokes both $\#\{d\in(D,2D]:da+1,db+1\text{ prime}\}\ll \mathfrak S(a,b)D/(\log D)^2$ (uniformly in $a,b$) and $\sum_{a,b\le A}\mathfrak S(a,b)/(ab)\ll(\log A)^2$ with no proof, no citation, and $a\ne b$ omitted from the sum subscript. Crucially, in $U(x)$ the cofactors $a,b$ are **not** restricted to $(a,b)=1$ (so [murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt#L187-L194) Lemma 2.7 does not apply verbatim). When $p\mid(a,b)$, $\rho(p)=0$ and the local factor in $\mathfrak S(a,b)$ is $(1-1/p)^{-2}$ rather than $(1-1/p)^{-1}$.
   * *Fix:* Cite Halberstam–Richert Theorem 2.3 (e.g., [ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt#L374-L394) Lemma 3.7) for the uniform sieve bound (noting $\mathfrak S(a,b)\asymp\prod_{p\mid ab(a-b)}(1-1/p)^{\rho(p)-2}\ll \prod_{p\mid ab(a-b)}(1+1/p)^2$ uniformly for all $a\ne b$, since $2\mid ab(a-b)$ always), and either cite Ding–Zhao ([ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt#L357-L371) Lemma 3.6) or give the 3-line elementary proof (valid without $(a,b)=1$): for $1\le a<b\le A$,
     $$\mathfrak S(a,b)\ll \left(\frac{a}{\varphi(a)}\right)^2\left(\frac{b}{\varphi(b)}\right)^2\left(\frac{b-a}{\varphi(b-a)}\right)^2 \le \frac13\left[\left(\frac{a}{\varphi(a)}\right)^6+\left(\frac{b}{\varphi(b)}\right)^6+\left(\frac{b-a}{\varphi(b-a)}\right)^6\right],$$
     and using $b>b-a$ for the third term plus $\sum_{n\le A}\frac1n(n/\varphi(n))^6\ll\log A$ immediately gives $\sum_{1\le a\ne b\le A}\frac{\mathfrak S(a,b)}{ab}\ll(\log A)^2$ with an absolute implied constant.

2. **Uniformity in $\varepsilon$ conflicts with §0** ([proof-under-review.md](proof-under-review.md#L40-L41), [L190-L205](proof-under-review.md#L190-L205)):
   * *What fails:* Letting $\varepsilon\to 0$ on lines 191 and 205 requires the implied constants in $V(\{\max(\sigma,\tau)<\varepsilon\})\ll\varepsilon$ and $U_{\{a,b<x^\varepsilon\}}(x)\ll\varepsilon L$ to be **independent of $\varepsilon$**, contradicting §0's blanket convention.
   * *Fix:* State explicitly that those implied constants are absolute (valid for $x\ge x_0(\varepsilon)$), while only the $o_\varepsilon(L)$ terms depend on $\varepsilon$.

3. **Terse "by homogeneity" justification for $V(\{\max(\sigma,\tau)<\varepsilon\})\ll\varepsilon$** ([proof-under-review.md](proof-under-review.md#L190)):
   * *What fails:* $\Delta\cap\{\max(\sigma,\tau)<\varepsilon\}$ is not itself a rescaled copy of a fixed set because of the upper boundary $\delta+\sigma+\tau\le 1$.
   * *Fix:* Drop $\delta+\sigma+\tau\le 1$ to bound the integral by $\iiint_{\mathbb R_{\ge 0}\times[0,\varepsilon)^2} w = \varepsilon \int_0^\infty (\log(1+1/u))^2\,du \ll \varepsilon$, noting that the one-dimensional integral converges at both $u=0$ (like $(\log u)^2$) and $u=\infty$ (like $u^{-2}$).

4. **Other minor omissions in §6 (and §0's (EH) remark)**:
   * In the EH error term ([L186-L188](proof-under-review.md#L186-L188)), note $2^{j+1}\le 4x$, choose $A>2$ in (EH), and note that the $O(x^{-\varepsilon})$ integral approximation error sums to $O(L x^{-\varepsilon})=o(1)$.
   * In Bullet 3 ($a=b$, [L202](proof-under-review.md#L202)), specify $p\le x+1$ and cite [murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt#L138-L147) Lemma 2.4 (or simplify the whole bullet to one line via Lemma 1.1: $\sum_{p\le x+1}\sum_{d\mid p-1}\frac{\varphi(d)}{(p-1)^2}=\sum_{p\le x+1}\frac{1}{p-1}\ll\log L$).
   * In Lemma 6.1 ([L213](proof-under-review.md#L213)), cite Wilson (1922) (or standard divisor-moment bounds) for $\frac{1}{x}\sum_{n\le 2x}\tau(n)^3\ll(\log x)^7$.
   * In §0 ([L49-L50](proof-under-review.md#L49-L50)), the parenthetical deduction of $\max_{y\le Y}$ (EH) from fixed-$y$ (EH) is true (using a geometric grid $y_k=Y(1-\Delta)^k$ with $\Delta=(\log Y)^{-C}$ down to $Y^{\vartheta'}$ where $\vartheta<\vartheta'<1$, applying fixed-$y$ (EH) at exponent $\vartheta/\vartheta'<1$ on the $\ll(\log Y)^{C+1}$ grid points, (BT) between grid points, and the trivial bound $\pi(y;d,1)\le y/d+1$ for $y\le Y^{\vartheta'}$), though if the paper wants to be self-contained it should sketch this cutoff at $Y^{\vartheta'}$ rather than just mentioning a geometric grid and (BT).

*(Check on `table.py.txt`: the Möbius-inversion identity $x S_2(x)=\sum_{d\le x}\omega^*(d)^2 M(\lfloor x/d\rfloor)$ and the brute-force loop at $10^5$ in [table.py.txt](table.py.txt#L1-L74) are algebraically and algorithmically correct; I cannot verify the actual runtime numerical output `2849314` without executing code.)*

---

### Item 7: Section 7 — **GAP** (contains a quantitative error + imprecisions; fixable)

1. **Factor-of-$L$ error in the displayed variance bound** ([proof-under-review.md](proof-under-review.md#L228)):
   * *What fails:* Line 228 writes
     $$\sum_{d\sim D}\frac{\varphi(d)}{d^2}\bigl(S_d-M_d\bigr)^2 = o(L) \quad\text{in the ranges } D>\max(a,b).$$
     For a single dyadic interval $d\sim D$, the main term is $\sum_{d\sim D}\frac{\varphi(d)}{d^2}M_d^2 \asymp \sum_{d\sim D}\frac{1}{\varphi(d)} \asymp 1$ (not $L$). Because there are $\asymp L$ dyadic intervals $D\in[1,x]$, an $o(L)$ bound per dyadic interval would only sum to $o(L^2)$, which is useless. Also, "$D>\max(a,b)$" mixes the summed variables $a,b$ (already summed inside $S_d$) with the dyadic scale $D$.
   * *Fix:* Change $o(L)$ to **$o(1)$** for each dyadic range $d\sim D$ (or drop $d\sim D$ and write the full sum $\sum_d\frac{\varphi(d)}{d^2}(S_d-M_d)^2=o(L)$), and specify $a,b<\min(d,\sqrt{x/d})$ inside $S_d$.
   * *Check of line 230:* By contrast, line 230's formulation
     $$\sum_{q\sim Q}\Bigl(\pi(y;q,1)-\frac{\mathrm{li}(y)}{\varphi(q)}\Bigr)^2 = o\!\left(\frac{y^2}{Q\log^2 y}\right)\qquad (y^{1/2}<Q<y^{1-\varepsilon})$$
     **does** have the right scaling! On a dyadic box $q\sim Q$, $a,b\sim y/Q$, the main term is $\sum_{q\sim Q}\frac{1}{\varphi(q)\log^2 y}\asymp (\log y)^{-2}$, while the variance is $\approx \frac{Q}{y^2}\sum_{q\sim Q}E(y;q)^2$, so $o(y^2/(Q\log^2 y))$ beats the trivial Brun–Titchmarsh bound $\ll y^2/(Q\log^2 y)$ by $o(1)$ (and note that the expected size from the diagonal $p_1=p_2$ / Hooley's heuristic is $\asymp y/\log y$, which is indeed $o(y^2/(Q\log^2 y))$ throughout $Q<y^{1-\varepsilon}$).

2. **Lost corner and "equivalence" precision** ([proof-under-review.md](proof-under-review.md#L33-L35), [L226-L233](proof-under-review.md#L226-L233)):
   * *What fails:* The single-sum variance $\sum_d\frac{\varphi(d)}{d^2}(S_d-M_d)^2=o(L)$ only gives a matching upper bound on the product region $\mathcal S$, not on the coupled "lost corner" $R_{\mathrm{lost}}$ (where $ab\le x/d$). On the other hand, line 230's bound *is* sufficient for the entire hard range (including $R_{\mathrm{lost}}$), by decomposing into fine boxes in $(\delta,\sigma,\tau)$, applying Cauchy–Schwarz to the bilinear error, and integrating by parts in $t$. Conversely, $M_2(x)\sim B\zeta(2)\log x$ only requires an *averaged* (over $Q$ and $y$) form of line 230, not every single $(y,Q)$.
   * *Fix:* State clearly that line 230 implies the full asymptotic on all of the hard range (including $R_{\mathrm{lost}}$), while matching upper bounds on the hard sub-boxes are equivalent to averaged versions of it. (Also on line 233, note $|E(y;q)|\ll y/q$ is already trivial without (BT); (BT) gives the stronger $|E(y;q)|\ll y/(\varphi(q)\log(y/q))$.)

3. **Inaccurate statement about what Theorem 1 uses, and unverified citations** ([proof-under-review.md](proof-under-review.md#L233-L235)):
   * *What fails:* Line 235 states *"First-moment versions over large moduli are known (Fouvry; Bombieri–Friedlander–Iwaniec; Fiorilli arXiv:1104.2542, 1108.0439; Drappeau–Fiorilli arXiv:2003.02201), and that is all Theorem 1 uses."* In fact, **Theorem 1 does not use Fouvry, BFI, Fiorilli, or Drappeau–Fiorilli at all** — it only uses Bombieri–Vinogradov plus elementary divisor switching (with (BT) absorbing the diagonal band $d\approx a$). Moreover, `arXiv:1104.2542` and `arXiv:2003.02201` are not in `refs/` (and [fiorilli-1108.0439.txt](refs/fiorilli-1108.0439.txt#L1172) cites Fiorilli's earlier preprint as `arXiv:1009.2699`, not `1104.2542`); those two arXiv identifiers should be verified before posting.
   * *Fix:* Replace "and that is all Theorem 1 uses" with a statement that Theorem 1 only needs first-moment control over large moduli, which here is obtained directly from (BV) via divisor switching (with (BT) in the band $d\approx a$), and verify every cited arXiv number.

4. **Is line 230 really unknown?**
   * Based on what I am sure of: **yes, it is genuinely open unconditionally** for any fixed $\theta\in(1/2,1)$ (with $Q=y^\theta$). Classical Barban–Davenport–Halberstam / Montgomery / Hooley theorems average over all reduced residue classes $a\bmod q$, not a fixed class $a=1$. For a fixed class $a$, Bombieri–Friedlander–Iwaniec (1989) ([fiorilli-1108.0439.txt](refs/fiorilli-1108.0439.txt#L45-L56), Theorem 1.2) give an $L^1$ bound with factor $K(\theta-1/2)^2$, which only saves $o(1)$ when $\theta=1/2+o(1)$. Even GRH only yields $\sum_{q\sim Q}E(y;q)^2\ll Q y\log^2 y$, which fails to beat $y^2/(Q\log^2 y)$ once $Q>y^{1/2}$. As §7 notes, via divisor switching, line 230 is essentially equivalent to an averaged Hardy–Littlewood asymptotic for pairs of linear forms $(rq+1,sq+1)$ over $r,s\le y/Q$ (where upper-bound sieves are blocked from the sharp constant $1$ by the parity barrier).

---

### Item 8: Novelty and Fairness to Ding–Guo–Zhang — **GAP**

1. **Novelty:**
   * Among the literature I am sure of — specifically Murty–Murty (2021) ([murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt)), Ding (2023), Ding–Guo–Zhang (2023) ([ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt)), Fan–Pomerance (2024) ([fan-pomerance-2401.10427.txt](refs/fan-pomerance-2401.10427.txt)), Kai Fan (2024) ([kai-fan-2406.05217.txt](refs/kai-fan-2406.05217.txt)), and Gabdullin (2025) ([gabdullin-2505.24050.txt](refs/gabdullin-2505.24050.txt)) — I do **not** know for sure of any paper that proves either Theorem 1 (an unconditional explicit lower bound anywhere near $3.12461\ldots$, i.e., $97.73\%$ of Fan's constant) or Theorem 2 (an EH-conditional proof of $M_2(x)\sim B\zeta(2)\log x$). Fan–Pomerance §7 only gives $M_2(x)\gg\log x$ with an unspecified constant, Kai Fan §4 gives only an unrigorous Bateman–Horn heuristic for $B\zeta(2)$, and Gabdullin proves $M_k(x)\asymp_k(\log x)^{2^k-k-1}$ for all $k\ge 2$ without sharp constants.
   * *(Caveat: I cannot certify absolute novelty against preprints outside `refs/` or posted after my knowledge cutoff.)*

2. **Fairness to Ding–Guo–Zhang** ([proof-under-review.md](proof-under-review.md#L27-L29)):
   * *What is accurate:* Calling their paper "an EH-conditional result with constant $2B$" is actually fairer than Fan–Pomerance and Kai Fan calling it a "heuristic", since [ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt#L4-L9) (Abstract and Theorem 1.1, [L88-L92](refs/ding-guo-zhang-2209.01087.txt#L88-L92)) genuinely attempts a conditional proof under EH.
   * *What is unfair by omission (fixable):*
     1. Saying *"an identity used there is false"* without saying where it came from risks making it look like Ding–Guo–Zhang's own mistake. In fact, [ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt#L167-L181) (Lemma 2.4) quotes [murty-murty-hrj2021.txt](refs/murty-murty-hrj2021.txt#L409-L423) eq. (4.10) verbatim.
     2. Ding–Guo–Zhang's proof in §§2–4 actually evaluates the uncoupled sum $M'_2(x)=\sum_{p,q\le x}1/[p-1,q-1]$ to $2B\log x$ under EH (as noted in [kai-fan-2406.05217.txt](refs/kai-fan-2406.05217.txt#L2813-L2818); indeed, in log-coordinates $\delta+\sigma\le 1,\delta+\tau\le 1$, $\int_0^1(\log(1/\delta))^2 d\delta=2$, giving $2B$, and the difference $(2-\zeta(2))B\approx 0.6901$ matches Fan–Pomerance's Table 3!). Moreover, their Proposition 3.1/3.2 ([ding-guo-zhang-2209.01087.txt](refs/ding-guo-zhang-2209.01087.txt#L396-L539)) already uses essentially the same two-linear-form sieve + singular-series average as Section 6's Upper bound part 1.
   * *Fix:* Revise lines 27–29 to explicitly note that Ding–Guo–Zhang inherited the false identity from Murty–Murty (2021, eq. (4.10)), that their EH-conditional argument applies to $\sum_{p,q\le x}1/[p-1,q-1]\sim 2B\log x$, and cite their Lemma 3.6/3.7 (or Halberstam–Richert) when using the small-cofactor sieve bound in §6.

---

## 3. Overall Judgement and Recommended Public Summary

### Overall Judgement
**Yes — this is fit to post publicly as a partial result after making the straightforward revisions below.** Both main theorems (Theorem 1 and Theorem 2) have **genuinely sound core proofs**, with no fatal mathematical errors. The idea of using the positivity inequality $S_d^2\ge 2M_d S_d - M_d^2$ with $M_d=\frac{d}{\varphi(d)}m_\eta(\delta)$ so that $\varphi(d)$ cancels in the cross term—converting the hard range $d>\sqrt{p}$ into a symmetric bilinear prime sum accessible to Bombieri–Vinogradov via divisor switching (Lemma 2.1)—is clean, clever, and effective.

### Required Fixes Before Posting
1. **§0 (Implied constants & (EH)):** Separate absolute implied constants (needed in the $\eta'$-band of Lemma 2.1 and the $\varepsilon$-bounds of §6) from $\eta,\eta',\varepsilon,A$-dependent error terms. Optionally add two lines explaining the $Y^{\vartheta'}$ cutoff in the fixed-$y \Rightarrow \max_{y\le Y}$ (EH) remark.
2. **Lemma 2.1:** Restrict $\Sigma_F(x)$ explicitly to $1\le d,a\le x$ (handling $\delta=1,\sigma=1$ in $O(L/x)$); add the $[0,\rho)^2$ cutoff in the step-function sandwiching against $1/(\delta+\sigma)$; add the upper limit $2^j\le x^2+1$ on the dyadic sum, fix $A>1$ in (BV), and explicitly sum the $O(x^{-\eta'})$ error. (Same minor bookkeeping in Prop. 3.1 with $A>2$ and $2^{j+1}\le 4x$.)
3. **Proposition 4.1:** Add the upper summation limit $d\le x$ (i.e., $x^{\eta'}\le d\le x$) in lines 151 and 155 so the subtracted sum $\sum m_\eta(\delta)^2/\varphi(d)$ does not diverge.
4. **Section 6 (Theorem 2):** Cite or prove (via the 3-line AM-GM argument) the non-coprime singular-series average $\sum_{1\le a\ne b\le A}\mathfrak S(a,b)/(ab)\ll(\log A)^2$ and the uniform two-linear-form sieve bound; justify $V(\{\max(\sigma,\tau)<\varepsilon\})\ll\varepsilon$ by dropping $\delta+\sigma+\tau\le 1$ and noting $\int_0^\infty(\log(1+1/u))^2\,du<\infty$; simplify or cite the $a=b$ bound and $\sum_{n\le 2x}\tau(n)^3\ll x(\log x)^7$.
5. **Section 7:** Fix $o(L)$ to $o(1)$ in line 228 (for $d\sim D$, or remove $d\sim D$); clarify the lost corner vs. line 230; correct the claim that Theorem 1 uses Fouvry/BFI/Fiorilli/Drappeau–Fiorilli (it only uses BV + divisor switching); verify or remove the two unverified arXiv IDs (`1104.2542`, `2003.02201`).
6. **Introduction & tiny polish:** Credit Murty–Murty (2021, eq. (4.10)) as the source of the false identity used in Ding–Guo–Zhang and note that DGZ's argument evaluates $\sum_{p,q\le x}1/[p-1,q-1]$; fix `3.197088\ldots` to `3.1970879\ldots` (or `3.197088`) on line 180; fix the unsorted breakpoint list on line 24 of `constants.py.txt`.

### Suggested Short Public Summary
> **Partial results on the Murty–Murty second-moment conjecture for $\omega^*(n)$.** Let $\omega^*(n)=\#\{p\text{ prime}:p-1\mid n\}$, $M_2(x)=\frac1x\sum_{n\le x}\omega^*(n)^2$, and $B=\zeta(2)\zeta(3)/\zeta(6)$. Kai Fan (arXiv:2406.05217, Conj. 4.1) conjectured $M_2(x)\sim B\zeta(2)\log x = 3.19708\ldots\log x$. Using the divisor expansion of $1/[p-1,q-1]$, Bombieri–Vinogradov with divisor switching, and a positivity lower bound in the large-gcd regime, we prove:
> 1. **(Unconditional)** $\liminf_{x\to\infty} M_2(x)/\log x \ge B(\zeta(2)-V_{\mathrm{lost}}) = 3.12461\ldots$ ($97.73\%$ of Fan's conjectured constant), improving on the previously known $M_2(x)\gg\log x$ with unspecified constant.
> 2. **(Conditional on Elliott–Halberstam)** $M_2(x)\sim B\zeta(2)\log x$, confirming the Murty–Murty conjecture with Fan's constant (whereas Ding–Guo–Zhang's EH-conditional constant $2B$ evaluated $\sum_{p,q\le x}1/[p-1,q-1]$ due to an identity from Murty–Murty (2021) later disproved by Fan–Pomerance).
>
> The full unconditional asymptotic remains open; closing the remaining gap is essentially blocked by a mean-square equidistribution estimate for primes $\equiv 1\pmod q$ with moduli $q\in(y^{1/2},y^{1-\varepsilon})$.
