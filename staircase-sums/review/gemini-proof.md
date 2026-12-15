# Gemini referee report on PROOF.md, Steps 0-6 (2026-12-15)

> Repo note: by gemini-4-neon-xhigh, run independently of the two earlier Claude reports. Line numbers refer to PROOF.md before the fixes; all eight issues are applied there (a separate Claude instance verified each one before fixing it; its exact checks are in scripts/experiments/proof_ref/, outputs in results/proof_ref/). Paths files/ refer to the referee's working copy.

## Verdict: **MINOR REVISION**

The proof of the main Theorem (Steps 0–6 of `files/PROOF.md`) is **mathematically sound in its architecture and core arguments**. Every essential step—exact block reduction to a Birkhoff sum, right Rauzy renormalisation and Boshernitzan–Carroll finiteness of normalised states, primitivity and excursion-sum periodicity, Dumont–Thomas path encoding, max-plus/Parry-measure rigidity, the self-contained proof of Beck's mean formula giving $\mu = 0$, and the invocation of Duke's Theorem 1 to force $\lambda_+ > 0 > \lambda_-$—holds under rigorous scrutiny and is independently confirmed by exact arithmetic and brute-force computation.

However, the manuscript cannot be accepted as-is as a self-contained proof because of several concrete, localized gaps and imprecise statements, most notably:
1. **Unproved/misstated proof that $\rho$ is a unit** (Step 6, line 179), which confuses the $(2q)\times(2q)$ cell substitution matrix $A$ with the $2\times 2$ Rauzy matrices.
2. **Missing proof of $\int_0^1 F = x\kappa(x)$** (Step 5, line 137) together with an inaccurate code-check claim (`files/lemmaB_check.py` checks only the finite sum, not the integral), a false endpoint formula at $k = m_n$ (line 141), missing irrationality/positivity/uniformity hypotheses in Lemma B, its Consequence, and Theorem B, and an $O(K)$ vs $O(K\log(a_0+1))$ slip in the Corollary (line 166).
3. **Omission of the explicit formula and derivation of $F$ in Step 0** (deferred to the repository) and **omission of the one-step Rauzy cell recursion in Step 1** (needed to justify determinism and the absence of spurious exchange-point boundaries).

All issues are cleanly fixable in a few lines each without altering the proof strategy.

---

## 1. Comparison with CGHMP Conjecture 6.16

In `files/cghmp.txt` (Section 6, lines 2608–2624), Cristofaro-Gardiner–Holm–Mandini–Pires define, for $n \in \mathbb{N}$ and $\theta \in \mathbb{R}\setminus\mathbb{Q}$,
$$C_\theta^{\text{CGHMP}}(n) := \sum_{k=0}^{n} \bigl(\{k\theta\} - \tfrac{1}{2}\bigr),$$
and state:
> **Conjecture 6.16.** Let $a_0$ be a quadratic surd with $a_0 + \frac{1}{a_0} \in \mathbb{Q}$. Then the function $C_{a_0}(n) + C_{1/a_0}(n)$ is bounded if and only if $a_0 + \frac{1}{a_0} \in \mathbb{N}$. In particular, when it is bounded, it is identically zero. If it is unbounded, then it is unbounded above and below; and more specifically, it is optimally $\pm O(\log(n))$.

Earlier (lines 2520–2524), "optimally $\pm O(\log(T))$" is defined to mean $f(T) = O(\log T)$ together with the existence of $K > 0$ and two increasing sequences $T_i, T_j$ such that
$$f(T_i) > K \log(T_i) \quad\text{and}\quad f(T_j) < -K \log(T_j) \qquad (6.10)$$
(here with integer sequences, as $C_\theta(n)$ is a function on $\mathbb{N}$).

**Quantifier and convention audit:**
1. **Parameter space.** Since $a_0 \in \mathbb{R}\setminus\mathbb{Q}$ satisfies $a_0^2 - r a_0 + 1 = 0$ with $r = a_0 + 1/a_0 \in \mathbb{Q}$, real irrationality of $a_0$ holds **if and only if** $r^2 - 4 > 0$ is not a rational square; in particular $|r| > 2$ is automatic. Swapping $a_0$ and $1/a_0$ leaves $S(n)$ unchanged, so taking $a = (p+\sqrt{D})/(2q) > 1$ for $r = p/q > 2$ loses no generality.
2. **Negative $a_0$ ($r < -2$).** For irrational $x$, $\{-kx\} = 1 - \{kx\}$ for all $k \ge 1$, so $C_{-x}(n) = -C_x(n)$ and $S_{-r}(n) = -S_r(n)$ (as noted in `PROOF.md`, line 16). Hence the $r > 2$ theorem implies $\max_{n\le N} S_{-r}(n) = (-\lambda_-/\log\rho)\log N + O(1)$ and $\min_{n\le N} S_{-r}(n) = (-\lambda_+/\log\rho)\log N + O(1)$ with $-\lambda_- > 0 > -\lambda_+$.
3. **Integer $r$ ($|r| \ge 3$).** When $r \in \mathbb{Z}$, $ka + k/a = kr \in \mathbb{Z}$ with $ka \notin \mathbb{Z}$, so $\{ka\} + \{k/a\} = 1$ for all $k \ge 1$, giving $S(n) \equiv 0$. Note two minor slips in CGHMP's own statement: (i) if $a_0 < 0$ is permitted, $r \in \mathbb{Z}_{<0}$ ($r \le -3$) also yields bounded $S \equiv 0$, so the exact iff condition is $a_0 + 1/a_0 \in \mathbb{Z}$, not $\mathbb{N}$; (ii) under CGHMP's $k=0$ convention, $C_x^{\text{CGHMP}}(n) = C_x(n) - \frac{1}{2}$, so $C_{a_0}^{\text{CGHMP}}(n) + C_{1/a_0}^{\text{CGHMP}}(n) = S(n) - 1$, which is $\equiv -1$ (not $0$) when $r \in \mathbb{Z}$—this is also why CGHMP's (6.15) reads $d(n\cdot\text{per}) = -(C_{a_0}^{\text{CGHMP}}(n) + C_{1/a_0}^{\text{CGHMP}}(n))$ while `PROOF.md` (line 18) writes $d(n\cdot\text{per}) = 1 - S(n)$. `PROOF.md` should note this constant offset $-1$ explicitly (it does not affect $O(1)$ or optimal $\pm O(\log n)$).
4. **Implication of "optimally $\pm O(\log n)$".** The Theorem of `PROOF.md` is strictly stronger than Conjecture 6.16. From $\max_{n\le N} S(n) = c_+ \log N + O(1)$ with $c_+ > 0$ (say error $\le C$) and $\min_{n\le N} S(n) = c_- \log N + O(1)$ with $c_- < 0$:
   - $|S(n)| \le \max(c_+, |c_-|)\log n + C = O(\log n)$ for $n \ge 2$.
   - Choosing $n_i \in [1, N_i]$ attaining $\max_{n \le N_i} S(n)$ gives $c_+ \log N_i - C \le S(n_i) \le c_+ \log n_i + C$, so $n_i \ge e^{-2C/c_+} N_i \to \infty$ and $S(n_i) \ge c_+ \log n_i - C > K \log n_i$ for any $0 < K < c_+$ and large $N_i$. Similarly for $S(m_j) < -K \log m_j$.

---

## 2. Step-by-Step Mathematical Assessment

### Step 0: Blocks (`PROOF.md`, lines 31–38)
- **Mathematics: Valid.** Writing $k = qt + j$ ($0 \le t < m$, $1 \le j \le q$) and using $qa + q/a = p \in \mathbb{Z}$, we have $(qt+j)a \equiv t\delta + ja \pmod 1$ and $(qt+j)/a \equiv -t\delta + j/a \pmod 1$ with $\delta = \{qa\} = \{(p+\sqrt{D})/2\}$. Since $a, 1/a \notin \mathbb{Q}$, $(qt+j)a, (qt+j)/a \notin \mathbb{Z}$ for all $t \ge 0$, $1 \le j \le q$. Using $\{-u\} = 1 - u + \lfloor u \rfloor$ for $u \notin \mathbb{Z}$ gives $S(qm) = \sum_{t=0}^{m-1} F(t\delta)$ with
  $$F(x) = \frac{(q+1)p}{2} + \sum_{j=1}^q \bigl(\lfloor x - j/a \rfloor - \lfloor x + ja \rfloor\bigr).$$
  - The $j = q$ summand is identically $-p$ (since $q/a = p - qa$), contributing no jump.
  - $F$ is $\mathbb{Z}$-periodic, right-continuous, takes values in $\frac{1}{2}\mathbb{Z}$ (in $\mathbb{Z}$ if $2\mid (q+1)p$, in $\mathbb{Z}+\frac{1}{2}$ if $q$ even, $p$ odd), and satisfies $\int_0^1 F(x)\,dx = \frac{(q+1)p}{2} - (a + 1/a)\sum_{j=1}^q j = 0$ (using $\int_0^1 \lfloor x + \alpha\rfloor\,dx = \alpha$).
  - For $1 \le j \le q-1$, $\{-ja\}$ and $\{j/a\}$ give $2(q-1)$ jumps of $-1$ and $+1$ respectively, all in $K = \mathbb{Q}(\sqrt{D}) \cap (0,1)$, and pairwise distinct: $j_1/a + j_2 a = j_1 p/q + (j_2 - j_1)a \in \mathbb{Z}$ would force $j_1 = j_2$ and $q \mid j_1 p$, impossible since $\gcd(p,q)=1$ and $1 \le j_1 < q$. Thus $\operatorname{Var}(F) = 2(q-1)$.
  - For $n = q\lfloor n/q\rfloor + r'$ ($0 \le r' \le q-1$), each summand $\{ka\} + \{k/a\} - 1 \in (-1, 1)$, so $|S(n) - S(q\lfloor n/q\rfloor)| \le q - 1 < q$.
- **Exposition gap:** None of this formula or derivation appears in `PROOF.md`; Step 0 only states the properties and points to `README §3, verify.py §1`.

### Step 1: Renormalisation and Finiteness (`PROOF.md`, lines 40–63)
- **Exactness of renormalisation: Valid, but one-step rule omitted.**
  At level $n$, the induced map $T_n$ on $I_n = [0, \ell_n)$ is a 2-IET with subintervals $[0, A_n)$ (shift $+B_n$, return time $h_L(n)$) and $[A_n, \ell_n)$ (shift $-A_n$, return time $h_R(n)$), where $A_n + B_n = \ell_n$ and $h_L(n)A_n + h_R(n)B_n = 1$, $A_n \equiv -h_R(n)\delta \pmod 1$, $B_n \equiv h_L(n)\delta \pmod 1$. One step of right Rauzy induction induces on $I_{n+1} = [0, \max(A_n, B_n))$:
  - If $A_n > B_n$: $\ell_{n+1} = A_n$, $(A_{n+1}, B_{n+1}) = (A_n - B_n, B_n)$, $(h_L, h_R) \mapsto (h_L, h_L + h_R)$; excursions on $[0, A_n-B_n)$ are kept, and on $[A_n-B_n, A_n)$ compose $x$ with $x + B_n$.
  - If $A_n < B_n$: $\ell_{n+1} = B_n$, $(A_{n+1}, B_{n+1}) = (A_n, B_n - A_n)$, $(h_L, h_R) \mapsto (h_L + h_R, h_R)$; excursions on $[0, A_n)$ compose $x$ with $x + B_n$, and on $[A_n, B_n)$ are kept.

  Crucially, I checked by induction that the static cell boundary set $\mathcal{U}_n = \{0, A_n\} \cup \{u \in I_n : \exists\, 0 \le k < h_n(u),\, R_\delta^k(u) \in X\}$ agrees **identically** with the recursive partition of `renorm.py`: the old exchange point $A_n$ maps cleanly to $A_{n+1}$ in both cases without generating ghost boundaries, and all $2q$ points of $\mathcal{U}_n$ stay pairwise distinct at every level (since the $2q-1$ points of $X$ lie on distinct $R_\delta$-orbits and $R_\delta^{h_R(n)}(A_n) = 0$). Because $0 \in X$, no tower floor wraps around $0$, and right-continuity of $F$ makes $F$ constant on every half-open floor. This rigorously proves determinism of the normalised state $(\tilde{A}_n, \ell_n^{-1}\mathcal{U}_n)$.
- **Lemma 1 (finiteness of normalised states): Valid, with minor omissions.**
  - Since $\delta$ has bounded type, $\|m\delta\| \ge c_\delta / m$ for $m \ge 1$. Combined with $h_L(n)A_n + h_R(n)B_n = 1$ and $A_n = \|h_R(n)\delta\|$ (or $\ge 1/2$), $B_n = \|h_L(n)\delta\|$ (or $\ge 1/2$), both ratios $A_n/B_n$ and $B_n/A_n$ are bounded by $1/c_\delta$, yielding $\max(h_L(n), h_R(n)) \le (1 + 1/c_\delta)/\ell_n$.
  - For $n \ge 1$, $\ell_n \in \{A_{n-1}, B_{n-1}\}$ has the form $|m_n \delta - k_n|$ with $m_n \in \{h_R(n-1), h_L(n-1)\}$ satisfying $1 \le m_n \le C/\ell_n$. (Minor slip in Item 1: at $n=0$, $\ell_0 = 1$ has $m_0 = 0$, not $m_0 \ge 1$, and $m_n$ is a return time to $I_{n-1}$, not $I_n$.)
  - Since $u = x + m\delta - k \in [0, 1]$ with $|m| \le C/\ell_n$, we also have $|k| \le C_1/\ell_n$ (omitted in Items 3–4), giving $|\bar{u}| \le C'/\ell_n$ and $|N(\ell_n)| \le C_2$. This includes the exchange point $A_n = -h_R(n)\delta + k$ (since $R_\delta^{h_R(n)}(A_n) = 0 \in X$).
  - Item 2 is exact (in fact $\delta$ is an algebraic integer, so $|N(\ell_n)| \ge 1$, hence $|\bar{\ell}_n| \ge 1/\ell_n$).
  - Item 4 is exact: since $1 \in \Lambda$, $\mathcal{O}(\Lambda) \subseteq \Lambda$, so $[\Lambda : \ell_n \mathcal{O}(\Lambda)] = [\Lambda : \mathcal{O}(\Lambda)] \cdot |N(\ell_n)|$ is bounded, giving finitely many sublattices $\ell_n\mathcal{O}(\Lambda)$, hence finitely many classes modulo $\mathcal{O}(\Lambda)^\times$, and $\eta \Lambda = \Lambda$ for every unit $\eta \in \mathcal{O}(\Lambda)^\times$ (whether $N(\eta) = +1$ or $-1$).
  - Item 5 is exact: every normalised point $(v, \bar{v})$ lies in a fixed compact box $[-1,1]\times[-C'',C'']$ in one of finitely many rank-2 lattices $\ell_n^{-1}\Lambda$.

### Step 2: Substitution, Primitivity, and Periodic Sums (`PROOF.md`, lines 65–79)
- **Lemma 2 (primitivity): Valid.** Once the normalised state repeats ($n_0, n_0+L$), the composition words $w_c$ are constant across periods and $A_{cd} = \#(d \text{ in } w_c)$. Because $\ell_{n+1} = \max(A_n, B_n) < \ell_n$, we have $\rho := \ell_{n_0}/\ell_{n_0+L} > 1$, so $\ell_{n_0 + kL} = \rho^{-k}\ell_{n_0} \to 0$, which forces the minimum $T_{n_0}$-return time $\min_c \sum_d (A^k)_{cd} \to \infty$ (this 1-line justification is omitted in `PROOF.md`). Since $T_{n_0}$ is a minimal irrational rotation and each level-$n_0$ cell has non-empty interior, compactness gives $K_0$ such that every orbit segment of length $\ge K_0$ visits every cell, so $A^k > 0$ for large $k$.
- **Lemma 3 (periodic sums): Valid.** Every excursion length $h$ is a return time to $I_n$ (in fact directly a semiconvergent denominator $q_{m-1} + b q_m$ with $0 \le b \le a_{m+1}$ for Rauzy intervals; Slater's theorem also covers $n_1 + n_2$ and yields $|s| \le 2(1 + \max_m a_m)\operatorname{Var}(F)$ via Denjoy–Koksma applied to the mean-zero bounded-variation function $F$, evaluated at an interior point of the cell avoiding discontinuities). Since $s^{(k)} \in (\frac{1}{2}\mathbb{Z})^{\text{cells}}$ is bounded and obeys $s^{(k+1)} = A s^{(k)}$, it is eventually periodic: shifting $n_0 \mapsto n_0 + k_0 L$ and $L \mapsto PL$ gives $A' s = s$ with $A' = A^P$ still primitive (worth explicitly stating primitivity is preserved).

### Step 3: Dumont–Thomas Path Representation (`PROOF.md`, lines 81–95)
- **Valid and exact.** $0$ always lies in the leftmost cell $c^*$ at every level $n_0 + jL$. Top-down decomposition of $0 \le N < H_j = (A^j h^{(0)})_{c^*}$ gives a unique path $e_1 \cdots e_j$ in the directed multigraph $G$ starting at $c^*$ and ending at $d$, plus a unique offset $0 \le t < h^{(0)}_d$. Crucially, because Lemma 3 ensures $s^{(k)} = s$ at every level $n_0 + kL$, the prefix sum before $e_k$ equals $\phi(e_k)$ independently of $k$. Thus $S(qN) = \sum_{k=1}^j \phi(e_k) + W_d(t)$ with $|W_d(t)| \le B := \max_{d, 0\le t < h^{(0)}_d} |W_d(t)|$, completely uniform in $j$ and $N$. (Minor note: specify that $G$ is a directed **multigraph**, since parallel edges $(c, i)$ from $c$ to $d$ can have distinct weights.)

### Step 4: Max-Plus Growth, Mean Growth, and Rigidity (`PROOF.md`, lines 96–115)
- **Lemma 4 (max-plus growth): Valid.** Since $A$ is primitive, $G$ is strongly connected, so standard max-plus Perron–Frobenius theory (Karp's maximal cycle mean $\lambda_+$ and potential $g(c) = \sup\{\sum (\phi(e)-\lambda_+)\}$ over paths from $c$ to a vertex on a maximal-mean cycle) provides $g$ with $\lambda_+ + g(c) = \max_{e: c\to d}(\phi(e) + g(d))$. Telescoping gives $\max_{N<H_j} S(qN) = \lambda_+ j + O(1)$ with error bounded uniformly by $2\|g\|_\infty + B$, and likewise $\min_{N<H_j} S(qN) = \lambda_- j + O(1)$. Since $\phi(e) \in \frac{1}{2}\mathbb{Z}$, $\lambda_+, \lambda_- \in \mathbb{Q}$ (this rationality is claimed in the Theorem but not explicitly mentioned in Step 4).
- **Lemma 5 (Parry-measure mean): Valid.** Counting paths via $e_k = e : c \to d$ yields $\mathbb{P}(e_k = e) = (A^{k-1})_{c^* c}(A^{j-k}h^{(0)})_d / H_j$ exactly. Using $A^m = \rho^m \frac{v u^T}{u\cdot v} + O((\rho\theta)^m)$ ($0 < \theta < 1$), $v_{c^*}$ and $u\cdot h^{(0)}$ cancel, giving $\mathbb{P}(e_k = e) = \pi(e) + O(\theta^{\min(k, j-k)})$ where $\pi(e) = u_c v_d / (\rho\, u\cdot v)$. Summing over $k = 1, \dots, j$ gives $(1/H_j)\sum_{N<H_j} S(qN) = \mu j + O(1)$.
- **Lemma 6 (rigidity): Valid and airtight.** With slack $\sigma(e) = \lambda_+ + g(c) - g(d) - \phi(e) \ge 0$, comparing the $j$-linear terms (or directly noting $\sum_e \pi(e)(g(c)-g(d)) = 0$ by stationarity of $\pi$) gives $\mu = \lambda_+ - \sum_e \pi(e)\sigma(e)$. Primitivity implies $u, v > 0$, hence $\pi(e) > 0$ for every edge $e$, so $\mu = \lambda_+$ forces $\sigma \equiv 0$, i.e. $\phi(e) = \lambda_+ + g(c) - g(d)$ on every edge and every path weight equals $\lambda_+ j + O(1)$ uniformly in $j$ (error $\le 2\|g\|_\infty$). Identically for $\lambda_-$.

### Step 5: $\mu = 0$ (Self-Contained Proof of Beck's Mean Formula) (`PROOF.md`, lines 116–169)
I verified every algebraic step by hand:
- **Lemma A (reciprocity): Exact** for all irrational $x > 0$ and all $n \ge 1$ (including when $\lfloor nx \rfloor = 0$).
- **Lemma B (mean reciprocity): Exact identity, but gaps in hypotheses and proof.**
  - Missing hypothesis: $x > 1$ must be **irrational** (to apply Lemma A).
  - Step 2 of the proof (line 141) states: "Inside a block, $\{k/x\} = (k - m_n)/x - \phi_n/x$." This is **false** at $k = m_n$ for $n \ge 1$ (where $\{m_n/x\} = 1 - \phi_n/x$); it holds for $m_n < k < m_{n+1}$, which is all that enters $C_y(m_n + r) - C_y(m_n) = \sum_{k=m_n+1}^{m_n+r} (\{k/x\} - \frac{1}{2})$.
  - The boundary block $n = 0$ gives $P(\lfloor x\rfloor, 0)$, and summation by parts matches all signs in lines 130–135 identically.
  - **Unproved integral $\int_0^1 F = x\kappa(x)$:** `PROOF.md` states this without proof and cites `lemmaB_check.py` as checking it to $10^{-40}$, whereas `files/lemmaB_check.py` never computes the integral! I verified the integral analytically: writing $x = a + \alpha$ ($a = \lfloor x\rfloor$, $\alpha = \{x\}$), $H(g, \phi) := g\psi(\phi) + P(g, \phi)$ satisfies $H(a+1, \phi) - H(a, \phi) = \psi(\phi - a)$; integrating $H(a, \phi)$ over $[0,1]$ yields $\frac{2a-a^2}{4} + \frac{2a^3-3a^2}{12x}$, while integrating $\psi(\phi-a)$ over $[1-\alpha, 1]$ yields $\frac{a^2-2a-x^2+2x}{4} + \frac{3a^2-2a^3}{12x} + \frac{x^2}{6} - \frac{x}{4}$; all $a$-terms cancel identically, leaving $-\frac{1}{12} + \frac{x}{4} - \frac{x^2}{12} = x(\frac{1}{4} - \frac{x+1/x}{12}) = x\kappa(x)$.
- **Consequence of Lemma B (lines 148–151): Valid, with missing hypotheses/uniformity note.**
  - Must assume $x > 1$ irrational and $N \ge 1, M \ge 1$ (since $|M - xN| \le x + 2$ allows $M \le 0$ for small $N, x$).
  - Line 148 writes $N D_N^* = O_K(\log N)$, which fails at $N=1$; it must be $O_K(1 + \log N)$ (which is what line 150 uses).
  - Crucially, Theorem B applies this inequality along the whole Gauss-map chain $x = 1/y_i$, so the text must state that $\operatorname{Var}_{[0,1]}(F) = O_K(1)$ and the discrepancy constant in $N D_N^*(x), M D_M^*(1/x) \le C_K'(1 + \log N)$ are **uniform** over all irrational $x > 1$ with all partial quotients (including $\lfloor x\rfloor$) $\le K$. I verified that dividing Lemma B by $xN$ and replacing $\frac{1}{xN}\sum_{m=1}^{m_{N+1}-1} C_y(m)$ by $\frac{1}{M}\sum_{m=1}^M C_y(m)$ indeed incurs error $\le C_K(1 + \log N)/N$ uniformly in $x$.
- **Theorem B (lines 152–162): Valid.**
  - Missing hypothesis: $y \in (0,1)$ **irrational**.
  - Stopping at $M_i < K + 2$ ensures $M_{i+1} = \lfloor y_i M_i \rfloor \ge 1$ whenever $M_i \ge K + 2$ (since $1/y_i < K + 1$), and $0 \le M_i - (1/y_i)M_{i+1} < 1/y_i < 1/y_i + 2$.
  - Constants telescope cleanly: $\kappa(1/y_i) = -a_{i+1}/12 + w_i + w_{i+1}$ with $w_i = \frac{1}{8} - \frac{y_i}{12}$, giving $\frac{1}{12}\sum_{\ell=1}^k (-1)^\ell a_\ell + w_0 - (-1)^k w_k$.
  - $y_i y_{i+1} < \frac{1}{2}$ gives both $M_i > 2 M_{i+2}$ (so $\sum |e_i| = O_K(1)$, noting $t \mapsto (1+\log t)/t$ is decreasing on $[1,\infty)$) and $0 \le \theta_{i-1} M - M_i < 4$ for all $i \ge 0$, where $\theta_{i-1} = y_0\cdots y_{i-1} = |q_{i-1}y - p_{i-1}| \in (\frac{1}{2q_i}, \frac{1}{q_i})$. This yields $k - 1 \le k(M) \le k + 2\log_2(2K+12) + 1$, so $|k - k(M)| = O(\log K) = O_K(1)$.
- **Corollary (Step 5) (lines 164–168): Valid conclusion, minor error-order slip.**
  - For $a > 1$ of bounded type, $q_k(1/a) = p_{k-1}(a) \in [a_0 q_{k-1}(\{a\}), (a_0+1)q_{k-1}(\{a\})]$. Hence the stopping indices $k_1 = k_{\{a\}}(M)$ and $k_2 = k_{1/a}(M)$ satisfy $|(k_2 - 1) - k_1| = O(\log(a_0 + 1))$—they are **not** equal in general (e.g., for $r = 61/9$ at $M = 2\cdot 10^5$, $k_1 = 15$ while $k_2 = 12$). Consequently, the two alternating sums cancel up to $O(K \log(a_0 + 1)) = O_K(1)$, not $O(K)$ uniformly in $K$ as written on line 166. For fixed $a$, this is still $O(1)$.
  - Passing from $(1/qH_j)\sum_{n=1}^{qH_j} S(n) = O(1)$ to $(1/H_j)\sum_{N=0}^{H_j-1} S(qN) = O(1)$ via Step 0 (with boundary term $S(qH_j) = s_{c^*} = O(1)$) and Lemma 5 rigorously forces $\mu = 0$.

### Step 6: Conclusion and Rates (`PROOF.md`, lines 170–181)
- **Duke's Theorem 1 (`files/duke.pdf`, p. 1): Checked and applicable.**
  Duke defines $S(\alpha, n) = \sum_{k=1}^n (\{k\alpha\} - \frac{1}{2}) = C_\alpha(n)$ and proves:
  > **Theorem 1.** Suppose that $\alpha$ is irrational and that $\alpha + \beta$ is rational. Then the values of $|S(\alpha, n) + S(\beta, n)|$ are unbounded in $n$ unless $\alpha + \beta \in \mathbb{Z}$, in which case it is zero.

  With $\alpha = a$ (irrational since $D = p^2 - 4q^2 > 0$ is not a square) and $\beta = 1/a$, we have $\alpha + \beta = r = p/q \in \mathbb{Q}\setminus\mathbb{Z}$ (since $q \ge 2$, $\gcd(p,q)=1$). All hypotheses hold verbatim.
- **Positivity $\lambda_+ > 0 > \lambda_-$: Valid.** Since $\mu = 0$ and $\lambda_- \le \mu \le \lambda_+$, assuming $\lambda_+ = 0$ gives $\mu = \lambda_+$, so Lemma 6 yields $|\sum_{k=1}^j \phi(e_k)| \le 2\|g\|_\infty$ for every path of length $j$, uniformly in $j$. Step 3 then gives $|S(qN)| \le 2\|g\|_\infty + B$ for all $N < H_j$ and all $j$ (hence all $N \ge 0$ since $H_j \to \infty$), and Step 0 gives $|S(n)| \le 2\|g\|_\infty + B + q$ for all $n \ge 1$, contradicting Duke's Theorem 1. Similarly $\lambda_- < 0$.
- **Rates and $\rho$ a unit: Gap at line 179.**
  - $H_j = (A^j h^{(0)})_{c^*} = C_0 \rho^j(1 + O(\theta^j))$ with $C_0 > 0$, and $A^T L^{(n_0)} = (\ell_{n_0}/\ell_{n_0+L}) L^{(n_0)}$ with $L^{(n_0)} > 0$, so by Perron–Frobenius $\rho = \ell_{n_0}/\ell_{n_0+L} \in K$, $\rho > 1$.
  - **Gap (line 179):** "It is a unit because $A$ is a product of unimodular Rauzy matrices." $A$ is a $(2q)\times(2q)$ cell substitution matrix, not a $2\times 2$ Rauzy matrix; `PROOF.md` never defines single-step cell matrices, never proves they have determinant $\pm 1$, and never notes why an eigenvalue of $A \in \mathrm{GL}_m(\mathbb{Z})$ is an algebraic unit.
  - **Clean fix:** Apply the $2\times 2$ Rauzy step matrices $\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}, \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z})$ directly to the 2-IET interval lengths $(A_n, B_n)^T$. Periodicity of the normalised exchange point gives $(A_{n_0+L}, B_{n_0+L})^T = \rho^{-1}(A_{n_0}, B_{n_0})^T = M(A_{n_0}, B_{n_0})^T$ with $M \in \mathrm{SL}_2(\mathbb{Z})$, so $\rho$ is an eigenvalue of $M^{-1} \in \mathrm{SL}_2(\mathbb{Z})$, hence a unit of $\mathcal{O}_K$ of norm $+1$ (automatically handling fundamental units of norm $-1$ as well).
  - **Interpolation (line 180):** Both Rauzy branches must occur in every period (otherwise $\tilde{A}$ or $\tilde{B}$ could not repeat), so $H_{j+1} > H_j$ strictly. For $q H_j \le N < q H_{j+1}$, $\log N = j\log\rho + O(1)$, and by Step 0 $\max_{1\le n\le q H_j} S(n)$ differs from $\max_{0\le m < H_j} S(qm)$ by at most $q + |s_{c^*}| = O(1)$, yielding $\max_{n\le N} S(n) = (\lambda_+/\log\rho)\log N + O(1)$ and likewise for $\min$.

### Edge Cases Checked
- **Odd CF periods / units of norm $-1$** (e.g., $r = 9/2, D = 65$; $r = 7/3, D = 13$; $r = 9/4, D = 17$; $r = 51/25, D = 101$): No obstruction in any step. Lemma 1 uses $\eta\Lambda = \Lambda$ for all $\eta \in \mathcal{O}(\Lambda)^\times$ regardless of norm sign; the $2\times 2$ Rauzy matrices lie in $\mathrm{SL}_2(\mathbb{Z})$, so the period automatically spans an even number of CF periods and produces $N(\rho) = +1$; Step 5 uses only bounded partial quotients, never CF parity.
- **Small $q = 2$** (smallest valid case $r = 7/2, D = 33$; $r = 5/2$ has $D = 9 = 3^2$): $F$ is genuinely $(\mathbb{Z} + \frac{1}{2})$-valued with 2 jumps and 4 cells; Lemma 3's $\frac{1}{2}\mathbb{Z}$ lattice handles this cleanly.
- **$r$ close to $2$** (e.g., $r = 11/5, 21/10, 47/23, 51/25, 101/50$): $a > 1$ still holds, $K = \max a_i(a)$ is finite for each fixed $r$, and all constants depend on $r$ as allowed.
- **Even $p$ / $4 \mid D$** (e.g., $r = 8/3, D = 28$; $r = 48/5, D = 2204$): $qa = p/2 + \sqrt{D/4}$ is still an algebraic integer and $F$ is $\mathbb{Z}$-valued; all steps go through unchanged.

---

## 3. Numbered List of Issues

1. **Location:** Step 6, line 179.
   - **Problem:** Claims $\rho$ is a unit "because $A$ is a product of unimodular Rauzy matrices." Here $A$ is the $(2q)\times(2q)$ cell substitution matrix, whose single-step matrices are neither defined nor proved unimodular, and it is not noted why an eigenvalue of a unimodular integer matrix is a unit.
   - **Suggested fix:** Replace with the 2-line argument on the 2-IET lengths $(A_n, B_n)^T$: each Rauzy step multiplies $(A_n, B_n)^T$ by a matrix in $\mathrm{SL}_2(\mathbb{Z})$, and periodicity of the normalised exchange point gives $(A_{n_0+L}, B_{n_0+L})^T = \rho^{-1}(A_{n_0}, B_{n_0})^T = M(A_{n_0}, B_{n_0})^T$ ($M \in \mathrm{SL}_2(\mathbb{Z})$), so $\rho$ is an eigenvalue of $M^{-1} \in \mathrm{SL}_2(\mathbb{Z})$, hence a unit of $\mathcal{O}_K$ with $N(\rho) = +1$.

2. **Location:** Step 5, Lemma B, lines 128–146.
   - **Problem:** (a) Omits the hypothesis that $x > 1$ is irrational. (b) Proof item 2 (line 141) writes $\{k/x\} = (k - m_n)/x - \phi_n/x$ "Inside a block", which is false at $k = m_n$ ($n \ge 1$). (c) The identity $\int_0^1 F = x\kappa(x)$ is stated without proof. (d) Line 146 claims `lemmaB_check.py` checked the integral to $10^{-40}$, whereas `files/lemmaB_check.py` checks only the finite sum identity.
   - **Suggested fix:** Add "$x > 1$ irrational"; specify "$m_n < k < m_{n+1}$" in item 2; include the 6-line elementary evaluation of $\int_0^1 F$ (splitting at $1 - \{x\}$ and using $H(a+1, \phi) - H(a, \phi) = \psi(\phi - a)$); update line 146 or add an integral check to `lemmaB_check.py`.

3. **Location:** Step 5, Consequence of Lemma B and Theorem B, lines 148–162.
   - **Problem:** (a) Consequence of Lemma B omits $x > 1$ irrational and $M, N \ge 1$; writes $N D_N^* = O_K(\log N)$ (false at $N = 1$, should be $O_K(1 + \log N)$); and does not state that $\operatorname{Var}(F) = O_K(1)$ and $C_K$ are uniform over all irrational $x > 1$ with partial quotients (including $\lfloor x\rfloor$) $\le K$. (b) Theorem B omits "$y \in (0, 1)$ irrational" and does not note why $M_i \ge K + 2$ guarantees $M_{i+1} = \lfloor y_i M_i\rfloor \ge 1$.
   - **Suggested fix:** Add the missing hypotheses, change $O_K(\log N)$ to $O_K(1 + \log N)$, state uniformity of $\operatorname{Var}(F)$ and $C_K$ in $x$, and note $y_i > 1/(K+1) \implies M_{i+1} \ge 1$ in Theorem B step 1 (plus the geometric tail $0 \le \theta_{i-1}M - M_i < 4$ in step 6).

4. **Location:** Step 5, Corollary, line 166.
   - **Problem:** States that the two alternating sums are $\sum_{\ell \le k} (-1)^\ell a_\ell$ and $-a_0 - \sum_{\ell \le k-1} (-1)^\ell a_\ell$, "so they cancel up to $O(K)$." Because $q_k(1/a) = p_{k-1}(a) \in [a_0 q_{k-1}(\{a\}), (a_0+1)q_{k-1}(\{a\})]$, the two indices $k_1 = k_{\{a\}}(M)$ and $k_2 = k_{1/a}(M)$ can differ by $\Theta(\log(a_0+1))$ (e.g., $k_1=15, k_2=12$ for $r=61/9$ at $M=2\cdot 10^5$), giving an error of $O(K\log(a_0+1)) = O_K(1)$, not uniformly $O(K)$.
   - **Suggested fix:** Distinguish $k_1 = k_{\{a\}}(M)$ and $k_2 = k_{1/a}(M)$, note $|(k_2 - 1) - k_1| = O(\log(a_0+1))$, and write "cancel up to $O_K(1)$" (or "$O(K\log(a_0+1))$").

5. **Location:** Step 0, lines 31–38.
   - **Problem:** Gives neither the explicit formula for $F(x)$ nor proofs of its claimed properties (mean 0, $\frac{1}{2}\mathbb{Z}$-valued, right-continuity, exact jump locations/sizes, and $|S(n) - S(q\lfloor n/q\rfloor)| \le q$), deferring to `README §3, verify.py §1`.
   - **Suggested fix:** Include the explicit formula $F(x) = \frac{(q+1)p}{2} + \sum_{j=1}^q (\lfloor x - j/a \rfloor - \lfloor x + ja \rfloor)$ and the short derivation (5–6 lines) directly in Step 0 so `PROOF.md` is self-contained.

6. **Location:** Step 1, lines 44–62.
   - **Problem:** (a) The one-step right Rauzy induction map on $(A_n, B_n)$ and cells is not stated, leaving determinism of normalised states (line 61) and the equivalence of static vs. recursive cell partitions (why $A_n$ leaves no spurious boundary) unproved. (b) Lemma 1 item 1 ("$1 \le m_n \le C/\ell_n$") fails literally at $n = 0$ ($m_0 = 0$) and calls $m_n$ a return time without noting it is a return time to $I_{n-1}$. (c) Items 3–4 omit $|k| \le C_1/\ell_n$ (needed for $|\bar{u}| \le C'/\ell_n$ and $|N(\ell_n)| \le C$) and why $A_n$ has the form $x + m\delta - k$. (d) Item 4 writes index $\asymp |N(\ell)|$ where it is an exact multiple $[\Lambda:\mathcal{O}(\Lambda)]|N(\ell)|$.
   - **Suggested fix:** Write out the 2-branch Rauzy step explicitly, restrict item 1 to $n \ge 1$, note $R_\delta^{h_R(n)}(A_n) = 0 \in X$ and $|k| \le C_1/\ell_n$, and note $\mathcal{O}(\Lambda) \subseteq \Lambda$.

7. **Location:** Step 2 (lines 69–74), Step 3 (lines 83–87), Step 4 (lines 98–106), Step 6 (lines 174, 180).
   - **Problem:** Small missing justifications: (a) Lemma 2 does not explain why $\min_c \sum_d (A^k)_{cd} \to \infty$ (from $\ell_{n_0+kL} = \rho^{-k}\ell_{n_0} \to 0$); (b) Lemma 3 does not note $A^P$ stays primitive; (c) Step 3 should state $G$ is a directed multigraph; (d) Step 4 never explicitly states why $\lambda_\pm \in \mathbb{Q}$ (cycle means of $\frac{1}{2}\mathbb{Z}$-valued weights) or cites/justifies existence of the max-plus eigenvector $g$; (e) Step 6 line 174 should note uniformity of $O(1)$ in $j$ and invoke Step 0 to bound $S(n)$ for all $n$, and line 180 should note $H_{j+1} > H_j$ and the $O(1)$ difference between $\max_{n\le qH_j} S(n)$ and $\max_{m<H_j} S(qm)$.
   - **Suggested fix:** Add one clarifying phrase/sentence at each of these five places.

8. **Location:** Notation and Theorem, lines 5–18.
   - **Problem:** Does not mention (a) the $k=1$ vs. $k=0$ convention difference from CGHMP ($S^{\text{CGHMP}}(n) = S(n) - 1$, explaining `1 - S(n)` in line 18 and CGHMP's "identically zero" vs. $-1$), (b) that $r \in \mathbb{Z}$ ($|r| \ge 3$, including negative integers if $a_0 < 0$ is allowed) gives $S \equiv 0$, or (c) the 2-line deduction of CGHMP's "optimally $\pm O(\log n)$" from the running max/min asymptotics.
   - **Suggested fix:** Add a short remark after the Theorem covering (a)–(c).

---

## 4. Computational Verification and Code Audit

### Audit of Provided Scripts (`files/`)
- **`qd.py`**: Exact $\mathbb{Q}(\sqrt{D})$ arithmetic using `fractions.Fraction`; `sign()` and `floor()` (float estimate refined by exact comparisons) are exact for non-square $D$.
- **`renorm.py`**: Implements the exact two-branch right Rauzy induction and exact `(h, s, M, m)` composition; maintains $0, A_n \in u$ and asserts strict monotonicity of cell endpoints at every step.
- **`certify.py`**: Word-summary composition `Summ.__add__` is exact; verifies summaries against `R.data` and repeats one lengthened period for determinism; primitivity check via Boolean squaring past Wielandt's bound $n^2$ is both necessary and sufficient; `rho_exact = QD(1)/scale` properly accumulates all $L \cdot P$ steps (the earlier $P \ge 2$ bug mentioned in `README.md` is fixed here). Note: `certify.py` assumes zero preperiod for $s^{(k)}$ (`k0 = 0`), which is verified whenever the assertion passes (and holds in all tested cases).
- **`mean_drift.py`**: Exact `compose5` and `S2` prefix-sum recursion; computes $\mu = u^T B v / (\rho\, u\cdot v)$ numerically in `float64` (accurate to $\sim 10^{-17}$ on tested cases, though exact $\mathbb{Q}(\sqrt{D})$ linear algebra is feasible and preferable).
- **`walk.py`**: Exact `int64` formula for $q S(n)$ using 3-step corrected `isqrt_vec` with overflow guard `(k_max + 1)^2 * D < 2^62`; verified exact against pure-Python `math.isqrt`.
- **`lemmaB_check.py`**: Requires `mpmath` (not installed in the default environment); checks **only** the finite sum identity of Lemma B, **not** $\int_0^1 F = x\kappa(x)$ (contrary to `PROOF.md`, line 146).

### Independent Scripts Run and Outputs
1. **Provided scripts (`certify.py`, `mean_drift.py`)** run with `PYTHONPATH=files` on `7/2, 9/2, 7/3, 9/4, 11/5, 48/5, 61/9`: all 7 certified with `n0 = 0`, `primitive = true`, reproducing the table in `README.md` §4 (`rho_exact`, `lam_plus`, `lam_minus`, `rate_plus`), and $|\mu| < 10^{-16}$ in every case.
2. **Independent exact check of Steps 0–4 and 6 (`ref_verify_12.py`)** using pure-Python `math.isqrt`, exact `Fraction` determinants, and exact Gaussian elimination over `QD` for $(A - \rho I)v = 0$:
   - **Step 0** verified for 10 values ($7/2, 9/2, 7/3, 8/3, 9/4, 11/5, 21/10, 48/5, 51/25, 61/9$): exact $2(q-1)$ distinct jumps, exact $\int_0^1 F = 0$ in `QD`, exact Birkhoff sum $S(qm) = \sum_{t<m} F(t\delta)$ for $m \le 400$, and $\max|S(n)-S(q\lfloor n/q\rfloor)| < q$.
   - **Exact linear algebra in $\mathbb{Q}(\sqrt{D})$** for 11 values (including norm $-1$ fundamental units $9/2, 7/3, 9/4, 21/10, 51/25$, even $p$ $8/3, 48/5$, $r$ close to 2 $51/25$, and $61/9$): in **every** case `cells = 2q`, `det(A) = +1`, `N(rho) = +1`, $A^T L^{(n_0)} = \rho L^{(n_0)}$ exact, $v > 0$, and **$\mu = 0 + 0\sqrt{D}$ identically**:
     - `7/2` ($D=33, L=10$): $\lambda_\pm = \pm 1/2$, $c_+ = 0.130611$, exact $\mu = 0$.
     - `9/2` ($D=65, L=18$): $\lambda_\pm = \pm 1/2$, $c_+ = 0.090042$, exact $\mu = 0$.
     - `7/3` ($D=13, L=6$): $\lambda_\pm = \pm 1/2$, $c_+ = 0.209246$, exact $\mu = 0$.
     - `8/3` ($D=28, L=7$): $\lambda_\pm = \pm 1/2$, $c_+ = 0.180593$, exact $\mu = 0$.
     - `9/4` ($D=17, L=10$): $\lambda_\pm = \pm 3/4$, $c_+ = 0.179022$, exact $\mu = 0$.
     - `11/5` ($D=21, L=4$): $\lambda_\pm = \pm 1/3$, $c_+ = 0.212748$, exact $\mu = 0$.
     - `21/10` ($D=41, L=22$): $\lambda_\pm = \pm 2$, $c_+ = 0.240435$, exact $\mu = 0$.
     - `43/7` ($D=1653, L=50$): $\lambda_\pm = \pm 11/2$, $c_+ = 0.757521$, exact $\mu = 0$.
     - `48/5` ($D=2204, L=67$): $\lambda_\pm = \pm 6$, $c_+ = 0.616856$, exact $\mu = 0$.
     - `51/25` ($D=101, L=22$, 50 cells): $\lambda_\pm = \pm 2$, $c_+ = 0.333531$, exact $\mu = 0$.
     - `61/9` ($D=3397, L=156$): $\lambda_\pm = \pm 16$, $c_+ = 0.497485$, exact $\mu = 0$.
   - Also tested `47/23` ($D=93, 46$ cells, $c_+ = 0.356495$) and `101/50` ($D=201, 100$ cells, $c_+ = 0.325021$): both certified with $|\mu| < 1.2\cdot 10^{-17}$.
   - **Exact Dumont–Thomas path bijection (Step 3)** verified point-by-point for every $0 \le N < H_j$: all $H_3 = 90{,}899$ values for $r = 7/2$, $H_4 = 12{,}970$ for $7/3$, $H_6 = 10{,}009$ for $11/5$, and $H_2 = 3{,}761$ for $9/4$ matched exact $S(qN)$ with zero discrepancies.
3. **Brute-force walk up to $N = 5\cdot 10^6$ (`ref_verify_walk_step5.py`):**
   - Verified `walk.py`'s `qS_chunk` exact against `math.isqrt` for $k \le 20{,}000$ across 9 values of $r$.
   - Tracked $\max_{n\le N} S(n) - c_+ \log N$ and $\min_{n\le N} S(n) - c_- \log N$ at $N \in \{10^3, 10^4, 10^5, 5\cdot 10^5, 10^6, 2\cdot 10^6, 5\cdot 10^6\}$ across 10 values of $r$; errors remained strictly bounded ($O(1)$) in every case, e.g. at $N = 5\cdot 10^6$:
     - `7/2`: $\max = +2.000$ (err $-0.015$), $\min = -2.500$ (err $-0.485$).
     - `9/2`: $\max = +1.500$ (err $+0.111$), $\min = -1.500$ (err $-0.111$).
     - `11/5`: $\max = +3.200$ (err $-0.082$), $\min = -3.400$ (err $-0.118$).
     - `43/7`: $\max = +11.429$ (err $-0.256$), $\min = -10.571$ (err $+1.113$).
     - `48/5`: $\max = +10.800$ (err $+1.285$), $\min = -12.000$ (err $-2.485$).
     - `61/9`: $\max = +9.778$ (err $+2.104$), $\min = -4.667$ (err $+3.007$).
4. **Independent Step 5 verification (`ref_verify_walk_step5.py`, `ref_verify_partCD.py`):**
   - Using 85-digit `decimal` arithmetic on $x \in \{a(7/2), a(43/7), a(51/25), \sqrt{2}, \pi, e\}$: Lemma A held to $\le 6\cdot 10^{-81}$ ($n \le 200$); Lemma B held to $\le 1.3\cdot 10^{-78}$ ($N \le 200$); and exact piecewise-quadratic integration confirmed $|\int_0^1 F - x\kappa(x)| \le 6\cdot 10^{-85}$.
   - Using exact quadratic continued fractions up to $M = 2\cdot 10^5$ on $r \in \{43/7, 48/5, 57/7, 7/2, 9/2, 51/25, 61/9\}$: verified $A_a(M)$ and $A_{1/a}(M)$ individually track Theorem B (reaching $+7.090 / -7.304$ for $43/7$ and $-7.668 / +4.466$ for $57/7$), while $|A_a(m) + A_{1/a}(m)|$ stayed bounded throughout $m \le 2\cdot 10^5$, and the Gauss-map chain satisfied $0 \le \theta_{i-1}M - M_i \le 1.65 < 4$ in every case.
   - Contrast cases (`renorm.GEN`): verified $(\frac{\sqrt{5}-1}{2}, t=\frac{1}{2})$ gives $\lambda_- = 0 < \mu = +\frac{1}{2} < \lambda_+ = 1$, and $(\sqrt{2}-1, t=\frac{1}{2})$ gives $\lambda_- = -\frac{3}{2} < \mu = -\frac{3}{4} < \lambda_+ = 0$, confirming the necessity of $\mu = 0$.

---

## 5. Brief Comparison with Prior AI Reports (`files/opus-proof.md`, `files/opus-arith.md`)

Comparing after completing the independent audit:
- **Agreements:** Both prior reports reach the same high-level conclusion that the proof architecture (Steps 0–6) is sound, with minor fixable gaps, and independently confirm Duke's Theorem 1, Beck's cancellation, and the brute-force walks.
- **New issues found here:**
  - `opus-proof.md` itself introduced the flawed unit justification ("$A$ is a product of unimodular $2\times 2$ Rauzy matrices", Issue 1 above), which was copied into `PROOF.md` line 179.
  - Because `opus-arith.md` authored the self-contained Step 5 (Lemmas A–B, Theorem B) now in `PROOF.md`, Step 5 had never received an independent referee pass; this audit identified Issues 2, 3, and 4 (unproved integral $\int_0^1 F = x\kappa(x)$, inaccurate citation of `lemmaB_check.py`, false endpoint identity at $k = m_n$, missing irrationality/positivity/uniformity hypotheses, and $O(K)$ vs. $O(K\log(a_0+1))$ in the Corollary).
  - Also identified the unstated Step 0 derivation, the unstated Step 1 one-step Rauzy recursion (and $n=0$ edge case in Lemma 1), and the minor justifications in Steps 2–4 and 6 (Issues 5–8).
