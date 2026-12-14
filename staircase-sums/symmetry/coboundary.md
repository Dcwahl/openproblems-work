# The Coboundary Identity (H), Primitivity, and Characteristic-Polynomial Symmetry

*Part of the proof of PROOF.md, Step 7. Written by Gemini (gemini-4-neon-xhigh) as the fourth revision of a Claude agent's first proof (2026-12-14). Refereed by Gemini twice (`../review/gemini-symmetry-1.md`, `-2.md`) and by Claude Opus (`../review/opus-symmetry.md`). Not checked by a person. File names: framework.md = report 1; selfsimilarity.md = the proof of (A3); bridge.md = the identification with PROOF.md. Step 7 uses only: Proposition 0, Lemma 1 with Corollary 1.1, Lemma 2, Lemmas A and B, Theorem 1 Steps 1-2, Theorem 2 Step 1, and Theorem 3. By (J4), only the horizontal parts of Lemmas A and B need checking.*

Complete and rigorous revision of Report 3 addressing Referee 2's New Issues 1–5 (together with all prior Referee Issues 1–9). Lemma numbers 2.x, 3.x, 4.x, and 5.x refer to `framework.md`. Every proved statement is labeled **PROVED**; open problems and unproved extensions are labeled **CONJECTURE** or **GAP**.

---

## Summary

- **Standing setup and hypotheses.** Let $K = \mathbb{Q}(\sqrt{D})$ be a real quadratic field (no squarefreeness of $D$ and no maximality of $\mathcal{O}$ is used; $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\delta$ may be a non-maximal order, e.g. $r = 17/5$) with Galois conjugation $z \mapsto \bar{z}$ and $\tau(z) := -\bar{z}$. Fix $\delta \in (0, 1) \cap K$, set $\mathcal{O} := \mathbb{Z} + \mathbb{Z}\delta$, and let $F : \mathbb{R}/\mathbb{Z} \to \mathbb{R}$ be the right-continuous step function
  $$F(u) = \sum_{i \in I} w_i \, h_{x_i}(u), \qquad h_x(u) := \mathbf{1}[\{u\} \ge x] - (1 - x),$$
  determined by a finite jump set $\{(x_i, w_i)\}_{i \in I}$.
  - **(A1)** $m_0 := \delta + \bar{\delta} \in \mathbb{Z}$ and $H_0 := -\bar{\delta} > 1$. (Together with $\delta \in (0,1) \cap K$, this automatically implies $\delta \notin \mathbb{Q}$ and $K = \mathbb{Q}(\delta)$.)
  - **(A2)** $\{(x_i, w_i)\}_{i \in I}$ is the **reduced** finite jump set of $F$: the points $x_i \in (0, 1) \cap K$ are pairwise distinct, the weights $w_i \in \mathbb{R} \setminus \{0\}$ are nonzero, $\bar{x}_i \notin \mathbb{Z}$ for all $i \in I$, and $\{(x_i, w_i)\}_{i \in I}$ is invariant under the involution $(x, w) \mapsto (\{\tau x\}, -w)$. (The empty case $I = \emptyset$, $F \equiv 0$, is permitted.)
  - **(A3)** Self-similarity with $n_0 = 0$: there exists $\varepsilon \in (0, 1)$ such that the first-return map $R_{[0,\varepsilon)}$ of the rotation $R_\delta(u) = \{u + \delta\}$ to $[0, \varepsilon)$ satisfies $R_{[0,\varepsilon)}(\varepsilon y) = \varepsilon R_\delta(y)$ for all $y \in [0, 1)$, and the renormalized excursion sum $(\mathcal{R}F)(y) := \sum_{k=0}^{h(\varepsilon y) - 1} F(R_\delta^k(\varepsilon y))$ equals $F(y)$ for all $y \in [0, 1)$, with $N(\varepsilon) := \varepsilon\bar{\varepsilon} = +1$. (Proposition 0 below proves that $\varepsilon \in \mathcal{O}$, $\varepsilon\delta \in \mathcal{O}$, $N(\varepsilon) = +1$, and $\varepsilon\mathcal{O} = \mathcal{O}$ actually follow from $R_{[0,\varepsilon)}(\varepsilon y) = \varepsilon R_\delta(y)$ alone, correcting the erroneous implication in `framework.md`, line 54.)
  - *Sign convention.* Replacing $F$ by $-F$ (equivalently $w_i \mapsto -w_i$) preserves `(A1)–(A3)` and `(A5)`, negates $\varphi, W, U, h, g, C, \mu$ (leaving `(H)` and all jump-chain identities invariant), and replaces $A(y)$ by $A(1/y)$ (leaving $A(1)$ unchanged); hence a sign convention $F$ vs. $-F$ does not affect any statement in this report.
- **Lemma 1 & Corollary 1.1 (PROVED).** Under `(A1)–(A3)`, condition `(A5)` ($0 < \bar{x}_i < H(x_i)$ for all $i \in I$) holds, the marked points $m_i = \Psi(x_i) \bmod \Gamma$ are pairwise distinct and distinct from $0$, $D_*\mu = \mu$, and for every level-0 cell $I_c$ and $0 \le m < r_c$ the image $R_\delta^m(\varepsilon I_c)$ lies inside a single cell $I_{d_m}$ (bridging the purely analytic `(A3)` to Report 1 Lemma 2.3).
- **Theorem 1 (PROVED).** Under `(A1)–(A3)`, the coboundary identity
  $$\text{(H)} \qquad W(P) + W(\hat{\tau} f P) = g(P) - g(fP)$$
  holds a.e. on $\mathbb{T}$ with Report 1's explicit potential $g$, and holds identically on every open component of the refined Markov partition $\mathcal{C} \vee f^{-1}\mathcal{C}$ used in Report 1 Theorem 4.3. An abstract cohomological version without Lemma B is also proved.
- **Theorem 2 (PROVED).** Under `(A1)–(A3)`, `(A4)` (primitivity of $A(1)$) follows from strong mixing of the hyperbolic toral automorphism $D$. Hence Report 1 Theorem 4.3 and Corollary 4.5 apply unconditionally under `(A1)–(A3)`: $\rho(A(y)) = \rho(A(1/y))$ for all $y > 0$, the pressure $P(s) = \log\rho(A(e^s))$ is even and real-analytic on $\mathbb{R}$, $\mu = P'(0) = 0$, and $\lambda_- = -\lambda_+$.
- **Theorem 3 (PROVED).** Under `(A1)–(A3)`,
  $$\det\big(xI - A(y)\big) = \det\big(xI - A(1/y)\big) \qquad \text{for all } x \in \mathbb{C},\ y > 0,$$
  and $\mathrm{tr}(A(1)^n) = |N(1 - \varepsilon^n)| + 2 + k_n$ for all $n \ge 1$. This removes Report 1's `ker L` gap by a periodic-orbit trace argument with a complete boundary analysis at $B = \{0\} \cup \{m_i\}$.
- **Logical architecture.** Theorem 3 uses Proposition 0, Lemma 1 (with Corollary 1.1), Lemma 2, Lemma A, Theorem 1 Steps 1–2 (via Lemma B, or abstract Step 3), and the $n$-step strip induction of Theorem 2 Step 1, and does **not** use primitivity (Theorem 2 Step 2), Report 1 Lemma 4.2, or Report 1 Theorem 4.3. Thus $\rho(A(y)) = \rho(A(1/y))$, evenness of $P(s)$, and $\lambda_- = -\lambda_+$ (via Report 1 Lemma 5.1) follow directly from Theorem 3; primitivity (Theorem 2 Step 2) is needed specifically for simplicity of the Perron root $\rho(A(e^s))$ (hence analyticity of $P(s)$ at $s = 0$ and $\mu = P'(0) = 0$ in Corollary 4.5) and for Lemma 4.4 in Theorem 4.3.
- **Coverage.**
  - For the $a + 1/a = r$ family with $r = p/q > 2$, $p, q \in \mathbb{Z}_{\ge 1}$, $\gcd(p, q) = 1$, and $p^2 - 4q^2$ non-square (so $a \notin \mathbb{Q}$), `(A1)`, `(A2)`, and `(A5)` hold unconditionally (with $I = \emptyset$, $F \equiv 0$ in the trivial integer case $q = 1$). Thus Theorems 1–3 hold for every such $r$ satisfying `(A3)`.
  - *Remark (unconditional status on the $a + 1/a = r$ family).* Hypothesis `(A3)` has now been proved separately for every non-integer $r = p/q > 2$ ($\gcd(p, q) = 1$) with $p^2 - 4q^2$ non-square (in `selfsimilarity.md`, Corollary 4.2), with scale $\varepsilon_0$ equal to the fundamental totally positive unit $< 1$ of the order $\mathbb{Z} + \mathbb{Z}\delta$ (and holds trivially for integer $r = p \ge 3$, where $I = \emptyset$, $F \equiv 0$, and $\varepsilon_0 = 1/a$). With that, the conclusions of Theorems 1–3—including `(H)`, primitivity, $\det(xI - A(y)) = \det(xI - A(1/y))$, evenness and real-analyticity of $P(s)$, $\mu = P'(0) = 0$, and $\lambda_- = -\lambda_+$—become **unconditional** on that entire family.
  - For general Galois pairs ($\alpha \in K \setminus \mathbb{Q}$, $\alpha > \bar{\alpha}$, $\alpha + \bar{\alpha} = p/q$ with $\gcd(p, q) = 1$, $\delta = \{q\alpha\}$, jump set $\{(\{-k\alpha\}, +1), (\{k\bar{\alpha}\}, -1)\}_{k=1}^{q-1}$), `(A2)` holds unconditionally, and `(A1)` reduces to $H_0 = \lfloor q\alpha \rfloor - q\bar{\alpha} > 1$; Lemma 1 Step 5 characterizes `(A5)` explicitly.
  - `(A3)` was verified exactly in all 124 cases tested in Report 1.
  - **CONJECTURE / GAP:** `(A3)` for general Galois pairs (beyond the $a + 1/a = r$ family) is not proved; $n_0 > 0$ and non-Galois $\tau$-duality are not treated (see [Gaps](#gaps)).

---

## Setting

### 1. Torus, fundamental domain, dynamics, and notation

- **Field and lattice.** Let $K = \mathbb{Q}(\sqrt{D})$ with $D > 1$ (not necessarily squarefree), $\delta \in (0, 1) \cap K$, and $\mathcal{O} := \mathbb{Z} + \mathbb{Z}\delta$. Under `(A1)`, $H_0 = -\bar{\delta} > 1 > 0 > -\delta$, so $\bar{\delta} < -1 < 0 < \delta < 1$. In particular $\delta \neq \bar{\delta}$, so $\delta \notin \mathbb{Q}$ and $K = \mathbb{Q}(\delta)$. Set
  $$M := -m_0 = -(\delta + \bar{\delta}) \in \mathbb{Z}, \qquad H_1 := H_0 + 1, \qquad A := 1 - \delta \in (0, 1).$$
  Then $H_0 = -\bar{\delta} = M + \delta > 1$ forces $M \ge 1$, $\lfloor H_0 \rfloor = M$, $\lceil H_0 \rceil = M + 1$, $H_1 = M + 1 + \delta > 2$, $\lceil H_1 \rceil = M + 2$, and $\lceil H_j \rceil - H_j = 1 - \delta = A$ for $j \in \{0, 1\}$. Also $\bar{A} = 1 - \bar{\delta} = H_1 \notin \mathbb{Z}$.
- **Minkowski embedding and torus.** Define $\Psi : K \to \mathbb{R}^2$ by $\Psi(z) = (z, \bar{z})$, $\Gamma := \Psi(\mathcal{O}) = \mathbb{Z}(1, 1) + \mathbb{Z}(\delta, \bar{\delta})$, and $\mathbb{T} := \mathbb{R}^2 / \Gamma$ with canonical projection $\pi_\Gamma : \mathbb{R}^2 \to \mathbb{T}$ and normalized Lebesgue (Haar) measure $\lambda$. The covolume of $\Gamma$ is $\mathrm{Area}(\mathbb{R}^2 / \Gamma) = \delta - \bar{\delta} = H_0 + \delta > 1$.
- **First-return roof and fundamental domain.** Define the roof function $H : [0, 1) \to \{H_0, H_1\}$ by $H(u) := H_0$ on $[0, A)$ and $H(u) := H_1$ on $[A, 1)$ (equivalently $H(u) = \lfloor u + \delta \rfloor - \bar{\delta}$). On $V := [0, 1) \times \mathbb{R}$, set $T(u, v) := (R_\delta(u), v - H(u))$, where $R_\delta(u) = u + \delta - \lfloor u + \delta \rfloor$. By Report 1 Lemma 2.1,
  $$\Omega := [0, A) \times [0, H_0) \cup [A, 1) \times [0, H_1)$$
  is a fundamental domain for $\Gamma$, with $\mathrm{Area}(\Omega) = A H_0 + \delta H_1 = H_0 + \delta = \mathrm{Area}(\mathbb{R}^2/\Gamma)$.
- **Linear maps on $\mathbb{T}$ and $\Omega$.** Set $D := \mathrm{diag}(\varepsilon, 1/\varepsilon)$ and $\rho(u, v) := (-v, -u)$. On $\Omega$, $f(P)$ is the unique point of $(DP + \Gamma) \cap \Omega$ (so $f(P) = T^j DP$ with $j \ge 0$), $W(P) := \sum_{r=0}^{j-1} F(u(T^r DP))$, $\hat{\tau}(u, v) := (\lceil v \rceil - v, \lceil v \rceil - u) = \rho(u, v) + \Psi(\lceil v \rceil)$, and $\sigma := \hat{\tau} f$. By Report 1 Lemma 2.4, $\hat{\tau}\Omega = \Omega$ mod null sets, $\rho D \rho = D^{-1}$ (equivalently $D \rho D = \rho$), and $\hat{\tau} f \hat{\tau} = f^{-1}$ a.e. on $\Omega$.
- **Cells and partitions.** Let $S := \{x_i : i \in I\} \subset (0, 1) \cap K$ be the jump locus of $F$. The level-0 cells $I_c$ are the open subintervals of $(0, 1)$ between consecutive points of $\{0, A, 1\} \cup S$. Set $R_c := I_c \times [0, H_c)$ (where $H_c \in \{H_0, H_1\}$ is constant on $I_c$), $\mathcal{P} := \{R_c\}$, and $\mathcal{C} := \mathcal{P} \vee \hat{\tau}\mathcal{P}$ (Report 1 Lemma 4.1).
- **Pairing notation from `(A2)`.** Under `(A2)`, each $i \in I$ has a partner $i' \in I$ with
  $$y_i := x_{i'} = \{\tau x_i\} = \{-\bar{x}_i\} \in (0, 1) \cap K, \qquad w_{i'} = -w_i.$$
  Define $n_i := \lceil \bar{x}_i \rceil \in \mathbb{Z}$. Since $\bar{x}_i \notin \mathbb{Z}$, we have $n_i - 1 < \bar{x}_i < n_i$, so
  $$y_i = n_i - \bar{x}_i, \qquad \bar{x}_{i'} = \bar{y}_i = n_i - x_i \in (n_i - 1, n_i).$$
  Consequently $\bar{x}_{i'} \notin \mathbb{Z}$, $n_{i'} = \lceil \bar{x}_{i'} \rceil = n_i$, and $\{\tau y_i\} = \{x_i - n_i\} = x_i$. Thus $i \mapsto i'$ is an involution on $I$. Moreover it is **fixed-point-free**: if $i' = i$, then $w_i = w_{i'} = -w_i$ forces $w_i = 0$, contradicting `(A2)`. In particular:
  1. $\sum_{i \in I} w_i = 0$ (terms cancel in pairs $\{i, i'\}$).
  2. $F(0^+) = F(0) = -\sum_{i \in I} w_i (1 - x_i) = \sum_{i \in I} w_i x_i = \sum_{i \in I} w_i (1 - (1 - x_i)) = F(1^-)$; call this common value $c := F(0^+) = F(1^-)$. Thus $F$ has **zero jump** at $0 \in \mathbb{R}/\mathbb{Z}$, and its exact jump locus in $\mathbb{R}/\mathbb{Z}$ is $S$ with $\Delta F(x_i) := F(x_i^+) - F(x_i^-) = w_i \neq 0$.
- **Transversal, cocycle functions, and marked measure.** Let $\mathcal{T}_h := [0, 1) \times \{0\}$ (oriented rightward, $[(0,0) \to (1,0)]$), so $D\mathcal{T}_h = [0, \varepsilon) \times \{0\}$. Define on $\Omega$ (and via $\Gamma$-periodicity on $\mathbb{T}$):
  $$\varphi(u, v) := F(u), \qquad \mathrm{Up}(w) := \sum_{j=1}^{J(w) - 1} F(R_\delta^j w), \qquad U(u, v) := \mathrm{Up}(u),$$
  where $J(w) := \min\{j \ge 1 : R_\delta^j w \in [0, \varepsilon)\}$ (empty sum $= 0$ when $J(w) = 1$), and
  $$h(u, v) := \sum_{i \in I} w_i \big(\mathbf{1}[u \ge x_i] - \mathbf{1}[\{-v\} \ge x_i]\big) \mathbf{1}[v \le \bar{x}_i],$$
  $$g(u, v) := \sum_{i \in I} w_i \big(\mathbf{1}[u \ge x_i] - \mathbf{1}[\{-v\} \ge x_i]\big) \mathbf{1}[v > \bar{x}_i].$$
  Set $m_i := \pi_\Gamma(\Psi(x_i)) \in \mathbb{T}$, $B := \{0\} \cup \{m_i : i \in I\}$, and $\mu := \sum_{i \in I} w_i \delta_{m_i}$. Since $\rho(\Psi(x_i)) = (-\bar{x}_i, -x_i) = (x_{i'} - n_i, \bar{x}_{i'} - n_i) = \Psi(x_{i'}) - \Psi(n_i) \equiv \Psi(x_{i'}) \pmod{\Gamma}$, we have $\rho(m_i) = m_{i'}$ and hence $\rho_*\mu = \sum_i w_i \delta_{m_{i'}} = -\sum_i w_{i'} \delta_{m_{i'}} = -\mu$.
- **Condition `(A5)`:** $0 < \bar{x}_i < H(x_i)$ for every $i \in I$.

---

### 2. Consequence of `(A1)` and `(A3)`: $\varepsilon\mathcal{O} = \mathcal{O}$, $N(\varepsilon) = +1$, and $b < 0$

*Remark on `framework.md`, line 54 (Issue 9.1).* Report 1 states "$\varepsilon \in \mathcal{O}$ with $N(\varepsilon) = +1$, so $\varepsilon\mathcal{O} = \mathcal{O}$." That implication is false when $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\delta$ is not a ring (i.e., when $\delta\bar{\delta} \notin \mathbb{Z}$): e.g., $\delta = \frac{\sqrt{15}}{2} - 1 \in (0, 1)$ satisfies `(A1)` ($m_0 = -2$, $H_0 = 1 + \frac{\sqrt{15}}{2} > 1$), and $\varepsilon = 4 - \sqrt{15} = 2 - 2\delta \in (0, 1) \cap \mathcal{O}$ has $N(\varepsilon) = +1$, yet $\varepsilon\delta = 6\delta - \frac{11}{2} \notin \mathcal{O}$. Below we deduce $\varepsilon\mathcal{O} = \mathcal{O}$ (along with $N(\varepsilon) = +1$, $D\Gamma = \Gamma$, and $b < 0$) directly from the return-map condition in `(A3)`.

**Proposition 0 (PROVED).** *Assume `(A1)` and the dynamical self-similarity condition of `(A3)`: $R_{[0,\varepsilon)}(\varepsilon y) = \varepsilon R_\delta(y)$ for all $y \in [0, 1)$ with $\varepsilon \in (0, 1)$. Let $h(u) := \min\{n \ge 1 : R_\delta^n(u) \in [0, \varepsilon)\}$ for $u \in [0, \varepsilon)$. Then:*
1. *$h(\varepsilon y)$ takes a constant value $h_0 \ge 1$ on $[0, A)$ and a constant value $h_1 \ge 1$ on $[A, 1)$, with integers $l_0, l_1 \in \mathbb{Z}$ such that $\varepsilon\delta = -l_0 + h_0\delta \in \mathcal{O}$ and $\varepsilon = a + b\delta \in \mathcal{O}$, where $a := l_1 - l_0$ and $b := h_0 - h_1$.*
2. *Multiplication by $\varepsilon$ maps $\mathcal{O}$ onto $\mathcal{O}$ ($\varepsilon\mathcal{O} = \mathcal{O}$), with matrix $M_\varepsilon = \begin{pmatrix} a & -l_0 \\ b & h_0 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z})$ in the $\mathbb{Z}$-basis $\{1, \delta\}$.*
3. *$N(\varepsilon) = \varepsilon\bar{\varepsilon} = +1$ (so $\bar{\varepsilon} = 1/\varepsilon$, hence $D\Gamma = \Gamma$), $b < 0$ (so $h_1 = h_0 + |b| > h_0$), and $R_\delta^{|b|}(\varepsilon) = 0$.*

*Proof.*
1. For any $y \in [0, A)$, $R_\delta(y) = y + \delta$, so $R_\delta^{h(\varepsilon y)}(\varepsilon y) = \varepsilon(y + \delta)$, giving $h(\varepsilon y)\delta - \varepsilon\delta \in \mathbb{Z}$. Since $\delta \notin \mathbb{Q}$, the congruence $n\delta \equiv \varepsilon\delta \pmod{\mathbb{Z}}$ has at most one integer solution $n$. Thus $h(\varepsilon y) \equiv h_0$ is constant on $[0, A)$, and $l_0 := h_0\delta - \varepsilon\delta \in \mathbb{Z}$, giving $\varepsilon\delta = -l_0 + h_0\delta \in \mathcal{O}$. Similarly, for $y \in [A, 1)$, $R_\delta(y) = y + \delta - 1$, so $h(\varepsilon y)\delta - (\varepsilon\delta - \varepsilon) \in \mathbb{Z}$ forces $h(\varepsilon y) \equiv h_1$ to be constant on $[A, 1)$, with $l_1 := h_1\delta - (\varepsilon\delta - \varepsilon) \in \mathbb{Z}$, i.e., $\varepsilon\delta - \varepsilon = -l_1 + h_1\delta \in \mathcal{O}$. Subtracting gives $\varepsilon = (l_1 - l_0) + (h_0 - h_1)\delta = a + b\delta \in \mathcal{O}$.
2. Because $R_\delta$ is an irrational rotation, it is minimal on $[0, 1)$, so every $x \in [0, 1)$ visits $[0, \varepsilon)$ under backward iterates $R_\delta^{-k}(x)$ ($k \ge 0$). Taking the least such $k \ge 0$ gives a **unique** representation $x = R_\delta^k(u)$ with $u \in [0, \varepsilon)$ and $0 \le k < h(u)$ (if $x = R_\delta^{k'}(u')$ with $0 \le k' < k$, then $R_\delta^{k-k'}(u) = u' \in [0, \varepsilon)$ with $0 < k - k' < h(u)$, contradicting minimality of $h(u)$). Thus the Kakutani tower
   $$[0, 1) = \bigsqcup_{k=0}^{h_0 - 1} R_\delta^k\big([0, \varepsilon A)\big) \;\sqcup\; \bigsqcup_{k=0}^{h_1 - 1} R_\delta^k\big([\varepsilon A, \varepsilon)\big)$$
   is an exact disjoint partition of $[0, 1)$. Taking Lebesgue measure yields
   $$1 = h_0 \cdot \varepsilon(1 - \delta) + h_1 \cdot \varepsilon\delta = \varepsilon\big(h_0 - (h_0 - h_1)\delta\big) = \varepsilon(h_0 - b\delta).$$
   Substituting $\varepsilon = a + b\delta$ and $\varepsilon\delta = -l_0 + h_0\delta$ directly into $\varepsilon(h_0 - b\delta) = 1$ gives
   $$1 = h_0(a + b\delta) - b(-l_0 + h_0\delta) = a h_0 + b l_0 = \det\begin{pmatrix} a & -l_0 \\ b & h_0 \end{pmatrix} = \det(M_\varepsilon).$$
   Since $\varepsilon \cdot 1 = a + b\delta \in \mathcal{O}$ and $\varepsilon \cdot \delta = -l_0 + h_0\delta \in \mathcal{O}$, multiplication by $\varepsilon$ has matrix $M_\varepsilon \in \mathrm{SL}_2(\mathbb{Z})$ in the basis $\{1, \delta\}$, hence $\varepsilon\mathcal{O} = \mathcal{O}$.
3. Because $\{1, \delta\}$ is a $\mathbb{Q}$-basis of $K$, $N(\varepsilon) = \det(M_\varepsilon) = +1$, so $\bar{\varepsilon} = 1/\varepsilon > 1 > \varepsilon$. Thus $D\Psi(z) = (\varepsilon z, \varepsilon^{-1}\bar{z}) = \Psi(\varepsilon z)$ for all $z \in K$, and combining with (2) gives $D\Gamma = \Psi(\varepsilon\mathcal{O}) = \Psi(\mathcal{O}) = \Gamma$. Consequently $b(\delta - \bar{\delta}) = \varepsilon - \bar{\varepsilon} < 0$; since $\delta - \bar{\delta} = \delta + H_0 > 0$, we obtain $b < 0$ (so $h_1 = h_0 - b = h_0 + |b| > h_0$). Finally, $\varepsilon = a - |b|\delta$ gives $\varepsilon + |b|\delta = a \in \mathbb{Z}$, i.e., $R_\delta^{|b|}(\varepsilon) = 0$. $\square$

*Note on right-continuity in `(A3)`.* Both $F$ and $\mathcal{R}F$ are right-continuous step functions on $[0, 1)$ (since $h(\varepsilon y)$ is right-continuous at $y = A$ and $F, R_\delta$ are right-continuous). Hence $\mathcal{R}F = F$ everywhere on $[0, 1)$ is equivalent to $\mathcal{R}F = F$ a.e. on $[0, 1)$.

---

### 3. Rectilinear jump-chain formalism and the Leaf Fact

**Vertical and horizontal leaves.** No vertical or horizontal line in $\mathbb{R}^2$ closes up modulo $\Gamma$: if $(0, t) \in \Gamma = \Psi(\mathcal{O})$, then $(0, t) = (\gamma, \bar{\gamma})$ for some $\gamma \in \mathcal{O}$, forcing $\gamma = 0$ and hence $t = \bar{0} = 0$; symmetrically, $(s, 0) \in \Gamma \implies s = 0$. Thus every vertical leaf $L_u := \pi_\Gamma(\{u\} \times \mathbb{R})$ and every horizontal leaf $H_v := \pi_\Gamma(\mathbb{R} \times \{v\})$ is injectively parametrized by $\mathbb{R}$.

**Leaf Fact (PROVED).** *Each vertical leaf and each horizontal leaf in $\mathbb{T}$ contains at most one point of $\pi_\Gamma(\Psi(K))$.*

*Proof.* Suppose $z_1, z_2 \in K$ have $\pi_\Gamma(\Psi(z_1)), \pi_\Gamma(\Psi(z_2))$ on the same vertical leaf. Then $\Psi(z_1) - \Psi(z_2) = (0, t) + \Psi(\gamma)$ for some $t \in \mathbb{R}$ and $\gamma \in \mathcal{O} \subset K$. Comparing first coordinates gives $z_1 - z_2 = \gamma$; applying Galois conjugation gives $\bar{z}_1 - \bar{z}_2 = \bar{\gamma}$; comparing second coordinates then yields $t = (\bar{z}_1 - \bar{z}_2) - \bar{\gamma} = 0$. Hence $\Psi(z_1) - \Psi(z_2) = \Psi(\gamma) \in \Gamma$, so $\pi_\Gamma(\Psi(z_1)) = \pi_\Gamma(\Psi(z_2))$. The proof for horizontal leaves is identical (comparing second coordinates first and conjugating back). $\square$

**Rectilinear 1-chains and step functions.**
- Let $\mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ be the real vector space generated by oriented compact horizontal and vertical segments $\pi_{\Gamma*}[\tilde{p} \to \tilde{q}]$ in $\mathbb{T}$ (projections of compact axis-parallel segments $[\tilde{p} \to \tilde{q}]$ in $\mathbb{R}^2$, each embedded by injectivity of horizontal/vertical leaves; keeping the $\mathbb{R}^2$ lift explicit avoids ambiguity since two distinct points in $\mathbb{T}$ can lie on both a common horizontal leaf and a common vertical leaf, e.g., $0$ and $\pi_\Gamma(1, 0) = \pi_\Gamma(0, -1)$), modulo $\Gamma$-translation $\pi_{\Gamma*}[(\tilde{p} + \gamma) \to (\tilde{q} + \gamma)] = \pi_{\Gamma*}[\tilde{p} \to \tilde{q}]$ ($\gamma \in \Gamma$), orientation reversal $\pi_{\Gamma*}[\tilde{q} \to \tilde{p}] = -\pi_{\Gamma*}[\tilde{p} \to \tilde{q}]$, subdivision $\pi_{\Gamma*}[\tilde{p} \to \tilde{r}] = \pi_{\Gamma*}[\tilde{p} \to \tilde{q}] + \pi_{\Gamma*}[\tilde{q} \to \tilde{r}]$ (for $\tilde{q} \in [\tilde{p} \to \tilde{r}]$), and $\pi_{\Gamma*}[\tilde{p} \to \tilde{p}] = 0$. (Below we also write $[\tilde{p} \to \tilde{q}] \pmod{\Gamma}$ as shorthand for $\pi_{\Gamma*}[\tilde{p} \to \tilde{q}]$.) Every $\eta \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ decomposes uniquely into horizontal and vertical parts $\eta = \eta_h + \eta_v$, has a well-defined support $\mathrm{supp}(\eta)$ (a finite union of compact horizontal/vertical segments), and has boundary $\partial\eta \in \mathcal{C}_0(\mathbb{T})$ defined linearly by $\partial(\pi_{\Gamma*}[\tilde{p} \to \tilde{q}]) = \delta_{\pi_\Gamma(\tilde{q})} - \delta_{\pi_\Gamma(\tilde{p})}$. A chain with $\partial\eta = 0$ is a **rectilinear 1-cycle**, whose homology class $[\eta] \in H_1(\mathbb{T}; \mathbb{R}) \cong \mathbb{R}^2$ is identified with its holonomy vector $\mathrm{hol}(\eta) := \int_\eta (du, dv) = \sum_k c_k (\tilde{q}_k - \tilde{p}_k) \in \mathbb{R}^2$ for $\eta = \sum_k c_k \pi_{\Gamma*}[\tilde{p}_k \to \tilde{q}_k]$; thus $[\eta] = 0$ in $H_1(\mathbb{T}; \mathbb{R})$ iff $\mathrm{hol}(\eta) = 0$.
- Let $\mathcal{S}(\mathbb{T})$ be the vector space of real-valued functions $X$ on $\mathbb{T}$ (taken modulo equality off a finite union of compact horizontal/vertical segments, equivalently modulo Lebesgue null sets) that are locally constant outside a finite union $E$ of compact horizontal and vertical segments. Splitting $\Omega$ into the two embedded open rectangles $R_1 = (0, A) \times (0, H_0)$ and $R_2 = (A, 1) \times (0, H_1)$ and extending all segments of $E \cap R_j$ across $R_j$ cuts $\Omega$ (off a finite union of segments) into finitely many embedded open axis-parallel rectangles $G_\alpha$ on which $X$ is constant; hence $\mathcal{S}(\mathbb{T})$ is spanned by indicator functions $\mathbf{1}_R$ of embedded open axis-parallel rectangles $R = \pi_\Gamma((u_1, u_2) \times (v_1, v_2))$.
- **Jump chain $J : \mathcal{S}(\mathbb{T}) \to \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$.** For an embedded open rectangle $R = \pi_\Gamma((u_1, u_2) \times (v_1, v_2))$, define $J(\mathbf{1}_R) := \partial [R]_{\mathrm{std}}$ (the positively / counterclockwise oriented boundary of $R$, projected to $\mathbb{T}$):
  $$J(\mathbf{1}_R) := \pi_{\Gamma*}\big([(u_1,v_1)\to(u_2,v_1)] + [(u_2,v_1)\to(u_2,v_2)] + [(u_2,v_2)\to(u_1,v_2)] + [(u_1,v_2)\to(u_1,v_1)]\big).$$
  Subdividing $R$ along a horizontal or vertical line introduces an interior edge with opposite orientations on the two sub-rectangles, which cancels; hence $J$ extends uniquely by linearity to $\mathcal{S}(\mathbb{T})$. On any oriented segment $e$ (away from vertices), the coefficient of $e$ in $J(X)$ is $X(\text{left}) - X(\text{right})$:
  - on a **rightward** horizontal segment: $X(u, v^+) - X(u, v^-)$;
  - on a **downward** vertical segment: $X(u^+, v) - X(u^-, v)$.

**Proposition 1 (Jump-chain calculus, PROVED).** *For $X \in \mathcal{S}(\mathbb{T})$ and $\eta \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$:*
- **(J1) Crossing formula.** *If $\gamma : [0, 1] \to \mathbb{T}$ is a piecewise-axis-parallel path whose endpoints avoid the finite rectilinear discontinuity locus $E$ of $X$ and which crosses $E$ transversely away from vertices of $E$, then $X(\gamma(1)) - X(\gamma(0)) = \langle J(X), \gamma \rangle$, where each crossing of an oriented segment $e$ counts $+1$ from right to left ($\det(\dot{e}, \dot{\gamma}) > 0$) and $-1$ from left to right. In particular, $J(X) = 0 \iff X$ is constant in $\mathcal{S}(\mathbb{T})$.*
- **(J2) Cycle property and its converse.** *For every $X \in \mathcal{S}(\mathbb{T})$, $J(X)$ is a null-homologous rectilinear 1-cycle ($\partial J(X) = 0$ and $[J(X)] = 0$ in $H_1(\mathbb{T}; \mathbb{R})$). Conversely, if $Z \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ satisfies $\partial Z = 0$ and $[Z] = 0$ in $H_1(\mathbb{T}; \mathbb{R})$, then there exists $S \in \mathcal{S}(\mathbb{T})$, unique up to an additive constant, such that $J(S) = Z$.*
- **(J3) Pullback rule.** *If $\varphi : \mathbb{T} \to \mathbb{T}$ is induced by $M \in \mathrm{GL}_2(\mathbb{R})$ with $M\Gamma = \Gamma$ preserving the set of coordinate axes (e.g., $D$ with $\det D = +1$, or $\rho$ with $\det \rho = -1$), then*
  $$J(X \circ \varphi) = \operatorname{sgn}(\det M)\, \varphi^{-1}_* J(X).$$
- **(J4) Vertical-arc rigidity.** *If $Y \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ is purely vertical ($Y_h = 0$) and $\partial Y = 0$, then $Y = 0$.*

*Proof.*
- **(J1):** At a single transverse crossing of an oriented segment $e$ with coefficient $c_e = X(\text{left}) - X(\text{right})$, passing from right to left changes $X$ by $+c_e$ and from left to right by $-c_e$; summing along $\gamma$ gives the identity. If $J(X) = 0$, any two points $p, q \in \mathbb{T} \setminus E$ can be joined by a piecewise-axis-parallel path avoiding the finite set of vertices of $E$, giving $X(q) - X(p) = 0$.
- **(J2), forward:** By linearity it suffices to check $X = \mathbf{1}_R$, for which $\partial(\partial [R]_{\mathrm{std}}) = 0$ and $\mathrm{hol}(\partial[R]_{\mathrm{std}}) = 0$.
- **(J2), converse:** Subdivide $\mathrm{supp}(Z)$ at all endpoints and intersections so $Z$ is a real 1-cycle on a finite directed rectilinear graph $G \subset \mathbb{T}$. By induction on the number of edges in $\mathrm{supp}(Z)$, $Z = \sum_{k=1}^m r_k L_k$ where $r_k \in \mathbb{R}$ and each $L_k$ is a simple closed rectilinear loop in $G$ (if $Z \neq 0$, walking from an edge $e_1 \in \mathrm{supp}(Z)$ without immediate backtracking is always possible at each vertex since $\partial Z = 0$, hence closes into a simple loop $L \subset \mathrm{supp}(Z)$; subtracting $c(e_0) L$ removes $e_0$ from $\mathrm{supp}(Z)$). Fix two closed rectilinear loops based at $0 \in \mathbb{T}$ realizing the lattice basis $v_1 = (1, 1)$ and $v_2 = (\delta, \bar{\delta})$ of $\Gamma$:
  $$\beta_1 := \pi_{\Gamma*}\big([(0,0)\to(1,0)] + [(1,0)\to(1,1)]\big), \qquad \beta_2 := \pi_{\Gamma*}\big([(0,0)\to(\delta,0)] + [(\delta,0)\to(\delta,\bar{\delta})]\big).$$
  For each $k$, write $\mathrm{hol}(L_k) = a_k v_1 + b_k v_2 \in \Gamma$ ($a_k, b_k \in \mathbb{Z}$), pick a basepoint $q_k \in L_k$, and join $0$ to $q_k$ by a rectilinear path $\sigma_k$. The concatenated loop $\alpha_k := \sigma_k * L_k * \sigma_k^{-1} * \beta_1^{-a_k} * \beta_2^{-b_k}$ has holonomy $0$, so it lifts to a closed rectilinear loop $\tilde{\alpha}_k$ in $\mathbb{R}^2$, while as 1-chains $\alpha_k = L_k - a_k \beta_1 - b_k \beta_2$.
  Extend the lines of $\tilde{\alpha}_k$ to a finite rectilinear grid in $\mathbb{R}^2$ refined so that every bounded open grid rectangle $Q$ embeds injectively into $\mathbb{T}$. Let $w_k(Q) \in \mathbb{Z}$ be the winding number of $\tilde{\alpha}_k$ about any point of $Q$; then $w_k(Q) = 0$ outside a bounding box and $w_k(\text{left}) - w_k(\text{right})$ equals the multiplicity of $\tilde{\alpha}_k$ on every grid edge. Thus $\tilde{\alpha}_k = \sum_Q w_k(Q)\,\partial[Q]_{\mathrm{std}}$, and pushing forward to $\mathbb{T}$ gives $\alpha_k = \pi_{\Gamma*}(\tilde{\alpha}_k) = J(f_k)$ for $f_k := \sum_Q w_k(Q)\,\mathbf{1}_{\pi_\Gamma(Q)} \in \mathcal{S}(\mathbb{T})$.
  Hence $Z = \sum_{k=1}^m r_k J(f_k) + (\sum_k r_k a_k)\beta_1 + (\sum_k r_k b_k)\beta_2$. Taking $\mathrm{hol}(\cdot)$ yields $0 = (\sum_k r_k a_k) v_1 + (\sum_k r_k b_k) v_2$; linear independence of $v_1, v_2$ forces $\sum_k r_k a_k = \sum_k r_k b_k = 0$, so $Z = J(S)$ with $S := \sum_{k=1}^m r_k f_k \in \mathcal{S}(\mathbb{T})$. Uniqueness up to an additive constant follows from `(J1)`.
- **(J3):** By linearity and subdivision, it suffices to check $X = \mathbf{1}_R$ for a small embedded open rectangle $R$ such that $\varphi^{-1}(R)$ is also embedded. Then $\mathbf{1}_R \circ \varphi = \mathbf{1}_{\varphi^{-1}(R)}$, and the affine map $\varphi^{-1}$ pushes $\partial[R]_{\mathrm{std}}$ forward to $\operatorname{sgn}(\det M^{-1})\,\partial[\varphi^{-1}(R)]_{\mathrm{std}} = \operatorname{sgn}(\det M)\,J(\mathbf{1}_{\varphi^{-1}(R)})$.
- **(J4):** Since $Y$ is a finite vertical chain and each vertical leaf $L_j$ is injectively parametrized by $\mathbb{R}$, $Y$ decomposes canonically across finitely many pairwise disjoint vertical leaves as $Y = \sum_{j=1}^m Y_j$. Because $\mathrm{supp}(\partial Y_j) \subset L_j$ and the leaves are disjoint, $\partial Y = 0 \implies \partial Y_j = 0$ for each $j$. Writing $Y_j = \sum_{s=1}^r a_s [t_{s-1} \to t_s]$ on $L_j \cong \mathbb{R}$ ($t_0 < \dots < t_r$), we get $0 = \partial Y_j = -a_1 \delta_{t_0} + \sum_{s=1}^{r-1}(a_s - a_{s+1})\delta_{t_s} + a_r \delta_{t_r}$, forcing $a_1 = a_2 = \dots = a_r = 0$, so $Y_j = 0$ and $Y = 0$. $\square$

**Fundamental 1-chain $C$ and cycle $Z_1$.** Define $C \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ by
$$C := F \cdot [\mathcal{T}_h] + \sum_{i \in I} w_i [\Psi(x_i) \to (x_i, 0)] + c \cdot [(0, -1) \to (0, 0)] \pmod{\Gamma},$$
where $F \cdot [\mathcal{T}_h]$ carries coefficient $F(u)$ on each constancy subinterval of $\mathcal{T}_h = [(0,0) \to (1,0)]$, and $[\Psi(x_i) \to (x_i, 0)]$ is the straight vertical segment from $(x_i, \bar{x}_i)$ to $(x_i, 0)$ projected to $\mathbb{T}$. Let $Z_1 := C + \rho_* C$.
- Computing $\partial C$: in $\mathbb{R}^2$, $\partial(F \cdot [\mathcal{T}_h]) = F(1^-)\delta_{(1,0)} - F(0^+)\delta_{(0,0)} - \sum_{i \in I} w_i \delta_{(x_i, 0)} = c\,\delta_{(1,0)} - c\,\delta_{(0,0)} - \sum_{i \in I} w_i \delta_{(x_i, 0)}$. Since $(1, 0) - (0, -1) = (1, 1) = \Psi(1) \in \Gamma$, projecting to $\mathbb{T}$ gives
  $$\partial C = \Big(c\,\delta_{(0,-1)} - c\,\delta_{(0,0)} - \sum_{i \in I} w_i \delta_{(x_i,0)}\Big) + \Big(\sum_{i \in I} w_i \delta_{(x_i,0)} - \sum_{i \in I} w_i \delta_{m_i}\Big) + \big(c\,\delta_{(0,0)} - c\,\delta_{(0,-1)}\big) = -\mu.$$
- Hence $\partial Z_1 = \partial C + \rho_*(\partial C) = -\mu - \rho_*\mu = -\mu + \mu = 0$, so $Z_1$ is a rectilinear 1-cycle.

---

## Lemma 1 (PROVED). `(A1) + (A2) + (A3)` $\implies$ `(A5)`, distinct $m_i$, and $D_*\mu = \mu$

**Statement.** *Assume `(A1)`, `(A2)` (with reduced jump set $S = \{x_i : i \in I\}$), and `(A3)`. Then:*
1. *(A5) holds: $0 < \bar{x}_i < H(x_i)$ for every $i \in I$.*
2. *The marked points $m_i = \pi_\Gamma(\Psi(x_i))$ ($i \in I$) are pairwise distinct, distinct from $0$, and lie in $\pi_\Gamma(\mathrm{int}(\Omega))$.*
3. *$D$ permutes $\{m_i : i \in I\}$ preserving weights, so $D_*\mu = \mu$.*
4. *(Galois pairs and the $a + 1/a = r$ family.) For any Galois pair with $\alpha \in K \setminus \mathbb{Q}$, $\alpha > \bar{\alpha}$, $\alpha + \bar{\alpha} = p/q$ ($p \in \mathbb{Z}$, $q \in \mathbb{Z}_{\ge 1}$, $\gcd(p, q) = 1$), $\delta = \{q\alpha\}$, jump set $\{(\{-k\alpha\}, +1), (\{k\bar{\alpha}\}, -1)\}_{k=1}^{q-1}$, and `(A1)` ($H_0 = \lfloor q\alpha \rfloor - q\bar{\alpha} > 1$): hypothesis `(A2)` holds unconditionally, and `(A5)` holds if and only if $(l\bar{\alpha}, l\alpha) \cap \mathbb{Z} \neq \emptyset$ for every $l \in \{1, \dots, q - 1\}$. In particular, for the family $a + 1/a = r = p/q > 2$ with $\gcd(p, q) = 1$ and $p^2 - 4q^2$ non-square ($\alpha = a > 1$, $\bar{\alpha} = 1/a$), `(A1)`, `(A2)`, and `(A5)` hold unconditionally.*

*Proof.* If $I = \emptyset$, assertions (1)–(3) hold vacuously; assume $I \neq \emptyset$.

**Step 1: $S \subset (0, 1) \setminus \mathcal{O}$ and vanishing of the origin-leaf jump.**
For every $x = r + s\delta \in \mathcal{O}$ ($r, s \in \mathbb{Z}$), `(A1)` gives $\bar{\delta} = m_0 - \delta$, so
$$\tau(x) = -\bar{x} = -r - s(m_0 - \delta) = x - (2r + s m_0) \equiv x \pmod{\mathbb{Z}},$$
hence $\{\tau x\} = \{x\}$. If some $x_i \in S$ lay in $\mathcal{O}$, then $x_{i'} = \{\tau x_i\} = x_i$, forcing $i' = i$ (distinctness of $x_j$ in `(A2)`), contradicting that $i \mapsto i'$ has no fixed points. Therefore **$S \subset (0, 1) \setminus \mathcal{O}$**; in particular $0 \notin S$ and $A = 1 - \delta \notin S$.

*(Remark on the origin's leaf.)* At $y = A$, as $y$ crosses $A$ from $A^-$ to $A^+$, $h(\varepsilon y)$ jumps from $h_0$ to $h_1 = h_0 + |b|$ (Proposition 0), and $R_\delta^{h_0}(\varepsilon A) = \varepsilon(A + \delta) = \varepsilon$. Since every $R_\delta^k(\varepsilon A) \in \mathcal{O}$ avoids $S$, $F$ is continuous along the orbit of $\varepsilon A$, so
$$(\mathcal{R}F)(A^+) - (\mathcal{R}F)(A^-) = \sum_{m=0}^{|b|-1} F(R_\delta^m(\varepsilon)) =: S_0.$$
Because $\mathcal{R}F = F$ by `(A3)` and $A \notin S$, this forces $S_0 = 0$. Likewise, since $R_\delta^{|b|}(\varepsilon) = 0$ (Proposition 0), $(\mathcal{R}F)(0^+) - (\mathcal{R}F)(1^-) = -S_0 = 0$.

**Step 2: The Kakutani bijection $\Phi$ and weight preservation on $S$.**
By the proof of Proposition 0(2), every $x \in [0, 1)$ has a unique representation $x = R_\delta^k(\varepsilon y)$ with $y \in [0, 1)$ and $0 \le k < h(\varepsilon y)$. Since $\delta \in \mathcal{O}$, $1 \in \mathcal{O}$, and $\varepsilon\mathcal{O} = \mathcal{O}$, we have $x \equiv \varepsilon y + k\delta \pmod{\mathbb{Z}}$, so $x \in \mathcal{O} \iff \varepsilon y \in \mathcal{O} \iff y \in \mathcal{O}$ (note $0 \in \mathcal{O}$). Hence $x \mapsto y =: \Phi(x)$ is a well-defined map $\Phi : (0, 1) \setminus \mathcal{O} \to (0, 1) \setminus \mathcal{O}$, with associated tower height $k(x) \in \{0, 1, \dots, h(\varepsilon \Phi(x)) - 1\}$.

Fix any $y_0 \in (0, 1) \setminus \{A\}$. In a neighborhood of $y_0$, the return time $h(\varepsilon y) \equiv h(\varepsilon y_0)$ is constant. For each $0 \le k < h(\varepsilon y_0)$, as $y$ increases across $y_0$, the point $R_\delta^k(\varepsilon y)$ increases strictly across $x^{(k)} := R_\delta^k(\varepsilon y_0)$ in $\mathbb{R}/\mathbb{Z}$ (with speed $\varepsilon > 0$). Because $F$ has zero jump at $0 \in \mathbb{R}/\mathbb{Z}$ (Setting §1), the jump of $y \mapsto F(R_\delta^k(\varepsilon y))$ at $y_0$ is $\Delta F(x^{(k)})$ even if $x^{(k)} = 0$. Since $R_\delta$ is an irrational rotation, the points $\{x^{(k)} : 0 \le k < h(\varepsilon y_0)\}$ are pairwise distinct; for $y_0 \notin \mathcal{O}$ they form precisely $\Phi^{-1}(y_0)$ (while for $y_0 \in \mathcal{O}$ they all lie in $\mathcal{O}$, missing $S$). Summing over $k$ yields
$$\Delta(\mathcal{R}F)(y_0) = \sum_{k=0}^{h(\varepsilon y_0) - 1} \Delta F\big(R_\delta^k(\varepsilon y_0)\big) = \sum_{\substack{x \in S \\ \Phi(x) = y_0}} \Delta F(x) \qquad \forall y_0 \in (0, 1) \setminus \{A\}.$$
By `(A3)`, $\mathcal{R}F = F$, so for every $y \in S$ (which avoids $A$ by Step 1),
$$\sum_{\substack{x \in S \\ \Phi(x) = y}} \Delta F(x) = \Delta F(y) \neq 0.$$
Hence the sum is nonempty: every $y \in S$ lies in $\Phi(S)$, i.e., $S \subset \Phi(S)$. Because $S$ is **finite**, it follows that $\Phi(S) = S$ and **$\Phi|_S : S \to S$ is a bijection**. Consequently, for each $y \in S$ there is a unique $x \in S$ with $\Phi(x) = y$, and the sum reduces to a single term:
$$\Delta F(\Phi(x)) = \Delta F(x) \qquad \text{for all } x \in S.$$

**Step 3: Conjugation inequalities and proof of `(A5)`.**
Take $x \in S$, let $y := \Phi(x) \in S$ and $k := k(x) \in \{0, \dots, h(\varepsilon y) - 1\}$, and set $u_r := R_\delta^r(\varepsilon y)$ for $0 \le r \le h(\varepsilon y)$ (so $u_0 = \varepsilon y$ and $u_k = x$). At each step $r$, $u_{r+1} - u_r = \delta - \nu_r$ where $\nu_r := \lfloor u_r + \delta \rfloor = \mathbf{1}[u_r \ge A]$, and Galois conjugation gives $\bar{\delta} - \nu_r = -H_0 - \mathbf{1}[u_r \ge A] = -H(u_r)$.
1. Summing from $r = 0$ to $k - 1$ gives $x - \varepsilon y = \sum_{r=0}^{k-1} (\delta - \nu_r)$. Applying Galois conjugation (with $\bar{\varepsilon} = 1/\varepsilon$ from Proposition 0) yields
   $$\bar{x} - \frac{\bar{y}}{\varepsilon} = -\sum_{r=0}^{k-1} H(u_r) =: -e(x) \le 0,$$
   so $\bar{y} = \varepsilon(\bar{x} + e(x)) \ge \varepsilon\bar{x}$.
2. Summing from $r = 0$ to $h(\varepsilon y) - 1$ and using $u_{h(\varepsilon y)} = R_{[0,\varepsilon)}(\varepsilon y) = \varepsilon R_\delta(y) = \varepsilon(y + \delta - \nu(y))$ (where $\nu(y) = \lfloor y + \delta \rfloor$) gives
   $$\varepsilon\big(\delta - \nu(y)\big) = u_{h(\varepsilon y)} - u_0 = \sum_{r=0}^{h(\varepsilon y) - 1} (\delta - \nu_r).$$
   Applying Galois conjugation gives (cf. Report 1 Lemma 2.3(a))
   $$\sum_{r=0}^{h(\varepsilon y) - 1} H(u_r) = \frac{H(y)}{\varepsilon}.$$
   Since $0 \le k \le h(\varepsilon y) - 1$, $u_k = x$, and $H \ge H_0 > 0$, we obtain
   $$e(x) + H(x) = \sum_{r=0}^{k} H(u_r) \le \sum_{r=0}^{h(\varepsilon y) - 1} H(u_r) = \frac{H(y)}{\varepsilon}.$$
   Substituting $e(x) = \bar{y}/\varepsilon - \bar{x}$ and multiplying by $\varepsilon > 0$ yields
   $$\bar{y} - H(y) \le \varepsilon\big(\bar{x} - H(x)\big).$$

Now fix any $x_i \in S$. Because $\Phi|_S$ is a bijection of the finite set $S$, $x_i$ lies on a $\Phi$-cycle of some length $n \ge 1$ ($\Phi^n(x_i) = x_i$). Iterating $\overline{\Phi(z)} \ge \varepsilon\bar{z}$ around the cycle gives $\bar{x}_i \ge \varepsilon^n \bar{x}_i$; since $0 < \varepsilon^n < 1$, this yields $\bar{x}_i \ge 0$, and strict inequality **$\bar{x}_i > 0$** follows from $\bar{x}_i \notin \mathbb{Z}$ in `(A2)`. Iterating $\overline{\Phi(z)} - H(\Phi(z)) \le \varepsilon(\bar{z} - H(z))$ around the cycle gives $\bar{x}_i - H(x_i) \le \varepsilon^n(\bar{x}_i - H(x_i))$, whence $\bar{x}_i \le H(x_i)$. Equality $\bar{x}_i = H(x_i)$ is impossible: if $x_i < A$, then $\bar{x}_i = H_0 = -\bar{\delta}$ implies $x_i = -\delta < 0$, contradicting $x_i \in (0, 1)$; if $x_i > A$, then $\bar{x}_i = H_1 = \bar{A}$ implies $x_i = A \in \mathcal{O}$, contradicting $x_i \notin \mathcal{O}$ (and $x_i \neq A$ by Step 1). Hence **$0 < \bar{x}_i < H(x_i)$** for every $i \in I$, proving `(A5)`.

**Step 4: Distinctness of $m_i$ and $D_*\mu = \mu$.**
By Step 1 ($x_i \in (0, 1) \setminus \{A\}$) and Step 3 ($0 < \bar{x}_i < H(x_i)$), every $\Psi(x_i) = (x_i, \bar{x}_i)$ lies in $\mathrm{int}(\Omega) \subset \Omega$ and is nonzero. Because $\Omega$ is a fundamental domain for $\Gamma$ and the $x_i$ are pairwise distinct, the projections $m_i = \pi_\Gamma(\Psi(x_i))$ are pairwise distinct and all distinct from $0$.

For each $i \in I$, let $j \in I$ be the index with $x_j = \Phi(x_i)$. From Step 3, $x_i = \varepsilon x_j + k\delta - l$ with $k, l \in \mathbb{Z}$, so $\Psi(x_i) = D\Psi(x_j) + \Psi(k\delta - l) \equiv D\Psi(x_j) \pmod{\Gamma}$, i.e., $D m_j = m_i$. By Step 2, $w_j = \Delta F(x_j) = \Delta F(x_i) = w_i$. Since $i \mapsto j$ is a bijection of $I$, $D$ permutes $\{m_i : i \in I\}$ preserving weights, so $D_*\mu = \sum_{j \in I} w_j \delta_{D m_j} = \sum_{i \in I} w_i \delta_{m_i} = \mu$.

**Step 5: Direct check for Galois pairs and the $a + 1/a = r$ family.**
Let $\alpha \in K \setminus \mathbb{Q}$ with $\alpha > \bar{\alpha}$ and $\alpha + \bar{\alpha} = p/q$ ($p \in \mathbb{Z}$, $q \in \mathbb{Z}_{\ge 1}$, $\gcd(p, q) = 1$). Set $\delta := \{q\alpha\} = q\alpha - \lfloor q\alpha \rfloor \in (0, 1) \cap K$. Then $\bar{\delta} = q\bar{\alpha} - \lfloor q\alpha \rfloor$, so $m_0 = \delta + \bar{\delta} = p - 2\lfloor q\alpha \rfloor \in \mathbb{Z}$, $H_0 = \lfloor q\alpha \rfloor - q\bar{\alpha}$, and $A = 1 - \{q\alpha\} = \{-q\alpha\} = \{q\bar{\alpha}\}$ (since $q\alpha + q\bar{\alpha} = p \in \mathbb{Z}$ and $q\alpha \notin \mathbb{Z}$).

If $q = 1$, the jump set is empty ($F \equiv 0$) and `(A2)`, `(A5)` hold trivially. Assume $q \ge 2$ and consider $x_k := \{-k\alpha\} = \lceil k\alpha \rceil - k\alpha$ (weight $+1$) and $y_k := \{k\bar{\alpha}\} = k\bar{\alpha} - \lfloor k\bar{\alpha} \rfloor$ (weight $-1$) for $k = 1, \dots, q - 1$.
- **Verification of `(A2)`:** Since $\alpha, \bar{\alpha} \notin \mathbb{Q}$, $x_k, y_k \in (0, 1) \cap K$ and $\bar{x}_k = \lceil k\alpha \rceil - k\bar{\alpha} \notin \mathbb{Z}$, $\bar{y}_k = k\alpha - \lfloor k\bar{\alpha} \rfloor \notin \mathbb{Z}$. Direct calculation gives $\{\tau x_k\} = \{k\bar{\alpha} - \lceil k\alpha \rceil\} = y_k$ and $\{\tau y_k\} = \{\lfloor k\bar{\alpha} \rfloor - k\alpha\} = x_k$. For distinctness: $x_k = x_j$ or $y_k = y_j$ ($1 \le k < j \le q-1$) is impossible since $\alpha, \bar{\alpha} \notin \mathbb{Q}$; and $x_k = y_j$ would give $k\alpha + j\bar{\alpha} = (k - j)\alpha + jp/q \in \mathbb{Z}$, which (since $\alpha \notin \mathbb{Q}$) forces $k = j$ and $q \mid jp$, impossible for $1 \le j \le q - 1$ because $\gcd(p, q) = 1$. Thus the $2(q - 1)$ jump points are pairwise distinct, so `(A2)` holds.
- **Characterization of `(A5)`:** Since $\alpha > \bar{\alpha}$ and $k \ge 1$, both $\bar{x}_k = \lceil k\alpha \rceil - k\bar{\alpha} > k(\alpha - \bar{\alpha}) > 0$ and $\bar{y}_k = k\alpha - \lfloor k\bar{\alpha} \rfloor > k(\alpha - \bar{\alpha}) > 0$ hold automatically. Put $l := q - k \in \{1, \dots, q - 1\}$ (note $x_k, y_k \neq A$ since $l\alpha, l\bar{\alpha} \notin \mathbb{Z}$).
  - For $x_k$: $x_k > A \iff 1 - \{k\alpha\} > 1 - \{q\alpha\} \iff \{q\alpha\} > \{k\alpha\}$. Since $\lceil k\alpha \rceil = \lfloor k\alpha \rfloor + 1$ and $l\alpha = q\alpha - k\alpha$, we have $\lfloor q\alpha \rfloor - \lceil k\alpha \rceil + \mathbf{1}[\{q\alpha\} > \{k\alpha\}] = \lfloor q\alpha \rfloor - \lfloor k\alpha \rfloor - \mathbf{1}[\{q\alpha\} < \{k\alpha\}] = \lfloor l\alpha \rfloor$. Hence
    $$H(x_k) - \bar{x}_k = \big(\lfloor q\alpha \rfloor - q\bar{\alpha} + \mathbf{1}[x_k > A]\big) - \big(\lceil k\alpha \rceil - k\bar{\alpha}\big) = \lfloor l\alpha \rfloor - l\bar{\alpha}.$$
  - For $y_k$: using $\lfloor q\alpha \rfloor = p - 1 - \lfloor q\bar{\alpha} \rfloor$ and $p - q\bar{\alpha} = q\alpha$, we have
    $$H(y_k) - \bar{y}_k = \big(q\alpha - 1 - \lfloor q\bar{\alpha} \rfloor + \mathbf{1}[\{k\bar{\alpha}\} > \{q\bar{\alpha}\}]\big) - \big(k\alpha - \lfloor k\bar{\alpha} \rfloor\big) = l\alpha - \big(\lfloor q\bar{\alpha} \rfloor - \lfloor k\bar{\alpha} \rfloor + \mathbf{1}[\{q\bar{\alpha}\} > \{k\bar{\alpha}\}]\big) = l\alpha - \lceil l\bar{\alpha} \rceil,$$
    since $l\bar{\alpha} = q\bar{\alpha} - k\bar{\alpha}$ gives $\lceil l\bar{\alpha} \rceil = \lfloor q\bar{\alpha} \rfloor - \lfloor k\bar{\alpha} \rfloor + \mathbf{1}[\{q\bar{\alpha}\} > \{k\bar{\alpha}\}]$.
  Since $l\alpha, l\bar{\alpha} \notin \mathbb{Z}$, both $\lfloor l\alpha \rfloor > l\bar{\alpha}$ and $\lceil l\bar{\alpha} \rceil < l\alpha$ are equivalent to $(l\bar{\alpha}, l\alpha) \cap \mathbb{Z} \neq \emptyset$. Thus `(A5)` holds iff $(l\bar{\alpha}, l\alpha) \cap \mathbb{Z} \neq \emptyset$ for every $l \in \{1, \dots, q - 1\}$.
- **The family $a + 1/a = r = p/q > 2$ ($\gcd(p, q) = 1$, $p^2 - 4q^2$ non-square):** Here $\alpha = a = \frac{p + \sqrt{p^2 - 4q^2}}{2q} > 1$ and $\bar{\alpha} = 1/a \in (0, 1)$, with $\alpha \notin \mathbb{Q}$. Since $p \ge 2q + 1$, $p^2 - 4q^2 \ge 4q + 1 \ge 5$, so
  $$H_0 = q(a - 1/a) - \delta = \sqrt{p^2 - 4q^2} - \delta > \sqrt{5} - 1 > 1,$$
  proving `(A1)`. By the above, `(A2)` holds, and for every $l \in \{1, \dots, q - 1\}$ we have $l/a < l < la$, so the integer $l$ lies in $(l\bar{\alpha}, l\alpha)$, proving `(A5)`. $\square$

**Corollary 1.1 (Bridge from analytic `(A3)` to Report 1 Lemma 2.3, PROVED).** *Assume `(A1)–(A3)` (including the empty case $I = \emptyset$). For every level-0 cell $I_c$, the return time $h(\varepsilon y)$ takes a constant value $r_c \in \{h_0, h_1\}$ on $I_c$, and for every $0 \le m < r_c$ the image $R_\delta^m(\varepsilon I_c)$ lies inside a single level-0 cell $I_{d_m}$. Consequently, Report 1 Lemma 2.3 (and its Markov transition matrix $A(y)$) holds under the purely analytic hypotheses `(A1)–(A3)`.*

*Proof.* Since $I_c$ is a connected open subinterval of $(0, 1) \setminus (\{A\} \cup S)$, we have $A \notin I_c$, so Proposition 0(1) gives $h(\varepsilon y) \equiv r_c \in \{h_0, h_1\}$ on $I_c$. Fix $0 \le m < r_c$ and let $z = R_\delta^m(\varepsilon y)$ with $y \in I_c$. Then:
- **(a) $z \notin S$:** if $z \in S$ (vacuous when $I = \emptyset$), then $z \notin \mathcal{O}$ by Lemma 1 Step 1 and $y = \Phi(z) \in \Phi(S) = S$ by Lemma 1 Step 2, contradicting $y \in I_c$;
- **(b) $z \neq 0$:** for $m = 0$ we have $z = \varepsilon y > 0$ (as $y \in I_c \subset (0, 1)$), and for $1 \le m < h(\varepsilon y)$ minimality of $h(\varepsilon y)$ gives $z \notin [0, \varepsilon)$;
- **(c) $z \neq A$:** if $z = A = 1 - \delta$, then $R_\delta^{m+1}(\varepsilon y) = R_\delta(A) = 0 \in [0, \varepsilon)$ with $1 \le m + 1 \le h(\varepsilon y)$, forcing $m + 1 = h(\varepsilon y)$ and hence $0 = R_{[0,\varepsilon)}(\varepsilon y) = \varepsilon R_\delta(y)$ by `(A3)`, i.e., $y = A$, contradicting $y \in I_c$.

Thus $R_\delta^m(\varepsilon I_c)$ is a connected open arc in $\mathbb{R}/\mathbb{Z}$ avoiding $\{0, A\} \cup S$, hence an open subinterval of $(0, 1) \setminus (\{A\} \cup S)$ contained in a single level-0 cell $I_{d_m}$. Together with Proposition 0 ($D\Gamma = \Gamma$) and Report 1 Lemma 2.2, this establishes all hypotheses and conclusions of Report 1 Lemma 2.3. $\square$

---

## Lemma 2 (PROVED). `(H)` a.e. $\iff$ $U \circ D + U \circ \rho = h - h \circ D$ a.e.

**Statement.** *Assume `(A1)–(A3)`. Then:*
1. *$g = \varphi - \varphi \circ \hat{\tau} - h$ identically on $\Omega_0 := \Omega \setminus \big(((0, 1) \times \{0\}) \cup (\{A\} \times (H_0, H_1))\big)$ (and identically on all of $\Omega$ if $\varphi \circ \hat{\tau}$ is evaluated via the $V$-function $(u, v) \mapsto F(u)$ on $V = [0, 1) \times \mathbb{R}$); hence $g = \varphi - \varphi \circ \rho - h$ a.e. on $\mathbb{T}$.*
2. *$W = \varphi - \varphi \circ f - U \circ f$ identically on $\Omega$ (hence $W = \varphi - \varphi \circ D - U \circ D$ a.e. on $\mathbb{T}$).*
3. *The coboundary identity `(H)`, $W(P) + W(\hat{\tau} f P) = g(P) - g(fP)$, holds a.e. on $\mathbb{T}$ if and only if*
   $$U \circ D + U \circ \rho = h - h \circ D \qquad \text{a.e. on } \mathbb{T}.$$

*Proof.*
1. For every real $v$, $\lceil v \rceil - v = \{-v\}$ (both sides vanish for $v \in \mathbb{Z}$, and for $v \notin \mathbb{Z}$ we have $\lceil v \rceil = -\lfloor -v \rfloor$). Hence for every $P = (u, v) \in \Omega$, $\hat{\tau} P = (\{-v\}, \lceil v \rceil - u) \in V = [0, 1) \times \mathbb{R}$. Direct inspection of the cases $v = 0$, $v \in (0, M]$, $v \in (M, H_0]$, $v \in (H_0, M + 1]$, and $v \in (M + 1, H_1)$ shows that $\hat{\tau} P \in \Omega$ for every $P \in \Omega_0 := \Omega \setminus \big(((0, 1) \times \{0\}) \cup (\{A\} \times (H_0, H_1))\big)$ (whereas on $(0, 1) \times \{0\}$ we have $\hat{\tau}(u, 0) = (0, -u) \notin \Omega$, and on $\{A\} \times (H_0, H_1)$ we have $v(\hat{\tau} P) = H(u(\hat{\tau} P))$, so $\hat{\tau} P \notin \Omega$). For $P \in \Omega_0$ (or on all of $\Omega$ when $\varphi(u, v) := F(u)$ is evaluated on $V$), we therefore have $\varphi(\hat{\tau} P) = F(\{-v\})$, giving
   $$\varphi(P) - \varphi(\hat{\tau} P) = F(u) - F(\{-v\}) = \sum_{i \in I} w_i \big(\mathbf{1}[u \ge x_i] - \mathbf{1}[\{-v\} \ge x_i]\big) = g(P) + h(P),$$
   using $\mathbf{1}[v > \bar{x}_i] + \mathbf{1}[v \le \bar{x}_i] = 1$. Since $\hat{\tau} \equiv \rho \pmod{\Gamma}$ and $\Omega \setminus \Omega_0$ has Lebesgue measure $0$ (cf. Report 1 Lemma 2.4), $g = \varphi - \varphi \circ \rho - h$ a.e. on $\mathbb{T}$.
2. By Report 1 Lemma 2.5, $W(P) = F(u(P)) - \nu(u(fP))$ for all $P \in \Omega$, where $\nu(w) = \sum_{j=0}^{J(w)-1} F(R_\delta^j w) = F(w) + \mathrm{Up}(w)$. Thus $W = \varphi - \varphi \circ f - U \circ f$ on $\Omega$, and since $f \equiv D \pmod{\Gamma}$, $W = \varphi - \varphi \circ D - U \circ D$ a.e. on $\mathbb{T}$.
3. Substituting (1) and (2) into `(H)` on $\mathbb{T}$ and using $D \rho D = \rho$ (Report 1 Lemma 2.4(e)):
   $$W + W \circ (\rho D) = \varphi - \varphi \circ D - U \circ D + \varphi \circ \rho D - \varphi \circ \rho - U \circ \rho,$$
   $$g - g \circ D = \varphi - \varphi \circ \rho - h - \varphi \circ D + \varphi \circ \rho D + h \circ D.$$
   All four $\varphi$-terms match identically; cancelling them leaves $-U \circ D - U \circ \rho = -h + h \circ D$, i.e., $U \circ D + U \circ \rho = h - h \circ D$ a.e. on $\mathbb{T}$. $\square$

---

## Lemma A (PROVED). $J(U) = D_* C - C$

**Statement.** *Assume `(A1)–(A3)`. Then $U \in \mathcal{S}(\mathbb{T})$ and $J(U) = D_* C - C$.*

*Proof.*
**Step 1: $U \in \mathcal{S}(\mathbb{T})$ and boundary seams of $\Omega$.**
From the Kakutani tower decomposition in Proposition 0(2), every $u \in [0, 1)$ is uniquely of the form $u = R_\delta^k(\varepsilon y)$ with $y \in [0, 1)$ and $0 \le k < h(\varepsilon y) \in \{h_0, h_1\}$. Thus $J(u) = h(\varepsilon y) - k \in \{1, \dots, h_1\}$ is bounded and piecewise constant on $[0, 1)$, constant on each interval $R_\delta^k([0, \varepsilon A))$ ($0 \le k < h_0$) and $R_\delta^k([\varepsilon A, \varepsilon))$ ($0 \le k < h_1$) (cut at $0$). Consequently $\mathrm{Up}(u) = \sum_{j=1}^{J(u)-1} F(R_\delta^j u)$ is a step function on $[0, 1)$ with finitely many discontinuities (all lying in $\{R_\delta^{-j}(0), R_\delta^{-j}(\varepsilon), R_\delta^{-j}(\varepsilon A), R_\delta^{-j}(x_i) : 0 \le j \le h_1, i \in I\}$).

Since $U(u, v) = \mathrm{Up}(u)$ on $\Omega$, inside $\mathrm{int}(\Omega)$ the discontinuities of $U$ lie on finitely many vertical segments, with no horizontal discontinuities. On $\partial\Omega$, the $\Gamma$-identifications are:
- **Horizontal boundary:** $[0, A) \times \{H_0\} \xrightarrow{+\Psi(\delta)} [\delta, 1) \times \{0\}$ and $[A, 1) \times \{H_1\} \xrightarrow{+\Psi(\delta - 1)} [0, \delta) \times \{0\}$, so **all** horizontal boundary segments of $\Omega$ project onto $\mathcal{T}_h = [0, 1) \times \{0\}$.
- **Vertical boundary:** $\{0\} \times [0, H_0) \xrightarrow{+\Psi(1)} \{1\} \times [1, H_1)$ and $\{1\} \times [0, 1) \xrightarrow{+\Psi(-\delta)} \{A\} \times [H_0, H_1)$, giving **two** vertical seams in $\mathbb{T}$.

Therefore $U \in \mathcal{S}(\mathbb{T})$, and the horizontal part of $J(U)$ is supported entirely on $\mathcal{T}_h$.

**Step 2: Horizontal jump on $\mathcal{T}_h$.**
Let $u \in (0, 1)$ avoid the finite set of discontinuity coordinates of $\mathrm{Up}$ and $\mathrm{Up} \circ R_\delta^{-1}$ (as well as $\delta, \varepsilon$).
- Above $\mathcal{T}_h$ ($v \to 0^+$): $(u, 0^+) \in \Omega$, so $U(u, 0^+) = \mathrm{Up}(u)$.
- Below $\mathcal{T}_h$ ($v \to 0^-$): $T^{-1}(u, 0^-) = (R_\delta^{-1} u, H(R_\delta^{-1} u)^-) \in \Omega$ (Lemma 2.1), so $U(u, 0^-) = \mathrm{Up}(w)$ where $w := R_\delta^{-1} u$ (i.e., $R_\delta w = u$).

Compute $U(u, 0^+) - U(u, 0^-) = \mathrm{Up}(u) - \mathrm{Up}(w)$:
- If $u \in (\varepsilon, 1)$: then $R_\delta w = u \notin [0, \varepsilon)$, so $J(w) = 1 + J(u)$ and $\mathrm{Up}(w) = F(u) + \sum_{k=1}^{J(u)-1} F(R_\delta^k u) = F(u) + \mathrm{Up}(u)$, giving $\mathrm{Up}(u) - \mathrm{Up}(w) = -F(u)$.
- If $u \in (0, \varepsilon)$: then $R_\delta w = u \in [0, \varepsilon)$, so $J(w) = 1$ and $\mathrm{Up}(w) = 0$. Meanwhile $J(u) = h(u)$, so by `(A3)` (Report 1 Lemma 2.2),
  $$\mathrm{Up}(u) = \sum_{j=1}^{h(u) - 1} F(R_\delta^j u) = (\mathcal{R}F)(u/\varepsilon) - F(u) = F(u/\varepsilon) - F(u),$$
  giving $\mathrm{Up}(u) - \mathrm{Up}(w) = F(u/\varepsilon) - F(u)$.

On the other hand, the horizontal part of $C$ is $F \cdot [\mathcal{T}_h]$; since $D = \mathrm{diag}(\varepsilon, 1/\varepsilon)$ preserves horizontal orientation ($\varepsilon > 0$), the horizontal part of $D_* C$ is $(F \circ D^{-1}) \cdot [D\mathcal{T}_h]$ with $(F \circ D^{-1})(u, 0) = F(u/\varepsilon)$ on $u \in (0, \varepsilon)$. Thus the horizontal part of $D_* C - C$ has coefficient $F(u/\varepsilon)\mathbf{1}_{(0,\varepsilon)}(u) - F(u)$ on rightward $\mathcal{T}_h$, matching the horizontal part of $J(U)$ identically.

**Step 3: Cancellation of the vertical remainder $Y$.**
Put $Y := J(U) - (D_* C - C) \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$. By Step 2, $Y$ is purely vertical ($Y_h = 0$). Taking boundaries using `(J2)` ($\partial J(U) = 0$) and $\partial C = -\mu$ gives
$$\partial Y = 0 - (-D_*\mu + \mu) = D_*\mu - \mu.$$
We note that $\partial Y = 0$ follows immediately from Lemma 1 ($D_*\mu = \mu$), **and also follows independently from the Leaf Fact** without invoking Lemma 1: decompose $Y = \sum_{j=1}^m Y_j$ across the finitely many distinct vertical leaves $L_1, \dots, L_m$ supporting $Y$. Each $Y_j$ is a compactly supported 1-chain on $L_j \cong \mathbb{R}$, so the sum of coefficients of $\partial Y_j$ (its total degree) vanishes: $\deg(\partial Y_j) = 0$. Since $\mathrm{supp}(\partial Y) = \mathrm{supp}(D_*\mu - \mu) \subset \{m_i, D m_i : i \in I\} \subset \pi_\Gamma(\Psi(K))$ (as $x_i, \varepsilon \in K$), the Leaf Fact ensures that each $L_j$ contains **at most one** point of $\mathrm{supp}(\partial Y)$. A 0-chain supported on at most one point with degree $0$ must vanish identically: $\partial Y_j = 0$ for every $j$, hence $\partial Y = 0$ (independently confirming $D_*\mu = \mu$).

Since $Y$ is a purely vertical rectilinear 1-chain with $\partial Y = 0$, `(J4)` gives $Y = 0$, i.e., $J(U) = D_* C - C$. $\square$

---

## Lemma B (PROVED). $J(h) = C + \rho_* C$

**Statement.** *Assume `(A1)–(A3)` (hence `(A5)` by Lemma 1). Then $h \in \mathcal{S}(\mathbb{T})$ and $J(h) = C + \rho_* C = Z_1$.*

*Proof.* If $I = \emptyset$, then $h \equiv 0$, $F \equiv 0$, $c = 0$, and $C = 0$, so the identity holds trivially; assume $I \neq \emptyset$. Clearly $h(u, v) = \sum_{i \in I} w_i (\mathbf{1}[u \ge x_i] - \mathbf{1}[\{-v\} \ge x_i])\mathbf{1}[v \le \bar{x}_i]$ is piecewise constant on $\Omega$ with finitely many axis-parallel discontinuity segments, so $h \in \mathcal{S}(\mathbb{T})$. Recall from Setting §1 that $M = -m_0 \ge 1$, $H_0 = M + \delta$, $H_1 = M + 1 + \delta$, $A = 1 - \delta$, $n_i = \lceil \bar{x}_i \rceil = n_{i'}$, $y_i = x_{i'} = n_i - \bar{x}_i$, and $\bar{x}_{i'} = n_i - x_i$. By `(A5)`, $0 < \bar{x}_i < H(x_i) \le H_1 < M + 2$, so $1 \le n_i \le M + 2$.

**Step 1: Explicit representation of $C + \rho_* C$ in $\overline{\Omega}$.**
Apply $\rho(u, v) = (-v, -u)$ to each term of $C = F\cdot[\mathcal{T}_h] + \sum_{i \in I} w_i [\Psi(x_i) \to (x_i, 0)] + c\cdot[(0, -1) \to (0, 0)]$:
1. $\rho([(0, -1) \to (0, 0)]) = [(1, 0) \to (0, 0)] = -[\mathcal{T}_h]$, so $F\cdot[\mathcal{T}_h] + c\,\rho_*[(0, -1)\to(0,0)] = (F - c)\cdot[\mathcal{T}_h]$.
2. Both $c\cdot[(0, -1)\to(0,0)] \equiv c\cdot[(1, 0)\to(1, 1)]$ and $\rho_*(F\cdot[\mathcal{T}_h])$ (supported on $[(0,0)\to(0,-1)] \equiv [(1,1)\to(1,0)]$, translating by $\Psi(1) = (1, 1)$) lie entirely on the single vertical seam $\{1\} \times [0, 1) \equiv \{A\} \times [H_0, H_1)$.
3. By `(A5)`, each vertical connector $w_i[(x_i, \bar{x}_i) \to (x_i, 0)]$ in $C$ lies inside $\mathrm{int}(\Omega)$ (oriented downward, meeting $\mathcal{T}_h$ at $(x_i, 0)$).
4. Applying $\rho$ to the connector $[(x_i, \bar{x}_i) \to (x_i, 0)]$ gives the rightward horizontal segment $[(-\bar{x}_i, -x_i) \to (0, -x_i)] = [(-n_i + y_i, -x_i) \to (0, -x_i)]$. Subdividing at integer $u$-coordinates and translating the $k$-th subsegment by $k\Psi(1) = (k, k) \in \Gamma$ ($1 \le k \le n_i$) gives:
   - for $1 \le k < n_i$: the rightward segment $[(0, k - x_i) \to (1, k - x_i)]$;
   - for $k = n_i$: the rightward segment $[(y_i, n_i - x_i) \to (1, n_i - x_i)] = [(y_i, \bar{x}_{i'}) \to (1, \bar{x}_{i'})]$.

We verify that every one of these horizontal segments lies inside $\Omega$:
- **Full-width containment for $1 \le k < n_i$ ($0 < k - x_i < H_0$):** Clearly $k - x_i > 1 - 1 = 0$. If $x_i < A$, then `(A5)` gives $\bar{x}_i < H_0 = M + \delta < M + 1$, so $n_i \le M + 1$, hence $k \le M$ and $k - x_i < M < H_0$. If $x_i > A$, then `(A5)` gives $\bar{x}_i < H_1 = M + 1 + \delta < M + 2$, so $n_i \le M + 2$, hence $k \le M + 1$ and
  $$k - x_i \le M + 1 - x_i < M + 1 - A = M + \delta = H_0.$$
  Thus $[0, 1) \times \{k - x_i\} \subset \Omega$ in both cases.
- **Containment for $k = n_i$ ($[y_i, 1) \times \{\bar{x}_{i'}\} \subset \Omega$):** By `(A5)` for $i'$, $0 < \bar{x}_{i'} < H(y_i) \le H_1$. If $\bar{x}_{i'} < H_0$, then $[0, 1) \times \{\bar{x}_{i'}\} \subset \Omega$. If $\bar{x}_{i'} > H_0$ (equality $\bar{x}_{i'} = H_0 = -\bar{\delta}$ is impossible as it implies $y_i = -\delta < 0$), then `(A5)` forces $H(y_i) = H_1$, hence $y_i > A$, so $[y_i, 1) \subset (A, 1)$ and $[y_i, 1) \times \{\bar{x}_{i'}\} \subset (A, 1) \times (0, H_1) \subset \Omega$.

Note also that all heights $\{k - x_i : i \in I,\, k \in \mathbb{Z}\}$ are **pairwise distinct** (if $k - x_i = k' - x_j$, then $x_i - x_j = k - k' \in \mathbb{Z}$, forcing $x_i = x_j$, hence $i = j$ and $k = k'$) and non-integer (since $x_i \in (0, 1)$). In particular, the set $\{\bar{x}_j : j \in I\} = \{n_i - x_i : i \in I\}$ meets $\{k - x_i : 1 \le k < n_i\}$ trivially.

**Step 2: Interior jumps of $h$ in $\mathrm{int}(\Omega)$.**
- **(a) Vertical jumps across $u = x_i$:** Only the $i$-th term depends on $\mathbf{1}[u \ge x_i]$. On a downward segment at $u = x_i$ ($v \in (0, H(x_i)) \setminus \{\bar{x}_i\}$), $h(x_i^+, v) - h(x_i^-, v) = w_i \mathbf{1}[v \le \bar{x}_i]$, which equals $+w_i$ on $(0, \bar{x}_i)$ and $0$ on $(\bar{x}_i, H(x_i))$. This gives $\sum_{i \in I} w_i [(x_i, \bar{x}_i) \to (x_i, 0)]$.
- **(b) Horizontal jumps at $v_0 = k - x_i$ with $1 \le k < n_i$:** By distinctness of the heights $k' - x_j$ and $v_0 \notin \{\bar{x}_j\}$, only the $i$-th term can jump at $v_0$. Since $v_0 = k - x_i < n_i - 1 < \bar{x}_i$, $\mathbf{1}[v \le \bar{x}_i] = 1$ near $v_0$. As $v$ increases across $k - x_i$, $\{-v\}$ decreases across $x_i$ from $x_i^+$ to $x_i^-$, so $-\mathbf{1}[\{-v\} \ge x_i]$ jumps from $-1$ to $0$ (a jump of $+1$). Thus $h(u, v_0^+) - h(u, v_0^-) = +w_i$ for all $u \in (0, 1)$, giving $w_i[(0, k - x_i) \to (1, k - x_i)]$. (For $k > n_i$, $k - x_i > n_i > \bar{x}_i$, so $\mathbf{1}[v \le \bar{x}_i] = 0$ near $k - x_i$ and the jump is $0$.)
- **(c) Horizontal jumps at $v_0 = n_i - x_i = \bar{x}_{i'}$:** By distinctness of the heights $k' - x_j$ and $\bar{x}_j = n_{j'} - x_{j'}$, exactly two distinct terms ($i$ and $i'$) jump across $v_0$:
  - In the $i'$-th term, $\{-v_0\} = x_i \neq y_i$, so $\mathbf{1}[\{-v\} \ge y_i]$ is continuous at $v_0$ and equals $\mathbf{1}[x_i \ge y_i]$, while $\mathbf{1}[v \le \bar{x}_{i'}]$ jumps by $-1$; its jump (for $u \notin \{x_i, y_i\}$) is $-w_{i'}(\mathbf{1}[u \ge y_i] - \mathbf{1}[x_i \ge y_i]) = +w_i(\mathbf{1}[u \ge y_i] - \mathbf{1}[x_i \ge y_i])$.
  - In the $i$-th term, $v_0 = \bar{x}_{i'} = n_i - x_i \neq n_i - y_i = \bar{x}_i$ (since $x_i \neq y_i$), so $\mathbf{1}[v \le \bar{x}_i]$ is continuous at $v_0$ and equals $\mathbf{1}[n_i - x_i \le n_i - y_i] = \mathbf{1}[x_i \ge y_i]$, while $-\mathbf{1}[\{-v\} \ge x_i]$ jumps by $+1$; its jump is $+w_i \mathbf{1}[x_i \ge y_i]$.
  Summing the two contributions cancels the $\mathbf{1}[x_i \ge y_i]$ terms and gives
  $$h(u, v_0^+) - h(u, v_0^-) = w_i\,\mathbf{1}[u \ge y_i].$$
  As shown in Step 1, when $\bar{x}_{i'} > H_0$ we have $y_i > A$, so on the horizontal slice of $\Omega$ at height $v_0$ this yields $w_i[(y_i, \bar{x}_{i'}) \to (1, \bar{x}_{i'})]$.
- **(d) Integer heights $v_0 = k \in \mathbb{Z} \cap (0, H_1)$:** Since $\bar{x}_i \notin \mathbb{Z}$, $\mathbf{1}[v \le \bar{x}_i]$ is locally constant near $k$ and equals $\mathbf{1}[\bar{x}_i > k] = \mathbf{1}[n_i > k]$. As $v$ increases across $k$, $\{-v\}$ jumps from $0^+$ to $1^-$, so $\mathbf{1}[\{-v\} \ge x_i]$ jumps from $0$ to $1$. Hence
  $$h(u, k^+) - h(u, k^-) = -\sum_{i : n_i > k} w_i = 0,$$
  because $i \mapsto i'$ preserves $n_i$ and negates $w_i$.

Thus $J(h)$ matches $C + \rho_* C$ identically on $\mathrm{int}(\Omega)$.

**Step 3: Horizontal seam $v = 0$ ($\mathcal{T}_h$, oriented rightward).**
Take $u \in (0, 1) \setminus (S \cup \{\delta\})$.
- For $v \to 0^+$: $\{-v\} = 1 - v \to 1^- > \max_i x_i$ and (by `(A5)`) $v < \min_i \bar{x}_i$, so $\mathbf{1}[\{-v\} \ge x_i] = 1$ and $\mathbf{1}[v \le \bar{x}_i] = 1$ for all $i \in I$. Using $\sum_i w_i = 0$ and $c = \sum_i w_i x_i$,
  $$h(u, 0^+) = \sum_{i \in I} w_i (\mathbf{1}[u \ge x_i] - 1) = F(u) - c.$$
- For $v \to 0^-$: by Lemma 2.1, $(u, -\eta) \equiv T^{-1}(u, -\eta) = (u', H(u') - \eta) \in \Omega$ where $u' := R_\delta^{-1} u \in (0, 1) \setminus \{A\}$, so $h(u, 0^-) = h(u', H(u')^-)$.
  - If $u' \in (A, 1)$: $H(u') = H_1$. By `(A5)`, $\bar{x}_i < H(x_i) \le H_1$ for all $i \in I$, so for sufficiently small $\eta > 0$, $H_1 - \eta > \max_i \bar{x}_i$ and hence $h(u', H_1^-) = 0$.
  - If $u' \in (0, A)$: $H(u') = H_0 = M + \delta$. For small $\eta > 0$, $-(H_0 - \eta) = -(M + 1) + (A + \eta)$ gives $\{-(H_0 - \eta)\} = A + \eta \to A^+$. Since $\bar{x}_i \neq H_0$ for all $i$ (as $\bar{x}_i = H_0 \implies x_i = -\delta < 0$), the only terms with $\mathbf{1}[H_0 - \eta \le \bar{x}_i] = 1$ have $\bar{x}_i > H_0$. For every such $i$, `(A5)` forces $H(x_i) = H_1$, hence $x_i > A$. Then both $u' < A < x_i$ and $A + \eta < x_i$ (for $\eta < x_i - A$), so $\mathbf{1}[u' \ge x_i] - \mathbf{1}[\{-(H_0 - \eta)\} \ge x_i] = 0 - 0 = 0$. Thus $h(u', H_0^-) = 0$.

Therefore $h(u, 0^+) - h(u, 0^-) = F(u) - c$, matching $(F - c) \cdot [\mathcal{T}_h]$ in $C + \rho_* C$.

**Step 4: Vertical seam $\{1\} \times [1, H_1) \equiv \{0\} \times [0, H_0)$.**
Orient the seam downward as $[(1, H_1) \to (1, 1)]$. Its left (east) side is $(1^+, v) \equiv (0^+, v - 1) \in \Omega$ (subtracting $\Psi(1) = (1, 1)$) and its right (west) side is $(1^-, v) \in \Omega$. Fix a generic $v \in (1, H_1) \setminus (\mathbb{Z} \cup \{\bar{x}_i, k - x_i\})$. Since $\mathbf{1}[0^+ \ge x_i] = 0$, $\mathbf{1}[1^- \ge x_i] = 1$, and $\{-(v - 1)\} = \{-v\}$,
$$h(0^+, v - 1) = -\sum_{\bar{x}_i \ge v - 1} w_i\,\mathbf{1}[\{-v\} \ge x_i], \qquad h(1^-, v) = \sum_{\bar{x}_i \ge v} w_i \big(1 - \mathbf{1}[\{-v\} \ge x_i]\big).$$
Subtracting cancels the terms with $\bar{x}_i \ge v$ carrying $\mathbf{1}[\{-v\} \ge x_i]$:
$$\Delta_{\mathrm{seam}}(v) := h(0^+, v - 1) - h(1^-, v) = -\sum_{\bar{x}_i \ge v} w_i - \sum_{v - 1 \le \bar{x}_i < v} w_i\,\mathbf{1}[\{-v\} \ge x_i].$$
Set $k := \lceil v \rceil$, so $v = k - \{-v\} \in (k - 1, k)$ and $v - 1 = k - 1 - \{-v\} \in (k - 2, k - 1)$, with $\{-v\} \notin S$. Partition $I$ by $n_i = \lceil \bar{x}_i \rceil$ (recalling $\bar{x}_i = n_i - y_i \in (n_i - 1, n_i)$):
- $n_i > k$: $\bar{x}_i > k > v$, contributing $-\sum_{n_i > k} w_i$.
- $n_i = k$: $\bar{x}_i = k - y_i > k - 1 > v - 1$, and $\bar{x}_i \ge v \iff \{-v\} \ge y_i$ (as $\{-v\} \neq y_i$). Thus $i$ contributes $-w_i$ if $\{-v\} \ge y_i$ and $-w_i\mathbf{1}[\{-v\} \ge x_i]$ if $\{-v\} < y_i$, i.e.,
  $$-w_i\Big(\mathbf{1}[\{-v\} \ge y_i] + \mathbf{1}[\{-v\} \ge x_i] - \mathbf{1}[\{-v\} \ge y_i]\,\mathbf{1}[\{-v\} \ge x_i]\Big).$$
- $n_i = k - 1$: $\bar{x}_i = k - 1 - y_i < k - 1 < v$, and $\bar{x}_i \ge v - 1 \iff \{-v\} \ge y_i$, contributing $-w_i\,\mathbf{1}[\{-v\} \ge y_i]\,\mathbf{1}[\{-v\} \ge x_i]$.
- $n_i \le k - 2$: $\bar{x}_i < k - 2 < v - 1$, contributing $0$.

Each of the first three sums is symmetric under $(x_i, y_i) \leftrightarrow (y_i, x_i)$ and $n_i = n_{i'}$, while $w_{i'} = -w_i$. Hence all terms cancel in pairs $\{i, i'\}$, giving $\Delta_{\mathrm{seam}}(v) = 0$. This matches $C + \rho_* C$ (which has zero coefficient on $\{1\} \times [1, H_1)$).

**Step 5: Closing via `(J4)`.**
As enumerated in Lemma A Step 1, the only remaining boundary seam of $\Omega$ in $\mathbb{T}$ is the single vertical seam $\pi_\Gamma(\{1\} \times [0, 1)) = \pi_\Gamma(\{A\} \times [H_0, H_1))$. Therefore $Y' := J(h) - (C + \rho_* C)$ is a purely vertical rectilinear 1-chain. By `(J2)` and $\partial(C + \rho_* C) = -\mu - \rho_*\mu = 0$, we have $\partial Y' = 0$. By `(J4)`, $Y' = 0$, so $J(h) = C + \rho_* C$. $\square$

---

## Theorem 1 (PROVED). The coboundary identity `(H)`

**Statement.** *Assume `(A1)–(A3)`. Then:*
1. *(Explicit version.) With Report 1's explicit potential $g$ (equal to $\varphi - \varphi \circ \hat{\tau} - h$ on $\Omega_0$), the coboundary identity*
   $$\text{(H)} \qquad W(P) + W(\hat{\tau} f P) = g(P) - g(fP)$$
   *holds a.e. on $\mathbb{T}$, and holds identically at every point of every open component $\kappa$ of $\mathcal{C} \vee f^{-1}\mathcal{C}$ used in Report 1 Theorem 4.3.*
2. *(Abstract cohomological version.) Let $C \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ be any finite rectilinear 1-chain satisfying $\partial C = -\mu$ and $J(U) = D_* C - C$ (in fact $C$ is uniquely determined by $J(U) = D_* C - C$, without invoking Lemma B). Then $Z_1 := C + \rho_* C$ is a null-homologous rectilinear 1-cycle, hence $Z_1 = J(S)$ for some $S \in \mathcal{S}(\mathbb{T})$ unique up to an additive constant. Replacing $S$ by $\tilde{S} := \frac{1}{2}(S - S \circ \rho)$ gives $\tilde{S} \circ \rho = -\tilde{S}$ a.e., and `(H)` holds a.e. with $g' := \varphi - \varphi \circ \rho - \tilde{S} \in \mathcal{S}(\mathbb{T})$, which satisfies $g' \circ \rho = -g'$ a.e. and has a unique canonical representative on $\bigcup_{C \in \mathcal{C}} C$ that is constant on each open rectangle of $\mathcal{C}$; for this canonical representative, `(H)` holds identically on every open component of $\mathcal{C} \vee f^{-1}\mathcal{C}$ (in fact $\tilde{S} = h$ and $g' = g$ a.e., so this canonical representative coincides with $g$ on every open rectangle of $\mathcal{C}$).*

*Proof.*

**Step 1: Jump-chain identity ($U \circ D + U \circ \rho = h - h \circ D + \kappa$ a.e.).**
By Lemma A, $J(U) = D_* C - C$. Applying the pullback rule `(J3)` to $D$ ($\det D = +1$) and $\rho$ ($\det \rho = -1$, $\rho^{-1} = \rho$, $\rho_* D_* = D^{-1}_* \rho_*$):
$$J(U \circ D) = D^{-1}_* J(U) = C - D^{-1}_* C,$$
$$J(U \circ \rho) = -\rho_* J(U) = \rho_* C - \rho_* D_* C = \rho_* C - D^{-1}_* \rho_* C.$$
Adding these equations and applying Lemma B ($Z_1 = C + \rho_* C = J(h)$) together with `(J3)` for $h \circ D$:
$$J(U \circ D + U \circ \rho) = Z_1 - D^{-1}_* Z_1 = J(h) - D^{-1}_* J(h) = J(h - h \circ D).$$
Hence $J\big((U \circ D + U \circ \rho) - (h - h \circ D)\big) = 0$. By `(J1)`, there exists a constant $\kappa \in \mathbb{R}$ such that
$$U \circ D + U \circ \rho = h - h \circ D + \kappa \qquad \text{a.e. on } \mathbb{T}.$$

**Step 2: Proof that $\kappa = 0$ (evaluation on $Q_2 \cap B_r$).**
Let $B_r := (-r, r)^2$ (the open $\ell^\infty$-box of radius $r > 0$) and $Q_2 := (-\infty, 0) \times (0, \infty)$, so $Q_2 \cap B_r = (-r, 0) \times (0, r)$.
1. **Embedding into $\Omega$ and vanishing of $h$:** Translating by $\Psi(1) = (1, 1) \in \Gamma$ gives
   $$(Q_2 \cap B_r) + \Psi(1) = (1 - r, 1) \times (1, 1 + r).$$
   Since $H_1 = H_0 + 1 > 2 > 1$ and $A < 1$, for $0 < r < r_1 := \min\big(\{1 - A,\; H_1 - 1\} \cup \{1 - x_i : i \in I\}\big)$ we have $(1 - r, 1) \times (1, 1 + r) \subset (A, 1) \times (1, H_1) \subset \mathrm{int}(\Omega)$. For every $(u, v) \in (1 - r, 1) \times (1, 1 + r)$ and every $i \in I$, we have $u > 1 - r > x_i$ and $\{-v\} = 2 - v \in (1 - r, 1)$ so $\{-v\} > x_i$ as well. Hence $\mathbf{1}[u \ge x_i] - \mathbf{1}[\{-v\} \ge x_i] = 1 - 1 = 0$ for all $i \in I$, giving
   $$h \equiv 0 \qquad \text{on } \pi_\Gamma(Q_2 \cap B_r).$$
2. **Proof that $\mathrm{Up}(1^-) = 0$ and $U \equiv 0$ on $\pi_\Gamma(Q_2 \cap B_r)$ for small $r > 0$:** By Proposition 0(3), $b < 0$ and $R_\delta^{|b|}(\varepsilon) = 0$, i.e., $\varepsilon = R_\delta^{-|b|}(0)$ with $-|b| < 0$. Because $\delta$ is irrational, the orbit $\{R_\delta^n(0) : n \in \mathbb{Z}\}$ is injective, so $\varepsilon$ does **not** belong to the forward orbit $\{R_\delta^j(0) : j \ge 1\}$. By definition of the first-return time $h_0 = h(0)$ of $0$ to $[0, \varepsilon)$, we have $R_\delta^j(0) \notin [0, \varepsilon)$ for $1 \le j < h_0$; combined with $R_\delta^j(0) \neq \varepsilon$, this gives $R_\delta^j(0) \notin [0, \varepsilon]$ for all $1 \le j < h_0$. At $j = h_0$, `(A3)` gives $R_\delta^{h_0}(0) = \varepsilon R_\delta(0) = \varepsilon\delta \in (0, \varepsilon)$ strictly. Moreover, for all $0 \le j < h_0$, $R_\delta^j(0) \in \mathcal{O}$ avoids $S$ (Lemma 1 Step 1), so $F$ is locally constant at $R_\delta^j(0)$.
   Therefore, for $u \in (1 - r, 1)$ with $r > 0$ sufficiently small, $R_\delta^j(u) = R_\delta^j(0) - (1 - u) \pmod 1$ lies outside $[0, \varepsilon)$ for $1 \le j < h_0$, lands in $(0, \varepsilon)$ at $j = h_0$ (so $J(u) = h_0$), and satisfies $F(R_\delta^j(u)) = F(R_\delta^j(0))$ for all $1 \le j < h_0$. Using `(A3)` at $y = 0$ (or as $y \to 0^+$):
   $$\mathrm{Up}(u) = \sum_{j=1}^{h_0 - 1} F(R_\delta^j(0)) = \sum_{j=0}^{h_0 - 1} F(R_\delta^j(0)) - F(0) = (\mathcal{R}F)(0^+) - F(0^+) = F(0^+) - F(0^+) = 0.$$
   Hence $U(u, v) = \mathrm{Up}(u) = 0$ identically on $(1 - r, 1) \times (1, 1 + r) \equiv Q_2 \cap B_r$.
3. **Exact invariance on $Q_2 \cap B_{\varepsilon r}$:** Choose $r > 0$ small enough that both $h \equiv 0$ and $U \equiv 0$ hold on $\pi_\Gamma(Q_2 \cap B_r)$, and set $W_r := Q_2 \cap B_{\varepsilon r} = (-\varepsilon r, 0) \times (0, \varepsilon r) \subset Q_2 \cap B_r$. For every $(u, v) \in W_r$:
   $$D(u, v) = (\varepsilon u, v/\varepsilon) \in (-\varepsilon^2 r, 0) \times (0, r) \subset Q_2 \cap B_r, \qquad \rho(u, v) = (-v, -u) \in (-\varepsilon r, 0) \times (0, \varepsilon r) \subset Q_2 \cap B_r.$$
   Thus for every $P \in \pi_\Gamma(W_r)$ (a nonempty open set of positive measure), $P, DP, \rho P \in \pi_\Gamma(Q_2 \cap B_r)$, so evaluating $U(DP) + U(\rho P) = h(P) - h(DP) + \kappa$ on $\pi_\Gamma(W_r)$ gives $0 + 0 = 0 - 0 + \kappa$, hence $\kappa = 0$.

By Lemma 2, `(H)` holds a.e. on $\mathbb{T}$.

**Upgrade to exact equality on every open component of $\mathcal{C} \vee f^{-1}\mathcal{C}$.**
Let $\kappa = \pi_m \cap f^{-1}(C') \subset C$ be any open component of $\mathcal{C} \vee f^{-1}\mathcal{C}$ ($C, C' \in \mathcal{C}$, $\pi_m$ a floor of $R_c$, as in Report 1 Lemma 4.2). On $\kappa$: $W$ is constant (Report 1 Lemma 2.3(b), justified from `(A1)–(A3)` by Corollary 1.1); $g$ is constant on $C \supset \kappa$ and on $C' \supset f(\kappa)$ (Report 1 Lemma 3.1(a)); and by the geometric half of Report 1 Theorem 4.3(i) (which uses only Lemmas 2.3, 2.4, 4.1, 4.2, not `(H)`), $\hat{\tau} f(\kappa)$ lies inside a single floor of $\mathcal{P}$, on which $W$ is constant. Thus both sides of `(H)` are constant on the nonempty open set $\kappa$; since they agree a.e., they agree identically on $\kappa$.

**Step 3: Abstract cohomological version (without Lemma B).**
Suppose we are given any finite rectilinear 1-chain $C \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ with $\partial C = -\mu$ and $J(U) = D_* C - C$.
1. **Uniqueness of $C$:** $D_* - I$ is **injective** on $\mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$. Indeed, if $\eta = \eta_h + \eta_v \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ satisfies $D_*\eta = \eta$, then $D_*\eta_h = \eta_h$ and $D_*\eta_v = \eta_v$ (as $D$ preserves horizontal and vertical directions). Define the $L^1$-mass $\|\eta_h\|_1 := \sum_k |c_k|\,\mathrm{len}(e_k)$ on a representation of $\eta_h$ as a finite sum of interior-disjoint compact horizontal segments $e_k$, and similarly $\|\eta_v\|_1$. Since $D : \mathbb{T} \to \mathbb{T}$ is a bijection scaling horizontal lengths by $\varepsilon$ and vertical lengths by $1/\varepsilon$, we have $\|D_*\eta_h\|_1 = \varepsilon\|\eta_h\|_1$ and $\|D_*\eta_v\|_1 = \varepsilon^{-1}\|\eta_v\|_1$. Since $\varepsilon \in (0, 1)$, $D_*\eta = \eta$ forces $\|\eta_h\|_1 = \|\eta_v\|_1 = 0$, hence $\eta = 0$. Therefore $C$ is uniquely determined by $J(U) = D_* C - C$ (so it coincides with the explicit $C$ of Lemma A).
2. **Null-homology of $Z_1$ and existence of $S$:** Set $Z_1 := C + \rho_* C$. Since $\partial C = -\mu$ and $\rho_*\mu = -\mu$, $Z_1$ is a rectilinear 1-cycle ($\partial Z_1 = 0$). By Step 1 (which used only Lemma A and `(J3)`, not Lemma B),
   $$J(U \circ D + U \circ \rho) = (I - D^{-1}_*) Z_1.$$
   By `(J2)`, $[J(U \circ D + U \circ \rho)] = 0$ in $H_1(\mathbb{T}; \mathbb{R})$, so $(I - D^{-1}_*)[Z_1] = 0$ in $H_1(\mathbb{T}; \mathbb{R}) \cong \mathbb{R}^2$. Under the holonomy identification $\eta \mapsto \int_\eta (du, dv)$, $I - D^{-1}_*$ acts as $\mathrm{diag}(1 - 1/\varepsilon, 1 - \varepsilon)$, which is invertible because $\varepsilon \in (0, 1)$. Hence $[Z_1] = 0$ in $H_1(\mathbb{T}; \mathbb{R})$. By the **converse of `(J2)`** (Proposition 1), there exists $S \in \mathcal{S}(\mathbb{T})$, unique up to an additive constant, such that $J(S) = Z_1$.
3. **Antisymmetrization:** By `(J3)`, $J(S \circ \rho) = -\rho_* J(S) = -\rho_* Z_1 = -Z_1 = J(-S)$, so $S + S \circ \rho$ is constant a.e. Replacing $S$ by $\tilde{S} := \frac{1}{2}(S - S \circ \rho)$ leaves $J(\tilde{S}) = Z_1$ unchanged and enforces $\tilde{S} \circ \rho = -\tilde{S}$ a.e. Setting $g' := \varphi - \varphi \circ \rho - \tilde{S}$ then satisfies $g' \circ \rho = -g'$ a.e.
4. **Proof that $\kappa' = 0$ (and a refinement of Referee Issue 5.1):** As in Step 1, $J(U \circ D + U \circ \rho) = Z_1 - D^{-1}_* Z_1 = J(\tilde{S} - \tilde{S} \circ D)$, so $U \circ D + U \circ \rho = \tilde{S} - \tilde{S} \circ D + \kappa'$ a.e. for some constant $\kappa' \in \mathbb{R}$.
   *Remark (friendly disagreement / refinement of Referee Issue 5.1):* In Issue 5.1, the referee observed that proving $\kappa' = 0$ by evaluating on $Q_2 \cap B_r$ requires $\mathrm{supp}(Z_1) \cap \pi_\Gamma(Q_2 \cap B_r) = \emptyset$ for small $r > 0$, and stated that this is not guaranteed for an arbitrary 1-chain $C$ unless one restricts to the explicit $C$ of Lemma A or invokes uniqueness of $C$. While we fully agree that $\kappa' = 0$ was omitted in Report 2 and that uniqueness of $C$ holds (proved in (1) above), we note a stronger geometric fact: **for ANY finite rectilinear 1-chain $Z_1 \in \mathcal{C}_1^{\mathrm{rect}}(\mathbb{T})$ whatsoever**, $\mathrm{supp}(Z_1)$ is automatically disjoint from $\pi_\Gamma(Q_2 \cap B_r)$ for sufficiently small $r > 0$. Indeed, in a local chart $B_{r_0} = (-r_0, r_0)^2$ embedding injectively around $0 \in \mathbb{T}$, $\pi_\Gamma^{-1}(\mathrm{supp}(Z_1)) \cap B_{r_0}$ consists of finitely many horizontal segments at heights $v_j$ and vertical segments at coordinates $u_k$. Taking $0 < r < \min\big(\{r_0\} \cup \{|v_j| : v_j \neq 0\} \cup \{|u_k| : u_k \neq 0\}\big)$, no point $(u, v) \in Q_2 \cap B_r = (-r, 0) \times (0, r)$ has $u = 0, v = 0, u = u_k$, or $v = v_j$; hence $\mathrm{supp}(Z_1) \cap \pi_\Gamma(Q_2 \cap B_r) = \emptyset$ unconditionally (only non-rectilinear chains containing diagonal segments through $0$ could enter $Q_2 \cap B_r$).
   Therefore $\tilde{S}$ is constant on $\pi_\Gamma(Q_2 \cap B_r)$ (in fact $\tilde{S} \equiv 0$ there since $\rho(Q_2 \cap B_r) = Q_2 \cap B_r$ and $\tilde{S} \circ \rho = -\tilde{S}$). Choosing $r > 0$ small enough that $U \equiv 0$ on $\pi_\Gamma(Q_2 \cap B_r)$ as well, evaluating $U(DP) + U(\rho P) = \tilde{S}(P) - \tilde{S}(DP) + \kappa'$ on $P \in \pi_\Gamma(Q_2 \cap B_{\varepsilon r})$ gives $\kappa' = 0$. By Lemma 2, `(H)` holds a.e. with $g'$.
5. **Constancy of $g'$ on $\mathcal{C}$ (for Report 1 Theorem 4.3):** By uniqueness (1), $C$ is the explicit chain of Lemma A. Under `(A5)` (Lemma 1), the vertical connectors $[\Psi(x_i) \to (x_i, 0)]$ in $C$ stay inside $\mathrm{int}(\Omega)$ without wrapping across $\mathcal{T}_h$ onto non-endpoint lines $u = R_\delta^k(x_i)$. Hence, as computed in Lemma B Step 1 (which uses only $\Gamma$-reduction of $C + \rho_* C$, not the formula for $h$), $\mathrm{supp}(Z_1) \cap \mathrm{int}(\Omega)$ lies entirely on the vertical lines $u = x_i$ and horizontal lines $v = k - x_i$ ($1 \le k \le n_i$), all of which are boundary lines of $\mathcal{C} = \mathcal{P} \vee \hat{\tau}\mathcal{P}$. The same holds for $\mathrm{supp}(J(\varphi - \varphi \circ \rho)) \cap \mathrm{int}(\Omega)$. Thus $J(g')$ vanishes on every open rectangle of $\mathcal{C}$, so $g' \in \mathcal{S}(\mathbb{T})$ agrees a.e. with a unique canonical representative that is constant on each open rectangle of $\mathcal{C}$, for which `(H)` holds identically on every open component of $\mathcal{C} \vee f^{-1}\mathcal{C}$ just as in Step 2 (and in fact, comparing with Lemma B gives $J(\tilde{S} - h) = 0$; since both vanish on $Q_2 \cap B_r$, $\tilde{S} = h$ and $g' = g$ a.e., so this canonical representative coincides with $g$ on each open rectangle of $\mathcal{C}$). $\square$

---

## Theorem 2 (PROVED). Primitivity of $A(1)$

**Statement.** *Assume `(A1)–(A3)`. Then `(A4)` holds: the substitution matrix $A(1)$ is primitive. Consequently, Report 1 Theorem 4.3 and Corollary 4.5 apply unconditionally under `(A1)–(A3)`: $\rho(A(y)) = \rho(A(1/y))$ for all $y > 0$, $P(s) = \log\rho(A(e^s))$ is even and real-analytic on $\mathbb{R}$, $\mu = P'(0) = 0$, and $\lambda_- = -\lambda_+$.*

*Proof.*
**Step 1: Induction for $n$-step horizontal strips and weights.**
We prove by induction on $n \ge 1$ that for every pair of cells $c, d$, the set $R_c \cap f^{-n}(R_d)$ (modulo a null set of horizontal/vertical boundary lines) is a disjoint union of $(A(1)^n)_{cd}$ open full-width horizontal strips of $R_c$,
$$S_\kappa = I_c \times (v_\kappa, v_\kappa + \varepsilon^n H_d) \subset \mathring{R}_c = I_c \times (0, H_c),$$
each of width $|I_c|$ and height $\varepsilon^n H_d$, such that:
- $f^n|_{S_\kappa}$ is an affine bijection $f^n(u, v) = (\varepsilon^n u + \alpha_\kappa,\; \varepsilon^{-n}(v - v_\kappa))$ onto a full-height vertical strip $J_\kappa \times (0, H_d) \subset \mathring{R}_d$ with $|J_\kappa| = \varepsilon^n |I_c|$;
- the Birkhoff sum $S_n W(P) := \sum_{r=0}^{n-1} W(f^r P)$ takes a constant value $S_n W(\kappa)$ on $S_\kappa$;
- summing over these $n$-step strips gives $(A(y)^n)_{cd} = \sum_{\kappa : c \xrightarrow{n} d} y^{S_n W(\kappa)}$ for all $y > 0$.

*Base case $n = 1$:* By Report 1 Lemma 2.3(b) (justified from `(A1)–(A3)` by Corollary 1.1), $R_c = \bigsqcup_{m=0}^{r_c - 1} \pi_m$ with $\pi_m = I_c \times \varepsilon[a_m, a_m + H_{d_m})$. On $\mathring{\pi}_m = I_c \times (\varepsilon a_m, \varepsilon(a_m + H_{d_m}))$, $f(u, v) = (T^m(\varepsilon u), \varepsilon^{-1} v - a_m)$ maps onto $J_m \times (0, H_{d_m}) \subset \mathring{R}_{d_m}$ (since $J_m = T^m(\varepsilon I_c) \subset I_{d_m}$ avoids $0$, $T^m$ acts as a translation $w \mapsto w + \alpha_m$ on $\varepsilon I_c$), and $W \equiv \varphi_m$ on $\pi_m$. Selecting those $m$ with $d_m = d$ yields $(A(1))_{cd}$ disjoint strips of height $\varepsilon H_d$ with $\sum_{m : d_m = d} y^{\varphi_m} = (A(y))_{cd}$.

*Inductive step ($n \to n + 1$):* Write $R_c \cap f^{-(n+1)}(R_d) = \bigsqcup_e \big(R_c \cap f^{-1}(R_e \cap f^{-n}(R_d))\big)$. For each cell $e$, each 1-step floor $\mathring{\pi}_m \subset R_c$ with $d_m = e$ maps affinely onto $J_m \times (0, H_e) \subset \mathring{R}_e$ via $(u, v) \mapsto (\varepsilon u + \alpha_m, \varepsilon^{-1} v - a_m)$. By the induction hypothesis, $R_e \cap f^{-n}(R_d)$ (mod null sets) is a disjoint union of $(A(1)^n)_{ed}$ open full-width strips $S_{\kappa'} = I_e \times (v_{\kappa'}, v_{\kappa'} + \varepsilon^n H_d)$ with $f^n(u', v') = (\varepsilon^n u' + \alpha_{\kappa'}, \varepsilon^{-n}(v' - v_{\kappa'}))$. Since $J_m \subset I_e$, the intersection $f(\mathring{\pi}_m) \cap S_{\kappa'} = J_m \times (v_{\kappa'}, v_{\kappa'} + \varepsilon^n H_d)$ pulls back under $f|_{\mathring{\pi}_m}$ to the full-width open horizontal strip
$$S_{(m, \kappa')} := I_c \times \big(\varepsilon(a_m + v_{\kappa'}),\; \varepsilon(a_m + v_{\kappa'}) + \varepsilon^{n+1} H_d\big) \subset \mathring{\pi}_m \subset \mathring{R}_c,$$
of height $\varepsilon^{n+1} H_d$. On $S_{(m, \kappa')}$, $f^{n+1}(u, v) = (\varepsilon^{n+1} u + \varepsilon^n \alpha_m + \alpha_{\kappa'},\; \varepsilon^{-(n+1)}(v - \varepsilon(a_m + v_{\kappa'})))$ maps onto $J_{(m, \kappa')} \times (0, H_d) \subset \mathring{R}_d$ with $|J_{(m, \kappa')}| = \varepsilon^{n+1} |I_c|$, and $S_{n+1} W \equiv \varphi_m + S_n W(\kappa')$. These strips are pairwise disjoint across $(e, m, \kappa')$, their count is $\sum_e (A(1))_{ce} (A(1)^n)_{ed} = (A(1)^{n+1})_{cd}$, and their weight sum is $\sum_e \sum_{m : d_m = e} \sum_{\kappa' : e \xrightarrow{n} d} y^{\varphi_m + S_n W(\kappa')} = (A(y)^{n+1})_{cd}$. This completes the induction.

**Step 2: Measure formula, strong mixing of $D$, and primitivity.**
Taking normalized Lebesgue measure $\lambda$ on $\mathbb{T} = \mathbb{R}^2/\Gamma$ (identified with $\Omega$ via $\pi_\Gamma$) in Step 1 gives
$$\lambda\big(R_c \cap f^{-n}(R_d)\big) = \frac{(A(1)^n)_{cd} \cdot |I_c| \cdot \varepsilon^n H_d}{\mathrm{Area}(\Omega)}.$$
By Proposition 0(2)–(3), $D = \mathrm{diag}(\varepsilon, 1/\varepsilon)$ preserves $\Gamma$ (with $M_\varepsilon \in \mathrm{SL}_2(\mathbb{Z})$) and has eigenvalues $\varepsilon \in (0, 1)$ and $1/\varepsilon > 1$, so $D$ is a hyperbolic toral automorphism of $\mathbb{T}$. It is strongly mixing on $(\mathbb{T}, \lambda)$: let $\Gamma^* := \{k \in \mathbb{R}^2 : k \cdot \gamma \in \mathbb{Z}\ \forall \gamma \in \Gamma\}$ be the dual lattice and $e_k(x) := e^{2\pi i k \cdot x}$ ($k \in \Gamma^*$) the orthonormal Fourier basis of $L^2(\mathbb{T}, \lambda)$. Since $D = D^T$ preserves $\Gamma$, $D$ preserves $\Gamma^*$ and $e_k \circ D^n = e_{D^n k}$. No nonzero vector $k = (k_1, k_2) \in \Gamma^*$ can lie on a coordinate axis (if $(s, 0) \in \Gamma^*$, then $s = (s, 0)\cdot(1, 1) \in \mathbb{Z}$ and $s\delta = (s, 0)\cdot(\delta, \bar{\delta}) \in \mathbb{Z}$, forcing $s = 0$ since $\delta \notin \mathbb{Q}$; symmetrically $k_2 \neq 0$). Thus for every $k \in \Gamma^* \setminus \{0\}$, $\|D^n k\| \ge \varepsilon^{-n}|k_2| \to \infty$ as $n \to \infty$, so for all $k, \ell \in \Gamma^* \setminus \{0\}$ we have $\langle e_k \circ D^n, e_\ell \rangle = \delta_{D^n k, \ell} = 0$ for large $n$. By density of trigonometric polynomials in $L^2(\mathbb{T}, \lambda)$, $D$ is strongly mixing.

Applying strong mixing to $\mathbf{1}_{R_c}$ and $\mathbf{1}_{R_d}$ (since $f$ agrees with $D$ on $\mathbb{T}$) gives
$$\lim_{n \to \infty} \lambda\big(R_c \cap f^{-n}(R_d)\big) = \lambda(R_c)\,\lambda(R_d) = \frac{|I_c| H_c \cdot |I_d| H_d}{\mathrm{Area}(\Omega)^2} > 0.$$
Hence for each pair $(c, d)$ there exists $N_{cd} \ge 1$ such that $(A(1)^n)_{cd} > 0$ for all $n \ge N_{cd}$. Since there are finitely many cells, setting $N := \max_{c, d} N_{cd}$ gives $(A(1)^n)_{cd} > 0$ for all $c, d$ and all $n \ge N$, so $A(1)$ is primitive. Together with Theorem 1, this verifies all hypotheses of Report 1 Theorem 4.3 and Corollary 4.5. $\square$

---

## Theorem 3 (PROVED). Characteristic-polynomial symmetry $\det(xI - A(y)) = \det(xI - A(1/y))$

**Statement.** *Assume `(A1)–(A3)`. Then:*
1. *For every $x \in \mathbb{C}$ and every $y > 0$,*
   $$\det\big(xI - A(y)\big) = \det\big(xI - A(1/y)\big).$$
2. *For every integer $n \ge 1$, the trace of $A(1)^n$ satisfies*
   $$\mathrm{tr}\big(A(1)^n\big) = \big|N(1 - \varepsilon^n)\big| + 2 + k_n = \varepsilon^{-n} + \varepsilon^n + k_n,$$
   *where $k_n := \big|\{i \in I : D^n m_i = m_i\}\big|$ is the number of marked points fixed by $D^n$ (note $k_n$ is always even).*

*Proof.* Fix an integer $n \ge 1$.

**Step 1: Trace formula and fixed-point map $\pi_{\mathrm{fix}} : \mathcal{B}_n \to \mathrm{Fix}(D^n)$.**
By Theorem 2 Step 1, summing $(A(y)^n)_{cc}$ over all cells $c$ yields
$$\mathrm{tr}\big(A(y)^n\big) = \sum_{\kappa \in \mathcal{B}_n} y^{S_n W(\kappa)},$$
where $\mathcal{B}_n$ is the finite set of all diagonal $n$-step branches $\kappa : c \xrightarrow{n} c$, each corresponding to an open horizontal strip $S_\kappa = I_c \times (v_\kappa, v_\kappa + \varepsilon^n H_c) \subset \mathring{R}_c$ on which $f^n|_{S_\kappa}$ is the affine bijection
$$F_\kappa(u, v) := \big(\varepsilon^n u + \alpha_\kappa,\; \varepsilon^{-n}(v - v_\kappa)\big)$$
onto $J_\kappa \times (0, H_c) \subset \mathring{R}_c$ (with $J_\kappa \subset I_c$). Extend $F_\kappa$ continuously to $\overline{S_\kappa} = \overline{I_c} \times [v_\kappa, v_\kappa + \varepsilon^n H_c]$:
- $u \mapsto \varepsilon^n u + \alpha_\kappa$ is a contraction (factor $\varepsilon^n \in (0, 1)$) of the compact interval $\overline{I_c}$ into $\overline{J_\kappa} \subset \overline{I_c}$, hence has a unique fixed point $u_\kappa = \alpha_\kappa / (1 - \varepsilon^n) \in \overline{J_\kappa} \subset \overline{I_c}$;
- $v \mapsto \varepsilon^{-n}(v - v_\kappa)$ maps $[v_\kappa, v_\kappa + \varepsilon^n H_c]$ bijectively onto $[0, H_c] \supset [v_\kappa, v_\kappa + \varepsilon^n H_c]$, with inverse contraction $v \mapsto v_\kappa + \varepsilon^n v$, hence has a unique fixed point $v^*_\kappa = v_\kappa / (1 - \varepsilon^n) \in [v_\kappa, v_\kappa + \varepsilon^n H_c]$.

Thus $F_\kappa$ has a **unique** fixed point $P_\kappa := (u_\kappa, v^*_\kappa) \in \overline{S_\kappa} \subset \overline{R_c} \subset \overline{\Omega}$. Since $F_\kappa(P) - D^n P \in \Gamma$ is continuous on the connected set $S_\kappa$ and $\Gamma$ is discrete, there is a constant $\gamma_\kappa \in \Gamma$ with $F_\kappa(P) = D^n P + \gamma_\kappa$ on $\overline{S_\kappa}$. Evaluating at $P_\kappa$ gives $D^n P_\kappa - P_\kappa = -\gamma_\kappa \in \Gamma$, so $X_\kappa := \pi_\Gamma(P_\kappa) \in \mathrm{Fix}(D^n)$. This defines a map $\pi_{\mathrm{fix}} : \mathcal{B}_n \to \mathrm{Fix}(D^n)$, $\kappa \mapsto X_\kappa$.

**Step 2: Discontinuity leaves $W^s(B) \cup W^u(B)$ and generic fixed points $\mathrm{Fix}(D^n) \setminus B$.**
Recall $B := \{0\} \cup \{m_i : i \in I\} \subset \mathbb{T}$. By Lemma 1 and Setting §1, $B$ is finite and invariant under both $D$ and $\rho$. For each $b \in B$ with lift $(u_b, v_b)$, let $W^s(b) := \pi_\Gamma(\mathbb{R} \times \{v_b\})$ and $W^u(b) := \pi_\Gamma(\{u_b\} \times \mathbb{R})$ be its horizontal (stable) and vertical (unstable) leaves under $D$, and set $W^s(B) := \bigcup_{b \in B} W^s(b)$ and $W^u(B) := \bigcup_{b \in B} W^u(b)$. Because $D(B) = B$ and $\rho(B) = B$ (with $\rho$ swapping horizontal and vertical leaves), $W^s(B) \cup W^u(B)$ is invariant under both $D$ and $\rho$.

- *All discontinuities lie in $W^s(B) \cup W^u(B)$:*
  1. For $\partial\mathcal{P}$: as shown in Lemma A Step 1, all horizontal boundaries of $\Omega$ (and of every $R_c$) project to $\mathcal{T}_h \subset W^s(0) \subset W^s(B)$. The vertical boundaries of $\mathcal{P}$ lie on $u = 0$ ($W^u(0)$), $u = 1$ ($(1, v) - \Psi(1) = (0, v - 1) \in W^u(0)$), $u = A$ (since $A = 1 - \delta \in \mathcal{O}$, $\Psi(A) = (A, H_1) \in \Gamma$, so $(A, v) - \Psi(A) = (0, v - H_1) \in W^u(0)$), and $u = x_i$ ($W^u(m_i)$). Thus $\pi_\Gamma(\partial\mathcal{P}) \subset W^s(B) \cup W^u(B)$.
  2. For $f$, $f^n$, $W$, and boundaries of the $n$-step strips $S_\kappa$: every floor boundary of $R_c$ lies either on $\partial\mathcal{P}$ (vertical) or on $D^{-1}(\mathcal{T}_h) \subset D^{-1}(W^s(0)) = W^s(0)$ (horizontal). By $D$-invariance, all boundaries of the $n$-step strips $S_\kappa$ and all discontinuities of $f, f^n, W$ lie in a finite union of compact horizontal and vertical segments inside $\bigcup_{r=0}^n D^{-r}(\pi_\Gamma(\partial\mathcal{P})) \subset W^s(B) \cup W^u(B)$; in particular, all discontinuities of $W$ lie in a closed finite-segment set $E_W \subset W^s(B) \cup W^u(B)$ (the boundaries of the 1-step floors $\pi_m$, which include $\pi_\Gamma(\partial\Omega)$).
  3. For $\partial\mathcal{C}$ and $g$: by $\rho$-invariance, $\pi_\Gamma(\partial\mathcal{C}) \subset \pi_\Gamma(\partial\mathcal{P}) \cup \rho(\pi_\Gamma(\partial\mathcal{P})) \subset W^s(B) \cup W^u(B)$. Explicitly, the discontinuities of $g$ inside $\Omega$ lie on $u = x_i$ ($W^u(m_i)$), $v = \bar{x}_i$ ($W^s(m_i)$), $v = k \in \mathbb{Z}$ ($(u, k) - \Psi(k) = (u - k, 0) \in W^s(0)$), and $v = k - x_i$ (since $\bar{x}_{i'} = n_i - x_i$, $(u, k - x_i) - \Psi(x_{i'}) - \Psi(k - n_i) = (u - x_{i'} - k + n_i, 0)$, so $\pi_\Gamma(\mathbb{R} \times \{k - x_i\}) = W^s(m_{i'}) \subset W^s(B)$), plus $\partial\Omega \subset W^s(0) \cup W^u(0)$; thus all discontinuities of $g$ lie in a closed finite-segment set $E_g \subset W^s(B) \cup W^u(B)$.

- *Pointwise `(H)` off $W^s(B) \cup W^u(B)$ (independent of Report 1 Lemma 4.2 and Theorem 4.3):* By items 2–3 and the $(D, \rho)$-invariance of $W^s(B) \cup W^u(B)$, the closed finite-segment set
  $$E_{(H)} := E_W \cup (\rho D)^{-1}(E_W) \cup E_g \cup D^{-1}(E_g)$$
  lies inside $W^s(B) \cup W^u(B)$, and all four functions $W$, $W \circ (\rho D)$, $g$, and $g \circ D$ are locally constant on the open set $\mathbb{T} \setminus E_{(H)}$. Hence every point $Q \in \mathbb{T} \setminus (W^s(B) \cup W^u(B))$ has an open neighborhood inside $\mathbb{T} \setminus E_{(H)}$ on which both sides of `(H)` are constant (with $f = D$ and $\hat{\tau} f = \rho D$ locally). Since Theorem 1 Steps 1–2 establish `(H)` a.e. on $\mathbb{T}$, the two constants must coincide, giving exact pointwise equality
  $$W(Q) + W(\rho D Q) = g(Q) - g(D Q) \qquad \text{for all } Q \in \mathbb{T} \setminus \big(W^s(B) \cup W^u(B)\big),$$
  without invoking Report 1 Lemma 4.2 or Theorem 4.3(i).

- *Intersection with $\mathrm{Fix}(D^n)$:* **Claim:** $\mathrm{Fix}(D^n) \cap (W^s(B) \cup W^u(B)) = \mathrm{Fix}(D^n) \cap B$.
  *Proof:* Suppose $X \in \mathrm{Fix}(D^n) \cap W^s(b)$ for some $b \in B$. Since $B$ is finite and $D$-invariant, there exists an integer $k \ge 1$ such that $D^{kn}(b) = b$. Write $X = b + \pi_\Gamma(s, 0)$ with $s \in \mathbb{R}$. Since $D^{kn}(X) = X$ and $D^{kn}(b) = b$, we have
  $$b + \pi_\Gamma(s, 0) = D^{kn}(X) = b + \pi_\Gamma(\varepsilon^{kn} s, 0),$$
  so $\big((1 - \varepsilon^{kn})s,\, 0\big) \in \Gamma$. Because $\Gamma \cap (\mathbb{R} \times \{0\}) = \{(0, 0)\}$ (Setting §3) and $1 - \varepsilon^{kn} \neq 0$, this forces $s = 0$, hence $X = b \in B$. Symmetrically, if $X \in \mathrm{Fix}(D^n) \cap W^u(b)$, writing $X = b + \pi_\Gamma(0, t)$ gives $\big(0,\, (1 - \varepsilon^{-kn})t\big) \in \Gamma$, forcing $t = 0$ and $X = b \in B$. $\square$

- *Generic fixed points $X \in \mathrm{Fix}(D^n) \setminus B$:* By the claim above, $X \notin W^s(B) \cup W^u(B)$, so by $D$-invariance the entire orbit $\{D^r X : 0 \le r < n\}$ avoids $W^s(B) \cup W^u(B)$, and hence avoids $\pi_\Gamma(\partial\mathcal{P})$ and all boundaries of the $n$-step strips $S_\kappa$. Since $X \notin W^s(0) \cup W^u(0) \supset \pi_\Gamma(\partial\Omega)$, the unique representative $P \in \Omega$ of $X$ lies in $\mathrm{int}(\Omega)$ and is in fact the **unique** representative of $X$ in $\overline{\Omega}$ (excluding any second branch $\kappa'$ with $P_{\kappa'} \in \partial\Omega$). Moreover, $P$ lies in the open interior $S_\kappa$ of a **unique** diagonal branch $\kappa \in \mathcal{B}_n$ (since $f^n(P) = P$, the initial and terminal cells coincide, and $P \notin \overline{S_{\kappa'}}$ for any $\kappa' \neq \kappa$ because the open strips $S_{\kappa'}$ are pairwise disjoint). Thus $P = P_\kappa$ and $|\pi_{\mathrm{fix}}^{-1}(X)| = 1$, with weight $S_n W(\kappa) = \omega(X) := \sum_{r=0}^{n-1} W(D^r X)$.

  Furthermore, $\rho$ restricts to an involution of $\mathrm{Fix}(D^n) \setminus B$: from $\rho D^n = D^{-n} \rho$, $D^n X = X \iff D^{-n}(\rho X) = \rho X \iff D^n(\rho X) = \rho X$, and $\rho(B) = B$. For every $0 \le r < n$, $D^r X \notin W^s(B) \cup W^u(B)$, so the pointwise `(H)` upgrade above gives exact equality:
  $$W(D^r X) + W(\rho D^{r+1} X) = g(D^r X) - g(D^{r+1} X).$$
  Summing over $r = 0, \dots, n - 1$, the right-hand side telescopes to $g(X) - g(D^n X) = 0$. On the left-hand side, $\rho D^{r+1} X = D^{-(r+1)} \rho X = D^{n - 1 - r}(\rho X)$ (using $D^n(\rho X) = \rho X$), which runs through the orbit $\{D^s(\rho X) : 0 \le s < n\}$ once as $r$ runs from $0$ to $n - 1$. Hence
  $$\omega(X) + \omega(\rho X) = 0 \implies \omega(\rho X) = -\omega(X).$$

**Step 3: The origin $0 \in \mathrm{Fix}(D^n)$ — $W \equiv 0$ near $0$ and exact multiplicity $3$.**
- *Representatives of $0$ in $\overline{\Omega}$:* **Claim:** $\overline{\Omega} \cap \Gamma = \{(0, 0),\, (1, 1),\, (A, H_1)\}$.
  *Proof:* Let $\gamma = (a + b\delta,\, a + b\bar{\delta}) \in \overline{\Omega} \cap \Gamma$ ($a, b \in \mathbb{Z}$). Then $v - u = b(\bar{\delta} - \delta) = -b(H_0 + \delta)$. On $\overline{\Omega} = [0, A]\times[0, H_0] \cup [A, 1]\times[0, H_1]$, we have $-1 \le v - u \le H_1 = H_0 + 1$. Since $H_0 > 1$ and $\delta > 0$, we have $H_0 + \delta > 1$ and $2(H_0 + \delta) > H_0 + 1$, forcing $b \in \{0, -1\}$. For $b = 0$, $u = a \in [0, 1]$ gives $(0, 0)$ and $(1, 1)$ (both in $\overline{\Omega}$ since $1 < H_1$). For $b = -1$, $u = a - \delta \in [0, 1]$ forces $a = 1$, giving $(1 - \delta, 1 - \bar{\delta}) = (A, H_1) \in \overline{\Omega}$. $\square$

- *$W \equiv 0$ on a punctured neighborhood of $0$ in $\mathbb{T}$:* Choose $r > 0$ small enough that $r < \min\big(\{\varepsilon A,\, \varepsilon(1 - A),\, \varepsilon(H_0 - 1),\, \varepsilon\} \cup \{x_i,\, 1 - x_i,\, |A - x_i| : i \in I\}\big)$ and $\mathrm{Up} \equiv 0$ on $(1 - r, 1)$ (Theorem 1 Step 2). Evaluate $W$ on all four open quadrants of $B_r = (-r, r)^2$ around $0 \in \mathbb{T}$:
  1. **$Q_1 \cap B_r = (0, r) \times (0, r) \subset \Omega$:** For $(u, v) \in Q_1 \cap B_r$, $D(u, v) = (\varepsilon u, v/\varepsilon) \in (0, A) \times (0, H_0) \subset \Omega$, so $f(u, v) = D(u, v)$ ($j = 0$ steps of $T$) and hence $W(u, v) = 0$.
  2. **$(Q_2 \cup Q_3) \cap B_r \equiv (1 - r, 1) \times (1 - r, 1 + r) \subset \Omega$ (adding $\Psi(1) = (1, 1)$):** For $P = (1 - s, 1 + t)$ with $s \in (0, r)$ and $t \in (-r, r)$, $DP \equiv (-\varepsilon s, t/\varepsilon) \equiv (1 - \varepsilon s, 1 + t/\varepsilon) \pmod{\Gamma}$, and $(1 - \varepsilon s, 1 + t/\varepsilon) \in (A, 1) \times (0, H_1) \subset \Omega$, so $f(P) = (1 - \varepsilon s, 1 + t/\varepsilon)$. By Lemma 2 and Theorem 1 Step 2,
     $$W(P) = F(1 - s) - F(1 - \varepsilon s) - \mathrm{Up}(1 - \varepsilon s) = c - c - 0 = 0.$$
  3. **$Q_4 \cap B_r \equiv (A, A + r) \times (H_1 - r, H_1) \subset \Omega$ (adding $\Psi(A) = (A, H_1)$):** For $P = (A + s, H_1 - t)$ with $s, t \in (0, r)$, $DP \equiv (\varepsilon s, -t/\varepsilon) \equiv (A + \varepsilon s, H_1 - t/\varepsilon) \pmod{\Gamma}$, and $(A + \varepsilon s, H_1 - t/\varepsilon) \in (A, 1) \times (H_0, H_1) \subset \Omega$, so $f(P) = (A + \varepsilon s, H_1 - t/\varepsilon)$. Since $A \notin S$ (Lemma 1 Step 1), $F$ is locally constant at $A$, giving $F(A + s) = F(A + \varepsilon s) = F(A)$. Moreover $R_\delta(A + \varepsilon s) = \{1 - \delta + \varepsilon s + \delta\} = \varepsilon s \in (0, \varepsilon)$, so $J(A + \varepsilon s) = 1$ and $\mathrm{Up}(A + \varepsilon s) = 0$. By Lemma 2,
     $$W(P) = F(A + s) - F(A + \varepsilon s) - \mathrm{Up}(A + \varepsilon s) = F(A) - F(A) - 0 = 0.$$
  Thus $W \equiv 0$ on $\pi_\Gamma\big(B_r \setminus (\{u = 0\} \cup \{v = 0\})\big)$. For any branch $\kappa \in \pi_{\mathrm{fix}}^{-1}(0)$, $P_\kappa \in \overline{S_\kappa}$ has $\pi_\Gamma(P_\kappa) = 0$, so we can pick $P \in S_\kappa$ with $\pi_\Gamma(P) \in \pi_\Gamma\big(B_{\varepsilon^n r} \setminus (\{u = 0\} \cup \{v = 0\})\big)$. Then $D^j(\pi_\Gamma(P)) \in \pi_\Gamma\big(B_r \setminus (\{u = 0\} \cup \{v = 0\})\big)$ for all $0 \le j < n$, giving $W(f^j P) = 0$ for all $j$ and hence $S_n W(\kappa) = 0$.

- *Exact multiplicity $|\pi_{\mathrm{fix}}^{-1}(0)| = 3$:* Any $\kappa \in \pi_{\mathrm{fix}}^{-1}(0)$ has $P_\kappa \in \overline{\Omega} \cap \Gamma = \{(0, 0),\, (A, H_1),\, (1, 1)\}$.
  1. **At $(0, 0)$:** Only the leftmost cell $c_0$ ($I_{c_0} = (0, u_1)$, $H_{c_0} = H_0$) has $(0, 0) \in \overline{R_c}$. For every $(u, v) \in S_{\kappa_0} := I_{c_0} \times (0, \varepsilon^n H_0)$ and every $0 \le j \le n$, $D^j(u, v) = (\varepsilon^j u, \varepsilon^{-j} v) \in I_{c_0} \times (0, H_0) = \mathring{R}_{c_0}$, so $S_{\kappa_0}$ (of height $\varepsilon^n H_0$) is a single diagonal $n$-step strip of $R_{c_0}$ with fixed point $(0, 0)$. Every other strip in $R_{c_0}$ has $v \ge \varepsilon^n H_0 > 0$, so $(0, 0)$ carries **1** branch.
  2. **At $(A, H_1)$:** Since cells left of $A$ have height $H_0 < H_1$, only the cell $c_A^+$ immediately right of $A$ ($I_{c_A^+} = (A, u_+)$, $H_{c_A^+} = H_1$) has $(A, H_1) \in \overline{R_c}$. Because $A \in \mathcal{O}$ and $\varepsilon\mathcal{O} = \mathcal{O}$, we have $\Psi(\varepsilon^j A) \in \Gamma$ for all $j \ge 0$. Hence for every $(A + s, H_1 - t) \in S_{\kappa_A} := I_{c_A^+} \times ((1 - \varepsilon^n) H_1, H_1)$ ($0 < s < u_+ - A$, $0 < t < \varepsilon^n H_1$) and every $0 \le j \le n$,
     $$D^j(A + s, H_1 - t) = \Psi(\varepsilon^j A) + (\varepsilon^j s, -\varepsilon^{-j} t) \equiv (A + \varepsilon^j s,\, H_1 - \varepsilon^{-j} t) \in I_{c_A^+} \times (0, H_1) = \mathring{R}_{c_A^+} \pmod{\Gamma}.$$
     Thus $S_{\kappa_A}$ (height $\varepsilon^n H_1$) is a single diagonal $n$-step strip of $R_{c_A^+}$ with fixed point $(A, H_1)$, and all other strips lie in $v \le (1 - \varepsilon^n) H_1 < H_1$. So $(A, H_1)$ carries **1** branch.
  3. **At $(1, 1)$:** Only the rightmost cell $c_1$ ($I_{c_1} = (u_-, 1)$, $H_{c_1} = H_1 > 2$) has $(1, 1) \in \overline{R_c}$. Since $\Psi(\varepsilon^j) \in \Gamma$ for all $j \ge 0$, for every $(1 - s, 1 + t) \in S_{\kappa_1} := I_{c_1} \times (1 - \varepsilon^n,\; 1 + \varepsilon^n(H_1 - 1))$ ($0 < s < 1 - u_-$, $-\varepsilon^n < t < \varepsilon^n(H_1 - 1)$) and every $0 \le j \le n$,
     $$D^j(1 - s, 1 + t) = \Psi(\varepsilon^j) + (-\varepsilon^j s, \varepsilon^{-j} t) \equiv (1 - \varepsilon^j s,\, 1 + \varepsilon^{-j} t) \in I_{c_1} \times (0, H_1) = \mathring{R}_{c_1} \pmod{\Gamma}.$$
     Notice $0 < 1 - \varepsilon^n < 1 < 1 + \varepsilon^n(H_1 - 1) < H_1$, and the height of $S_{\kappa_1}$ is $\varepsilon^n H_1$. Thus $S_{\kappa_1}$ is a single diagonal $n$-step strip of $R_{c_1}$ with fixed point $(1, 1)$, and because $v = 1$ lies in the **strict $v$-interior** of $S_{\kappa_1}$, no other strip of $R_{c_1}$ contains $(1, 1)$ in its closure. So $(1, 1)$ carries **1** branch.

  Combining the three points yields $|\pi_{\mathrm{fix}}^{-1}(0)| = 1 + 1 + 1 = 3$.

**Step 4: Marked points $m_i \in \mathrm{Fix}(D^n)$ — local constancy of $W$, multiplicity $2$, and $\omega(m_{i'}) = -\omega(m_i)$.**

- *(a) Local constancy (hence continuity) of $W$ at every $m_i$ ($i \in I$):* Fix $i \in I$, and let $j \in I$ be the index with $D m_i = m_j$ (Lemma 1); then $w_j = w_i$ and $\Psi(x_i), \Psi(x_j) \in \mathrm{int}(\Omega)$. We first inspect $J(U) = D_* C - C$ (Lemma A) in a small open neighborhood $V_j \subset \pi_\Gamma(\mathrm{int}(\Omega))$ of $m_j$:
  - All horizontal segments of $D_* C - C$ lie on $\mathcal{T}_h \subset W^s(0)$, which avoids $m_j$ by the Leaf Fact (since $m_j \neq 0$).
  - All vertical segments of $D_* C - C$ lie on $W^u(0)$ or $W^u(m_k)$ ($k \in I$). Since the points $\{0\} \cup \{m_k : k \in I\} \subset \pi_\Gamma(\Psi(K))$ are pairwise distinct (Lemma 1), their vertical leaves are pairwise disjoint by the Leaf Fact. Hence only the vertical leaf $W^u(m_j) = W^u(D m_i)$ meets $V_j$ (for $V_j$ sufficiently small).
  - On $W^u(m_j)$ (which is injectively immersed in $\mathbb{T}$, so no segment wraps back to $m_j$), $D_* C - C$ consists of exactly two downward segments starting at $m_j$: $+w_i [D\Psi(x_i) \to (\varepsilon x_i, 0)]$ (descending from $m_j$ by length $\bar{x}_i / \varepsilon > 0$) and $-w_j [\Psi(x_j) \to (x_j, 0)]$ (descending from $m_j$ by length $\bar{x}_j > 0$). Choosing $V_j$ of vertical radius $< \min(\bar{x}_j, \bar{x}_i/\varepsilon)$, both vanish above $m_j$, while below $m_j$ their coefficients sum to $w_i - w_j = 0$!
  Hence $J(U)|_{V_j} = 0$, so by `(J1)`, $U(u, v) = \mathrm{Up}(u)$ takes the same constant value on both sides of $u = x_j$ inside $V_j$. Moreover, since $x_j \notin \mathcal{O}$ (Lemma 1 Step 1), the orbit $\{R_\delta^r(x_j) : r \ge 0\}$ avoids $\{0, \varepsilon, \varepsilon A\} \subset \mathcal{O}$, so $J(u)$ is constant near $x_j$; by right-continuity of $F$, $\mathrm{Up}(x_j) = \mathrm{Up}(x_j^+) = \mathrm{Up}(x_j^-)$, so $U$ is **identically constant** on the full open neighborhood $V_j$ of $m_j$.

  Now choose a small open neighborhood $V_i \subset D^{-1}(V_j) \cap \pi_\Gamma(\mathrm{int}(\Omega))$ of $m_i$ (avoiding $u = A$ and all $u = x_k$ for $k \neq i$). Note that by the leaf disjointness above, $V_j$ already avoids $u = x_k$ for all $k \neq j$. On $V_i$, $f(u, v) = (\varepsilon u + c_1, \varepsilon^{-1} v + c_2) \in V_j \subset \mathrm{int}(\Omega)$ maps $x_i$ to $x_j$ preserving left/right sides (since $\varepsilon > 0$), and $U \circ f \equiv U(m_j)$ is identically constant. By the exact $\Omega$-identity of Lemma 2(2), $W = \varphi - \varphi \circ f - U \circ f$:
  - for $u \ge x_i$ in $V_i$: $W(u, v) = F(x_i^+) - F(x_j^+) - U(m_j)$;
  - for $u < x_i$ in $V_i$: $W(u, v) = F(x_i^-) - F(x_j^-) - U(m_j) = (F(x_i^+) - w_i) - (F(x_j^+) - w_j) - U(m_j) = F(x_i^+) - F(x_j^+) - U(m_j)$ (since $w_j = w_i$).
  Therefore **$W$ is identically constant (equal to $W(m_i)$) on the full open neighborhood $V_i$ of $m_i$**!

- *(b) Exact multiplicity $|\pi_{\mathrm{fix}}^{-1}(m_i)| = 2$ for every $m_i \in \mathrm{Fix}(D^n)$:* Fix $i \in I$ with $D^n m_i = m_i$, and write $m_{i_r} := D^r m_i$ ($0 \le r \le n$, $i_0 = i_n = i$). By the Leaf Fact, $m_i \notin W^s(0) \cup W^u(0) \supset \pi_\Gamma(\partial\Omega)$, so $\Psi(x_i) = (x_i, \bar{x}_i) \in \mathrm{int}(\Omega)$ is the **unique** representative of $m_i$ in $\overline{\Omega}$. Since $x_i \in S \subset (0, 1) \setminus \{A\}$ separates two adjacent cells $c_i^-$ (left of $x_i$) and $c_i^+$ (right of $x_i$) with equal height $H_{c_i^\pm} = H(x_i) > \bar{x}_i > 0$, we have $\Psi(x_i) \in \overline{R_c}$ if and only if $c \in \{c_i^-, c_i^+\}$.

  Pick $\eta > 0$ small enough that for every $0 \le r \le n$, $(x_{i_r} - \eta, x_{i_r}) \subset I_{c_{i_r}^-}$, $(x_{i_r}, x_{i_r} + \eta) \subset I_{c_{i_r}^+}$, $(\bar{x}_{i_r} - \eta, \bar{x}_{i_r} + \eta) \subset (0, H(x_{i_r}))$, and the open box $(x_{i_r} - \eta, x_{i_r} + \eta) \times (\bar{x}_{i_r} - \eta, \bar{x}_{i_r} + \eta)$ projects into $V_{i_r}$. Consider the open half-boxes
  $$U_i^+ := (x_i, x_i + \eta) \times (\bar{x}_i - \varepsilon^n \eta,\, \bar{x}_i + \varepsilon^n \eta) \subset \mathring{R}_{c_i^+}, \qquad U_i^- := (x_i - \eta, x_i) \times (\bar{x}_i - \varepsilon^n \eta,\, \bar{x}_i + \varepsilon^n \eta) \subset \mathring{R}_{c_i^-}.$$
  For every $P = (x_i + s, \bar{x}_i + t) \in U_i^+$ ($0 < s < \eta$, $|t| < \varepsilon^n \eta$) and every $0 \le r \le n$,
  $$D^r P \equiv (x_{i_r} + \varepsilon^r s,\, \bar{x}_{i_r} + \varepsilon^{-r} t) \in (x_{i_r}, x_{i_r} + \eta) \times (\bar{x}_{i_r} - \eta, \bar{x}_{i_r} + \eta) \subset \mathring{R}_{c_{i_r}^+} \pmod{\Gamma}$$
  (since $\varepsilon^r > 0$ preserves $s > 0$ and $|\varepsilon^{-r} t| < \varepsilon^{n-r} \eta \le \eta$). Thus $f^r(U_i^+) \subset \mathring{R}_{c_{i_r}^+}$ for all $0 \le r \le n$, avoiding $\partial\mathcal{P}$; since $i_n = i$, the connected set $U_i^+$ lies inside a **single** diagonal $n$-step strip $S_{\kappa_i^+} \subset R_{c_i^+}$ with fixed point $P_{\kappa_i^+} = \Psi(x_i)$. Because $S_{\kappa_i^+}$ is full-width in $R_{c_i^+}$, its $v$-interval contains $(\bar{x}_i - \varepsilon^n \eta, \bar{x}_i + \varepsilon^n \eta)$, so $\bar{x}_i$ lies in its **strict $v$-interior**; hence no other $n$-step strip in $R_{c_i^+}$ contains $\Psi(x_i)$ in its closure. Symmetrically, $U_i^-$ determines a unique diagonal $n$-step strip $S_{\kappa_i^-} \subset R_{c_i^-}$ with $P_{\kappa_i^-} = \Psi(x_i)$ and no other strip in $R_{c_i^-}$ meets $\Psi(x_i)$. Since $c_i^- \neq c_i^+$, $\pi_{\mathrm{fix}}^{-1}(m_i) = \{\kappa_i^-, \kappa_i^+\}$ has size **2**. Moreover, for $P \in U_i^\pm$, $f^r(P) \in V_{i_r}$ for all $0 \le r < n$, so by (a) both branches carry the same weight
  $$S_n W(\kappa_i^\pm) = \sum_{r=0}^{n-1} W(m_{i_r}) =: \omega(m_i).$$

- *(c) Pairing $m_i \leftrightarrow m_{i'}$ and $\omega(m_{i'}) = -\omega(m_i)$ without evaluating `(H)` at a discontinuity of $g$:* Since $D^n m_i = m_i$ and $\rho D^n = D^{-n}\rho$, we have $D^{-n} m_{i'} = \rho(D^n m_i) = m_{i'}$, so $m_{i'} \in \mathrm{Fix}(D^n)$. Because $i' \neq i$ (Setting §1) and the marked points are distinct (Lemma 1), $m_{i'} \neq m_i$ (so $k_n$ is always even).

  Since $g \in \mathcal{S}(\mathbb{T})$, its discontinuity locus $E_g \subset W^s(B) \cup W^u(B)$ (Step 2) is a finite union of compact horizontal and vertical segments. In a small chart around $m_i$, the only horizontal or vertical segments meeting $m_i$ lie on the axes $W^s(m_i)$ and $W^u(m_i)$ (by the Leaf Fact). Hence there exists $\delta_0 > 0$ such that the **open upper-right quadrant box**
  $$Q^+_{\delta_0}(m_i) := \big\{m_i + \pi_\Gamma(s, t) : 0 < s < \delta_0,\; 0 < t < \delta_0\big\}$$
  is completely disjoint from $E_g$, so $g$ takes a constant value $g_+$ on $Q^+_{\delta_0}(m_i)$. Choose $\delta_1 \in (0, \delta_0)$ small enough that $\{m_k + \pi_\Gamma(a, b) : |a| < \delta_1,\, |b| < \delta_1\} \subset V_k$ for every $k \in I$.

  Because $W^s(B) \cup W^u(B)$ is a finite union of leaves (Lebesgue measure $0$), we may pick a point
  $$P := m_i + \pi_\Gamma(s, t) \notin W^s(B) \cup W^u(B) \qquad \text{with } 0 < s < \delta_1,\; 0 < t < \varepsilon^n \delta_1.$$
  Then for every $r \in \{0, 1, \dots, n - 1\}$:
  1. $D^r P \notin W^s(B) \cup W^u(B)$ (by $D$-invariance), so Step 2 gives exact pointwise equality of `(H)`:
     $$W(D^r P) + W(\rho D^{r+1} P) = g(D^r P) - g(D^{r+1} P).$$
  2. $D^r P = m_{i_r} + \pi_\Gamma(\varepsilon^r s,\, \varepsilon^{-r} t)$ has $0 < \varepsilon^r s < \delta_1$ and $0 < \varepsilon^{-r} t < \varepsilon^{n-r}\delta_1 < \delta_1$, so $D^r P \in V_{i_r}$, hence $W(D^r P) = W(m_{i_r})$ by (a).
  3. $\rho D^{r+1} P = m_{i'_{r+1}} + \pi_\Gamma(-\varepsilon^{-(r+1)} t,\, -\varepsilon^{r+1} s)$ has $0 < \varepsilon^{-(r+1)} t < \varepsilon^{n - (r+1)} \delta_1 \le \delta_1$ and $0 < \varepsilon^{r+1} s < \delta_1$, so $\rho D^{r+1} P \in V_{i'_{r+1}}$, hence $W(\rho D^{r+1} P) = W(m_{i'_{r+1}})$ by (a).
  4. Both $P = m_i + \pi_\Gamma(s, t)$ and $D^n P = m_i + \pi_\Gamma(\varepsilon^n s,\, \varepsilon^{-n} t)$ satisfy $0 < \varepsilon^n s < s < \delta_1 < \delta_0$ and $0 < t < \varepsilon^{-n} t < \delta_1 < \delta_0$, so **both $P$ and $D^n P$ lie in the same open quadrant $Q^+_{\delta_0}(m_i)$**, giving $g(P) = g_+ = g(D^n P)$!

  Summing `(H)` from $r = 0$ to $n - 1$ telescopes the right-hand side to $g(P) - g(D^n P) = 0$. On the left-hand side, $m_{i'_{r+1}} = \rho(D^{r+1} m_i) = D^{-(r+1)} m_{i'} = D^{n - 1 - r} m_{i'}$ runs through the $D$-orbit of $m_{i'}$ once as $r$ runs from $0$ to $n - 1$. Therefore
  $$\omega(m_i) + \omega(m_{i'}) = \sum_{r=0}^{n-1} W(m_{i_r}) + \sum_{r=0}^{n-1} W(m_{i'_{r+1}}) = g(P) - g(D^n P) = 0,$$
  proving $\omega(m_{i'}) = -\omega(m_i)$.

**Step 5: Trace symmetry and Newton's identities.**
Partitioning $\mathcal{B}_n$ over the fibers of $\pi_{\mathrm{fix}} : \mathcal{B}_n \to \mathrm{Fix}(D^n)$ via Steps 2–4 gives, for every $n \ge 1$ and every $y > 0$:
$$\mathrm{tr}\big(A(y)^n\big) = 3 \cdot y^0 + \sum_{\substack{i \in I \\ D^n m_i = m_i}} 2\, y^{\omega(m_i)} + \sum_{X \in \mathrm{Fix}(D^n) \setminus B} y^{\omega(X)}.$$
Replacing $y$ by $1/y$ and re-indexing the two sums by the involutions $i \mapsto i'$ (with $\omega(m_{i'}) = -\omega(m_i)$) and $X \mapsto \rho X$ (with $\omega(\rho X) = -\omega(X)$) leaves every term unchanged:
$$\mathrm{tr}\big(A(y)^n\big) = \mathrm{tr}\big(A(1/y)^n\big) \qquad \text{for all } n \ge 1,\ y > 0.$$
Let $d := |\mathcal{P}|$ be the dimension of $A(y)$, and write $\det(xI - A(y)) = x^d + \sum_{k=1}^d (-1)^k e_k(y) x^{d-k}$ and $p_n(y) := \mathrm{tr}(A(y)^n)$. By Newton's identities over $\mathbb{C}$ (characteristic $0$),
$$k\, e_k(y) = \sum_{j=1}^k (-1)^{j-1} e_{k-j}(y)\, p_j(y) \qquad (1 \le k \le d,\ e_0(y) := 1).$$
Since $p_n(y) = p_n(1/y)$ for $1 \le n \le d$, induction on $k$ yields $e_k(y) = e_k(1/y)$ for all $1 \le k \le d$, and hence $\det(xI - A(y)) = \det(xI - A(1/y))$ for all $x \in \mathbb{C}$ and $y > 0$.

**Step 6: Exact branch-count identity.**
Setting $y = 1$ in the trace decomposition of Step 5 yields
$$\mathrm{tr}\big(A(1)^n\big) = 3 + 2 k_n + \big(|\mathrm{Fix}(D^n)| - 1 - k_n\big) = |\mathrm{Fix}(D^n)| + 2 + k_n.$$
In the $\mathbb{Z}$-basis $\{1, \delta\}$ of $\mathcal{O}$, $D^n$ acts on $\mathbb{T} \cong \mathbb{R}^2/\mathbb{Z}^2$ by $M_\varepsilon^n \in \mathrm{SL}_2(\mathbb{Z})$ (Proposition 0(2)–(3)), so $\mathrm{Fix}(D^n) = \ker(I - M_\varepsilon^n \text{ on } \mathbb{R}^2/\mathbb{Z}^2)$ has cardinality
$$|\mathrm{Fix}(D^n)| = \big|\det(I - M_\varepsilon^n)\big| = \big|(1 - \varepsilon^n)(1 - \varepsilon^{-n})\big| = \big|N(1 - \varepsilon^n)\big| = \varepsilon^{-n} + \varepsilon^n - 2.$$
Therefore $\mathrm{tr}(A(1)^n) = |N(1 - \varepsilon^n)| + 2 + k_n = \varepsilon^{-n} + \varepsilon^n + k_n$. $\square$

---

## Checks

The following workspace scripts (exact $\mathbb{Q}(\sqrt{D})$ arithmetic unless marked float) provide independent numerical corroboration of the proved results above:
- `s1_space`: the weights satisfying `(H)` form a 1-dimensional nullspace, namely the true weights (`13/5`, `11/5`, `7/2`).
- `s2_reform`: the reformulation's nullspace is exactly the true weights.
- `s3_single`: negative result; the single-structure split fails.
- `s4_connectors`: `(A5)` holds in 10 cases, including Galois pairs.
- `s5_jumps` (float): Lemma A, Lemma B, and the identity give 0 mismatches in 13 cases, on 400 random paths each.
- `s5_controls`: negative controls fail as predicted (dropping the $c$-term gives 91 and 22 mismatches for `7/2`; replacing $\rho_* C$ by $-\rho_* C$ gives 58 and 65).
- `s6_find`: Galois pairs violating `(A5)` all have $n_0 > 0$ (consistent with Lemma 1).
- `s7_count`: $D$ permutes the marked points, and Theorem 3's formula $\mathrm{tr}(A(1)^n) = |N(1 - \varepsilon^n)| + 2 + k_n$ matches the `t4` branch counts (e.g., `7/2`: $44 + 2 + 2 = 48$ for $n = 1$, $2112 + 2 + 2 = 2116$ for $n = 2$; `11/5`: $3 + 2 + 0 = 5$, $21 + 2 + 0 = 23$; `13/5`: $23 + 2 + 0 = 25$, $621 + 2 + 0 = 623$).

---

## Gaps

All results in Report 2 (Lemmas 1, 2, A, B and Theorems 1, 2, 3, together with Proposition 0, Proposition 1, and Corollary 1.1) are now **PROVED** unconditionally under `(A1)–(A3)` (with reduced jump set in `(A2)`), regardless of the sign convention $F$ vs. $-F$. The status of `(A3)` and the remaining open problems beyond `(A1)–(A3)` are:

1. **Status of `(A3)` — RESOLVED separately on the $a + 1/a = r$ family; GAP / CONJECTURE for general Galois pairs.** Hypothesis `(A3)` is not proved within this report, but has now been proved separately for every non-integer $r = p/q > 2$ ($\gcd(p, q) = 1$) with $p^2 - 4q^2$ non-square in `selfsimilarity.md` (Corollary 4.2), with scale $\varepsilon_0$ equal to the fundamental totally positive unit $< 1$ of the order $\mathbb{Z} + \mathbb{Z}\delta$ (and holds trivially for integer $r = p \ge 3$, where $I = \emptyset$, $F \equiv 0$, and $\varepsilon_0 = 1/a$). Combined with Theorems 1–3 here, all conclusions become unconditional on that entire $a + 1/a = r$ family. Proving `(A3)` for general Galois pairs satisfying `(A1)`, `(A2)`, and `(A5)` (beyond the cases verified in Report 1) remains open.
2. **GAP / CONJECTURE — Cases with $n_0 > 0$.** General Galois pairs violating `(A5)` necessarily have pre-period $n_0 > 0$ (by Lemma 1). Extending Theorems 1–3 to $n_0 > 0$ requires formulating the level-$n_0$ tower fundamental domain $\Omega^{(n_0)}$, an adapted involution $\hat{\tau}^{(n_0)}$, and a corresponding coboundary potential $g^{(n_0)}$.
3. **GAP / CONJECTURE — Non-Galois $\tau$-duality.** Extending the 2D framework, jump-chain identity, and characteristic-polynomial symmetry to non-Galois $\tau$-dual pairs (where $x^*_i = \{\tau x_i\}$ is not given by Galois conjugation of a single quadratic pair) is not treated here.
