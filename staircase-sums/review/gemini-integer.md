# Gemini referee report on PROOF_integer.md (2026-12-15)

> Repo note: by gemini-4-neon-xhigh, run independently of the earlier Claude report (it compared with it only at the end). Line numbers refer to PROOF_integer.md before the fixes; issues 1-6, 8 and 9 are applied there. Issue 7 (state X in N in Lemma III.1, and |A_u(M)| = O(log M) for bounded-type u) is a wording point not yet edited. The simplification it proposes (eps * floor(a{eta - x}) = 0) is not adopted.

**Verdict: MINOR REVISION**

Theorem 3 is true and its proof architecture (Steps I–V) is sound, ingenious, and free of fatal or structural gaps. In particular, combining the common-graph renormalisation of `PROOF.md` (Steps 1–4), the all-$T$ Cesàro cancellation via Beck's formula ($\sum_j \mu_j = 0$), and the Gottschalk–Hedlund / rotation-eigenvalue obstruction to boundedness for $j\beta \notin \mathbb{Z}$ cleanly proves both lower and upper $\pm c\log X$ bounds without needing to prove $\mu_j = 0$ individually.

However, the manuscript contains **two localized factual errors in justifications** (Step I line 96 regarding $1 - \delta \in X_j$, and Step IV line 171 falsely asserting that later orbit points $\{ta\}$ are not doubled in the Cantor model), together with several minor precision omissions (unstated rationality of $\beta$ and $\text{per} \ge 2$ under the general $\text{vol} > 0$ hypothesis, imprecise phrasing of Pick's theorem in the Corollary, and small details in Steps I–V). All are easily repaired. I also note a structural simplification in Step I ($\varepsilon \lfloor a\{\eta - x\}\rfloor \equiv 0$) that reduces $F_j$ to a two-jump step function and simultaneously simplifies the proof and eliminates several of the issues below.

---

## 1. Alignment with CGHMP Section 6 and `PROOF_rational.md` Theorem 4

### 1.1. What CGHMP §6 needs

In `files/cghmp.txt` §6, for a rational convex toric domain $X_\Omega$ scaled to primitive integral negative weight expansion $(b; b_1, \dots, b_n)$ ($\gcd = 1$), Theorem 1.13 and Proposition 2.8 yield
> `(6.3) cap_{E(u,v)}(T) >= cap_{X_Omega}(T), for all T in N.` (`cghmp.txt`, line 2470)

Under Assumption 6.5 ($a_0$ irrational), writing $\text{cap}_{E(u,v)}(T) = \frac{1}{2\text{vol}}T^2 + \frac{\text{per}}{2\text{vol}}T + d(T)$ (eq. (6.7)) and using the quasipolynomial expansion (6.4) with bounded constant term $\Gamma_r$ gives
> `Now, modulo Assumption 6.5, if the ellipsoid embedding function of X_Omega has an infinite staircase, then (6.3) forces (6.8) d(T) >= Gamma_r, for all T in N.` (`cghmp.txt`, lines 2507–2509)

CGHMP then quote Cristofaro-Gardiner–Li–Stanley (Theorem 6.11): $\text{ehr}_{\Delta_{u,v}}(T)$ is a quasipolynomial iff
> `(6.12) u + v = alpha and 1/u + 1/v = beta for beta, alpha*beta in N.` (`cghmp.txt`, line 2535)

with $\alpha = \text{per}$ and $\beta = \text{per}/\text{vol}$ (Remark 6.13, line 2536), and state:
> `Conjecture 6.14. Let u/v be a quadratic surd such that u/v + v/u in Q. If (6.12) does not hold, then d(T) is optimally +-O(log(T)) where the T_i and T_j are sequences of positive integers.` (`cghmp.txt`, lines 2539–2541)

When (6.12) *does* hold ($\beta, \alpha\beta \in \mathbb{N}$), CGHMP scale $\tilde\Omega = \frac{\text{per}}{\text{vol}}\Omega = \beta\Omega$ and apply Pick's theorem to conclude $\tilde\Omega$ is reflexive (lines 2544–2557). They then reduce the case $\alpha\beta = \frac{\text{per}^2}{\text{vol}} \notin \mathbb{Z}$ to Conjecture 6.16 (lines 2558–2624), explicitly leaving open the case in footnote 12:
> `The general case is when alpha*beta = u/v + v/u + 2 in Q is not an integer^{12}, for alpha and beta defined by (6.12).` (`cghmp.txt`, lines 2559–2560)
> `12 By contrast, when Omega is a (scaling of a) reflexive polygon, we have that alpha*beta = per^2/vol is an integer. The special case of Conjecture 6.14 when alpha*beta = per^2/vol is an integer and Omega is not a reflexive polygon must be handled separately.` (`cghmp.txt`, lines 2575–2579)

**Assessment:**
- At the primitive integral scale ($\gcd(b, b_1, \dots, b_n) = 1$), $\Omega$ is a lattice polygon with $\text{per}, \text{vol} \in \mathbb{N}$ and $\alpha = u + v = \text{per} \in \mathbb{N}$. Any reflexive polygon $\Omega_{\text{ref}}$ is a lattice polygon, so if $\Omega$ is a scaling of $\Omega_{\text{ref}}$ then $\Omega_{\text{ref}} = k\Omega$ for some $k \in \mathbb{N}$; since $\text{per}_{\text{ref}} = \text{vol}_{\text{ref}}$ by Pick's theorem, $\beta = \text{per}/\text{vol} = k \in \mathbb{N}$. Conversely, if $\beta \in \mathbb{N}$, then $\tilde\Omega = \beta\Omega$ is a lattice polygon with $\tilde{\text{per}} = \tilde{\text{vol}} = \text{per}^2/\text{vol}$, hence reflexive. Thus, for $r = \alpha\beta - 2 \in \mathbb{Z}$ with $a_0$ irrational (equivalently $r \ge 3$, since $r \le 2$ gives no irrational real root of $a^2 - ra + 1 = 0$, while for $r \ge 3$ we have $(r-1)^2 < r^2 - 4 < r^2$), the open case of footnote 12 is **exactly** $r \in \mathbb{Z}_{\ge 3}$, $\text{per} \in \mathbb{N}$, $\beta = \text{per}/\text{vol} \notin \mathbb{N}$ (equivalently $\notin \mathbb{Z}$ since $\beta > 0$).
- Theorem 3's conclusion $\min_{T \le X} d(T) \le -c\log X$ and $\max_{T \le X} d(T) \ge c\log X$ for all large $X$ is strictly stronger than CGHMP (6.10) on positive integers (since any $T(X) \le X$ achieving the minimum satisfies $T(X) \to \infty$ and $d(T(X)) \le -c\log X \le -c\log T(X)$, and likewise for the maximum), and together with $d(T) = O(\log T)$ establishes optimal $\pm O(\log T)$ behavior.
- The manuscript candidly and accurately notes (line 32) that Conjecture 6.14 in full generality also permits $u + v \notin \mathbb{N}$, which Theorem 3 does not cover and CGHMP §6 does not need.
- Note that primitive scaling is essential for the geometric corollary, not merely cosmetic: scaling the reflexive triangle $(3)$ ($\text{per} = \text{vol} = 9$) by $2$ gives $(6)$ with $\text{per} = 18, \text{vol} = 36, r = 7, \beta = 1/2 \notin \mathbb{Z}$; Theorem 3 correctly shows $d(T)$ is unbounded below on odd $T$, while Lemma E fails because $\gcd(6) = 2 \ne 1$.

### 1.2. Use in `PROOF_rational.md` Theorem 4

In `files/PROOF_rational.md` §1 (lines 16–53), $X_\Omega$ is scaled to primitive integral weights ($\text{per}, \text{vol} \in \mathbb{N}$), and Lemma E (derived from CGHMP's sequence-subtraction formula (2.7), `cghmp.txt` line 702) gives $\text{cap}_{X_\Omega}(T) \ge \frac{T^2 + \text{per}\cdot T}{2\text{vol}} - C$ for all large $T \in \mathbb{N}$, without Wormleighton's monotonicity restriction. Combined with (6.3), this yields $d(T) \ge -C$ for all large $T \in \mathbb{N}$.

In `PROOF_rational.md` §3, Theorem 4 (lines 103–118) splits completely by $r = \text{per}^2/\text{vol} - 2 > -2$:
- $r < 2$ (no real $a_0$), $r = 2$ ($a_0 = 1$, Corollary R or reflexive),
- $r \in \mathbb{Z}, r \ge 3$: $r^2 - 4$ is non-square so $a_0$ is irrational; if $\beta \in \mathbb{N}$ then $\beta\Omega$ is reflexive by Pick; if $\beta \notin \mathbb{N}$ then all hypotheses of Theorem 3 hold ($\text{per} \in \mathbb{N}$, $\text{vol} > 0$, $r \in \mathbb{Z}_{\ge 3}$, $\beta \notin \mathbb{Z}$), making $\min_{T \le X} d(T) \le -c\log X \to -\infty$, which contradicts $d(T) \ge -C$ for all large $T \in \mathbb{N}$,
- $r \notin \mathbb{Z}$ (split into $r^2 - 4$ non-square via `PROOF.md`, and rational square via Corollary R / residual family).

The invocation of Theorem 3 in Theorem 4 is **completely correct**.

---

## 2. Section-by-Section Assessment

### Setting, Theorem 3, Remarks, and Corollary (lines 7–42)
- The algebraic identities $u + v = \text{per}$, $uv = \text{vol}$, $1/u + 1/v = \text{per}/\text{vol} = \beta$ are exact.
- Because Theorem 3 states only $\text{per} \in \mathbb{N}$ and $\text{vol} > 0$ (not $\text{vol} \in \mathbb{N}$), two immediate consequences of $\text{per}\cdot\beta = \text{per}^2/\text{vol} = r + 2 \in \mathbb{Z}$ and $\beta \notin \mathbb{Z}$ are used silently later and should be stated up front:
  1. $\beta = (r + 2)/\text{per} \in \mathbb{Q}_{>0}$ (used in Step II for $\text{den}\,\beta$ and in Step IV to deduce $k = 0$ from $j\beta - k\delta \in \mathbb{Z}$);
  2. $\text{per} \ge 2$ (since $\text{per} = 1 \implies \beta = r + 2 \in \mathbb{Z}$), needed in Step V Case 2 so that $j = 1 \in \{1, \dots, \text{per} - 1\}$ exists.
- The remark that $d(T) = O(\log T)$ follows from (4) is valid: for $T = n\cdot\text{per} + j$ ($j \ge 1$) with $H_{k-1} \le n < H_k$, (4) bounds $|d(T)| \le \max(|\lambda_+^{(j)}|, |\lambda_-^{(j)}|) k + O_j(1) = O(\log T)$ since $H_k = \Theta(\rho^k)$, and $d(n\cdot\text{per}) = 1$.
- Minor imprecisions in the Corollary (lines 37, 39): see Issues 3 and 9.

### Notation and Step I (lines 43–98)
- **Notation:** Since $a > 1$ solves $a^2 - ra + 1 = 0$ with $r \ge 3$, $0 < 1/a < 1$, so $\lfloor a \rfloor = r - 1$, $\delta = \{a\} = 1 - 1/a = [0; \overline{1, r-2}]$ (purely periodic of period 1 for $r=3$, period 2 for $r \ge 4$), $D = r^2 - 4$ is non-square, and $u, v \in \mathbb{K} = \mathbb{Q}(\sqrt{D}) \setminus \mathbb{Q}$.
- **Lemma I.1:** Re-derived and verified completely. Every substitution and index bound ($-K_n \le k \le n$ with $K_n = \lfloor n/a + \eta \rfloor \ge 0$) is exact.
- **Lemma I.2:** Re-derived from scratch and verified completely. Every identity in lines 78–82 is exact:
  - $K_n = nr - \lfloor na \rfloor + \lfloor \eta - y \rfloor$ (from $n/a = nr - na$);
  - $\varepsilon = K_{n+1} - K_n = \lfloor \eta - y + 1/a \rfloor - \lfloor \eta - y \rfloor = 1 - w + \lfloor \eta - x \rfloor - \lfloor \eta - y \rfloor \in \{0, 1\}$ (identically for all $y \in [0, 1)$);
  - $\gamma - K_{n+1}a = -(n + 1) + a\{\eta - x\}$;
  - smooth-part difference $S((n+1)\text{per} + j) - S(n\cdot\text{per} + j) = (r + 2)(n + 1) + j\beta$.
- **Important structural simplification:** Notice that $\varepsilon = 1$ iff $\{\eta - y\} \ge 1 - 1/a = \delta$, in which case $\{\eta - x\} = \{\eta - y - \delta\} = \{\eta - y\} - \delta \in [0, 1/a)$, so $0 \le a\{\eta - x\} < 1$ and hence **$\varepsilon \cdot \lfloor a\{\eta - x\} \rfloor = 0$ identically for all $y \in [0, 1)$**! Substituting $\varepsilon = 1 - w + \lfloor \eta - x \rfloor - \lfloor \eta - y \rfloor$ cancels $w$ and $\lfloor \eta - y \rfloor$ completely, giving the exact identity
  $$F_j(y) = 1 + \lfloor \eta - x \rfloor + \lfloor x + \gamma \rfloor - j\beta = 1 - \{\eta - x\} - \{x + \gamma\} \quad (x = \{y + \delta\}).$$
  (The same identity also drops out in three lines directly from CGHMP's eq. [17, (2.1)] at `cghmp.txt` lines 2565–2569 by differencing $T = (n+1)\text{per} + j$ and $T = n\cdot\text{per} + j$.) This immediately explains:
  1. $F_j$ has only **two** genuine discontinuities on $\mathbb{R}/\mathbb{Z}$ (jump $+1$ at $\{-\gamma - \delta\}$ and jump $-1$ at $\{\eta - \delta\}$), which coincide and cancel iff $\gamma + \eta = j\beta \in \mathbb{Z}$ (so $F_j^+ \equiv 0 \iff j\beta \in \mathbb{Z}$);
  2. $\int_0^1 F_j = 1 - \frac{1}{2} - \frac{1}{2} = 0$ directly, without invoking Weyl equidistribution or CLS Lemma 2.1;
  3. $F_j$ is manifestly continuous at $0$ and at $1 - \delta$;
  4. the Galois antisymmetry $F_j^\tau = -F_j$ (checked in `tau_check.py`) follows in two lines since $\bar\gamma = \eta$, $\bar\eta = \gamma$, $\bar\delta \equiv -\delta \pmod 1$, so $\tau(y) = -\bar y$ swaps the two jump points.
- **Errors/gaps in lines 92–96 as written:**
  - **Line 96 (Error):** Claims every point of $X_j$ "differs from a multiple of $a$ by an irrational amount." This is **false for $1 - \delta \in X_j$**, since $1 - \delta = r - a \equiv -a \pmod 1$ differs from $(-1)a$ by an integer (see Issue 1). The conclusion $\{ta\} \notin X_j$ for $t \ge 0$ still holds because $(t+1)a \notin \mathbb{Z}$ for $t \ge 0$.
  - **Line 93:** Continuity at $0$ is explained only by cancellation of $w$ and $\lfloor \eta - y \rfloor$, omitting their simultaneous cancellation inside $\varepsilon$ and the check $0 \notin X_j$ (Issue 4).
  - **Line 95:** "$F_j^+$ takes the same values" fails slightly for flat classes $j\beta \in \mathbb{Z}$, where $F_j(\{\eta - \delta\}) = 1$ while $F_j^+ \equiv 0$ (Issue 5).
- **Mean zero (line 97):** The Weyl equidistribution + Riemann integrability + $d(T) = o(T)$ argument is completely sound.

### Step II: Renormalisation (lines 99–119)
- Applying `PROOF.md` Steps 1–4 to the single common marked set $X = \{0\} \cup \bigcup_{j=1}^{\text{per}-1} X_j \subset \mathbb{K} \cap [0, 1)$ is valid and crucial: it produces **one** primitive substitution matrix $A$, **one** directed multigraph $G$, **one** Perron root $\rho > 1$ and Parry edge measure $\pi(e) = u_c v_d / (\rho\, u\cdot v) > 0$, and **one** common sequence of leftmost-cell return times $H_k = (A^k h^{(0)})_{c^*} = \Theta(\rho^k)$ across all $1 \le j \le \text{per} - 1$.
- I audited `PROOF.md` Lemmas 1–6 in this setting:
  - **Lemma 1:** $\Lambda = \mathbb{Z} + \mathbb{Z}\delta + \sum_{x \in X} \mathbb{Z}x$ is a rank-2 lattice in $\mathbb{K}$, $\delta$ has bounded partial quotients, $|N(\ell_n)| \le C$, and $\ell_n\mathcal{O}(\Lambda) \subset \Lambda$ has index $\asymp |N(\ell_n)|$, yielding finitely many normalised states and eventual periodicity. Sound.
  - **Lemma 2:** Minimality of the induced irrational rotation on $I_{n_0}$ and $\min_c \sum_d (A^k)_{cd} \to \infty$ give $A^k > 0$ for large $k$, so $A$ is primitive. Sound.
  - **Lemma 3:** Using $\beta = (r+2)/\text{per} \in \mathbb{Q}$, excursion sums lie in $\mathbb{Z} - hj\beta \subset (\text{den}\,\beta)^{-1}\mathbb{Z}$, and Slater + Denjoy–Koksma (valid pointwise for bounded-variation mean-zero $F_j^+$) uniformly bound them. Thus the joint tuple $(s_1^{(k)}, \dots, s_{\text{per}-1}^{(k)})$ takes finitely many values and is eventually periodic. Note: one must both advance $n_0$ past the common preperiod and lengthen $L$ to the common period (Issue 6).
  - **Dumont–Thomas & Lemmas 4–6:** Verified for multigraphs $G$. Because $0 \in X$ and $F_j^+$ is right-continuous, $F_j^+$ is constant on every half-open floor of every level-$n_0$ cell. Max-plus eigenvector existence, Perron–Frobenius spectral gap in Lemma 5 ($\sum_{m=1}^k \theta^{\min(m, k-m)} = O(1)$), and slack rigidity in Lemma 6 all hold verbatim.
  - **Eq. (6) (lines 115–118):** Since $0$ lies in the leftmost cell $c^*$ at every level, the Dumont–Thomas path for $N = 0$ repeats the first edge $(c^*, 0): c^* \to c^*$, whose prefix weight is the empty sum $\phi_j = 0$. If $\mu_j = \lambda_\pm^{(j)} =: \lambda$, Lemma 6 yields $\lambda k + O(1) = 0$ for all $k$, forcing $\lambda = 0$, hence every path weight is $O(1)$ and $d(n\cdot\text{per} + j)$ is bounded for all $n \ge 0$. Flat classes ($j\beta \in \mathbb{Z}$, $F_j^+ \equiv 0$) cause no trouble: they simply have $\phi_j \equiv 0$ and $\lambda_-^{(j)} = \mu_j = \lambda_+^{(j)} = 0$.

### Step III: All-$T$ Cesàro Average and Beck's Formula (lines 120–160)
- **Lemma III.1:** Re-derived line by line for integer $X \ge v$:
  1. Sum swap $\sum_{T=0}^X \#\{p : z_p \le T\} = \sum_{p \in P_X}(X + 1 - \lceil z_p \rceil)$ is exact for $X \in \mathbb{Z}_{\ge 0}$.
  2. Splitting by $k = m - n \ge 0$ ($z_p = n\cdot\text{per} + ku$) and $l = n - m \ge 1$ ($z_p = m\cdot\text{per} + lv$) is bijective. Since $u = \text{per}/(1+a)$ is irrational, $z_p \notin \mathbb{Z}$ for $k \ne 0$, giving $X + 1 - \lceil z_p \rceil = X - z_p + \frac{1}{2} + \psi(z_p)$ with $\psi(n\cdot\text{per} + ku) = \psi(ku)$ and $\psi(m\cdot\text{per} + lv) = -\psi(lu)$ (using $\text{per} \in \mathbb{Z}$). On $k = 0$ the discrepancy is $\frac{1}{2}$ per point, totaling $O(X/\text{per}) = O(X)$.
  3. Exact evaluation of $G(Y) = \sum_{n=0}^{\lfloor Y/\text{per} \rfloor}(Y - n\cdot\text{per} + \frac{1}{2})$ confirms $G(Y) = \frac{Y^2}{2\text{per}} + Y(\frac{1}{2\text{per}} + \frac{1}{2}) + (1 - f)(\frac{1}{2} + \frac{\text{per}\cdot f}{2})$ ($f = \{Y/\text{per}\}$): the linear $f$-dependence cancels identically and $b(f)$ is bounded. Euler–Maclaurin on degree-2 polynomials terminates at $f'$, the $+P(X)/2$ ($k \ge 0$) and $-P(X)/2$ ($l \ge 1$) near-endpoint terms cancel, the integrals give $(\frac{1}{u} + \frac{1}{v})\int_0^X P(y)\,dy = \frac{X^3}{6\text{vol}} + \frac{1 + \text{per}}{4\text{vol}}X^2$, matching $\sum_{T=0}^X \frac{T^2 + \text{per}\cdot T}{2\text{vol}}$ through $O(X^2)$ with $O(X)$ remainder, and all derivative/far-endpoint/$b$ terms are $O(X)$.
  4. In the fluctuating part, $w_k = \frac{X - ku}{\text{per}} + \frac{1}{2} - \psi(\frac{X - ku}{\text{per}})$ holds for all real arguments; $\psi\cdot\psi$ cross terms are $O(X)$, $\frac{1}{2}(C_u(M_1) - C_u(M_2)) = O(\log X)$, and writing $X = u M_1 + r_1$ ($r_1 \in [0, u)$) gives
     $$\sum_{k=1}^{M_1} (X - ku)\psi(ku) = X A_u(M_1) - r_1 A_u(M_1) + (r_1 - u) C_u(M_1).$$
     Since $u$ is a quadratic irrational (bounded type), both $C_u(M)$ and $A_u(M)$ are $O(\log M) = O(\log X)$, so the error is indeed $O(\log X) \subset O(X)$ (the bound $A_u(M) = O(\log M)$ should be stated explicitly; Issue 7).
- **Use of Beck's formula (Corollary III.2):**
  - The exact result invoked is **Theorem B of `PROOF.md`** (Beck's mean formula for the Cesàro average of the discrepancy $C_y(N) = \sum_{k=1}^N (\{ky\} - \frac{1}{2})$; cf. J. Beck, *Probabilistic Diophantine Approximation*, Springer 2014, Ch. 2, and B. Borda, arXiv:2104.06716, display before Theorem 3):
    > For $y \in (0, 1)$ irrational with all partial quotients $a_\ell \le K$, and every $M \ge 1$,
    > $$A_y(M) = \frac{1}{12} \sum_{\ell=1}^{k(M)} (-1)^\ell a_\ell + O_K(1), \qquad k(M) = \max\{k : q_k \le M\}.$$
  - **Hypotheses hold:** $y = \{u\} \in (0, 1)$ is a quadratic irrational in $\mathbb{K}$, hence its continued fraction is eventually periodic and has bounded partial quotients $\le K$. Since $C_u = C_{\{u\}}$, Theorem B applies directly.
  - **Audit of `PROOF.md`'s self-contained proof of Theorem B (lines 122–163):** Checked completely. Lemma A (lattice-point reciprocity) and Lemma B (block decomposition + summation by parts) are exact; $\int_0^1 F(\phi)\,d\phi = x\kappa(x)$ with $\kappa(x) = \frac{1}{4} - \frac{x + 1/x}{12}$ was verified symbolically in $\mathbb{Q}(\sqrt{D})$; Koksma's inequality with $N D_N^*(x) = O_K(1 + \log N)$ holds uniformly over all $x$ with partial quotients $\le K$, so the Gauss-map chain step error $|e_i| \le C_K(1 + \log M_{i+1})/M_{i+1}$ sums to $O_K(1)$ via $M_i > 2 M_{i+2}$ (and $M_i \ge K + 2 \implies M_{i+1} \ge 1$); the telescoping $\kappa(1/y_i) = -a_{i+1}/12 + w_i + w_{i+1}$ gives the exact sign $\frac{1}{12}\sum_{\ell=1}^k (-1)^\ell a_\ell$; and $M_i = \theta_{i-1}M + O(1)$ with $\theta_{i-1} = |q_{i-1}y - p_{i-1}| \in (\frac{1}{2q_i}, \frac{1}{q_i})$ forces $|k - k(M)| = O_K(1)$.
  - **Deduction of Corollary III.2:** Since $M_1/M_2 \to a$ and $q_{k+2} \ge 2q_k$, $0 \le k(M_1) - k(M_2) = O(1)$, so $|A_u(M_1) - A_u(M_2)| \le \frac{K}{12}(k(M_1) - k(M_2)) + O_K(1) = O(1)$, yielding $\sum_{T \le X} d(T) = O(X)$. Sound.
- **Lemma III.3:** Summing (5) over $1 \le j \le \text{per}-1$ with the **common** $H_k$ and adding $\sum_{n < H_k} d(n\cdot\text{per}) = H_k$ gives $\sum_{T < \text{per}\cdot H_k} d(T) = H_k (\sum_j \mu_j) k + O(H_k)$ (uniform over the fixed finite set of $\text{per}-1$ classes). Comparing with Corollary III.2 at $X = \text{per}\cdot H_k - 1$ and dividing by $H_k k$ gives $\sum_{j=1}^{\text{per}-1} \mu_j = 0$. Sound.

### Step IV: Classes with $j\beta \notin \mathbb{Z}$ Are Not Coboundaries (lines 162–176)
- **Step 1 (Cantor model):**
  - Line 168 should specify doubling the **full $\mathbb{Z}$-orbits** of $X$ under $R$ so that $\hat{R}$ is a minimal homeomorphism on the compact metric space $\hat{\Omega}$ (Issue 8).
  - **Line 171 (Error — Issue 2):** Claims *"the orbit of $0^+$ realises the walk, since $\hat{F}_j(0^+) = F_j(0)$ ($F_j$ is continuous at $0$) and the later orbit points are not doubled."* Because $0 \in X$ (line 101) and also $1 - \delta \in X_j \subset X$ with $R(1-\delta) = 0$, **every** point $\{ta\} = R^t(0)$ ($t \ge 0$) lies in the $R$-orbit of $X$ and **is** doubled! Nevertheless, the conclusion is still true and even simpler to justify: $\hat{R}^t(0^+) = \{ta\}^+$ for all $t \ge 0$, and the continuous lift $\hat{F}_j$ of the right-continuous function $F_j^+$ satisfies $\hat{F}_j(p^+) = F_j^+(p)$ at every doubled point $p$; since $\{ta\} \notin X_j$ for all $t \ge 0$, $\hat{F}_j(\hat{R}^t(0^+)) = F_j^+(\{ta\}) = F_j(\{ta\})$. (Alternatively, doubling only the $\mathbb{Z}$-orbits of the true two-point discontinuity set $\{\{-\gamma-\delta\}, \{\eta-\delta\}\}$ avoids doubling the orbit of $0$ altogether.)
- **Step 2 (Gottschalk–Hedlund, forward-sum form):** Verified from scratch. For $\Phi(x, s) = (\hat{R}x, s + \hat{F}_j(x))$ on $\hat{\Omega} \times \mathbb{R}$, boundedness of the forward sums along $0^+$ puts the forward orbit closure $Y = \overline{\mathcal{O}^+(0^+, 0)}$ inside compact $\hat{\Omega} \times [-M, M]$ with $\Phi(Y) \subseteq Y$. Any minimal nonempty compact forward-invariant subset $E \subseteq Y$ automatically satisfies $\Phi(E) = E$ (or take a minimal set inside the $\omega$-limit set $\omega(0^+, 0)$); minimality of $\hat{R}$ gives $\pi_1(E) = \hat{\Omega}$; vertical translation invariance $V_t \circ \Phi = \Phi \circ V_t$ implies that if $(x, s_1), (x, s_2) \in E$ with $t = s_2 - s_1 \ne 0$, then $E \cap V_t(E) \ne \emptyset \implies V_t(E) = E \implies V_{kt}(E) = E$ for all $k \in \mathbb{Z}$, contradicting compactness of $E$. Hence $E$ is the graph of a continuous $h: \hat{\Omega} \to [-M, M]$, and $\hat{g} = -h$ satisfies $\hat{F}_j = \hat{g} - \hat{g}\circ\hat{R}$. Sound (and Katok–Hasselblatt Theorem 2.9.4 is an accurate citation).
- **Steps 3–4 (Push down and $L^2$ eigenvalue):** Off the countable $\mathbb{Z}$-invariant set $D$ of doubled points, $\pi: \hat{\Omega} \to \mathbb{R}/\mathbb{Z}$ is a homeomorphism, so $g = \hat{g} \circ \pi^{-1}$ is bounded and Borel measurable on $(\mathbb{R}/\mathbb{Z}) \setminus D$ with $F_j^+ = g - g \circ R$ a.e. Hence $e(g) \in L^2(\mathbb{R}/\mathbb{Z})$ has $|e(g)| = 1$ a.e. (nonzero) and satisfies $e(g) \circ R = e(g) e(j\beta)$ a.e. Expanding in Fourier series forces $e(j\beta) = e(k\delta)$ for some $k \in \mathbb{Z}$, so $j\beta - k\delta \in \mathbb{Z}$. Since $\beta = (r+2)/\text{per} \in \mathbb{Q}$ and $\delta \notin \mathbb{Q}$, this forces $k = 0$ and $j\beta \in \mathbb{Z}$, contradiction. Sound.

### Step V: Proof of Theorem 3 and Edge Cases (lines 178–186)
- **Does $\sum_{j=1}^{\text{per}-1} \mu_j = 0$ really imply one-sided unboundedness (both below and above)?**
  **Yes, with complete rigour:**
  - If not all $\mu_j$ vanish, then $\sum_{j=1}^{\text{per}-1} \mu_j = 0$ forces the existence of both some $j_-$ with $\mu_{j_-} < 0$ (hence $\lambda_-^{(j_-)} \le \mu_{j_-} < 0$) and some $j_+$ with $\mu_{j_+} > 0$ (hence $\lambda_+^{(j_+)} \ge \mu_{j_+} > 0$).
  - If all $\mu_j = 0$, then since $\text{per} \ge 2$ (as $\text{per} = 1 \implies \beta = r + 2 \in \mathbb{Z}$), the class $j = 1 \in \{1, \dots, \text{per}-1\}$ exists and has $1\cdot\beta = \beta \notin \mathbb{Z}$. By (6) and Lemma IV.1, neither $\lambda_-^{(1)} = \mu_1 = 0$ nor $\lambda_+^{(1)} = \mu_1 = 0$ can occur, so $\lambda_-^{(1)} < 0 < \lambda_+^{(1)}$.
- **Logarithmic rates:** Given $j_-$ with $\lambda_-^{(j_-)} < 0$, choosing $k$ with $\text{per}\cdot H_k \le X < \text{per}\cdot H_{k+1}$ gives $\min_{1 \le T \le X} d(T) \le \min_{n < H_k} d(n\cdot\text{per} + j_-) = \lambda_-^{(j_-)} k + O(1) \le (\lambda_-^{(j_-)}/\log\rho)\log X + O(1) \le -c\log X$ for all large $X$ (and symmetrically for $\max$ using $j_+$).
- **Edge cases checked:**
  - $r = 3$: $D = 5$ non-square, $\delta = (\sqrt{5}-1)/2 = [0; \overline{1}]$, $1 \le i \le r-1 = 2$; works without change.
  - $\text{per} = 2$, non-integer $\text{vol} > 0$ (e.g. $\text{per} = 2, \text{vol} = 4/5, r = 3, \beta = 5/2$): allowed by Theorem 3, only class $j = 1$ exists, Lemma III.3 gives $\mu_1 = 0$ directly; works without change.
  - $\beta$ close to an integer (e.g. $\beta = 9/10, 11/10, 6/5$): jump points $\{-\gamma-\delta\}$ and $\{\eta-\delta\}$ for $j = 1$ remain distinct (distance $\{\beta\} > 0$); all steps hold for any fixed $(\text{per}, \text{vol})$.
  - Degenerate (flat) classes with $j\beta \in \mathbb{Z}$ (e.g. even $j$ for $(6,4)$ or $(10,20)$): $F_j^+ \equiv 0$, $\phi_j \equiv 0$, $\lambda_-^{(j)} = \mu_j = \lambda_+^{(j)} = 0$, harmless in Step II–III and bypassed in Step V (Case 1 picks $\mu_j < 0$, Case 2 picks $j = 1$).

---

## 3. Numbered List of Issues

1. **Step I, line 96 (`Orbit of 0`) — False justification for $1 - \delta \in X_j$.**
   - *Problem:* The text states: *"For $t \ge 0$ the point $\{ta\}$ never meets $X_j$, since each point of $X_j$ differs from a multiple of $a$ by an irrational amount."* This is false for $1 - \delta \in X_j$, because $1 - \delta = 1 - \{a\} = r - a \equiv -a \pmod 1$ differs from $(-1)a$ by the integer $r$.
   - *Fix:* Handle $1 - \delta$ separately (for $t \ge 0$, $\{ta\} = 1 - \delta \iff (t+1)a \in \mathbb{Z}$, impossible since $t+1 \ge 1$ and $a \notin \mathbb{Q}$), while every other element of $X_j$ has $a$-coefficient congruent to $-j/\text{per} \notin \mathbb{Z} \pmod 1$ in $\mathbb{Q} + \mathbb{Q}a$ and hence differs from every integer multiple of $a$ by an irrational amount. (Better yet, note $\varepsilon\lfloor a\{\eta - x\}\rfloor \equiv 0$, simplifying $F_j(y) = 1 + \lfloor \eta - x \rfloor + \lfloor x + \gamma \rfloor - j\beta$ so $X_j$ reduces to $\{\{-\gamma - \delta\}, \{\eta - \delta\}\}$, removing $1 - \delta$ entirely.)

2. **Step IV, Lemma IV.1, Step 1, line 171 — False statement about doubled points in the Cantor model.**
   - *Problem:* The text states: *"the orbit of $0^+$ realises the walk, since $\hat{F}_j(0^+) = F_j(0)$ ($F_j$ is continuous at $0$) and the later orbit points are not doubled."* Because $0 \in X$ (line 101) and $1 - \delta \in X_j \subset X$ with $R(1 - \delta) = 0$, every orbit point $R^t(0) = \{ta\}$ ($t \ge 0$) lies in the $R$-orbit of $X$ and **is** doubled in $\hat{\Omega}$.
   - *Fix:* Replace the justification with: $\hat{R}^t(0^+) = \{ta\}^+$ for all $t \ge 0$, and the continuous lift $\hat{F}_j$ of the right-continuous function $F_j^+$ satisfies $\hat{F}_j(p^+) = F_j^+(p)$ for every doubled point $p$; since $\{ta\} \notin X_j$ for all $t \ge 0$ (Step I), $\hat{F}_j(\hat{R}^t(0^+)) = F_j^+(\{ta\}) = F_j(\{ta\})$ for all $t \ge 0$. (Or, if using the simplified two-jump $F_j$, build $\hat{\Omega}$ by doubling only the full $R$-orbits of $\{\{-\gamma-\delta\}, \{\eta-\delta\}\}$, which misses the entire $\mathbb{Z}$-orbit of $0$.)

3. **Setting / Theorem 3 (line 26), Step II (line 103), Step IV (line 176), Step V (line 183) — Unstated consequences $\beta \in \mathbb{Q}$ and $\text{per} \ge 2$.**
   - *Problem:* Theorem 3 assumes only $\text{per} \in \mathbb{N}$ and $\text{vol} > 0$ (not $\text{vol} \in \mathbb{N}$), yet Step II writes $\text{den}\,\beta$, Step IV deduces $k = 0$ from $j\beta - k\delta \in \mathbb{Z}$, and Step V Case 2 takes $j = 1 \in \{1, \dots, \text{per}-1\}$.
   - *Fix:* State immediately after Theorem 3 (or in Notation) that $\text{per}\cdot\beta = \text{per}^2/\text{vol} = r + 2 \in \mathbb{Z}$ implies $\beta = (r+2)/\text{per} \in \mathbb{Q}_{>0}$, and $\beta \notin \mathbb{Z}$ forces $\text{per} \ge 2$.

4. **Setting / Corollary, line 37 — Imprecise phrasing of Pick's theorem scale.**
   - *Problem:* *"What remains is $r \in \mathbb{Z}$ with $\beta \in \mathbb{N}$, where Pick's theorem applies at the same scale."* Pick's theorem for reflexivity is applied to the scaled lattice polygon $\tilde\Omega = \beta\Omega$ (as in CGHMP §6, lines 2545–2557, and `PROOF_rational.md` line 113), not directly at the primitive scale $\Omega$ unless $\beta = 1$.
   - *Fix:* Reword to: *"where $\Omega$ is a lattice polygon at the primitive scale, so $\beta \in \mathbb{N}$ makes $\beta\Omega$ a lattice polygon with area $\text{per}^2/(2\text{vol})$ and $\text{per}^2/\text{vol}$ boundary points, hence reflexive by Pick's theorem."*

5. **Step I, lines 93 and 95 — Incomplete continuity explanation at $0$, and imprecise value claim for flat classes.**
   - *Problem:* (a) Line 93 attributes continuity at $0$ to cancellation of $w$ and $\lfloor \eta - y \rfloor$, without noting that they also cancel inside $\varepsilon$ and that $0 \notin X_j$. (b) Line 95 says $F_j^+$ *"takes the same values"* as $F_j$, which is slightly false when $j\beta \in \mathbb{Z}$ ($F_j(\{\eta-\delta\}) = 1$ while $F_j^+ \equiv 0$).
   - *Fix:* Either adopt the simplification $F_j(y) = 1 + \lfloor \eta - x \rfloor + \lfloor x + \gamma \rfloor - j\beta$ (making continuity at $0$ immediate from $0 \notin \{\{-\gamma-\delta\}, \{\eta-\delta\}\}$), or add the two missing checks in line 93; and change *"takes the same values"* in line 95 to *"takes values in $\mathbb{Z} - j\beta$"*.

6. **Step II, line 103 — Advancing $n_0$ past the preperiod.**
   - *Problem:* Line 103 says *"So they are eventually periodic. Lengthen the period to a common one for all $j$."* Eventual periodicity of the joint tuple $(s_1^{(k)}, \dots, s_{\text{per}-1}^{(k)})$ requires advancing $n_0$ past the common preperiod as well as lengthening $L$ to a common period (as in `PROOF.md` Lemma 3).
   - *Fix:* Change to *"Advance $n_0$ past the common preperiod and lengthen $L$ to a common period for all $j$, so $A s_j = s_j$ for every $j$."*

7. **Step III, Lemma III.1 (lines 122, 146–148) — Integer $X$ and explicit $A_u(M) = O(\log M)$ error.**
   - *Problem:* Step 1 uses $X + 1 - \lceil z_p \rceil$ (valid for $X \in \mathbb{Z}_{\ge 0}$, and $M_2 \ge 1$ needs $X \ge v$). In Step 4, replacing $(u M_1) A_u(M_1)$ by $X A_u(M_1) + O(\log X)$ uses $|A_u(M)| = O(\log M)$ without mentioning it.
   - *Fix:* Specify $X \in \mathbb{N}$ (large, so $M_2 \ge 1$) in Lemma III.1, and note in Step 4 that $|C_u(M)|, |A_u(M)| = O(\log M)$ since $u$ is of bounded type.

8. **Step IV, Lemma IV.1, Step 1 (line 168) and Step V (lines 180–185) — Minor wording clarifications.**
   - *Problem:* (a) Line 168 says *"double each point of the $R$-orbits of $X$"*; full $\mathbb{Z}$-orbits are needed for $\hat{R}$ to be a homeomorphism. (b) In Step V, splitting into *"1. Some $\mu_j < 0$"* and *"2. All $\mu_j = 0$"* leaves implicit that if some $\mu_j > 0$ then $\sum_j \mu_j = 0$ forces some other $\mu_{j'} < 0$ (and symmetrically for the upper bound in Case 1). (c) Theorem 3 (line 28) should clarify $T \in \mathbb{N}$ (or $1 \le T \le X$, $T \in \mathbb{Z}$) in the display, and align $\mathbb{N}$ usage across the file.
   - *Fix:* Specify *"full $\mathbb{Z}$-orbits"* in line 168; write Case 1 of Step V as *"Not all $\mu_j = 0$: since $\sum_j \mu_j = 0$, some $\mu_{j_-} < 0$ and some $\mu_{j_+} > 0$"*; clarify $T \in \mathbb{Z}_{\ge 1}$ in Theorem 3.

9. **Setting / Corollary (line 39) and Scripts (`intcase.py`) — Minor metadata/code issues.**
   - *Problem:* (a) Line 39 lists only `PROOF.md` as an unpublished AI-refereed dependency of the Corollary, omitting `PROOF_rational.md` §1 (Lemma E, needed for non-monotone domains not covered by Wormleighton). (b) `files/intcase.py` line 4 docstring cites `(PROOF.md, Theorem 3, Lemma I.2)` instead of `PROOF_integer.md`. (c) `intcase.py` and `int_table.py` import `mean_drift`, which is absent from `files/`, and build separate graphs per $j$ rather than the common graph $G$ of Step II.
   - *Fix:* Mention `PROOF_rational.md` §1 (Lemma E) in line 39; fix the docstring in `intcase.py`.

---

## 4. Computational Verification

All scripts were run in Python 3 with exact `Fraction` / `QD` ($\mathbb{Q}(\sqrt{D})$) arithmetic or exact `int64`/integer-square-root arithmetic, adapting `PYTHONPATH=files`.

### 4.1. Repository scripts audited and run
- **`exact_d.py`:** Audited lines 12–53 (exact `floor_ksqrt` with `isqrt`-style assertions and exact parity logic for $\lceil ku \rceil, \lceil lv \rceil$). Ran against `naive_E` for $T \le 400$ on all 11 pairs in `__main__` (`(6,4), (10,20), (12,16), (9,9), (32,64), (33,99), (35,49), (36,48), (13,13), (40,80), (44,121)`): **0 mismatches** on every pair.
- **`tau_check.py`:** Ran verbatim (`PYTHONPATH=files python3 files/tau_check.py`). Confirmed `tau=-F` on every non-flat class and `flat` on every $j\beta \in \mathbb{Z}$ class for `(6,4), (10,20), (12,16), (12,18), (12,24), (15,25)`.
- **`lemma31.py`:** Ran up to $X = 2 \times 10^6$ on all 9 pairs. Confirmed:
  - $A_u(\lfloor X/u \rfloor)$ and $A_u(\lfloor X/v \rfloor)$ drift logarithmically (e.g. `(32,64)`: $-3.321 \to -5.780$ and $-2.696 \to -5.115$), while their difference stays $O(1)$ (`pred/X` in $[-0.050, -0.012]$) and $R(X)/X$ converges to a constant (`+1.4323` for `(32,64)`, `+2.1810` for `(35,49)`, `+0.9167` for `(6,4)`).
  - Reflexive controls `(9,9)` and `(13,13)` ($\beta = 1$) stay bounded (`d(T) in [+0.444, +1.111]` and `[+0.462, +1.615]`) with constant $j=1$ walk.
- **`intcase.py` and `int_table.py`:** Audited both scripts; note both import `mean_drift` (not included in `files/`). Verified the Pick-admissible enumeration in `int_table.py` for $\text{per} \le 44$: **70 pairs** and **1510 non-flat classes** (matching `PROOF_integer.md` lines 194–195). Using `renorm.py` + `certify.py` directly, certified **all 23 Pick-admissible pairs with $\text{per} \le 24$**: 274 non-flat classes (all certified with exact $\lambda_- = -\lambda_+ < 0$ and exactly 2 jumps) and 119 flat classes (all with 0 jumps, exactly when $j\beta \in \mathbb{Z}$), in 9.3 s.

### 4.2. Independent checks written and run
1. **Exact verification of Lemma I.2 and the simplified 2-jump formula $F_j(y) = 1 + \lfloor \eta - x \rfloor + \lfloor x + \gamma \rfloor - j\beta$:**
   Checked exact equality $\varepsilon\lfloor a\{\eta-x\}\rfloor = 0$, exact equality of original and simplified $F_j$, $\int_0^1 F_j = 0$, exact 2-jump structure ($\{-\gamma-\delta\}$ with $+1$, $\{\eta-\delta\}$ with $-1$) iff $j\beta \notin \mathbb{Z}$, and exact agreement with brute-force `brute_d` for $n \le 6$ across all $j$, on 12 parameter sets including **non-integer $\text{vol}$**, **$r = 3$**, **$\text{per} = 2$**, and **$\beta$ near an integer**:
   - `(2, 4/5)` ($r=3, \beta=5/2$): $j=1$ certified $\lambda_\pm = \pm 1/2$, $\rho \approx 17.944$, rate $\pm 0.1732$.
   - `(3, 9/5)` ($r=3, \beta=5/3$): $j=1, 2$ certified $\lambda_\pm = \pm 2/3$, $\rho \approx 46.979$, rate $\pm 0.1732$.
   - `(2, 4/7)` ($r=5, \beta=7/2$): $j=1$ certified $\lambda_\pm = \pm 1$, $\rho \approx 109.991$, rate $\pm 0.2127$.
   - `(5, 25/6)` ($r=4, \beta=6/5$): $j=1..4$ certified, rates $\pm 0.1519, \pm 0.2025$.
   - `(10, 100/11)` ($r=9, \beta=11/10$): all $j=1..9$ certified, rates $\pm 0.1221$ to $\pm 0.3052$.
   - `(10, 100/9)` ($r=7, \beta=9/10$): all $j=1..9$ certified, rates $\pm 0.2494$ to $\pm 0.2702$.
   - `(6,4), (10,20), (12,16), (12,24), (20,25), (35,49)`: all tested classes certified with $\lambda_- = -\lambda_+ < 0$.
2. **Independent common-graph $G$ (Step II) + exact Parry drift $\mu_j$:**
   Implemented right Rauzy induction on the **joint** marked set $X = \{0\} \cup \bigcup_{j \ge 1} X_j$, verified primitivity of $A$, joint periodicity of excursion sums, exact rational $\lambda_\pm^{(j)}$, and computed $\mu_j = \sum_e \pi(e)\phi_j(e)$ directly from exact prefix-weight sums and Perron eigenvectors of $A$:
   - `(2, 4/5)`: $n_0=4, L=6, P=1, 4$ cells, $\rho=17.9443$, $\max|\mu_j| = 1.7\times 10^{-18}$, rates $\pm 0.1732$.
   - `(3, 9/5)`: $n_0=6, L=2, P=4, 6$ cells, $\rho=46.9787$, $\max|\mu_j| = 3.0\times 10^{-17}$, rates $\pm 0.1732$.
   - `(6, 4)`: $n_0=12, L=18, P=2, 10$ cells, $\rho=103682.0$, $\max|\mu_j| = 2.4\times 10^{-17}$, $\sum \mu_j = +1.8\times 10^{-17}$, non-flat rates $\pm 0.2598$.
   - `(10, 20)`: $n_0=8, L=6, P=2, 16$ cells, $\rho=321.9969$, $\max|\mu_j| = 1.7\times 10^{-16}$, non-flat rates $\pm 0.1732$.
   - `(12, 24)`: $n_0=9, L=3, P=4, 19$ cells, $\rho=193.9948$, $\max|\mu_j| = 2.3\times 10^{-16}$, non-flat rates $\pm 0.1898$.
3. **Exact verification of Lemma B's integral and Beck's formula (`PROOF.md` Theorem B) on $y = \{u\}$:**
   - Exact piecewise-polynomial integration in $\mathbb{Q}(\sqrt{D})$ confirmed $\int_0^1 F(\phi)\,d\phi = x(\frac{1}{4} - \frac{x + 1/x}{12})$ with zero error for four quadratic irrationals in $\mathbb{Q}(\sqrt{5}), \mathbb{Q}(\sqrt{45}), \mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3})$.
   - Exact continued fractions of $\{u\}$ vs $A_u(M)$ up to $M \sim 3\times 10^5$–$6.5\times 10^5$ for `(6,4), (10,20), (12,16), (32,64), (35,49)`: e.g. for `(32,64)`, $\text{cf}(\{u\}) = [0; 6, 1, \overline{26, 1, 5, 1}]$, $A_u(233255) = -5.196$ vs $\frac{1}{12}\sum_{\ell=1}^9 (-1)^\ell a_\ell = -5.333$ (diff $+0.137$); for `(12,16)`, $\text{cf}(\{u\}) = [0; 1, 1, \overline{8, 2}]$, $A_u(327256) = -2.119$ vs $-2.000$ (diff $-0.119$).
4. **Independent brute-force exact $d(T)$ checks:**
   - Up to $X = 10^7$ via exact integer-square-root counting:
     - `(6, 4)`: $\min = -3.8750$, $\max = +5.1250$ (exact match with line 211); empirical $[10^5, 10^7]$ slopes $-0.326, +0.217$ vs certified $\pm 0.2598$.
     - `(10, 20)`: $\min = -2.2750$, $\max = +3.2250$; empirical $[10^5, 10^7]$ slopes $-0.174, +0.152$ vs certified $\pm 0.1732$.
     - `(35, 49)`: $\min = -8.5918$, $\max = +12.1224$ (exact match with line 211); empirical $[10^5, 10^7]$ slopes $-0.669, +0.727$ vs certified $\pm 0.5861$.
   - Independent `isqrt` exact $d(T)$ for the non-integer-$\text{vol}$ edge case `(2, 4/5)` up to $X = 2 \times 10^5$ (cross-checked against direct `QD` lattice-point enumeration for $T \le 200$ with 0 mismatches): $d(2n) = 1$ identically, $\min = -1.8750$, $\max = +2.6250$ (consistent with certified $\pm 0.1732 \log X \approx \pm 2.114$), and $\frac{1}{X}\sum_{T \le X} d(T) \in [0.652, 0.810]$.

---

## 5. Comparison with `files/opus-integer.md`

After completing the independent review above, I compared with `files/opus-integer.md`:
- Both reports agree on the overall correctness of Theorem 3 and its proof strategy, and on the absence of fatal gaps.
- The revisions applied after `opus-integer.md` resolved its Issues 1–8 (switching to $F_j^+$, excluding $j=0$, proving $\lambda = 0$ via $N=0$, adding Lemma E via `PROOF_rational.md`, citing Katok–Hasselblatt Theorem 2.9.4), **but** left or introduced the two factual errors identified here as Issues 1 and 2 (line 96's claim about $1-\delta \in X_j$ and line 171's false claim that later orbit points are not doubled) and the imprecise Pick phrasing (Issue 4).
- Our review additionally identified the exact simplification $\varepsilon\lfloor a\{\eta-x\}\rfloor \equiv 0$, verified the unstated $\beta \in \mathbb{Q}$ and $\text{per} \ge 2$ prerequisites for general $\text{vol} > 0$, audited `PROOF.md`'s proof of Beck's formula (Theorem B) and Lemmas 1–6 in detail, and directly tested both the common-graph construction of Step II and non-integer-$\text{vol}$ edge cases. (Note also a tiny typo in `opus-integer.md` line 11: $d(n\cdot\text{per})$ is identically $1$, not $0$.)
