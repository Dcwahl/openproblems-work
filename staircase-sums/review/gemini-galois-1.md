# Gemini referee report on the first version of the Galois-pair note

> Repo note: this report (by gemini-4-neon-xhigh, verdict MINOR REVISION) refers to the first version of the note; line references like "galois.md L101" are to that version, not to symmetry/galois.md (the revised v2). Its fixes were made in v2 (see "Changes from v1" at the end of symmetry/galois.md).


---

## Section-by-Section Assessment

### 1. Lemma 0 ($\Lambda_0$-separation, rationality, and `PROOF.md` Lemmas 1–6)
- **$\Lambda_0$-separation** (galois.md (L49-L52)): Correct. Using $\{1, \alpha\}$ as a $\mathbb{Q}$-basis of $K$ and $\gcd(p, q) = 1$, all three congruences ($x_j^- - x_{j'}^-$, $x_j^+ - x_{j'}^+$, $x_j^+ - x_{j'}^-$ modulo $\mathbb{Z} + \mathbb{Z}(q\alpha)$) are checked without gap. `selfsimilarity.md` Lemma 1.2(1)–(2) indeed uses only $\alpha \notin \mathbb{Q}$, $q(\alpha + \bar{\alpha}) = p \in \mathbb{Z}$, and $\{m\delta\} \notin \{x_j^+\}$, never $\alpha\bar{\alpha} = 1$.
- **Rationality** (galois.md (L56-L58)): Correct. Pairing $\{i, i'\}$ with $n_i = \lceil \bar{x}_i \rceil = n_{i'}$ gives $w_i x_i + w_{i'} x_{i'} = w_i(x_i + \bar{x}_i - n_i) \in \mathbb{Q}$, so $F(0^+) = \sum_i w_i x_i \in \mathbb{Q}$ and all values of $F$ lie in $\frac{1}{N_0}\mathbb{Z}$.
- **Applicability of `PROOF.md` Lemmas 1–6** ([galois.md](galois.md L46), [L58](galois.md L58)): Substantively valid, but **not literally verbatim** in two minor respects (Issue 6 below): (i) `PROOF.md` Lemma 3's Denjoy–Koksma step requires $\int_0^1 F = 0$ and $\mathrm{Var}(F) < \infty$ (both hold since $F = \sum w_i h_{x_i}$, but are omitted from the hypothesis summary at line 58), and replaces $\frac{1}{2}\mathbb{Z}$ by $\frac{1}{N_0}\mathbb{Z}$; (ii) `PROOF.md` Steps 3–4 are written for $S(qN)$, whereas under `(A2_Λ)` they apply to $S_F(N) := \sum_{t=0}^{N-1} F(R_\delta^t(0))$.
- **Scope mismatch with Theorem 1**: Lemma 0(1) assumes $\alpha > \bar{\alpha}$ ($\sigma = +1$), which later causes an invalid symmetry reduction in Theorem 1's proof (Issue 1 below).

### 2. Lemma 1 (Sign separation and fundamental domain $\Omega^{(n_0)}$ when $H_0 \le 1$)
- **Sign separation** ([galois.md](galois.md L88)): Correct. Both $M_A$ and $M_B$ must occur in $M = M_{s_1}\cdots M_{s_L}$ (since $\varepsilon^{-1} > 1$), forcing $m_{ij} \ge 1$ for all $i, j$. Then $(m_{11} - \varepsilon)(\sigma\overline{L_0}) = -m_{12}(\sigma\overline{L_1})$ with $m_{11} - \varepsilon > 0$ and $m_{12} \ge 1$, combined with $L_0(\sigma\overline{L_1}) - L_1(\sigma\overline{L_0}) = -|\delta - \bar{\delta}| < 0$, forces $H_1 = \sigma\overline{L_0} > 0$, $H_0 = -\sigma\overline{L_1} > 0$, and $H_1 - H_0 = \sigma\bar{\ell} \neq 0$. This holds unconditionally even when the level-0 height $H_0^{(0)} \le 1$ or $H_0^{(0)} < 0$, and for both $\sigma = \pm 1$.
- **Fundamental domain and first-return structure** ([galois.md](galois.md L90)): Correct. Since $\{\ell, L_1\}$ is a $\mathbb{Z}$-basis of $\Lambda_0$ and $H_0, H_1 > 0$, every $\Gamma$-coset meets $V^{(n_0)}$ in a single $T_{n_0}$-orbit with strictly decreasing $v$-coordinate and meets $\Omega^{(n_0)}$ in a unique point. Unlike `coboundary.md`, $H_0$ need not exceed $1$ and both $H_1 > H_0$ (Case 1) and $H_0 > H_1$ (Case 2) occur; the downstream proofs in Section 3 do not rely on any result from `framework.md`/`coboundary.md` that assumed $H_0 > 1$ or $H_1 > H_0$.

### 3. Lemma 2 (Level-$n_0$ self-similarity, interiority, $D_*\mu = \mu$)
- **Preservation of $\Gamma$ by $D$** ([galois.md](galois.md L86)): Correct. Because $M\binom{L_0}{L_1} = \varepsilon^{-1}\binom{L_0}{L_1}$ with $M \in \mathrm{SL}_2(\mathbb{Z})$ and $\{L_0, L_1\}$ a $\mathbb{Z}$-basis of $\Lambda_0$, multiplication by $\varepsilon^{-1}$ acts on $\Lambda_0$ by $M^T \in \mathrm{SL}_2(\mathbb{Z})$. Hence $\varepsilon\Lambda_0 = \Lambda_0$ and $N(\varepsilon) = +1$ hold directly, whether or not $\varepsilon$ is fundamental or $\Lambda_0$ is a ring, so $D\Gamma = \Gamma$.
- **Return times and $\mathcal{R}_\varepsilon^{(n_0)} F^{(n_0)} = F^{(n_0)}$** ([galois.md](galois.md L101)): Correct. Both $h_0$ and $h_1$ are constant ($\ge 2$; in fact $h_0 = m_{11} + m_{21} \ge 2$ and $h_1 = m_{12} + m_{22} \ge 2$), and transitivity of first-return excursions gives $\mathcal{R}_\varepsilon^{(n_0)} F^{(n_0)} = F^{(n_0)}$ pointwise on every half-open cell $I_c^{(n_0)}$.
- **Interiority and $D_*\mu = \mu$** (galois.md (L105-L107)): Correct. For any $y_0 \in (0, \ell) \setminus \Lambda_0$, every iterate $T_{n_0}^r(\varepsilon y_0) \notin \Lambda_0$ avoids $\{0, L_0\}$, so nonzero jumps of $F^{(n_0)}$ at $0$ and $L_0$ do not contaminate the jump identity for $\Phi_{n_0}$. Iterating the conjugate inequalities around finite $\Phi_{n_0}$-cycles gives $0 < \sigma\overline{y_i^{(n_0)}} < H^{(n_0)}(y_i^{(n_0)})$ and $D_*\mu = \mu$. One minor omission: uniqueness of $\Psi_\sigma(y_i^{(n_0)})$ in $\overline{\Omega^{(n_0)}}$ (excluding $\partial\Omega^{(n_0)}$) is stated without its 1-line justification (Issue 7).

### 4. Lemma 3 (Jump-chain calculus on $\Omega^{(n_0)}$, elimination of Lemma B, $\kappa' = 0$)
- **Jump-chain calculus `(J1)–(J4)` and nonzero jumps at $0, L_0$** (galois.md (L122-L136)): Correct. The Leaf Fact and Proposition 1 (`(J1)–(J4)`) of coboundary.md (L92-L123) depend only on $\Gamma = \Psi_\sigma(\Lambda_0)$ being a rank-2 lattice disjoint from both coordinate axes. In $C^{(n_0)}$, the two boundary vertical connectors $F^{(n_0)}(\ell^-)[(\ell, 0) \to \Psi_\sigma(\ell)]$ and $-\Delta_0[(L_0, 0) \to \Psi_\sigma(L_0)]$ both lie on $W^u(0)$ and cancel $\delta_{(\ell, 0)}$ and $\delta_{(L_0, 0)}$, while the $\delta_0$-coefficient vanishes because $F^{(n_0)}(\ell^-) - F^{(n_0)}(0^+) - \Delta_0 = \sum_{i \in I} w_i = 0$. All horizontal seams of $\partial\Omega^{(n_0)}$ project onto $\mathcal{T}_h^{(n_0)}$, matching $J(U^{(n_0)})_h = (D_* C^{(n_0)} - C^{(n_0)})_h$, and `(J4)` kills the purely vertical remainder $Y$ (since $\partial Y = D_*\mu - \mu = 0$).
- **Elimination of Lemma B** (galois.md (L138-L139)): Valid. Since $J(U^{(n_0)} \circ D + U^{(n_0)} \circ \rho_\sigma) = (I - D_*^{-1})Z_1$ is null-homologous by `(J2)` and $I - D_*^{-1} = \mathrm{diag}(1 - \varepsilon^{-1}, 1 - \varepsilon)$ is invertible on $H_1(\mathbb{T}; \mathbb{R}) \cong \mathbb{R}^2$, we get $[Z_1] = 0$; the converse of `(J2)` and antisymmetrization produce $\tilde{S} \in \mathcal{S}(\mathbb{T})$ without needing an explicit formula for $\tilde{S}$ (Lemma B). However, `galois.md` omits specifying that $g' \in \mathcal{S}(\mathbb{T})$ must be replaced by its canonical representative locally constant on $\mathbb{T} \setminus \mathrm{supp}(J(g'))$ before pointwise evaluation in Theorem 1 (Issue 4).
- **Proof that $\kappa' = 0$** (galois.md (L141-L143)):
  - For $\sigma = +1$: Correct and unified across Case 1 and Case 2; $Q_4 \cap B_r$ is $\rho_{+1}$-invariant and shifts by $\Psi_{+1}(L_0) = (L_0, H_1)$ into $(L_0, L_0 + r) \times (H_1 - r, H_1) \subset \mathrm{int}(\Omega^{(n_0)})$, where $T_{n_0}(L_0 + s) = s \in (0, \varepsilon\ell)$ gives $J^{(n_0)} = 1$ and $\mathrm{Up}^{(n_0)} = 0$.
  - For $\sigma = -1$: Correct in substance, with a minor forward-reference omission: $T_{n_0}^k(s) = T_{n_0}^k(0) + s$ for $1 \le k \le h_0$ requires $T_{n_0}^k(0) \neq L_0$ for $1 \le k < h_0$, which is not proved until Lemma 4 line 163 (Issue 5).

### 5. Lemma 4 and Theorem 1 (Trace formula, Case 1 / Case 2 boundary analysis, involution)
- **Classification of $\overline{\Omega^{(n_0)}} \cap \Gamma$** (galois.md (L154-L158)): Correct: 3 points $\{(0,0), (L_0, H_1), (\ell, H_1 - H_0)\}$ in Case 1 ($H_1 > H_0$), and 2 points $\{(0,0), (L_0, H_1)\}$ in Case 2 ($H_0 > H_1$).
- **$W^{(n_0)} \equiv 0$ near $0$** (galois.md (L160-L166)):
  - $Q_1$, $Q_4$, and Case 2 $(Q_2 \cup Q_3)$ are correct.
  - In **Case 1 $(Q_2 \cup Q_3)$** (line 163), the identity $v(T_{n_0}^{h_0}(\varepsilon L_0, 0)) = -H_0/\varepsilon$ is asserted without justification; Lemma 2(1) applies only to $u \in 0, L_0)$, not $u = L_0$, and taking $u \uparrow L_0$ would beg the question of continuity of $T_{n_0}^{h_0}$ at $\varepsilon L_0$ before knowing $h_1 > h_0$ (Issue 2; easily fixed in 1 line via Lemma 1(3)).
- **Branch multiplicities** ([galois.md (galois.md L167-L174), L185-L187 (galois.md L185-L187)):
  - At $0$: $|\pi_{\mathrm{fix}}^{-1}(0)| = 3$ in both Case 1 and Case 2. (One minor omission: when $c_0 = c_A^-$ in Case 2 or $c_A^+ = c_1$ in Case 1, distinctness of the two strips inside the same cell should be noted as following from uniqueness of the fixed point $P_\kappa$, Issue 8.)
  - At $m_i \in \mathrm{Fix}(D^n)$: Correct. Using $\Lambda_0$-separation, $T_{n_0}^r(y_j^{(n_0)}) \notin \{0, L_0, \varepsilon\ell\} \cup S^{(n_0)}$ for all $r \ge 1$, giving local constancy of $U^{(n_0)}$ near $m_j$ directly, hence local constancy of $W^{(n_0)}$ near $m_i$, multiplicity 2, and $\omega(m_{i'}) = -\omega(m_i)$ via `coboundary.md` Theorem 3 Step 4(b)–(c) for both $\sigma = \pm 1$.
  - At $X \in \mathrm{Fix}(D^n) \setminus B$: Multiplicity 1 and $\omega(\rho_\sigma X) = -\omega(X)$ follow verbatim from `coboundary.md` Theorem 3 Step 2 (once the canonical representative of $g'$ is fixed).
- **Trace formula and involution** (galois.md (L189-L192)): $\mathrm{tr}(A(y)^n)$ equals the weighted periodic-point count and is invariant under $y \mapsto 1/y$, giving $\det(xI - A(y)) = \det(xI - A(1/y))$ and $\mathrm{tr}(A(1)^n) = |N(1 - \varepsilon^n)| + 2 + k_n$.
- **Invalid reduction at line 184** (Issue 1): Theorem 1 does not assume $\alpha > \bar{\alpha}$, yet line 184 invokes symmetry of $S(n)$ in $\{\alpha, \bar{\alpha}\}$ to assume $\alpha > \bar{\alpha}$. That changes $\delta = \{q\alpha\}$ to $1 - \delta$ and changes $A(y)$ itself, so it is invalid for Theorem 1(1)–(2).

### 6. Theorem 2 (Black-box reduction to `(A1)–(A3)` with $n_0 = 0$)
- **Part (1) (block size $Q = Mq$ restores `(A1)`)**: Correct. $H_0^{(M)} > Q(\alpha - \bar{\alpha}) - 1 > 1$ for $M > \frac{2}{q(\alpha - \bar{\alpha})}$; excluding $q \mid j$ preserves $\Lambda_0^{(M)}$-separation and $S(Qm) = \sum_{t=0}^{m-1} F_M(R_{\delta_M}^t(0))$; every jump lies in $\frac{1}{Q}\Lambda_0^{(M)}$.
- **Part (2) (cohomologous modification $F_M^* = F_M + \psi \circ R_{\delta_M} - \psi$ restores `(A5)`)**: Correct. Using `framework.md` Lemma 2.4(b) ($\hat{\tau} T_M = T_M \hat{\tau}$ identically on $V_M$) and `coboundary.md` Lemma 2(1) ($\hat{\tau}(\Psi(x_i^*)) \in \Omega_M$ for $\Psi(x_i^*) \in \mathrm{int}(\Omega_M)$), $r_{i'} = r_i$ and $x_{i'}^* = \{\tau x_i^*\}$ follow rigorously, verifying `(A2)` and `(A5)`. The pointwise coboundary $F_M^*(u) - F_M(u) = \psi(R_{\delta_M}(u)) - \psi(u)$ with bounded $\psi$ (lines 222–226) checks out identically for all $u \in \mathbb{R}$, giving $|S^*(m) - S(Qm)| \le 2\|\psi\|_\infty$. Minor omission: $F_M(0) \in \frac{1}{2}\mathbb{Z}$ is asserted on line 220 without checking it (Issue 9; Theorem 2(3) only needs rationality $F_M^* \in \mathbb{Q}$, which is already proved by Lemma 0(2)).
- **Part (3) (multiplier ring $R$, $\varepsilon = \varepsilon_0^k \equiv 1 \pmod{QR}$, proving `(A3)` with $n_0 = 0$)**: Correct. $R = \mathbb{Z} + \mathbb{Z}(A_0 \delta_M)$ is a Galois-stable quadratic order; $\varepsilon - 1 \in QR$ implies $\varepsilon^{-1} - 1 \in QR$ and $(\varepsilon^{-1} - 1)x_i^* \in R\Lambda_0^{(M)} = \Lambda_0^{(M)}$, so $D_\varepsilon(m_i) = m_i$. `selfsimilarity.md` Theorem 2.2 ($\Leftarrow$) and Lemma 3.3(2) apply verbatim without assuming $\Lambda_0^{(M)}$ is a ring, and with $\pi = \mathrm{id}$, `(A5)` plus $0 < \varepsilon < 1$ forces $m = 0$ uniquely with no universal height bound. Rokhlin-tower integration (`coboundary.md` Prop 0(2)) gives $0 = \int_0^1 G = C_0 + \delta_M(C_1 - C_0)$ with $C_0, C_1 \in \mathbb{Q}$; irrationality of $\delta_M$ forces $C_0 = C_1 = 0$, proving $\mathcal{R}_\varepsilon F_M^* = F_M^*$ identically on $[0, 1)$, i.e. `(A3)` with $n_0 = 0$.
- **Part (4) (exact invariance of growth rates $c_\pm$)**: Correct. `coboundary.md` Theorems 1–3 explicitly allow non-ring $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\delta_M$ (Proposition 0) and give primitivity of $A^*(1)$, $\rho(A^*(1)) = \varepsilon^{-1}$, $\det(xI - A^*(y)) = \det(xI - A^*(1/y))$, and $\lambda_-^* = -\lambda_+^*$. By Corollary 1.1 and `(A3)`, the level-$j$ scaled cells $\varepsilon^j I_c^*$ form exact self-similar towers with level-0 length $1$, so Dumont–Thomas gives $S^*(t) = \sum_{k=1}^j \varphi^*(e_k)$ for $0 \le t < H_j = \Theta(\varepsilon^{-j})$, whence $\max_{m \le N} S^*(m) = (\lambda_+^*/\log(1/\varepsilon))\log N + O(1)$ and $\min_{m \le N} S^*(m) = (\lambda_-^*/\log(1/\varepsilon))\log N + O(1)$. Since $|S(n) - S(Q\lfloor n/Q \rfloor)| < Q$, $|S(Qm) - S^*(m)| = O(1)$, and $\log\lfloor N/Q \rfloor = \log N + O(1)$, the rates $c_\pm$ stay **exact**: $c_\pm = \lambda_\pm^*/\log(1/\varepsilon)$, so $c_- = -c_+$ and $\lambda_- = -\lambda_+$.
- **Post-proof Remark** ([galois.md](galois.md L238)): Contains an error / undefined notation "$N L_R$" (should be $N k L_R$ where $L_R$ is the Rauzy period of $\varepsilon_0$; Issue 3).

---

### 7. Section 6 Computer Checks (Independent Re-Execution)

Python 3.13.7 was executed locally against `./files/renorm.py` and `./files/weighted.py` using an independently implemented exact $\mathbb{Q}(\sqrt{D})$ arithmetic class `QD` (exact `Fraction` + integer `isqrt` floor/sign). All workspace files in `./files` were left unmodified.

1. **Representative table (§6.3 — all 15 rows re-run):**
   - Verified every column ($t, N(\alpha), H_0, \text{(A5)}, n_0, L, P, \text{Case}, k_1$, exact Karp $(\lambda_+, \lambda_-)$ on rows 1–14, char-poly symmetry mod $2^{61}-1$ at 3 random $y = t^2$, trace formula $\mathrm{tr}(A(1)^n) \equiv \varepsilon^{-n} + \varepsilon^n + k_n$ for $n = 1, 2, 3$, Lemma 1 sign separation, Lemma 2 interiority & $D_*\mu = \mu$, and exact Laurent-polynomial palindromicity of $\mathrm{tr}(A(y)^n)$ for $1 \le n \le 2q$ on rows 1–14).
   - **Outcome:** **15/15 matched `galois.md`'s table identically** (including $H_0 \le 1$, $H_0 < 0$, $n_0 > 0$, Case 2, and $P = 2$: e.g. $\frac{1}{3}+\frac{1}{6}\sqrt{3}$ [$H_0 = 0.866, n_0 = 3, L = 24, \text{C2}, \Delta_0 = 2$], $\frac{1}{4}+\frac{1}{10}\sqrt{5}$ [$H_0 = -0.053, n_0 = 10, L = 34(2), \text{C2}, \Delta_0 = 4$], $\frac{1}{4}+\frac{1}{10}\sqrt{6}$ [$H_0 = -0.010, n_0 = 50, L = 194(2), \text{C2}, \Delta_0 = 24$]).
2. **All 96 small-$v$ pairs (§6.2 — full re-run):**
   - Re-ran all $96$ pairs ($D \in \{2,3,5,6,7,13\}$, $u \in \{\frac{1}{4},\frac{1}{6},\frac{1}{3},\frac{3}{8}\}$, $v \in \{\frac{1}{4},\frac{1}{6},\frac{1}{8},\frac{1}{10}\}$).
   - **Outcome:** **96/96 passed** all checks (Lemma 1, Lemma 2 interiority & $D_*\mu = \mu$, char-poly symmetry mod $2^{61}-1$, trace formula $n = 1, 2, 3$), with exact counts `n0 > 0: 35`, `H0 <= 1: 20`, `H0 < 0: 8`, `Case 1: 69`, `Case 2: 27` (matching line 265 identically; 34 of the 96 have $\Delta_0 \neq 0$).
3. **All 120 `galois_test.py` pairs (§6.1 — full re-run):**
   - **Outcome:** **120/120 passed** char-poly symmetry mod $2^{61}-1$ at 3 random $y = t^2$, reproducing the exact 5 long periods $L \in \{810, 844, 925, 1220, 3285\}$.
4. **Negative-$v$ ($\alpha < \bar{\alpha}$, $\sigma = -1$) Galois pairs (probing Issue 1):**
   - Tested $(1-\sqrt{3})/4$, $\frac{3}{8}-\frac{1}{4}\sqrt{2}$, $\frac{1}{3}-\frac{1}{6}\sqrt{3}$, $\frac{1}{4}-\frac{1}{10}\sqrt{5}$, $\frac{1}{4}-\frac{1}{12}\sqrt{7}$ (exact Laurent-polynomial palindromicity, Karp, Lemma 1–2, trace formula, and $\mathrm{Up}^{(n_0)}$).
   - **Outcome:** **5/5 passed** all checks. Notably, replacing $\alpha$ by $\bar{\alpha}$ flips Case 1 $\leftrightarrow$ Case 2 (e.g. $(1-\sqrt{3})/4$ is Case 2 with $\mathrm{Up}(\ell^-) = -1/2, \mathrm{Up}(L_0^-) = 0$, whereas $(1+\sqrt{3})/4$ is Case 1 with $\mathrm{Up}(\ell^-) = 0, \mathrm{Up}(L_0^-) = 1/2$), confirming that $A(y)$ changes under $\alpha \leftrightarrow \bar{\alpha}$ while the $\sigma = -1$ proof works directly.
5. **Theorem 2 black-box reduction & Remark line 238 (§6.4):**
   - Tested 6 pairs ($\frac{3}{8}+\frac{1}{4}\sqrt{2}$ [$M=1$], $\frac{1}{3}+\frac{1}{6}\sqrt{3}$ [$M=2$], $\frac{1}{3}+\frac{1}{8}\sqrt{5}$ [$M=2$], $\frac{1}{4}+\frac{1}{10}\sqrt{5}$ [$M=3$], $\frac{1}{4}+\frac{1}{12}\sqrt{7}$ [$M=3$], $\frac{1}{3}+\frac{1}{3}\sqrt{6}$ [$M=1$]).
   - **Outcome:** **6/6 passed** $r_{i'} = r_i$, `(A2)`, `(A5)`, $F_M^* \in \frac{1}{2}\mathbb{Z}$, exact coboundary $F_M^* - F_M = \psi \circ R_{\delta_M} - \psi$ at 15 points, $n_0^* = 0$, char-poly symmetry of $A^*(y)$, $k_{\mathrm{perm}} \mid k_{\mathrm{fix}}$, and $|c_+^* - c_+^{\mathrm{orig}}| = 0.0$ (in float64).
   - For the **Remark at line 238** on $\alpha = \frac{3}{8}+\frac{1}{4}\sqrt{2}$ ($M=1, H_0 = 1.914, n_0 = 4$): the rotation Rauzy period is $L_R = 13$ with $k_{\mathrm{fix}} = 4$ and $N = 1$; at level $N L_R = 13$ the state does **not** match $(\delta, F^*)$, whereas at level $N k_{\mathrm{fix}} L_R = 52$ it matches $(\delta, F^*)$ identically.
6. **Direct crossing test of Lemma 3 with $\Delta_0 \neq 0$:**
   - On $D = 2, u = 1/4, v = 1/8$ ($n_0 = 4, L = 10$, Case 2, $\Delta_0 = 1$, $F^{(n_0)}(0^+) = -1/2$, $F^{(n_0)}(\ell^-) = +1/2$), directly verified $J(U^{(n_0)}) = D_* C^{(n_0)} - C^{(n_0)}$ at 30 horizontal crossings on $\mathcal{T}_h^{(n_0)}$ and 25 vertical crossings across $W^u(0)$ and $W^u(m_i)$ (6 nonzero): **55/55 exact matches**.
7. **Non-Galois $\tau$-dual checks (Corollary 1.1) and negative control (§6.5):**
   - Tested 4 non-Galois cases (including non-integer weights $w_i \in \{\pm\frac{2}{3}, \pm\frac{3}{5}, \pm\frac{1}{3}, \pm\frac{1}{2}\}$, $\sigma = -1$ with $\delta = 1 - \sqrt{2}/3$, $H_0 = -0.029 < 0$ with $n_0 = 29$, and $H_0 = \sqrt{2}/2 \approx 0.707 \le 1$ with $n_0 = 0$): **4/4 passed** `charpoly_sym = True`, `nontriv = True`. Negative control (golden ratio with non-trace shift $t = 1/2$): `charpoly_sym = False`.

---

## Itemized List of Issues

### Issue 1 — Invalid symmetry reduction $\alpha > \bar{\alpha}$ in Theorem 1
- **Location:** [galois.md](galois.md L45) (Lemma 0(1)), L178–L184 (galois.md L178-L184) (Theorem 1 statement and proof).
- **Problem:** Theorem 1 is stated for any real quadratic irrational $\alpha$ with $t = \alpha + \bar{\alpha} \in \mathbb{Q} \setminus \mathbb{Z}$, without assuming $\alpha > \bar{\alpha}$. The proof begins: *"By symmetry of $S(n)$ in $\{\alpha, \bar{\alpha}\}$, assume $\alpha > \bar{\alpha}$."* While $S(n)$ is symmetric in $\{\alpha, \bar{\alpha}\}$, the Step 3 matrix $A(y)$ of conclusions (1) and (2) is built from $\delta = \{q\alpha\}$ and is **not** invariant under $\alpha \leftrightarrow \bar{\alpha}$ (which replaces $\delta$ by $1 - \delta$ and swaps Case 1 with Case 2). As written, conclusions (1)–(2) of Theorem 1 are unproved when $\alpha < \bar{\alpha}$.
- **Severity:** **MAJOR** (leaves half the domain of Theorem 1(1)–(2) unproved via a false invariance claim, though all $\sigma = -1$ machinery is already proved in Lemmas 1–4).
- **Fix:** Remove the assumption $\alpha > \bar{\alpha}$ from Lemma 0(1) and set $\sigma := \operatorname{sgn}(\alpha - \bar{\alpha}) \in \{+1, -1\}$ (Lemma 0(1)'s proof never uses $\alpha > \bar{\alpha}$). Delete the first sentence of Theorem 1's proof and invoke Lemmas 1–4 directly for $\sigma = \operatorname{sgn}(\alpha - \bar{\alpha})$.

### Issue 2 — Unjustified evaluation $v(T_{n_0}^{h_0}(\varepsilon L_0, 0)) = -H_0/\varepsilon$ in Lemma 4 (Case 1)
- **Location:** [galois.md](galois.md L163) (Lemma 4 proof, Case 1).
- **Problem:** Line 163 writes *"Since $v(T_{n_0}^{h_0}(\varepsilon L_0, 0)) = -H_0/\varepsilon > -H_1/\varepsilon = v(T_{n_0}^{h_1}(\varepsilon L_0, 0))$, we have $h_1 > h_0$ and $T_{n_0}^{h_1 - h_0}(\varepsilon\ell) = 0$."* Lemma 2(1) gives $T_{n_0}^{h_0}(\varepsilon u, 0) = D(T_{n_0}(u, 0))$ only for $u \in [0, L_0)$, not at $u = L_0$, and passing to the limit $u \uparrow L_0$ would require proving continuity of $T_{n_0}^{h_0}$ at $(\varepsilon L_0, 0)$ (which is not established before knowing $h_1 > h_0$).
- **Severity:** **MINOR**.
- **Fix:** Deduce $T_{n_0}^{h_0}(\varepsilon L_0, 0) = (\varepsilon\ell, -H_0/\varepsilon)$ directly from Lemma 1(3): by Lemma 2(1) at $u = 0$, $T_{n_0}^{h_0}(0, 0) = \Psi_\sigma(\varepsilon L_1) = (\varepsilon L_1, -H_0/\varepsilon)$ has $\Psi_\sigma(L_1)$-coordinate $h_0$ in the basis $\{\Psi_\sigma(\ell), \Psi_\sigma(L_1)\}$; since $(\varepsilon L_0, 0) + \Psi_\sigma(\varepsilon L_1) = (\varepsilon\ell, -H_0/\varepsilon) \in V^{(n_0)}$, Lemma 1(3) gives $T_{n_0}^{h_0}(\varepsilon L_0, 0) = (\varepsilon\ell, -H_0/\varepsilon)$ with no limit argument.

### Issue 3 — Wrong / undefined step bound "$N L_R$" in the Remark after Theorem 2
- **Location:** [galois.md](galois.md L238) (Remark after Theorem 2).
- **Problem:** The Remark claims right Rauzy induction on $(\delta, F)$ lands on the periodic orbit of $(\delta, F^*)$ *"after at most $N L_R$ steps."* First, $L_R$ is never defined in `galois.md`. Second, in `selfsimilarity.md`/`bridge.md`, $L_R$ denotes the Rauzy period of the fundamental unit $\varepsilon_0$, whereas here $\varepsilon = \varepsilon_0^k$ has Rauzy length $k L_R$ (and as verified on $\frac{3}{8}+\frac{1}{4}\sqrt{2}$ with $L_R = 13, k = 4, N = 1$, level $N L_R = 13$ does not match $(\delta, F^*)$, whereas level $N k L_R = 52$ does). The Remark also omits citing the non-ring applicability of `selfsimilarity.md` Theorem 4.1(1)–(2) (valid whenever $H_0 > 1$ because $1/\delta$ is reduced).
- **Severity:** **MINOR** (confined to a post-proof Remark).
- **Fix:** Define $L_R$ as the additive Rauzy period of $R_\delta$ at scale $\varepsilon_0$ (noting $1/\delta$ is reduced since $H_0 > 1$, so `selfsimilarity.md` Theorem 4.1(1)–(2) applies without assuming $\Lambda_0$ is a ring), and replace $N L_R$ by $N k L_R$.

### Issue 4 — Unspecified canonical representative of $g' \in \mathcal{S}(\mathbb{T})$
- **Location:** [galois.md](galois.md L130), [L145](galois.md L145) (Lemma 3(2)), [L185](galois.md L185), [L187](galois.md L187) (Theorem 1).
- **Problem:** Elements of $\mathcal{S}(\mathbb{T})$ are defined modulo null sets ([coboundary.md](coboundary.md L100)); an arbitrary representative from `(J2)` converse may have removable discontinuities outside $\mathrm{supp}(J(g'))$, whereas Theorem 1 evaluates $g'$ pointwise on $\mathbb{T} \setminus (W^s(B) \cup W^u(B))$ and on $Q^+_{\delta_0}(m_i)$.
- **Severity:** **MINOR**.
- **Fix:** State in Lemma 3(2) that by `(J1)`, $g'$ is constant a.e. on each connected component of the open set $\mathbb{T} \setminus E_{g'}$ ($E_{g'} := \mathrm{supp}(J(g'))$), and replace $g'$ by its unique representative that is locally constant on $\mathbb{T} \setminus E_{g'}$.

### Issue 5 — Forward-reference omission in $\sigma = -1$ proof of $\kappa' = 0$
- **Location:** [galois.md](galois.md L143) (Lemma 3(2) proof).
- **Problem:** Asserting $T_{n_0}^k(s) = T_{n_0}^k(0) + s$ for $1 \le k \le h_0$ and small $s > 0$ requires $T_{n_0}^k(0) \neq L_0$ for $1 \le k < h_0$, which is not justified until Lemma 4 line 163. Also $s$ must satisfy $s/\varepsilon \in I_{c_0}^{(n_0)}$ to write $F^{(n_0)}(s/\varepsilon) = F^{(n_0)}(0^+)$.
- **Severity:** **MINOR**.
- **Fix:** Include the 1-line proof that $T_{n_0}^k(0) \neq L_0$ for $1 \le k < h_0$ (else $T_{n_0}^{k+1}(0) = 0 \in [0, \varepsilon\ell)$ forces $k + 1 = h_0$, contradicting $T_{n_0}^{h_0}(0) = \varepsilon L_1 > 0$) and require $r < \varepsilon \min(L_0, \min_i y_i^{(n_0)})$.

### Issue 6 — Minor imprecision in citing `PROOF.md` Steps 1–4 "verbatim" under `(A2_Λ)`
- **Location:** [galois.md](galois.md L46), [L58](galois.md L58) (Lemma 0(2)).
- **Problem:** Line 58 omits $\int_0^1 F = 0$ and $\mathrm{Var}(F) < \infty$ among the hypotheses of Denjoy–Koksma in `PROOF.md` Lemma 3, and `PROOF.md` Steps 3–4 apply to $S_F(N) := \sum_{t=0}^{N-1} F(R_\delta^t(0))$ (with values in $\frac{1}{N_0}\mathbb{Z}$) rather than literally $S(qN)$ (with values in $\frac{1}{2}\mathbb{Z}$).
- **Severity:** **MINOR**.
- **Fix:** Mention $\int_0^1 F = 0$ and $\mathrm{Var}(F) < \infty$ explicitly, and state that `PROOF.md` Steps 1–4 apply to $S_F(N)$ with $\frac{1}{2}\mathbb{Z}$ replaced by $\frac{1}{N_0}\mathbb{Z}$.

### Issue 7 — Missing 1-line justification of uniqueness of $\Psi_\sigma(y_i^{(n_0)})$ in $\overline{\Omega^{(n_0)}}$
- **Location:** [galois.md](galois.md L98), [L107](galois.md L107) (Lemma 2(3)).
- **Problem:** The proof establishes $\Psi_\sigma(y_i^{(n_0)}) \in \mathrm{int}(\Omega^{(n_0)})$ and states it is the unique representative of $m_i$ in $\overline{\Omega^{(n_0)}}$, without stating why $m_i$ cannot also have a representative on $\partial\Omega^{(n_0)}$.
- **Severity:** **MINOR**.
- **Fix:** Add one sentence: since $\pi_\Gamma(\partial\Omega^{(n_0)}) \subset W^s(0) \cup W^u(0)$ whereas $y_i^{(n_0)} \notin \Lambda_0$ (or since $\Omega^{(n_0)}$ is a fundamental domain with $\overline{\Omega^{(n_0)}} = \overline{\mathrm{int}(\Omega^{(n_0)})}$), no point of $\mathrm{int}(\Omega^{(n_0)})$ is $\Gamma$-equivalent to a point of $\partial\Omega^{(n_0)}$.

### Issue 8 — Missing remark on strip distinctness in Lemma 4(2) when $c_0 = c_A^-$ or $c_A^+ = c_1$
- **Location:** galois.md (L168-L172) (Lemma 4(2)).
- **Problem:** In Case 2, line 172 remarks that the $c_A^-$ branch is distinct from the $c_A^+$ branch, but does not address the case $c_0 = c_A^-$ (when no $y_i^{(n_0)}$ lies in $(0, L_0)$), nor $c_A^+ = c_1$ in Case 1 (when no $y_i^{(n_0)}$ lies in $(L_0, \ell)$).
- **Severity:** **MINOR**.
- **Fix:** Note that the three strips have pairwise distinct fixed points $(0, 0)$, $(L_0, H_1)$, and (in Case 1) $(\ell, H_1 - H_0)$ in $\mathbb{R}^2$; since each branch affine map $F_\kappa$ has a unique fixed point $P_\kappa \in \overline{S_\kappa}$, the three branches are distinct even when two lie in the same cell.

### Issue 9 — Unverified claim $F_M(0) \in \frac{1}{2}\mathbb{Z}$ in Theorem 2(2)
- **Location:** [galois.md](galois.md L211), [L220](galois.md L220) (Theorem 2(2)).
- **Problem:** Line 220 asserts $F_M(0) \in \frac{1}{2}\mathbb{Z}$ without proof (Lemma 0(2) only proves $F_M(0) \in \mathbb{Q}$).
- **Severity:** **MINOR** (the claim is true, and Theorem 2(3) only needs rationality).
- **Fix:** Add the 1-line check $F_M(0) = \sum_{1 \le j < Mq,\, q \nmid j} (x_j^+ - x_j^-) \equiv \frac{p}{q}\sum_{1 \le j < Mq,\, q \nmid j} j = \frac{p M^2 (q - 1)}{2} \pmod{\mathbb{Z}} \in \frac{1}{2}\mathbb{Z}$.

### Issue 10 — Inaccurate entry in Section 5 reused-results table
- **Location:** [galois.md](galois.md L248) (Section 5 table, row 3).
- **Problem:** Lists `selfsimilarity.md` Theorem 2.2 ($\Leftarrow$) under *"Theorem 2(3) only"*, whereas Lemma 2(1) (line 101, used for Theorem 1) explicitly adapts its proof to $(V^{(n_0)}, T_{n_0})$.
- **Severity:** **MINOR**.
- **Fix:** Change *"Theorem 2(3) only"* to note that Theorem 2.2 ($\Leftarrow$) is also adapted to $(V^{(n_0)}, T_{n_0})$ in Lemma 2(1).

---

## Verdict

**MINOR REVISION**

- **Theorem 2:** **PROVED** (unconditional for all Galois pairs with $\alpha + \bar{\alpha} \in \mathbb{Q} \setminus \mathbb{Z}$; Issue 9 is a 1-line omitted check not needed for part (3), and Issue 3 lies solely in the post-proof Remark).
- **Theorem 1:** **PROVED for $\alpha > \bar{\alpha}$** (up to minor 1-line omissions in Issues 2, 4, 7, 8), and **not proved as written for $\alpha < \bar{\alpha}$ in conclusions (1)–(2)** because of the invalid symmetry reduction at line 184 (Issue 1). Because the manuscript already proves all $\sigma = -1$ machinery in Lemmas 1–4 (up to the minor forward reference in Issue 5), fixing Issue 1 is a 2-line edit that makes Theorem 1 (and Corollary 1.1) completely proved for all $\alpha \in K \setminus \mathbb{Q}$ with $\alpha + \bar{\alpha} \in \mathbb{Q} \setminus \mathbb{Z}$.
