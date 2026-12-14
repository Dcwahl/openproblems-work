# Referee Report

*Gemini (gemini-4-neon-xhigh) referee of the first version of coboundary.md (then called REPORT2). Verdict MAJOR; all issues were addressed in the revision. File names have changed since: REPORT2.md -> coboundary.md (earlier version); report1_full.txt -> framework.md.*


**Manuscripts reviewed:** [REPORT2.md](../symmetry/coboundary.md) (new proofs) and [report1_full.txt](../symmetry/framework.md) (framework, Lemmas 2.x–4.x, numerical checks [s1_space.py](../scripts/experiments/symmetry/)–[s7_count.py](../scripts/experiments/symmetry/)).

## Verdict: **MAJOR**

**Overall assessment.** The main results of [REPORT2.md](../symmetry/coboundary.md) (Lemmas 1, 2, A, B and Theorems 1, 2, 3) are **mathematically true** under the intended hypotheses, and the central ideas—the jump-chain calculus on $\mathbb{T}=\mathbb{R}^2/\Gamma$, the leaf-fact cancellation in Lemma A, the sign flip from orientation-reversing $\rho$ in `(J3)`, the evaluation at quadrant $Q_2$ near $0$, mixing of $D$ for primitivity, and the periodic-orbit boundary trace analysis for Theorem 3—are **sound, non-circular, and genuinely elegant**.

However, [REPORT2.md](../symmetry/coboundary.md) is currently an extended proof outline rather than a complete proof. It requires **major revision** to fix (i) missing hypotheses needed for Lemma 1 and Theorem 3, (ii) a circular/unjustified step in the written proof of Lemma 1, and (iii) substantial unproved, nontrivial claims in Lemma B, Theorem 1 (abstract version), and especially Theorem 3.

---

## Numbered List of Issues

### Issue 1 — Missing hypotheses in `(A2)` and Lemma 1 (unreduced multiset, $x_i \in K$, and `(A1)`)
- **Severity:** **Major**
- **Location:** [REPORT2.md](../symmetry/coboundary.md), [REPORT2.md](../symmetry/coboundary.md); [report1_full.txt](../symmetry/framework.md).
- **Criticism:**
  1. Lemma 1 is stated as "`(A2) + (A3) ⟹ D_*μ = μ and (A5)`", omitting `(A1)`. Hypothesis `(A1)` is used both to ensure $H_0 > 1 > 0$ and to deduce $\tau(\delta) = \delta - m_0 \equiv \delta \pmod{\mathbb{Z}}$ (so $\tau(A) \equiv A$ and no jump of $F$ can occur on $\mathcal{O}$).
  2. In [report1_full.txt](../symmetry/framework.md), `{(x_i, w_i)}` is called a *multiset*, and neither report requires the $x_i$ to be distinct with $w_i \neq 0$. If cancelling pairs $(x_0, +1), (x_0, -1), (\{\tau x_0\}, -1), (\{\tau x_0\}, +1)$ are included at any $x_0 \in (0,1)\cap K$ with $\bar{x}_0 < 0$ (or at $x_0 = A$, where $\bar{A} = H_1 \notin \mathbb{Z}$ and $\{\tau A\} = A$), $F$ is unchanged so `(A1)–(A3)` still hold, while `(A5)` fails for $x_0$ and Theorem 3's set $B = \{0\} \cup \{m_i\}$ includes extraneous points not preserved by $D$.
  3. Neither report explicitly states $x_i \in K$ (used by the Leaf Fact) or $\delta \in (0,1)$ in [REPORT2.md](../symmetry/coboundary.md).
- **Suggested fix:** State explicitly in the hypotheses that $\delta \in (0,1) \cap K$, that `{(x_i, w_i)}` is the **reduced** set of nonzero jumps of $F$ (distinct $x_i \in (0,1)\cap K$, $w_i \neq 0$; note $x_i = 0$ is already excluded by $\bar{x}_i \notin \mathbb{Z}$), and include `(A1)` in the hypothesis of Lemma 1.

---

### Issue 2 — Circular/unjustified steps in Lemma 1 (distinct leaves, origin's leaf, strict positivity, and `(A5)`)
- **Severity:** **Major**
- **Location:** [REPORT2.md](../symmetry/coboundary.md):
  > "2. $\mathcal{R}F$ jumps by $w_j$ on the leaf of $D^{-1}m_j$. Distinct $j$ give distinct leaves, and there are no jumps on the origin's leaf. Hence $D$ permutes the marked points, preserving weights.
  > 3. Iterating gives $\bar{x}_i = \varepsilon^n(\bar{x}_i + e)$ with $e \ge 0$, so $\bar{x}_i > 0$.
  > 4. For large $n$ there are no $\mathcal{T}_h$ points between $(x_i,0)$ and $m_i$, which gives (A5)."
- **Criticism:**
  1. **"Distinct $j$ give distinct leaves" is circular as written.** The Leaf Fact guarantees only that distinct points $m_j \neq m_k$ in $\mathbb{T}$ lie on distinct leaves. A priori, two distinct $x_j, x_k \in (0,1)$ could satisfy $x_j - x_k \in \mathcal{O}$ (i.e., lie in the same $R_\delta$-orbit), giving $m_j = m_k$ and the *same* leaf. Distinctness of the $m_j$ follows only *after* `(A5)` places all $\Psi(x_j)$ inside the fundamental domain $\Omega$.
  2. **"There are no jumps on the origin's leaf" is unjustified.** At $y = A$ (which lies on the origin's leaf since $A = 1-\delta \in \mathcal{O}$), the return time $h(\varepsilon y)$ jumps from $h_0$ to $h_1 = h_0 - b > h_0$ (where $\varepsilon = a + b\delta$, $b < 0$), giving $\mathcal{R}F(A^+) - \mathcal{R}F(A^-) = S_0 := \sum_{m=0}^{|b|-1} F(R^m(\varepsilon))$ and $\mathcal{R}F(0^+) - \mathcal{R}F(1^-) = -S_0$. That $S_0 = 0$ is not automatic a priori; it must be deduced from $\mathcal{R}F = F$ plus the fact that $F$ has no jump at $A$ (since $x \in \mathcal{O} \implies \{\tau x\} = \{x\}$, forcing $w = 0$ by `(A1)+(A2)`) or at $0$ (since $x_i \in (0,1)$ and $\sum w_i = 0$).
  3. **Step 3 gives only $\bar{x}_i \ge 0$.** From $\bar{x}_i = \varepsilon^n(\bar{x}_i + e)$ with $e \ge 0$, one gets $\bar{x}_i = \frac{\varepsilon^n e}{1-\varepsilon^n} \ge 0$; strict inequality $\bar{x}_i > 0$ requires citing $\bar{x}_i \notin \mathbb{Z}$ from `(A2)`.
  4. **Step 4 is only a sketch.** It omits why $(0, \bar{x}_i - \varepsilon^n \bar{x}_i]$ misses $\mathcal{T}_h$ (using $\mathcal{T}_h \subset D^{-1}\mathcal{T}_h$ and $k < h$), why the remaining top sliver of length $\varepsilon^n \bar{x}_i$ misses $\mathcal{T}_h$ for large $n$ (requiring $m_i \notin \overline{\mathcal{T}_h}$ via the Leaf Fact and $m_i \neq 0$), and why missing $\mathcal{T}_h$ on $(0, \bar{x}_i]$ is equivalent to $\bar{x}_i < H(x_i)$.
- **Suggested fix:**
  - First note from `(A1)+(A2)` that for every $x \in \mathcal{O}$, $\{\tau x\} = \{x\}$, so $S := \mathrm{supp}(\Delta F) \subset (0,1)\setminus\mathcal{O}$ (in particular $0, A \notin S$, which combined with $\mathcal{R}F = F$ forces $S_0 = 0$).
  - Define $\Phi : (0,1)\setminus\mathcal{O} \to (0,1)\setminus\mathcal{O}$ by writing $x = R^k(\varepsilon y)$ with unique $y = \Phi(x) \in (0,1)\setminus\mathcal{O}$ and $0 \le k < h(\varepsilon y)$ (Kakutani tower bijection over $[0,\varepsilon)$). Then $\Delta(\mathcal{R}F)(y) = \sum_{x \in S:\,\Phi(x)=y} \Delta(F)(x)$. Since $\mathcal{R}F = F$, every $y \in S$ must lie in $\Phi(S)$, i.e. $S \subset \Phi(S)$. Because $S$ is finite, $\Phi|_S : S \to S$ is a **bijection** preserving weights ($\Delta F(\Phi(x)) = \Delta F(x)$), without ever needing the $m_j$ to be distinct beforehand.
  - For $y = \Phi(x)$ with $x = R^k(\varepsilon y) = \varepsilon y + k\delta - l$, Galois conjugation gives $\bar{x} = \bar{y}/\varepsilon - e(x)$ where $e(x) = \sum_{r=0}^{k-1} H(R^r(\varepsilon y)) \ge 0$, so $\bar{y} = \varepsilon(\bar{x} + e(x))$. Furthermore, Lemma 2.3(a) gives $e(x) + H(x) \le \sum_{r=0}^{h(\varepsilon y)-1} H(R^r(\varepsilon y)) = H(y)/\varepsilon$, whence
    $$\bar{y} - H(y) \le \varepsilon(\bar{x} - H(x)).$$
  - Iterating both inequalities along a $\Phi$-cycle of length $n$ yields $\bar{x}_i \ge 0$ (hence $\bar{x}_i > 0$ since $\bar{x}_i \notin \mathbb{Z}$) and $\bar{x}_i \le H(x_i)$ (strict since $H(x_i) \in \{-\bar{\delta}, 1-\bar{\delta}\}$ would force $x_i = -\delta \notin (0,1)$ or $x_i = A \in \mathcal{O}$). This proves `(A5)` in two lines (completely bypassing Step 4), whence $\Psi(S) \subset \mathrm{int}(\Omega)$, so the $m_i$ are automatically distinct and $D_* \mu = \mu$.

---

### Issue 3 — Substantial unproved boundary arguments in Theorem 3
- **Severity:** **Major**
- **Location:** [REPORT2.md](../symmetry/coboundary.md):
  > "2. All discontinuities lie on the stable and unstable leaves of $B = \{0\} \cup \{m_i\}$. So each $X \in \mathrm{Fix}(D^n) \setminus B$ gives exactly one branch, and (H) holds along its orbit. Telescoping gives $\omega(\rho X) = -\omega(X)$.
  > 3. At the origin, $W \equiv 0$ on a punctured neighbourhood, so its weight is $y^0$.
  > 4. Marked points: $W$ is continuous at $m_i$, each $m_i$ carries 2 branches, and $\omega(m_{i'}) = -\omega(m_i)$."
- **Criticism:** Almost all the subtle steps in Theorem 3 are asserted without proof:
  1. **Step 1:** No proof is given that each $n$-step diagonal branch $\kappa$ has a unique fixed point $X_\kappa \in \mathrm{Fix}(D^n)$ (via affine contraction/expansion on $\overline{R_\kappa}$).
  2. **Step 2:** It is not verified that all discontinuities of $f, W, g, \partial\mathcal{P}$ lie on $W^s(B) \cup W^u(B)$ (notably $u = A \in W^u(0)$ since $A \in \mathcal{O}$, and $v = k - x_i \in W^s(m_{i'})$ since $(u, k - x_i) - \Psi(x_{i'}) - \Psi(k - n_i) = (u - x_{i'} - k + n_i, 0)$). Crucially, it is not proved that $\mathrm{Fix}(D^n) \cap (W^s(B) \cup W^u(B)) = \mathrm{Fix}(D^n) \cap B$.
  3. **Step 3 (Origin):** "`W ≡ 0` on a punctured neighbourhood" is stated without proof, and the multiplicity `3` (used implicitly in Step 6's `+ 2`) is never proved or even mentioned in Step 3. (Note: the exact multiplicity $3$ is actually *not* needed for $\mathrm{tr}\,A(y)^n = \mathrm{tr}\,A(1/y)^n$ once $W \equiv 0$ near $0$, since any number of $y^0$ terms is symmetric, though it is needed for Step 6's branch-count identity.)
  4. **Step 4 (Marked points):** Three nontrivial statements are left completely unproved:
     - *Continuity of $W$ at $m_i$:* Both $\varphi$ and $\varphi \circ D$ jump across $u = x_i$! Showing that $W = \varphi - \varphi \circ D - U \circ D$ is continuous (in fact locally constant!) near $m_i$ requires an exact cancellation between $\varphi$, $\varphi \circ D$, and $U \circ D$.
     - *Multiplicity $2$ at every $m_i \in \mathrm{Fix}(D^n)$:* This **is** strictly required for the trace symmetry (to ensure $m_i$ and $m_{i'}$ carry equal multiplicities), and requires `(A5)` and $D$-invariance of $\{m_i\}$.
     - *$\omega(m_{i'}) = -\omega(m_i)$:* Because **$g$ is discontinuous at $m_i$** (jumping across both $u = x_i$ and $v = \bar{x}_i$), one **cannot** evaluate `(H)` directly at $m_i$ to telescope!
- **Suggested fix:** Insert the missing arguments explicitly:
  - *Step 1:* On the closure $\overline{R_\kappa} = \overline{I_c} \times [v_\kappa, v_\kappa + \varepsilon^n H_c]$ of an $n$-step diagonal branch, the affine extension of $f^n|_{R_\kappa}$ contracts $u$ by $\varepsilon^n$ into $\overline{I_c}$ and expands $v$ by $1/\varepsilon^n$ from $[v_\kappa, v_\kappa + \varepsilon^n H_c]$ onto $[0, H_c]$, yielding a unique fixed point $P_\kappa \in \overline{R_\kappa}$ and $X_\kappa = P_\kappa \bmod \Gamma \in \mathrm{Fix}(D^n)$.
  - *Step 2:* Prove $\mathrm{Fix}(D^n) \cap (W^s(B) \cup W^u(B)) = \mathrm{Fix}(D^n) \cap B$: if $X \in \mathrm{Fix}(D^n) \cap W^s(b)$ for $b \in B$, choose $k \ge 1$ with $D^{kn}(b) = b$ (possible since $B$ is finite and $D$-invariant by Lemma 1); then $\mathrm{dist}_{W^s}(X,b) = \mathrm{dist}_{W^s}(D^{rkn}X, D^{rkn}b) = \varepsilon^{rkn}\mathrm{dist}_{W^s}(X,b) \to 0$, so $X = b$ (and symmetrically for $W^u(b)$ using $D^{-rkn}$). Also check $\rho(\mathrm{Fix}(D^n)\setminus B) = \mathrm{Fix}(D^n)\setminus B$ via $\rho D^n = D^{-n}\rho$ and $\rho(B) = B$.
  - *Step 3:* Check $W \equiv 0$ on all four quadrants around $0$ in $\mathbb{T}$:
    - $Q_1$: $(0^+, 0^+) \in \Omega$ has $j = 0$, so $W = 0$;
    - $Q_2, Q_3$: $(1^-, 1^\pm) \in \Omega$ satisfy $W = F(1^-) - F(1^-) - \mathrm{Up}(1^-) = 0$ (from Theorem 1, Step 2);
    - $Q_4$: $(A^+, H_1^-) \in \Omega$ satisfies $W = F(A^+) - F(A^+) - \mathrm{Up}(A^+) = 0$ because $R(A^+) = 0^+ \in [0,\varepsilon)$ gives $J(A^+) = 1$, hence $\mathrm{Up}(A^+) = 0$.
    For multiplicity $3$: show $\overline{\Omega} \cap \Gamma = \{(0,0), (1,1), (A, H_1)\}$ (for $(a+b\delta, a+b\bar{\delta}) \in \overline{\Omega}$, $H_0 > 1$ forces $b \in \{0, -1\}$), and observe that $Q_1$ gives 1 branch at $(0,0)$, $Q_4$ gives 1 branch at $(A, H_1)$, while $Q_2 \cup Q_3$ forms a single branch at $(1,1)$ since $v = 1 \in (0, H_1)$ never hits $\mathcal{T}_h$ under $D^r$.
  - *Step 4:*
    - *Local constancy of $W$ at $m_i$:* Let $m_j = D m_i$. In $J(U) = D_*C - C$ (Lemma A), the connector $w_i[D m_i \to (\varepsilon x_i, 0)]$ in $D_*C$ and $-w_j[m_j \to (x_j, 0)]$ in $-C$ have equal and opposite weights below $m_j$ (since $w_j = w_i$ by Lemma 1) and both vanish above $m_j$; by the Leaf Fact no other discontinuity of $U$ passes through $m_j$, so $U$ is locally constant at $m_j$. Hence across $u = x_i$ near $m_i$, $W = \varphi - \varphi \circ D - U \circ D$ jumps by $w_i - w_j - 0 = 0$, so $W$ is locally constant on a full open neighbourhood of every $m_i$.
    - *Multiplicity $2$:* By `(A5)`, $\Psi(x_i) \in \mathrm{int}(\Omega)$ is the unique representative of $m_i$ in $\overline{\Omega}$; the orbit $\{D^r m_i\}$ stays in $\{m_j\} \subset \mathrm{int}(\Omega)$ avoiding $\mathcal{T}_h$, so $v = \bar{x}_i$ lies in the $v$-interior of a unique $n$-step strip on each side of $u = x_i$, and $\varepsilon^n > 0$ preserves left/right sides, giving exactly 2 diagonal branches ($\kappa_i^-$ and $\kappa_i^+$), both with weight $\omega(m_i)$.
    - *$\omega(m_{i'}) = -\omega(m_i)$:* Take $P = m_i + (s, t)$ with $s, t > 0$ sufficiently small. By the Leaf Fact, the only discontinuities of $g$ meeting $m_i$ are $u = x_i$ and $v = \bar{x}_i$, so $g$ is locally constant on the upper-right quadrant of $m_i$. Since $D^n(P) = m_i + (\varepsilon^n s, t/\varepsilon^n)$ lies in the **same** quadrant, $g(P) - g(D^n P) = 0$. Meanwhile, $D^r(P)$ stays near $m_{i_r}$ (avoiding $W^s(B) \cup W^u(B)$) and $\rho D^{r+1}(P)$ stays near $m_{i'_{r+1}}$, so local constancy of $W$ at all $m_j$ turns the telescoping sum of `(H)` along $P, \dots, D^{n-1}P$ into $\omega(m_i) + \omega(m_{i'}) = 0$. Note also $m_{i'} \in \mathrm{Fix}(D^n)$ and $m_{i'} \neq m_i$ (as $w_{i'} = -w_i \neq 0$ and the $m_j$ are distinct).

---

### Issue 4 — Nontrivial omitted verifications in Lemma B (especially when $\bar{x}_i > H_0$)
- **Severity:** **Major**
- **Location:** [REPORT2.md](../symmetry/coboundary.md):
  > "- (b) full-width rightward pieces at heights $k - x_i$, for $1 \le k < n_i$;
  >  - (c) at $v = \bar{x}_{i'}$: $w_i \cdot 1[u \ge y_i]$;
  >  ...
  >  On the seams:
  >  - at $v = 0$ the coefficient is $F - c$;
  >  - on $u = 1$ with $v \in [1, H_1)$ the jump is 0."
- **Criticism:** Four genuinely nontrivial calculations are skipped—three of them become delicate specifically when $H_0 < \bar{x}_i < H_1$, which **actually occurs** in the family (e.g., for $r = 11/5$, $H_0 \approx 3.791$, $H_1 \approx 4.791$, and at $k = 4$ both $x_4 = \{-4a\} \approx 0.767$ and $y_4 = \{4/a\} \approx 0.567$ have $\bar{x}_4 \approx 4.433, \bar{y}_4 \approx 4.233 \in (H_0, H_1)$):
  1. **Why `(b)` is full-width ($k - x_i < H_0$ for $1 \le k < n_i$):** Not obvious when $x_i > A$ and $n_i = M + 2$ (where $M := -m_0 = \lfloor H_0 \rfloor$, so $H_0 = M + \delta$).
  2. **Type `(c)` cancellation and domain containment:** At $v = \bar{x}_{i'} = n_i - x_i$, *both* the $i$-th term (where $\{-v\}$ crosses $x_i$) and the $i'$-th term (where $v$ crosses $\bar{x}_{i'}$) jump; their $1[x_i \ge y_i]$ pieces cancel, and when $\bar{x}_{i'} > H_0$ one must verify $[y_i, 1) \subset [A, 1)$ so the segment fits inside $\Omega$.
  3. **Seam $v = 0$ (`h(u, 0^-) = 0`):** Computing $h(u, 0^+) = F(u) - c$ is routine, but $h(u, 0^-) = h(R^{-1}u, H(R^{-1}u)^-) = 0$ is **not** trivial when $u' = R^{-1}u < A$ and some $\bar{x}_i > H_0$.
  4. **Seam $u = 1, v \in [1, H_1)$ (jump is 0):** No proof is given that $h(0^+, v-1) - h(1^-, v) = 0$, nor is it explained why the boundary of $\Omega$ has only two vertical seams in $\mathbb{T}$, namely $\{1\}\times[1,H_1) \equiv \{0\}\times[0,H_0)$ and $\{1\}\times[0,1) \equiv \{A\}\times[H_0,H_1)$.
- **Suggested fix:** Add the following four short verifications (writing $M = -m_0$, $H_0 = M + \delta$, $A = 1 - \delta$):
  1. For `(b)`: if $x_i < A$, `(A5)` gives $\bar{x}_i < H_0 < M+1$, so $k \le n_i - 1 \le M$ and $k - x_i < M < H_0$; if $x_i > A$, `(A5)` gives $\bar{x}_i < H_1 < M+2$, so $k \le M+1$ and $k - x_i \le M + 1 - x_i < M + 1 - A = M + \delta = H_0$. Thus $[0,1)\times\{k-x_i\} \subset \Omega$ always.
  2. For `(c)`: across $v = \bar{x}_{i'} = n_i - x_i$ going north, the $i'$-th term jumps by $-w_{i'}(1[u \ge y_i] - 1[x_i \ge y_i]) = w_i(1[u \ge y_i] - 1[x_i \ge y_i])$ and the $i$-th term jumps by $+w_i \cdot 1[\bar{x}_{i'} \le \bar{x}_i] = +w_i \cdot 1[x_i \ge y_i]$; the sum is $+w_i \cdot 1[u \ge y_i]$. If $\bar{x}_{i'} > H_0$, then `(A5)` for $i'$ forces $H(y_i) = H_1$, hence $y_i > A$, so $[y_i, 1) \subset [A, 1)$ lies inside $\Omega$.
  3. For $v = 0^-$: if $u' < A$, any term with $\bar{x}_i \ge H_0$ has $H(x_i) = H_1$ by `(A5)`, hence $x_i > A$; then both $u' < A < x_i$ and $\{-H_0^-\} = A^+ < x_i$, so $1[u' \ge x_i] - 1[\{-H_0^-\} \ge x_i] = 0$. (If $u' > A$, $\bar{x}_i < H_1$ for all $i$ by `(A5)`.) Thus $h(u, 0^-) = 0$ identically.
  4. For $u = 1, v \in (1, H_1)$: put $k = \lceil v \rceil$. Direct expansion yields
     $$h(0^+, v-1) - h(1^-, v) = -\sum_{\bar{x}_i \ge v} w_i - \sum_{v-1 \le \bar{x}_i < v} w_i\,1[\{-v\} \ge x_i].$$
     Split into $n_i > k$ (sums to $0$ by $w_{i'} = -w_i$, $n_{i'} = n_i$), $n_i = k - 1$ (gives $-\sum_{n_i=k-1} w_i\,1[\{-v\}\ge y_i]1[\{-v\}\ge x_i] = 0$ by symmetry in $(x_i,y_i)$), and $n_i = k$ (gives $-\sum_{n_i=k} w_i (1[\{-v\}\ge y_i] + 1[\{-v\}\ge x_i] - 1[\{-v\}\ge y_i]1[\{-v\}\ge x_i]) = 0$, again symmetric in $(x_i,y_i)$). Finally note that the only remaining vertical seam of $\Omega$ in $\mathbb{T}$ is $\{1\}\times[0,1) \equiv \{A\}\times[H_0,H_1)$, so the difference $J(h) - (C + \rho_*C)$ is a vertical-arc cycle and vanishes by `(J4)`.

---

### Issue 5 — Gaps in Theorem 1, Step 3 (the "abstract version")
- **Severity:** **Moderate**
- **Location:** [REPORT2.md](../symmetry/coboundary.md):
  > "3. Abstract version: for any $C$ with $\partial C = -\mu$ and $J(U) = D_*C - C$, hyperbolicity makes $I - D^{-1}_*$ invertible on $H_1$. So $Z_1 = J(S)$, and (H) holds with $g' = \varphi - \varphi\circ\rho - S$."
- **Criticism:**
  1. **The constant $\kappa' = 0$ is not proved** in the abstract version: $J(U\circ D + U\circ\rho) = J(S - S\circ D)$ implies $U\circ D + U\circ\rho = S - S\circ D + \kappa'$, and one still needs Step 2 (evaluating on $Q_2 \cap B_r$), which requires $\mathrm{supp}(Z_1)$ to be disjoint from $Q_2 \cap B_r$ for small $r$. This is not guaranteed for an *arbitrary* 1-chain $C$ unless one either restricts to the explicit $C$ of Lemma A or proves $C$ is uniquely determined by $J(U) = D_*C - C$ (since $D_* - I$ is injective on finite rectilinear 1-chains).
  2. **Converse of `(J2)` is unstated and unproved:** Concluding $Z_1 = J(S)$ from $[Z_1] = 0$ in $H_1(\mathbb{T}; \mathbb{R})$ uses the converse of `(J2)` (a null-homologous *finite rectilinear* 1-cycle is the jump chain of a piecewise-constant function $S$, unique up to an additive constant), which is not included in `(J1)–(J4)`.
  3. **Properties required by Theorem 4.3:** Applying Theorem 4.3 with $g' = \varphi - \varphi\circ\rho - S$ requires $g'$ to be constant on each rectangle of $\mathcal{C} = \mathcal{P}\vee\hat{\tau}\mathcal{P}$. For the explicit $C$ of Lemma A this still uses `(A5)` (so the connectors $[\Psi(x_i)\to(x_i,0)]$ do not wrap around $\mathbb{T}$ onto non-endpoint lines $u = R^k(x_i)$). Also, if $g'\circ\rho = -g'$ is desired, one must fix the additive constant in $S$ by replacing $S$ with $\tfrac12(S - S\circ\rho)$.
- **Suggested fix:** Restrict to finite rectilinear 1-chains (or prove uniqueness of $C$ from $D_*\eta = \eta \implies \eta = 0$), state and prove the converse of `(J2)` (path-integration of intersection numbers with a null-homologous rectilinear 1-cycle), carry over the $Q_2$-evaluation for $\kappa' = 0$ (checking $\mathrm{supp}(Z_1)\cap(Q_2\cap B_r)=\emptyset$ for small $r$), and note the dependence on `(A5)` if $g'$ is to be constant on $\mathcal{C}$ without refining the partition.

---

### Issue 6 — Under-specified jump-chain formalism and compressed Leaf-Fact step in Lemma A
- **Severity:** **Moderate**
- **Location:** [REPORT2.md](../symmetry/coboundary.md), [REPORT2.md](../symmetry/coboundary.md):
  > "1. $U$ is a step function. Its discontinuities lie on $\mathcal{T}_h$ and on finitely many vertical arcs below the special points.
  > ...
  > 3. The vertical remainder $Y$ has $\partial Y = D_*\mu - \mu$, which is 0 by the leaf fact. So $Y = 0$ by (J4)."
- **Criticism:**
  1. The domain of $J$ (piecewise-constant functions mod null sets with finite rectilinear discontinuity locus) and the chain space (finite $\mathbb{R}$-linear combinations of oriented rectilinear segments in $\mathbb{T}$ mod subdivision/reversal) are never specified, and `(J1)–(J4)` are stated without proof. In particular, `(J4)` holds precisely because every vertical leaf in $\mathbb{T}$ is non-compact/injectively immersed ($(0,T) \in \Gamma \implies T = 0$ since $\gamma = 0 \implies \bar{\gamma} = 0$) and chains are finite linear combinations of bounded segments.
  2. In Lemma A Step 3, "$\partial Y = D_*\mu - \mu$, which is 0 by the leaf fact" is remarkably clever (it actually yields an independent proof of $D_*\mu = \mu$ without Lemma 1!), **but the crucial step is missing**: decomposing the finite vertical-arc chain $Y = \sum_L Y_L$ across distinct vertical leaves $L$, each $Y_L$ is a compactly supported 1-chain on $L \cong \mathbb{R}$, so the sum of coefficients of $\partial Y_L$ on $L$ is $0$; since $\mathrm{supp}(D_*\mu - \mu) \subset \Psi(K) \bmod \Gamma$ meets each $L$ in at most one point (by the Leaf Fact), that single coefficient must vanish, giving $\partial Y_L = 0$ and hence $D_*\mu - \mu = 0$.
  3. In Lemma A Step 1, saying discontinuities of $U$ lie on "finitely many vertical arcs below the special points" is premature prior to proving $Y = 0$: directly from the definition of $\mathrm{Up}$ (bounded return time $J(u) \le h_1$), the vertical discontinuities of $U$ lie on finitely many vertical segments of $\Omega$ (at $R^{-j}(0), R^{-j}(\varepsilon), R^{-j}(x_i)$ and $\partial\Omega$), which already suffices to make $Y$ a finite vertical-arc chain for `(J4)`.
- **Suggested fix:** Give a 1-paragraph formal definition of rectilinear jump chains and short justifications of `(J1)–(J4)` (noting $J(1_R) = \partial[R]_{\mathrm{std}}$, which makes `(J2)` and `(J3)` immediate); expand Lemma A Step 3 with the leafwise zero-degree argument above; and weaken Step 1 to "finitely many vertical segments" before invoking `(J4)`.

---

### Issue 7 — Omitted details in Theorem 1, Step 2 ($\kappa = 0$)
- **Severity:** **Minor**
- **Location:** [REPORT2.md](../symmetry/coboundary.md):
  > "- $\mathrm{Up}(1^-) = 0$, because $\varepsilon = a + b\delta$ has $b < 0$, so $\varepsilon$ is not in the forward orbit of $0$;
  >  - $h$ is constant near $(1,1)$;
  >  - $D$ and $\rho$ map $Q_2 \cap B_{\varepsilon r}$ into $Q_2 \cap B_r$."
- **Criticism:**
  1. Why $b < 0$ is not proved (from $\varepsilon - \bar{\varepsilon} = b(\delta - \bar{\delta})$ with $\varepsilon < 1 < 1/\varepsilon = \bar{\varepsilon}$ and $\delta > 0 > -1 > \bar{\delta}$).
  2. The implication from "$\varepsilon$ is not in the forward orbit of $0$" to $\mathrm{Up}(1^-) = 0$ skips the key steps: $R^j(0) \in \mathcal{O}$ avoids all $x_i$ (so $F$ is continuous along the orbit of $0$), $R^{h_0}(0) = \varepsilon\delta \in (0,\varepsilon)$ strictly, so $J(1^-) = J(0^+) = h_0$ and $\mathrm{Up}(1^-) = \mathrm{Up}(0^+) = \mathcal{R}F(0^+) - F(0^+) = 0$ by `(A3)`.
  3. For a Euclidean disk $B_{\varepsilon r}$, $D(Q_2 \cap B_{\varepsilon r})$ has points of norm up to $\sqrt{1+\varepsilon^4}\,r > r$. Using the $\ell^\infty$-box $B_r = (-r,r)^2$ (so $Q_2 \cap B_r = (-r,0)\times(0,r)$) makes the inclusion exact.
  4. It should be noted explicitly that translating $Q_2 \cap B_r$ by $\Psi(1) = (1,1) \in \Gamma$ places it at $(1-r, 1)\times(1, 1+r) \subset \Omega$ (valid since $H_1 > 2 > 1$), where $1[u \ge x_i] = 1[\{-v\} \ge x_i] = 1$ for $r < 1 - \max x_i$, so $h \equiv 0$ identically there.
- **Suggested fix:** Add the 4–5 lines supplying each of these details and specify $B_r = (-r,r)^2$.

---

### Issue 8 — Theorem 2 is a two-sentence sketch
- **Severity:** **Minor**
- **Location:** [REPORT2.md](../symmetry/coboundary.md):
  > "$(A(1)^n)_{cd}$ counts full-width strips (Lemma 2.3). $D$ is mixing, so $A(1)$ is primitive."
- **Criticism:** While completely correct in substance, the proof omits the induction extending Lemma 2.3 from $n = 1$ to general $n \ge 1$ and the explicit link between strip count and Lebesgue measure.
- **Suggested fix:** Include a short induction proving that (mod null sets) $R_c \cap f^{-n}(R_d)$ is a disjoint union of $(A(1)^n)_{cd}$ full-width horizontal strips of $R_c$, each of height $\varepsilon^n H_d$ (so $\lambda(R_c \cap f^{-n}(R_d)) = (A(1)^n)_{cd} \cdot \varepsilon^n |I_c| H_d / \mathrm{Area}(\Omega)$). Note that $D$ is a hyperbolic toral automorphism (since $\varepsilon\mathcal{O} = \mathcal{O}$ and its eigenvalues $\varepsilon, 1/\varepsilon$ are not roots of unity), hence strongly mixing on $(\mathbb{T},\lambda)$; therefore $\lambda(R_c \cap f^{-n}(R_d)) \to \lambda(R_c)\lambda(R_d) > 0$, forcing $(A(1)^n)_{cd} > 0$ for all $n \ge N_{cd}$ and hence for all $n \ge \max_{c,d} N_{cd}$.

---

### Issue 9 — False implication in Report 1 (`ε ∈ O, N(ε) = +1 ⟹ εO = O`) and minor overstatements/omissions
- **Severity:** **Minor**
- **Location:** [report1_full.txt](../symmetry/framework.md); [REPORT2.md](../symmetry/coboundary.md), [REPORT2.md](../symmetry/coboundary.md), [REPORT2.md](../symmetry/coboundary.md).
- **Criticism:**
  1. **False implication in [report1_full.txt](../symmetry/framework.md):** "`ε ∈ O` with `N(ε) = +1`, so `εO = O`" is false when $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\delta$ is not a ring (i.e., $\delta\bar{\delta} \notin \mathbb{Z}$). Concrete counterexample: $\delta = \frac{\sqrt{15}}{2} - 1 \in (0,1)$ satisfies `(A1)` ($m_0 = -2$, $H_0 = 1 + \frac{\sqrt{15}}{2} > 1$), and $\varepsilon = 4 - \sqrt{15} = 2 - 2\delta \in (0,1) \cap \mathcal{O}$ has $N(\varepsilon) = +1$, yet $\varepsilon\delta = 6\delta - \frac{11}{2} \notin \mathcal{O}$. (Fortunately, the return-map condition $R_\varepsilon(\varepsilon y) = \varepsilon R_\delta(y)$ in `(A3)` *does* imply both $\varepsilon \in \mathcal{O}$ and $\varepsilon\delta \in \mathcal{O}$, which together with $N(\varepsilon) = +1$ gives $\varepsilon\mathcal{O} = \mathcal{O}$.)
  2. **Overstatement on coverage ([REPORT2.md](../symmetry/coboundary.md)):** "For $a + 1/a = r$, (A1) holds for every $r$, and (A2) holds for every Galois pair." This requires $a \notin \mathbb{Q}$ (i.e. $r = p/q > 2$ with $p^2 - 4q^2$ non-square; e.g., $r = 5/2$ gives $a = 2 \in \mathbb{Q}$). For general Galois pairs it also requires $\alpha \notin \mathbb{Q}$ and $q = \mathrm{denom}(\alpha + \bar{\alpha})$ (so $\gcd(p,q)=1$ prevents $x_k = y_j$). For integer $r \ge 3$ ($q = 1$), the jump set is empty ($F \equiv 0$, trivial case).
  3. **Unproved family check ([REPORT2.md](../symmetry/coboundary.md)):** Step 5 of Lemma 1 states "`(A5)` holds iff $(k\bar{\alpha}, k\alpha)$ contains an integer for $k = 1..q-1$" without proof (and implicitly assumes $\alpha > \bar{\alpha}$).
  4. **Silently imported notation:** [REPORT2.md](../symmetry/coboundary.md) uses $n_i = \lceil \bar{x}_i \rceil$, $i'$, $y_i = \{\tau x_i\}$, and `H1` without defining them (they appear in [report1_full.txt](../symmetry/framework.md)).
  5. **Logical architecture note:** Once Theorem 3 is proved, $\rho(A(y)) = \rho(A(1/y))$, evenness of $P(s)$, and $\lambda_- = -\lambda_+$ follow immediately *without* Theorem 2 or Theorem 4.3; Theorem 2 (primitivity) is only needed for analyticity of $P(s)$ at $s=0$ (hence $\mu = P'(0) = 0$) in Corollary 4.5 and for Lemma 4.4 in Theorem 4.3.
- **Suggested fix:** Deduce $\varepsilon\mathcal{O} = \mathcal{O}$ directly from $R_\varepsilon(\varepsilon y) = \varepsilon R_\delta(y)$ plus $N(\varepsilon) = +1$; qualify $r = p/q > 2$ with $p^2 - 4q^2$ non-square (and $\alpha > \bar{\alpha}$, $\alpha \notin \mathbb{Q}$, $\gcd(p,q)=1$ for Galois pairs); include the brief proof of Lemma 1 Step 5 (checking both $x_k = \{-k\alpha\}$ and $y_k = \{k\bar{\alpha}\}$ against $A = \{q\bar{\alpha}\}$ and noting $k \in (k/a, ka)$ when $a > 1$); and define $n_i, i', y_i, H_1$ inside [REPORT2.md](../symmetry/coboundary.md).

---

## Steps Verified in Detail

The following claims and calculations were independently checked from first principles and confirmed to be **rigorously true** (with the caveats/fixes noted above):

1. **Report 1 foundations ([report1_full.txt](../symmetry/framework.md)):** Lemmas 2.1, 2.2, 2.3, 2.4 (including $\hat{\tau}^2 = \mathrm{id}$ and $\hat{\tau}T = T\hat{\tau}$ everywhere on $V$), 2.5, 3.1, 4.1, 4.2, Theorem 4.3, Lemma 4.4, Corollary 4.5, and Lemma 5.1 are all mathematically sound (apart from the minor slip in line 54 noted in Issue 9.1).
2. **Leaf Fact ([REPORT2.md](../symmetry/coboundary.md)):** Verified directly: if $\Psi(z_1) - \Psi(z_2) = (0, t) + \Psi(\gamma)$ with $z_1, z_2 \in K$ and $\gamma \in \mathcal{O} \subset K$, then $z_1 - z_2 = \gamma \implies \bar{z}_1 - \bar{z}_2 = \bar{\gamma} \implies t = 0$, so $\Psi(z_1) \equiv \Psi(z_2) \pmod{\Gamma}$ (and symmetrically for horizontal leaves).
3. **Lemma 1 conclusion and family check ([REPORT2.md](../symmetry/coboundary.md)):** Under `(A1)–(A3)` (with reduced jump set), $\Phi|_S$ is a weight-preserving bijection, giving $0 < \bar{x}_i < H(x_i)$, distinctness of $m_i$, and $D_*\mu = \mu$. For Galois pairs with $\alpha > \bar{\alpha}$ and $\gcd(p,q)=1$, both $x_k = \{-k\alpha\}$ and $y_k = \{k\bar{\alpha}\}$ (in both cases $x < A$ and $x > A$) satisfy `(A5)` iff $(l\bar{\alpha}, l\alpha) \cap \mathbb{Z} \neq \emptyset$ for $l = q - k \in \{1,\dots,q-1\}$; for $\alpha = a > 1$, $\bar{\alpha} = 1/a$, the integer $k$ itself lies in $(k/a, ka)$, and $H_0 = \sqrt{p^2-4q^2} - \delta \ge \sqrt{5} - \delta > 1$.
4. **Jump-chain sign rule `(J3)` and $\partial C = -\mu$ ([REPORT2.md](../symmetry/coboundary.md)):** Under $J(1_R) = \partial[R]_{\mathrm{std}}$ (matching rightward-horizontal / downward-vertical conventions in [s5_jumps.py](../scripts/experiments/symmetry/)), an orientation-reversing map $\rho$ satisfies $\rho_*[R]_{\mathrm{std}} = -[\rho(R)]_{\mathrm{std}}$, giving $J(X \circ \rho) = -\rho_* J(X)$ (also verified directly on a rectangle). Using $(1,0) \equiv (0,-1) \pmod{\Gamma}$ and $F(0^+) = F(1^-) = c$, $\partial C = -\mu$ and $\partial(C + \rho_*C) = -\mu - \rho_*\mu = 0$ check out with exact signs.
5. **Lemma 2 ([REPORT2.md](../symmetry/coboundary.md)):** Verified algebraically from $W = \varphi - \varphi\circ D - U\circ D$, $g = \varphi - \varphi\circ\rho - h$ (using $\lceil v \rceil - v = \{-v\}$ everywhere), and $D\rho D = \rho$.
6. **Lemma A ([REPORT2.md](../symmetry/coboundary.md)):** Verified the horizontal jump on $\mathcal{T}_h$: $\mathrm{Up}(u) - \mathrm{Up}(R^{-1}u)$ equals $-F(u)$ on $(\varepsilon, 1)$ and $\mathcal{R}F(u/\varepsilon) - F(u) = (F \circ D^{-1})(u,0) - F(u)$ on $(0, \varepsilon)$ via Lemma 2.2. Verified that the vertical remainder $Y$ satisfies $\partial Y = D_*\mu - \mu$, which vanishes by the leafwise degree-zero + Leaf Fact argument, giving $Y = 0$ by `(J4)`.
7. **Lemma B ([REPORT2.md](../symmetry/coboundary.md)):** Verified all interior jump types `(a)–(d)`, their exact agreement with the $\Gamma$-reduction of $C + \rho_*C$, the horizontal seam $v = 0$ (including $h(u', H_0^-) = 0$ when $\bar{x}_i > H_0$), the vertical seam $u = 1, v \in [1, H_1)$ (zero jump), and the `(J4)` elimination of the remaining seam $\{1\}\times[0,1)$ (also spot-checked directly to have coefficient $F(1-v) - c$, matching $\rho_*(F[\mathcal{T}_h]) + c[(0,-1)\to(0,0)]$).
8. **Theorem 1 ([REPORT2.md](../symmetry/coboundary.md)):** Verified the chain algebra $J(U\circ D + U\circ\rho) = (C - D^{-1}_*C) + (\rho_*C - D^{-1}_*\rho_*C) = Z_1 - D^{-1}_*Z_1 = J(h - h\circ D)$, the proof of $b < 0 \implies \varepsilon \notin \{R^j(0) : j \ge 1\} \implies \mathrm{Up}(1^-) = 0$, $h \equiv 0$ on $Q_2 \cap B_r \equiv (1-r,1)\times(1,1+r)$, hence $\kappa = 0$, the upgrade from a.e. to exact equality on the open components of Theorem 4.3, and the invertibility of $I - D^{-1}_*$ on $H_1(\mathbb{T};\mathbb{R})$ (eigenvalues $1 - \varepsilon, 1 - 1/\varepsilon \neq 0$).
9. **Theorem 2 ([REPORT2.md](../symmetry/coboundary.md)):** Verified the strip-counting induction for $(A(1)^n)_{cd}$ and the deduction of primitivity of $A(1)$ from strong mixing of the hyperbolic toral automorphism $D$.
10. **Theorem 3 ([REPORT2.md](../symmetry/coboundary.md)):** Verified the branch-to-fixed-point bijection on $\mathrm{Fix}(D^n)\setminus B$, the 4-quadrant constancy $W \equiv 0$ and multiplicity $3$ at $0$, the local constancy of $W$, multiplicity $2$, and quadrant-limit proof of $\omega(m_{i'}) = -\omega(m_i)$ at every $m_i \in \mathrm{Fix}(D^n)$, the branch count $\mathrm{tr}\,A(1)^n = |N(1-\varepsilon^n)| + 2 + k_n$, and Newton's identities yielding $\det(xI - A(y)) = \det(xI - A(1/y))$ for all $y > 0$.

---

## Rigor Summary by Section

| Section | Status of mathematical truth | Status of written proof in [REPORT2.md](../symmetry/coboundary.md) |
|---|---|---|
| Setting & `(J1)–(J4)`, Leaf Fact | True (needs reduced jump set, $x_i \in K$) | Definitions informal; `(J1)–(J4)` and Leaf Fact unproved |
| Lemma 1 | True (needs `(A1)` and reduced jump set) | **Flawed/circular in Step 2**; gaps in Steps 3–5 |
| Lemma 2 | True | Complete (given Report 1 Lemma 2.5) |
| Lemma A | True | Near-rigorous; Step 3 leafwise degree argument needs unpacking |
| Lemma B | True | **Sketch**; 4 nontrivial calculations omitted (esp. $\bar{x}_i > H_0$ case) |
| Theorem 1 (Steps 1–2) | True | Step 1 rigorous; Step 2 missing minor steps ($b < 0$, $J(1^-) = h_0$, $\ell^\infty$ box) |
| Theorem 1 (Step 3, abstract) | True (with caveats) | **Incomplete** (missing $\kappa'=0$, converse of `(J2)`, $\mathcal{C}$-constancy) |
| Theorem 2 | True | 2-sentence sketch; easily made fully rigorous |
| Theorem 3 | True | **Sketch**; all boundary proofs (Steps 2–4) omitted |
