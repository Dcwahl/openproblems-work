# Referee report: Gemini 4 Carbon

Report by Gemini 4 Carbon (gemini-4-carbon-high), an AI model, on the version at commit 83a96d3. It was given the README, `qd.py`, `renorm.py`, `certify.py`, and text excerpts of CGHMP (Theorem 1.13 and Section 6) and of Duke (Theorem 1 and closing remark). It was asked not to run code. The report is reproduced unedited below. Our responses are in [NOTE.md](NOTE.md).

---

### Summary Verdict

The mathematics of the block reduction, the right Rauzy renormalization, and **all 68 certificates in the table** ($q \le 6$) are **sound**. Modulo the proved theorems cited in CGHMP Section 6 (CGHMP Theorem 1.13 and Wormleighton [67, Theorem 8]), the certificates rigorously prove Conjecture 6.16 and rule out infinite staircases for every rational convex toric domain with $\mathrm{per}^2/\mathrm{vol} = r + 2$ for each of the 68 certified values of $r$. However, there are a few **errors** (latent code bugs in `certify.py` for $q \ge 9$ and missing certificate assertions, plus overclaims/omissions in the `README`) and several **suggestions**, numbered below.

---

### Task 1: The Symplectic / Ehrhart Reduction (`README` Section 1 & CGHMP Section 6)

1. **[Verified] Inequality direction, $k=0$ offset, and integrality of $T = n\cdot\mathrm{per}$.**
   - **Integrality of $T$:** Scaling a rational convex toric domain $X_\Omega$ so its finite negative weight expansion $(b; b_1, \dots, b_n) \in \mathbb{Z}_{>0}^{n+1}$ is primitive ($\gcd = 1$) makes $\Omega$ a primitive lattice polygon (slicing smooth lattice corners by integer weights keeps all vertices in $\mathbb{Z}^2$; conversely, in $\mathrm{AGL}_2(\mathbb{Z})$ local coordinates at each smooth corner, $\min_{\Omega}(x'+y')$ is attained at a lattice vertex of $\Omega$). Hence $\mathrm{per} = 3b - \sum b_i \in \mathbb{Z}_{>0}$ and $\mathrm{vol} = b^2 - \sum b_i^2 \in \mathbb{Z}_{>0}$, so $T = n\cdot\mathrm{per} \in \mathbb{N}$ for every $n \in \mathbb{Z}_{\ge 1}$.
   - **Direction (unbounded *above*, not below):** Infinite staircase $\implies c_{X_\Omega}(a_0) = \sqrt{a_0/\mathrm{vol}}$ (Thm. 1.13) $\implies c_k^{\mathrm{ECH}}(E(u,v)) \le c_k^{\mathrm{ECH}}(X_\Omega)$ for all $k \ge 0$ (6.1), where $u = \sqrt{\mathrm{vol}/a_0}, v = \sqrt{a_0\mathrm{vol}}$ ($uv = \mathrm{vol}$, $u+v = \mathrm{per}$, $v/u = a_0$) $\implies \mathrm{ehr}_{\Delta_{u,v}}(T) = \mathrm{cap}_{E(u,v)}(T) \ge \mathrm{cap}_{X_\Omega}(T)$ for all $T \in \mathbb{N}$ (6.3). Subtracting $\frac{T^2}{2\mathrm{vol}} + \frac{\mathrm{per}\cdot T}{2\mathrm{vol}}$ and applying Wormleighton (6.4) forces $d(T) \ge \Gamma_{T \bmod \mathrm{vol}}$ for all *sufficiently large* $T \in \mathbb{N}$.
   - **Identity (6.15) and $k=0$ shift:** Slicing $T\Delta_{u,v} \cap \mathbb{Z}^2_{\ge 0}$ by $m = \min(x,y)$ gives an exact identity for all $T = n\cdot\mathrm{per}$:
     $$d(n\cdot\mathrm{per}) = -\big(C_{a_0}^{\mathrm{CGHMP}}(n) + C_{1/a_0}^{\mathrm{CGHMP}}(n)\big) = 1 - S(n),$$
     since CGHMP sums from $k=0$ (contributing $-\frac{1}{2} - \frac{1}{2} = -1$) while the `README` sums from $k=1$. Note $S(n)$ is symmetric under $a_0 \leftrightarrow 1/a_0$. Thus a staircase forces $S(n) \le 1 - \min_r \Gamma_r$ for all large $n$ ($S$ bounded **above**), so **$S$ unbounded above** ($\limsup_{n\to\infty} S(n) = +\infty \implies \liminf_{n\to\infty} d(n\cdot\mathrm{per}) = -\infty$) rules out an infinite staircase.

2. **[Error] Equivalence for Assumption 6.5 (`README` Section 1) omits $r \ge 2$.**
   - The `README` states: *"The hypothesis that $a_0$ is irrational is the paper's Assumption 6.5. It holds exactly when $r^2 - 4$ is not a rational square, since $a_0 = (r \pm \sqrt{r^2-4})/2$."*
   - Without restricting to $r \ge 2$, this is false: rational convex toric domains can have $0 < r < 2$, i.e. $2 < \mathrm{per}^2/\mathrm{vol} < 4$ (e.g. lattice polygons approximating a quarter-disk satisfy $\mathrm{per}^2/\mathrm{vol} \to 8/\pi \approx 2.55 < 4$). There $r^2 - 4 < 0$ is not a rational square, yet $a_0 \notin \mathbb{R}$ is non-real complex rather than irrational.
   - *Impact:* Harmless for staircases and for the table—if a staircase exists, Theorem 1.13 guarantees $a_0 \in \mathbb{R}_{>0}$, forcing $r = a_0 + 1/a_0 \ge 2$ (and every listed $r$ has $r > 2$). Qualified by "$r \ge 2$", the equivalence is exact.

3. **[Suggestion] Minor notation clash in `README` Section 1, step 4.**
   - Writing `d(n·per) = -(C_{a₀}(n) + C_{1/a₀}(n))` uses CGHMP's $k=0$ definition of $C_x$ after the TLDR already defined $C_x$ starting at $k=1$. Write `d(n·per) = 1 - S(n)` directly and note CGHMP's $k=0$ convention.

4. **[Verified] Audit of non-rigorous steps in CGHMP Section 6 ("evidence") and validity of the `README`'s main claim.**
   - CGHMP calls Section 6 "evidence" because Conjectures 6.14/6.16 are unproved there and the cases $a_0 \in \mathbb{Q}$ and non-reflexive $r \in \mathbb{Z}$ are omitted.
   - Slips in CGHMP's exposition:
     1. **Eventually vs. all $T \in \mathbb{N}$:** Wormleighton [67, Thm. 8] proves (6.4) only *eventually* ($T \ge T_0(\Omega)$), so CGHMP's (6.8) ("for all $T \in \mathbb{N}$") and (6.9) ("finding *one* $T$ with $d(T) < \Gamma_r$") are literally false for small $T$. The `README` already corrects this to *"for all large $T$"*, and $S$ unbounded above yields infinitely many arbitrarily large $T = n\cdot\mathrm{per}$ with $d(T) < \min_r \Gamma_r$.
     2. **Infimum embedding & $(6.1) \iff (6.3)$:** $c_X(a_0) = \lambda_0$ is an infimum, so one need not invoke an embedding *at* $\lambda_0$ before (6.1): embeddings into $(\lambda_0 + \epsilon)X_\Omega$ for all $\epsilon > 0$ give (6.1) directly by monotonicity and conformality of $c_k^{\mathrm{ECH}}$. Also, CGHMP states $(6.1) \iff (6.3)$ for $T \in \mathbb{N}$; the reverse direction uses $c_k^{\mathrm{ECH}}(X_\Omega) \in \mathbb{Z}$ (true for lattice $\Omega$), while the reduction only needs the trivial forward direction $(6.1) \implies (6.3)$.
   - **Verdict on the `README`'s claim:** *"This rules out infinite staircases for every rational convex toric domain whose $\mathrm{per}^2/\mathrm{vol}$ equals $r + 2$"* (for each certified $r$) **is justified** (relying on CGHMP Thm. 1.13 and Wormleighton [67, Thm. 8]; Assumption 6.5 holds automatically for all 68 values).

---

### Task 2: The Block Formula and Jump Description

5. **[Verified] Exactness of the block formula, mean $0$, and jumps.**
   - With $a = \frac{p+\sqrt{D}}{2q}$, $a' = \frac{1}{a} = \frac{p-\sqrt{D}}{2q} = \frac{p}{q} - a$, we have $qa + qa' = p \in \mathbb{Z}$. Setting $k = qt + j$ ($0 \le t < m$, $1 \le j \le q$) and $\delta = \{qa\} = \{\frac{p+\sqrt{D}}{2}\}$:
     $$\{(qt+j)a\} = \{t\delta + ja\}, \qquad \{(qt+j)a'\} = \{pt - qta + ja'\} = \{-t\delta + ja'\}.$$
   - For all $t \ge 0$ and $1 \le j \le q$, $z := t\delta - ja' \equiv \frac{(qt-j)p}{2q} + \frac{qt+j}{2q}\sqrt{D} \pmod 1$ has $\sqrt{D}$-coefficient $\frac{qt+j}{2q} > 0$, so $z \notin \mathbb{Z}$. Thus $\{-z\} = 1 - \{z\} = 1 - z + \lfloor z \rfloor$, giving
     $$\{(qt+j)a\} + \{(qt+j)a'\} - 1 = j(a+a') + \lfloor t\delta - ja' \rfloor - \lfloor t\delta + ja \rfloor.$$
     Summing $j = 1,\dots,q$ ($\sum_{j=1}^q j\frac{p}{q} = \frac{(q+1)p}{2}$) and noting $F(x+1) = F(x)$ for all $x \in \mathbb{R}$ gives $S(qm) = \sum_{t=0}^{m-1} F(t\delta)$ identically.
   - **$j=q$ cancellation & distinctness of the $2(q-1)$ jumps:** For $j = q$, $\lfloor x - qa' \rfloor - \lfloor x + qa \rfloor = \lfloor x + qa - p \rfloor - \lfloor x + qa \rfloor \equiv -p$ is constant (the $+1$ and $-1$ jumps at $\{qa'\} = \{-qa\} = 1-\delta$ cancel). For $1 \le j, k \le q-1$, $\{-ja\}$ and $\{ka'\}$ have $\sqrt{D}$-parts $-\frac{j}{2q}$ and $-\frac{k}{2q}$; they can agree mod $1$ only if $k = j$, in which case $\{ja'\} - \{-ja\} \equiv j(a+a') = \frac{jp}{q} \notin \mathbb{Z}$ because $\gcd(p,q) = 1$ and $1 \le j \le q-1$. None has $\sqrt{D}$-part $0$ or $-\frac{1}{2}$, so all $2(q-1)$ jump points lie in $(0,1) \setminus \{1-\delta\}$ and are strictly distinct, giving right-continuous jumps $-1$ at $\{-ja\}$ and $+1$ at $\{j/a\}$ ($2q$ level-0 cells in every case).
   - **Mean $0$:** Using $\int_0^1 \lfloor x + c \rfloor\,dx = c$ for all $c \in \mathbb{R}$, $\int_0^1 F(x)\,dx = \frac{(q+1)p}{2} - \sum_{j=1}^q j(a+a') = 0$.

---

### Task 3: Certificate Logic and Code Audit (`qd.py`, `renorm.py`, `certify.py`)

6. **[Verified] Mathematical validity of Steps 3(a)–(d).**
   - **(a) Normalised-state repetition $\implies$ fixed words forever:** `Renorm.step()` computes $(A', u')$ and the 1-step word map solely from $(A, u)$; `QD.key()` is canonical (reduced `Fraction` pairs in $\mathbb{Q}(\sqrt{D})$); and `compose` is associative. Hence $(A_{n_0+L}, u_{n_0+L}) = (A_{n_0}, u_{n_0})$ deterministically implies every later $L$-step period composes cells by the exact same words $w_c$ (checking a second period in `certify.py` is redundant mathematically, though good defensive coding).
   - **(b) Max-plus recursion (`Wmax` / `Wmin`):** Once `apply(s, Wd) == s` holds at level $n_0$, $s^{(j)} = s$ for all $j \ge 0$. Grouping positions $r$ in $w_c$ by letter $d = w_c[r]$ gives $\max_{r:\,w_c[r]=d}(P_r(c) + M^{(j)}(d)) = (\max_{r:\,w_c[r]=d} P_r(c)) + M^{(j)}(d)$, matching `Wmax[c][i] = max(Wmax[c].get(i, pre), pre)` prior to `pre += s[i]` (and `min` for `Wmin`). Note `M, m` track *non-empty* prefixes ($1 \le t \le h$), consistently with `(1, v, v, v)` at level 0 and `compose`.
   - **(c) Constant-vector difference $\implies$ eventual periodicity:** Every word $w_c$ is non-empty, and $(\mathcal{M}v)_c = \max_d(W_{c,d} + v_d)$ satisfies $\mathcal{M}(v + \Delta\mathbf{1}) = \mathcal{M}(v) + \Delta\mathbf{1}$. Thus $v^{(j_2)} = v^{(j_1)} + \Delta\mathbf{1}$ ($0 \le j_1 < j_2$) implies by induction $v^{(m + k(j_2-j_1))} = v^{(m)} + k\Delta\mathbf{1}$ for all $m \ge j_1, k \ge 0$, yielding $v^{(j)}_c = j\lambda_+ + O(1)$ with $\lambda_+ = \frac{\Delta}{j_2-j_1} \in \mathbb{Q}$ (and analogously for min-plus).
   - **(d) Logarithmic rate for all $N$:** Right Rauzy induction keeps $0$ at the left endpoint, and because $F$ is *right-continuous*, $F(x)$ equals the cell midpoint value on every entire half-open cell $[u_i, u_{i+1})$ (including $x = 0$). Thus cell $0$'s period-$j$ excursion is the walk from $0$ of length $h_0^{(j)}$. Primitivity of the non-negative integer matrix $A_2$ (with $nc = 2q \ge 4$ and at least one row sum $\ge 2$) gives $\rho > 1$ and $h_0^{(j)} = C_0 \rho^j(1 + o(1))$ ($C_0 > 0$). Between multiples of $q$, $|S(qm+r_0) - S(qm)| < q - 1 = O(1)$. Finally, for arbitrary $N$ with $h_0^{(j)} \le \lfloor N/q \rfloor \le h_0^{(j+1)}$, **monotonicity** of $M \mapsto \max_{1\le t\le M} S(qt)$ sandwiches it between $M_0^{(j)} = j\lambda_+ + O(1)$ and $M_0^{(j+1)} = (j+1)\lambda_+ + O(1) = j\lambda_+ + O(1)$, while $\log(N/q) = j\log\rho + O(1)$ since $h_0^{(j+1)}/h_0^{(j)} \to \rho = O(1)$ (and symmetrically for $\min$). *(Suggestion: mention this monotonicity interpolation across $[h_0^{(j)}, h_0^{(j+1)}]$ in one sentence in Step 4.)*

7. **[Verified] Audit of 3(e) suspects in `qd.py`, `renorm.py`, `certify.py`.**
   - **Right Rauzy step:** Both branches (`A > B` inducing on `[0, A)` with `keep(0, A-B) + two(A-B, A, B)`, `lam = A`, `nA = A-B`; and `A < B` inducing on `[0, B)` with `two(0, A, B) + keep(A, B)`, `lam = B`, `nA = A`) are exact. $A = B = 1/2$ can never occur because $A \notin \mathbb{Q}$ at every level.
   - **Endpoint invariants & `cell(x)`:** `0` and `s.A` are preserved in `s.u` at every step, ensuring `two(A-B, A, B)` always starts at `A-B` (via `x = A` shifted by `-B`) and `keep(A, B)` starts at `A`, so no cell is mis-truncated. Binary search `cell(x)` always terminates with the unique cell containing $x \in [0,1)$, and `two` splits at all pullbacks of `u`, so `cell(x)` and `cell(x + shift)` are constant across each sub-cell.
   - **Sums-period lengthening loop:** `Wd = [sum((list(words[i]) for i in w), []) for w in Wd]` computes $\sigma(\sigma^{P-1}(c)) = \sigma^P(c)$; since word substitution $\sigma$ is a monoid endomorphism, $\sigma \circ \sigma^{P-1} = \sigma^{P-1} \circ \sigma$, so composition order is right.
   - **Cyclicity search & `QD` arithmetic:** `cyc` compares $v^{(j)}$ against $v^{(j_1)}$ for all $0 \le j_1 < j$ in exact `Fraction` arithmetic; `QD.sign` and `QD.floor` are exact (`pts.sort()` re-sorts using exact `QD.__lt__` after the float pre-sort).
   - **Bottom line:** **No bug invalidates any of the 68 certificates in the table.**

8. **[Error] Silent `int64` overflow (for $q \ge 9$) and non-sharp exponent in `primitive` (`certify.py` line 59).**
   - `primitive = bool((np.linalg.matrix_power((A2 > 0).astype(np.int64), nc) > 0).all())` has two bugs:
     1. **`int64` overflow for $q \ge 9$ ($nc \ge 18$):** Entries of $B^{nc}$ for an $nc \times nc$ $\{0,1\}$-matrix $B$ can reach $nc^{nc-1}$. For the 68 table entries ($q \le 6 \implies nc \le 12$), $12^{11} \approx 7.43 \times 10^{11} \ll 2^{63}-1 \approx 9.22 \times 10^{18}$, so **all 68 certificates are unaffected**. However, for $q \ge 9$ ($18^{17} \approx 2.18 \times 10^{21} > 2^{63}-1$ — and `results/table_q12_r10.jsonl` targets $q \le 12$, $nc \le 24$), NumPy wraps `int64` modulo $2^{64}$ into negative integers without warning, corrupting `> 0`.
     2. **Wielandt exponent:** General primitivity of an $nc \times nc$ matrix requires testing power $nc^2 - 2nc + 2$, not $nc$ (testing $nc$ can give false negatives, never false positives when overflow-free).
   - *Fix:* Repeatedly square a boolean matrix `B = (A2 > 0)` via `B = (B @ B) > 0` (or `(B.astype(np.int64) @ B.astype(np.int64)) > 0`) $\lceil \log_2(nc^2) \rceil$ times.

9. **[Error] Missing assertions before returning `'status': 'certified'` (`certify.py` lines 54–62).**
   - `certify()` returns `'status': 'certified'` without `assert primitive` or `assert lp > 0 and lm < 0`. (All 68 rows in the table visibly satisfy `primitive == True` and `lp > 0 > lm`, so the table is unaffected, but the script itself would mark a bounded or imprimitive output as `'certified'`.)

10. **[Suggestion] Minor code hygiene (`certify.py`, `qd.py`).**
    - `Amat` (`certify.py` line 36) is dead code; `A2` (line 56) uses `float64` default dtype instead of integer/`object`; `QD.D` is mutated as a global class attribute in `setup()`.

---

### Task 4: Overclaims, Missing Caveats, and "Optimally $\pm O(\log n)$"

11. **[Error / Overclaim] "$c_+ > 0 > c_-$ given in closed form" and "exact computations in $\mathbb{Q}(\sqrt{D})$" (`README` TLDR & Status).**
    - Only $\lambda_\pm \in \mathbb{Q}$ is computed in closed form. Neither the `README` nor `certify.py` gives $\rho$ or $c_\pm = \lambda_\pm/\log\rho$ in closed form: line 58 computes `rho = max(abs(np.linalg.eigvals(A2)))` numerically in `float64`, and the table rounds $\rho$ to 6 significant digits (making quadratic units such as $2177 + 176\sqrt{153} \approx 4353.99977$ for $r = 13/2$ print as integers `4354`, `93102`, `1454`, etc.). (Note: floating-point `eigvals` does not affect the proof that $S$ is unbounded with rate $\lambda_\pm/\log\rho$, since $\rho > 1$ is guaranteed abstractly by primitivity of the exact integer matrix $A_2$.)
    - *Suggestion to make the closed-form claim literally true:* By Kac's lemma, the level-$n_0$ cell-length vector is the left Perron eigenvector of $A_2$, so $\rho$ is **literally the reciprocal product of the Rauzy scaling factors `lam` over one lengthened period**, $\rho = (\prod_{t=n_0}^{n_0+PL-1} \lambda_t)^{-1} \in \mathbb{Q}(\sqrt{D})$ (a quadratic unit, e.g. $23 + 4\sqrt{33}$ for $7/2$ and $\frac{11+3\sqrt{13}}{2}$ for $7/3$). Accumulating `lam` in `QD` yields $\rho$ (hence $c_\pm = \lambda_\pm/\log\rho$) in exact closed form.

12. **[Error] Missing $r \notin \mathbb{Z}$ ($2 \le q \le 5$ in lowest terms) in the TLDR list description.**
    - The TLDR states: *"The listed values are every $r = p/q$ with $q \le 5$ and $2 < r \le 10$ ($r^2 - 4$ not a rational square), except $35/4$ and $39/4$, plus $17/6$ and $23/6$: 68 values."*
    - Integers $r \in \{3, 4, \dots, 10\}$ have $q = 1 \le 5$ and $r^2 - 4$ not a rational square, yet have $S \equiv 0$. Replace `$q ≤ 5$` by `$p/q$ in lowest terms with $2 ≤ q ≤ 5$` (with that fix, the count $7 + 15 + 13 + 31 + 2 = 68$ and the excluded rational-square cases $5/2, 10/3, 17/4, 26/5, 13/6$ are exact).

13. **[Suggestion] Imprecise wording in Section 3, Step 2 ("becomes fixed after a few periods").**
    - `while apply(s, Wd) != s:` checks $A^P s = s$ directly on `base` (level $n_0$). That means $s$ is *periodic* of period $P \mid 12$ from the very start of the cycle (fixed by $A^P$ immediately at $n_0$), not fixed only after a transient pre-period of a few periods.

14. **[Verified] "Optimally $\pm O(\log n)$ in the paper's sense (6.10), with integer sequences" is justified.**
    - From $\max_{1\le m\le n} S(m) = c_+\log n + O(1)$ and $\min_{1\le m\le n} S(m) = c_-\log n + O(1)$ ($c_+ > 0 > c_-$), one gets $|S(n)| \le \max(c_+, |c_-|)\log n + O(1) = O(\log n)$.
    - Choosing $n_k \in \{1, \dots, N_k\}$ ($N_k = q h_0^{(k)}$) achieving $S(n_k) = \max_{n \le N_k} S(n)$ and passing to a subsequence along which $S(n_k)$ increases strictly forces the integers $n_k$ to increase strictly while $S(n_k) = c_+\log N_k + O(1) \ge c_+\log n_k + O(1) > K\log n_k$ for any $0 < K < \min(c_+, |c_-|)$ and large $k$ (and symmetrically $S(n'_k) < -K\log n'_k$). This establishes CGHMP's definition of "optimally $\pm O(\log n)$" in Conjecture 6.16 (and, together with $d(T) = O(\log T)$ from Hardy–Littlewood [25] for quadratic surds, Conjecture 6.14 for $d(T)$).

---

### Task 5: Literature

15. **Known results vs. open territory:**
    - **One-sided unboundedness of $C_a(n) + C_{1/a}(n)$ ($a + 1/a \in \mathbb{Q} \setminus \mathbb{Z}$):** As of Duke (*Acta Arith.* 214, 2024), only two-sided unboundedness was proved and the one-sided problem was explicitly stated as open. Whether a proof of the one-sided bound (in general or for specific $r$) has appeared since Duke (2024): **not sure**. (Methodologically, once Section 3 reduces $S(qm)$ to a zero-mean step cocycle over a *single* quadratic rotation $\delta$, periodicity of the induced partition is an instance of Boshernitzan–Carroll, *J. Anal. Math.* 72 (1997), and Ostrowski/Rauzy skew-product discrepancy methods go back to Sós, Dupain, Conze–Keane, and Ralston.)
    - **CGHMP Conjecture 1.23 for whole classes of rational polygons:** Confident that Conjecture 1.23 is proved for **all rational ellipsoids** $E(a,b)$ (Cristofaro-Gardiner–Kleinman, *J. Lond. Math. Soc.* 2020; also recovered in CGHMP) and for **all rational Hirzebruch surfaces / one-point blowups of $\mathbb{CP}^2$** (Bertozzi et al., *Symplectic Geometry* / arXiv:2010.08567, cited in CGHMP). For complete classifications of other multi-parameter rational polygon classes (e.g. all rational polydisks or general multi-blowups) after CGHMP: **not sure**.

---

### Task 6: Why $\lambda_- = -\lambda_+$ Holds in Every Case

16. **Mechanism and roadmap toward a general proof of $\lambda_- = -\lambda_+$:**
    - **Why the `README`'s two symmetries look insufficient—and how they actually reduce the problem:** First, the `README`'s "two symmetries" ($F(-\delta - x) = -F(x)$ and evenness of the bi-infinite walk from $0$) are the *same* identity: since $t\delta$ never hits a discontinuity of $F$ ($\sqrt{D}$-parts $\frac{t}{2}$ vs. $-\frac{j}{2q}$ for $1 \le j \le q-1$), $F(-(t+1)\delta) = -F(t\delta)$ holds for *every* $t \in \mathbb{Z}$, whose sum is $W(-m) = W(m)$. Along a forward excursion, $\iota(x) = -\delta - x$ both negates $F$ and reverses time ($\iota \circ R_\delta = R_{-\delta} \circ \iota$); each flips $\max \leftrightarrow \min$, so their composition cancels. **However**, summing $F(-\delta - t\delta) = -F(t\delta)$ from $0$ under the *backward* rotation $R_{-\delta}$ gives, for every $m \ge 0$,
      $$S_{m+1}^{R_{-\delta}}(0) = F(0) + \sum_{t=0}^{m-1} F(-\delta - t\delta) = F(0) - S(qm).$$
      Taking $\max_{m \le M}$ shows that $\lambda_- = -\lambda_+$ is **equivalent** to $c_+(R_{+\delta}, F;\, 0) = c_+(R_{-\delta}, F;\, 0)$ (same upper rate under $+\delta$ and $-\delta$).
    - **Exact Karp cycle-mean duality under word reversal:** In the certificate's substitution $c \mapsto w_c$ with invariant sums $s_c = \sum_{r} s_{w_c[r]}$, reversing every word ($w_c \mapsto w_c^{\mathrm{rev}}$) replaces the prefix weight $P_{\mathrm{before}}(r)$ on each transition $c \to d$ ($w_c[r] = d$) by
      $$P_{\mathrm{after}}(r) = -P_{\mathrm{before}}(r) + (s_c - s_d).$$
      Around every closed cycle in the cell graph, the coboundary $s_c - s_d$ telescopes to $0$. By Karp's cycle-mean theorem, **$\lambda_+(w^{\mathrm{rev}}) = -\lambda_-(w)$ identically**. Since $w^{\mathrm{rev}}$ is the time-reversed ($R_{-\delta}$) excursion composition, $\lambda_- = -\lambda_+$ follows whenever the periodic renormalization of $(R_{+\delta}, F)$ is cycle-conjugate to that of $(R_{-\delta}, F)$.
    - **Immediate proof when $\delta$ has odd continued-fraction period (norm $-1$ unit, e.g. $r = 7/3, 9/2, 11/3, 17/6$):** After one odd CF period ($L/2$ Rauzy steps), right Rauzy induction reaches $A_{L/2} = \delta = 1 - A_0$ (which is $R_{-\delta}$), with partition $1 - u^{(0)}_{\mathrm{rev}}$ and reversed negated sums $s^{(L/2)}_{nc-1-c} = -s^{(0)}_c$ (verified explicitly on $r = 7/3$, $L = 6$, where Level 3 has $A_3 = \delta$ and $s^{(3)}_{5-c} = -s^{(0)}_c$). Conjugating by $y \mapsto 1 - y$ maps $(R_{+\delta}, F)$ to $(R_{+\delta}, -F)$ every half-period, forcing $\lambda_- = -\lambda_+$.
    - **Universal palindromic Galois symmetry for *all* $r = p/q$ (including even CF period / no norm $-1$ unit, e.g. $D = 21, 33$):** Write $\delta = \frac{\sqrt{D} - m}{2} \in (0,1)$ with $m = 2\lfloor(p+\sqrt{D})/2\rfloor - p \in \mathbb{Z}_{>0}$. For all $q \ge 2$ ($D = p^2 - 4q^2$ non-square), $D \ge 13$, so the Galois conjugate satisfies $\bar{\delta} = \frac{-\sqrt{D}-m}{2} < -1$ and $-\bar{\delta} = m + \delta$. By Galois's theorem on continued fractions, $1/\delta$ is reduced—so $\delta = [0; \overline{a_1, \dots, a_{k-1}, m}]$ is *always* purely periodic after `0;`—and the reversed period equals $-\bar{\delta} = [m; \overline{a_1, \dots, a_{k-1}, m}]$, forcing **$(a_1, \dots, a_{k-1})$ to be a palindrome for every $r = p/q$** (e.g. $7/2 \mapsto [0;\overline{2,1,2,5}]$, $11/5 \mapsto [0;\overline{1,3}]$). Hence the Gauss/Rauzy period matrix is always conjugate to its transpose, making the forward cocycle $(R_{+\delta}, F)$ and backward cocycle $(R_{-\delta}, F)$ (whose max-plus rate is $-\lambda_-$) dual in the natural extension / Ostrowski skew-product. Exhibiting this transpose involution explicitly on the $2q$-cell partition (or on Ostrowski digits) would prove $\lambda_- = -\lambda_+$ for all $r$.
