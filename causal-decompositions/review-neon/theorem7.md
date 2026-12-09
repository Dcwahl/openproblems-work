# Referee report on Theorem 7 (crown.md §6)

Referee: Gemini 4 Neon (xhigh), via the Antigravity CLI, 2026-12-08. It was given crown.md §§1–2 (definitions), §6
(Theorem 7 and its proof), `scripts/twocut.py` and `scripts/check_ring.py`, and asked to check the proof, the
equivalence "at most two non-scalar ξ's ⇔ some pair commutes or anticommutes", whether the script checks what the text
says, and overclaims. Line references in the report are to that packet, not to the current files.

**Verdict: the theorem and its constructions are correct; no errors.** The gaps it lists are omissions. All were fixed
before the commit that added this file:
* Case B, scalar z: τ3 = z and "identities elsewhere" were missing from the text (the script had them).
* Case A: a, b, c, d real and normalised; the reduction of anticommuting y, z to iX, iZ spelled out; the x branch
  argument (D diagonal commutes with CNOT₁₂; X(uD)X = u) written out.
* §1: one line on why a scalar ξ means commute or anticommute (det ξ = 1, so ξ = ±1).
* "Pair of distinct lines" in the definition of monomial; the K = 4 tensor instance moved out of the
  triple-commutator bullet (its triple commutator is trivial).
* Script: gate unitarity and isometry now asserted in the float checks; the formula for X u† X u checked
  symbolically; check 4 listed in the docstring; case B diagonalises the better-conditioned generator.

Not changed: the "(proved)" label on the triple-commutator bullet (from the earlier write-up, refereed by Carbon: a
Frobenius distance ≈ 8 against rounding errors of order 1e-15).

The report follows.

---

Overall: the theorem and its constructions are **mathematically correct**, with no errors found. There are a few minor exposition omissions in the written proof and minor assertion gaps in the script checks.

*(Verification note: the referee could not run `twocut.py` end to end (no sympy, no data files in its sandbox); it re-derived the symbolic identities with exact rational polynomial arithmetic and re-ran the constructions in numpy against `check_ring.py`, cost ≤ 1.1e-29.)*

---

### 1. Proof correctness and completeness — **GAP** *(minor omissions only; mathematically sound)*

* **Three reductions** ([theorem7.md](theorem7.md)): **OK.**
  * *Rotation:* $s \mapsto s+4 \pmod 6$ maps $(6,1)\to(4,5)\to(2,3)\to(6,1)$ ($\tau_1\to\tau_2\to\tau_3\to\tau_1$) and $(1,2)\to(5,6)\to(3,4)\to(1,2)$ ($\phi_2\to\phi_3\to\phi_1\to\phi_2$), preserving site order as well. Applying the site permutation $P$ to $\tau_1 V = \phi_2 V x$, $\tau_2 V = \phi_3 V y$, $\tau_3 V = \phi_1 V z$ gives $\tau'_2 V' = \phi'_3 V' x$, $\tau'_3 V' = \phi'_1 V' y$, $\tau'_1 V' = \phi'_2 V' z$, i.e., ring data for $(z, x, y)$. The relations shift cyclically ($r_1\to r_2\to r_3\to r_1$), and order-3 shifts move any unordered pair to $\{y, z\}$.
  * *Phases:* Each of $r_1, r_2, r_3$ has exponent sum $1$ in each generator; scaling a generator and its matching $\tau_i$ by a unit scalar preserves unitarity, relations, commutation/anticommutation, scalarity, and staircase conditions.
  * *Basis:* For unitary $W$ (left implicit by $W^\dagger$), $\tau V = \phi V (WsW^\dagger) \implies \tau(VW) = \phi(VW)s$, and $VW$ is an isometry.
* **Anticommuting $2\times 2$ unitaries $\to (iX, iZ)$** ([theorem7.md](theorem7.md)): **OK** (slightly terse). $yz=-zy \implies y = -zyz^{-1} \implies \operatorname{tr} y = \operatorname{tr} z = 0$. Scaling into $SU(2)$ *first* writes $y = i\mathbf{n}_y\cdot\boldsymbol{\sigma}$, $z = i\mathbf{n}_z\cdot\boldsymbol{\sigma}$ with unit $\mathbf{n}_y, \mathbf{n}_z \in \mathbb{R}^3$ (before phase removal "their Bloch vectors" is slightly loose), and $yz+zy = -2(\mathbf{n}_y\cdot\mathbf{n}_z)I = 0$ gives $\mathbf{n}_y \perp \mathbf{n}_z$. Completing to a right-handed frame $(\mathbf{n}_y, \mathbf{n}_z\times\mathbf{n}_y, \mathbf{n}_z)$ and using surjectivity of $SU(2)\to SO(3)$ avoids any orientation obstruction and sends $(y,z)\mapsto(iX,iZ)$. Worth stating explicitly that $a,b,c,d\in\mathbb{R}$ with $a^2+b^2+c^2+d^2=1$.
* **Identity $r_1 = r_3$ and $r_1 - r_2 = -4(ac-bd)u$** ([theorem7.md](theorem7.md)): **OK.** Exact (including the sign): $r_1 = r_3 = XuZ$ holds identically without $|u|=1$; $r_1 - r_2 = -4(ac-bd)u$ holds for all $u\in SU(2)$. Since $u$ is invertible, relations hold iff $ac=bd$.
* **4-qubit-code construction for $x$** ([theorem7.md](theorem7.md)): **OK** (slightly compressed). The five stabilizers commute pairwise, are independent (implying $Z_4Z_6=+1$), and define the isometric $V|k\rangle = \frac{1}{\sqrt{2}}\sum_{m=0}^1 |k\oplus m\rangle_1 |k\oplus m\rangle_2 |0\rangle_3 |m\rangle_4 |0\rangle_5 |m\rangle_6$ with $\bar{X} = X_4X_6$, $\bar{Z} = Z_2Z_4$. Gates for $y, z$ are unitary and exact. For $x$, $\tau_1$ and $\phi_2$ are unitary (with $D = u^\dagger X u X$ unitary, and $\mathrm{CNOT}_{12}$ controlled on site 1 targeting site 2, fixed by the text's description). Because $D$ is diagonal when $ac=bd$, $D_1$ preserves $Z_1Z_2=+1$ and commutes with $\mathrm{CNOT}_{12}$; on the $m=1$ branch site 1 holds $k\oplus 1$, so applying $D$ then $u$ to site 1 acts logically as $X(uD)X = X(XuX)X = u$ (line 30 writes only "Since $u\cdot D = XuX$, both branches then act as $u$", leaving the conjugation by $X$ and commutation with $\mathrm{CNOT}_{12}$ implicit). The formula $XDX = Xu^\dagger Xu = (a^2+b^2-c^2-d^2) + 2i(ac-bd)Y + 2i(ad+bc)Z$ is exact (even without $|u|=1$), so $XDX$—hence $D$—is diagonal iff $ac=bd$.
* **Case B** ([theorem7.md](theorem7.md)): **Minor GAP.**
  * *Scalar $z$* ([line 39](theorem7.md)): omits **$\tau_3 = z$** (i.e. $z_{11} I_4$) **and "identities elsewhere"** (unlike scalar $y$ on line 38; [twocut.py.txt](twocut.py.txt) does include `'tau3': z[0, 0] * one`). Without it, $\tau_3 V = \phi_1 V z$ fails unless $z$ was first phase-reduced to $1$.
  * *Scalar $y$* ([line 38](theorem7.md)): valid, though writing $\tau_2 = y$ slightly abuses dimensions ($y$ is $2\times 2$ scalar $\lambda I_2$; $\tau_2 = \lambda I_4$).
  * *Commuting non-scalar $y, z$* ([lines 40–42](theorem7.md)): reuses Case A's $a,b,c,d$ without stating that $x$ is phase-scaled into $SU(2)$ with real $a,b,c,d$ (needed both for the exact equality without an $\alpha_x$ factor and to conclude $(a+id)(b^2+c^2)=0 \implies a=d=0$ or $b=c=0$). Under that convention, $r_1 = r_3 = yxz$ and $(r_1 - r_2)_{11} = (a+id)(b^2+c^2)(1-p^2)(1-q^2)/(pq)$ are exact, and $p^2\ne 1\ne q^2$ forces $x$ diagonal or anti-diagonal (and conversely both satisfy $r_1=r_2$).
  * *Repetition code* ([lines 44–45](theorem7.md)): **OK** (implicit that sites $1,3,4,5$ are in $|0\rangle$ and unmentioned gates are $I_4$). All three staircase conditions hold identically for arbitrary diagonal unitaries $y, z$ and diagonal or anti-diagonal unitary $x$.

---

### 2. Equivalence of "at most two non-scalar $\xi_i$'s" and "some pair commutes or anticommutes" — **OK**

Exact for $K=2$. Each $\xi_i$ ([crown_s1_s2.md](crown_s1_s2.md)) is a group commutator $hg^{-1}h^{-1}g$ with $\det(\xi_i) = 1$ (even for $g,h\in U(2)$). Thus if $\xi_i = \lambda I_2$, then $\lambda^2 = \det(\lambda I_2) = 1$, so $\lambda \in \{+1,-1\}$, giving $gh = hg$ ($\lambda=1$) or $gh = -hg$ ($\lambda=-1$). Having at most two non-scalar $\xi_i$'s means at least one $\xi_i$ is scalar, i.e., some pair commutes or anticommutes. *(Note: [crown_s1_s2.md](crown_s1_s2.md) asserts this without the one-line determinant argument; it fails for $K\ge 3$ where $\lambda$ can be any $K$-th root of unity.)*

---

### 3. Does `twocut.py` check what the text claims? — **GAP** *(minor assertion gaps; core symbolic proof is sound)*

What **is** sound:
* **Gröbner reduction with $J^2 = -1$** ([twocut.py.txt](twocut.py.txt)): Ideal membership in $\mathbb{Q}[a,b,c,d,J,\dots]/\langle J^2+1,\dots\rangle$ is exact over $\mathbb{Q}(i)$. Substituting $J \mapsto -J$ (`hX`, line 145) matches Hermitian conjugation on the real locus $a,b,c,d\in\mathbb{R}$, and line 163 properly sets `ax=ay=az=1` before checking unitarity (so it does not falsely treat the phases as real). Using `diag(1, 1, c[1,1], c[0,0])` with `c = X u^+ X u` matches `D = u^+ X u X = X c X` because line 159 verifies `c[0,1] = c[1,0] = 0` mod `ac - bd`.
* **Case B generic entries & `.inv()` vs adjoints** ([twocut.py.txt](twocut.py.txt), [L171-L190](twocut.py.txt)): No missing unitary edge cases. A vanishing rational-function identity in free entries holds at every specialization where denominators are nonzero; here `.inv()` introduces only powers of $p, q$ (step 1c) and $\det x$, $\det y$, or $y_0 y_1$ (step 1d), all nonzero for unitary matrices, and $U^{-1} = U^\dagger$ on unitaries.
* **Exact $2T$ check** ([twocut.py.txt](twocut.py.txt)): Sound. In $\mathbb{Z}[\frac{1}{8},\sqrt{5}]$ with $|q|\le 8$, distinct elements are separated by $\ge 6.97\times 10^{-3} \gg 10^{-12}$, so `recognise` is unique. Finite semigroup closure in $SU(2)$ equals the generated subgroup, and among order-24 finite subgroups of $SU(2)$, `tr.count(0) == 6` uniquely identifies $2T$ ($C_{24}$ has 2, $2D_6$ has 14). Entries of `gg * M` have no radical denominators, so `sp.expand` is canonical. `nz(e) == False` is sound (any missed `radsimp` simplification only causes a false negative).

Gaps / discrepancies:
1. **Float checks skip unitarity and isometry assertions:** Standalone [check_ring.py.txt](check_ring.py.txt) enforces isometry/unitarity via `polar()` inside `unpack()`, which `twocut.py` bypasses. `CR.report` ([L112-L119](check_ring.py.txt)) only *prints* `V`'s isometry error (no assertion) and never checks or prints unitarity of `tau1..phi3`; step 4 ([twocut.py.txt](twocut.py.txt)) checks neither. This matters in principle because `build_float` zeros off-diagonal entries of `c` (line 296, guarded only to `1e-8`) and of `y, z` / diagonal `x` (lines 119–122).
2. **`XDX` formula not symbolically checked:** Step 1b asserts `cmat[0,1] = cmat[1,0] = 0` under `ac = bd`, but does not check the explicit expansion on [theorem7.md](theorem7.md) or the "only if" direction of diagonality.
3. **Unchecked trivialities in 1c/1d:** Step 1d omits unitarity checks for the gates and isometry checks for `V` (unlike 1b), calls rational-function identities "polynomial identities" ([L181](twocut.py.txt)), and does not programmatically check `sp.denom(...)` is nonvanishing on unitaries. Step 1c checks the algebraic identity for $(r_1-r_2)_{00}$; deducing $a=d=0$ or $b=c=0$ uses $a,b,c,d\in\mathbb{R}$ on paper.
4. **Unnormalized `V` in `exact_2T`:** `V` is kept unnormalized over $\mathbb{Q}(i,\sqrt{5})$ with `V.H * V = lam * I` (`lam > 0`, [L253-L254](twocut.py.txt)). The exact check is valid by homogeneity, though the actual normalized isometry $V/\sqrt{\lambda}$ generally adds a scalar $\sqrt{\lambda}$ (e.g. $\sqrt{2}$ from `CODE4`) outside $\mathbb{Q}(i,\sqrt{5})$.
5. **Minor script nits:** The module docstring ([L19-L26](twocut.py.txt)) lists only checks 1–3, omitting step 4 (`synthetic`). In `synthetic()` ([L328](twocut.py.txt)), `c = b*d/a` skips $a=0$ boundary cases (covered symbolically). In `build_float` ([L305](twocut.py.txt)), the `if ... else t[2]` condition is redundant after line 302 and always diagonalizes `t[1]` even when `t[1]` is near-scalar and `t[2]` is better conditioned (at gap $10^{-8}$, cost degrades to $\sim 10^{-17}$). Note also step 3 validates the `three-cut` gap via `‖mn ± nm‖ > 1e-6`, which equals `‖ξ ∓ I‖` for unitary $m, n$, cleanly separated from `tol = 1e-9`.

---

### 4. Overclaims or unclear points in the text — **GAP** *(minor)*

* **"Not killed by triple commutators (proved)"** ([theorem7.md](theorem7.md)): Labeled `(proved)` on the strength of a floating-point evaluation `≈ 8` in `circrep.py` without an explicit error bound or exact witness (and `ρ_g` / `circrep.py` are outside the provided excerpt). Also, placing the $K=4$ tensor instance in this bullet invites misreading: since each two-cut factor has a scalar $\xi_i$, $[[\xi_1,\xi_2],\xi_3] = 1$ in the tensor product too (only the three individual $\xi_i$'s are non-scalar).
* **Step 1 summary** ([theorem7.md](theorem7.md)): "for all $(a,b,c,d)$ with $ac=bd$" omits the normalization $a^2+b^2+c^2+d^2=1$ (and $a,b,c,d\in\mathbb{R}$).
* **Monomial definition** ([theorem7.md](theorem7.md)): Say "a pair of *distinct* (or orthogonal) lines"; the $2T$ irreducibility / no-index-2-subgroup argument itself is completely valid (it rules out preserving any 1- or 2-element set of lines).
* **`qudit_k3_s3` bound** ([theorem7.md](theorem7.md)): $\sqrt{24 \times 3.8\times 10^{-15}} \approx 3.02\times 10^{-7}$ and $10\times \approx 3.02\times 10^{-6}$ are right, implicitly assuming the stored float array `qudit_k3_s3` is (or is $\ll 10^{-7}$ from) an exact representation of $\Gamma$.
* **Bond ordering & indexing conventions:** Tensor factors for gates follow the written order inside `{6,1}`, `{4,5}`, etc. in [crown_s1_s2.md](crown_s1_s2.md) consistently everywhere, but worth stating once that bonds are ordered pairs. Also note 1-based indexing in `theorem7.md` (`(r1 - r2)₁₁`) and `twocut.py`'s docstring (`c22, c11`) vs 0-based indexing in `twocut.py`'s code/output (`(r1 - r2)_00`, `c[1, 1], c[0, 0]`).
* **External references:** `R_ex`, Prop. 3, and `ρ_g` are cited from omitted sections (§3–§5) and were taken as given here.
