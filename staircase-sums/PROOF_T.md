# Proof of Conjecture T

> **Repo note (2026-12-15).** Written by Gemini (gemini-4-neon-xhigh) in one pass, from PROOF_rational.md §3g and the agent reports. The main session checked the critical path (Lemmas 1–3, Theorem T(1), Remark 1) by hand. A separate Claude (Opus) instance refereed it with independent code: **overall MINOR, no MAJOR or WRONG item, critical path correct** (review/opus-T.md, which also writes out Remark 1 in full as its Proposition L). PROOF_rational.md §3h gives the critical path with the fixes applied. Not checked by a person. The text below is Gemini's, unedited; the referee's fixes:
> 1. Remark 1 uses "Z̃_i ∈ {0, 4pq} ⇒ PA_i ∈ {0, 4pq}". That needs the stronger form of Lemma 2(4), "Y_i ≡ 0 (mod 4pq) ⇒ PA_i ∈ {0, 4pq}", which the given proof already yields (only y_i mod 2p and mod 2q are used).
> 2. The dependency lists of Corollaries 1–2 should also name Lemma F, CGHMP Theorem 1.13 and Proposition 2.8, and PROOF_rational.md §1.
> 3. Remark 1 suffices for "no staircase", but Corollary 1's c_X ≡ 1/2q just left of a0 needs T(2).
> 4. T(2) depends on Theorem F(ii) (κ− ≤ 0, i.e. monotonicity of c_X) through Lemma 2(6); the statement should say so.
> 5. §1, "Remark (abstract classes)": "purely algebraically" is inaccurate, since Lemma 2(1) uses Karshon–Kessler positivity (symplectic topology). The claim that T(2) holds for abstract classes is unsupported.
> 6. Cosmetic: s, r, b are used both as parameters and as indices.
>
> Scripts: verify_T.py is in scripts/experiments/residual/fibre/conjT/ (paths adapted to the repo), with the referee's refcheck.py, refextra2.py and lemma4_coeffs.py; logs in results/residual/fibre/conjT/.

This note proves **Conjecture T** of `PROOF_rational.md` §3g in full generality, including both the strict right-hand slope inequality $\kappa_+ > \frac{1}{4p}$ (with an explicit gap) and the exact left-hand equality $\kappa_- = 0$, for every residual rational convex toric domain (monotone or not) with $q \ge 2$ satisfying (6.3).

Combined with Theorem F (§3g), this eliminates infinite staircases in every residual class with $q \ge 2$. Together with Theorem 6 (§3f, $q = 1$) and Theorem 4 (§3, non-residual classes, conditional on `PROOF.md` and `PROOF_integer.md`), it completes CGHMP Conjecture 1.23 for all rational convex toric domains.

Labels follow the required convention: **PROVED** (complete proof given), **CHECKED** (exact integer/Fraction computation, scope stated), **CONJECTURED** (open).

---

## 1. Setup and Main Result

Let $X = X_\Omega$ be a rational convex toric domain (monotone or not) in the residual family with $q \ge 2$:
- $a_0 = p/q$ with coprime integers $p > q \ge 2$;
- primitive integral negative weight expansion $A = (b; b_1, \dots, b_n)$ ($b_1, \dots, b_n \ge 0$, $n \ge 0$);
- $\operatorname{per} = 3b - \sum_{t=1}^n b_t = 2(p+q)$ and $\operatorname{vol} = b^2 - \sum_{t=1}^n b_t^2 = 4pq$.

Assume $X$ satisfies (6.3). Let $w_0 = w(a_0)$ be the weight expansion of $a_0$ (length $m_w$) and $N := n + m_w$. Work in $H_2(\mathbb{C}P^2 \# N \overline{\mathbb{C}P}^2; \mathbb{Z})$ with standard basis $L, E_1, \dots, E_N$ ($L^2 = 1$, $E_t^2 = -1$, other pairings $0$) and standard canonical class $K = -3L + \sum_{t=1}^N E_t$, so $c_1(v) = -K \cdot v$. As in `PROOF_rational.md` §3g, a vector $(v_0; v_1, \dots, v_N)$ represents the homology class
$$v = v_0 L - \sum_{t=1}^N v_t E_t,$$
so $v_0 = v \cdot L$, $v_t = v \cdot E_t$, $u \cdot v = u_0 v_0 - \sum_{t=1}^N u_t v_t$, and $c_1(v) = 3 v_0 - \sum_{t=1}^N v_t$. Note that $E_t$ has vector $(0; 0, \dots, -1 \text{ at } t, \dots, 0)$.

Set
$$A := bL - \sum_{t=1}^n b_t E_t, \qquad W := A - \sum_{j=1}^{m_w} (2q w_{0,j}) E_{n+j}.$$
By Lemma F (`PROOF_rational.md` §3g), (6.3) holds if and only if there is a Cremona transformation $\Phi$ (a composition of reflections in $(-2)$-classes $L - E_a - E_b - E_c$) sending $W$ to the fibre class $F := L - E_{i_1}$ for some $i_1 \in \{1, \dots, N\}$. For small $s > 0$, write $\operatorname{head}(a_0 \pm s) = w_0 + s B_\pm$ (Lemma H), define
$$B_\pm^{\mathrm{cls}} := -\sum_{j=1}^{m_w} B_{\pm, j} E_{n+j}$$
(represented by the vector $(0; 0^n \mid B_\pm)$), and in the $F$-frame put
$$PA := \Phi(A), \qquad PB_\pm := \Phi(B_\pm^{\mathrm{cls}}), \qquad Y := PA + 4p\, PB_+, \qquad Z := PA - 4p\, PB_-.$$
Let $\kappa_\pm$ be the slopes of Theorem F (`PROOF_rational.md` §3g):
$$\kappa_+ = \max\left\{\frac{-PB_{+,i}}{PA_i}\ (PA_i > 0),\ \frac{PB_{+,i}}{4pq - PA_i}\ (PA_i < 4pq),\ \frac{1}{4p}\right\},$$
$$\kappa_- = \max\left\{\frac{-PB_{-,i}}{PA_i}\ (PA_i > 0),\ \frac{PB_{-,i} - 2q}{4pq - PA_i}\ (PA_i < 4pq),\ -\frac{1}{4p}\right\},$$
where $i$ ranges over $\{1, \dots, N\} \setminus \{i_1\}$.

**Theorem T (PROVED).** *Let $X$ be any residual rational convex toric domain with $a_0 = p/q$, $\gcd(p,q) = 1$, $p > q \ge 2$, satisfying (6.3). Then:*
1. $\displaystyle \kappa_+ \ge \frac{1}{4p} + \frac{1}{4p(2pq - 1)} > \frac{1}{4p}$;
2. $\displaystyle \kappa_- = 0$ *(attained by a head row with $c_\mu = 2q m_L$ for some integer $m_L \in \{1, \dots, 2p - 1\}$)*.

**Corollary 1 (PROVED, modulo Theorem F of `PROOF_rational.md` §3g).** *No residual rational convex toric domain (monotone or not) with $q \ge 2$ has an infinite staircase. Moreover, if $X$ satisfies (6.3), then there exists $\delta > 0$ such that $c_X(z) = \frac{1}{2q}$ on $(a_0 - \delta, a_0]$ and $c_X(z) = \frac{1}{2q} + \kappa_+(z - a_0)$ on $[a_0, a_0 + \delta)$ with $\kappa_+ > \frac{1}{4p}$.*

*Proof.* If $X$ fails (6.3), it has no infinite staircase by CGHMP Theorem 1.13 and Proposition 2.8 (`PROOF_rational.md` §1). If $X$ satisfies (6.3), Theorem T gives $\kappa_+ > \frac{1}{4p}$ and $\kappa_- = 0 > -\frac{1}{4p}$, so Theorem F(iii)–(iv) applies directly. $\square$

**Corollary 2 (PROVED, modulo Theorem 4, Theorem 6, and Theorem F of `PROOF_rational.md`, hence conditional on `PROOF.md` and `PROOF_integer.md`).** *CGHMP Conjecture 1.23 holds for every rational convex toric domain.*

*Remark (abstract classes).* Theorem T(1) and the weaker bound $\kappa_- \ge -\frac{1}{4p} + \frac{1}{4p(2pq - 1)}$ (Remark 1 in §5) hold purely algebraically for *every* integral vector $A = (b; b_1, \dots, b_n)$ with $A^2 = 4pq$, $c_1(A) = 2(p+q)$, and $W \sim F$, without assuming $A$ arises from a toric domain or using monotonicity of $c_X$. Theorem T(2) ($\kappa_- = 0$) also holds for every such abstract class once $0 \le PB_{-,i} \le 2q$ (which follows from $W \in \bar{C}$ and monotonicity of ball packings via McDuff's ball-packing sharpness theorem, JDG 88 (2011)).

---

## 2. Continued Fraction and Head-Derivative Identities

Since $a_0 = p/q > 1$ is not an integer ($\gcd(p,q)=1$, $q \ge 2$), it has a unique simple continued fraction expansion
$$a_0 = [k_0; k_1, \dots, k_m], \qquad m \ge 1,\quad k_0, \dots, k_{m-1} \ge 1,\quad k_m \ge 2.$$
Define the convergent numerators and denominators $P_r, Q_r$ by $P_{-1} = 1, Q_{-1} = 0$, $P_0 = k_0, Q_0 = 1$, and
$$P_r = k_r P_{r-1} + P_{r-2}, \qquad Q_r = k_r Q_{r-1} + Q_{r-2} \qquad (1 \le r \le m).$$
Then $P_m = p$, $Q_m = q$, and $m_w = \sum_{r=0}^m k_r \ge k_0 + k_m \ge 3$ (so $N = n + m_w \ge 3$). Partition the indices $\{1, \dots, m_w\}$ into blocks $0, 1, \dots, m$ of lengths $k_0, k_1, \dots, k_m$.

**Lemma 1 (PROVED).** *For $r \in \{0, \dots, m\}$, let $t_r := (-1)^{r-1}(p Q_{r-1} - q P_{r-1}) > 0$ be the Euclidean remainders ($t_{-1} = p, t_0 = q, t_{r+1} = t_{r-1} - k_r t_r, t_m = 1, t_{m+1} = 0$). Then:*
1. *For $j$ in block $r$, $w_{0,j} = t_r / q$, so $2q w_{0,j} = 2 t_r \in 2\mathbb{Z}_{>0}$, and $\sum_{j=1}^{m_w} (2q w_{0,j})^2 = 4pq$.*
2. *For $j$ in block $r$ ($0 \le r \le m$),*
   $$B_{+,j} = (-1)^{r-1} Q_{r-1} - [m \text{ odd},\ j = m_w]\, q, \qquad B_{-,j} = -(-1)^{r-1} Q_{r-1} - [m \text{ even},\ j = m_w]\, q.$$
3. *$B_+^{\mathrm{cls}} + B_-^{\mathrm{cls}} = q E_N$.*
4. *$B_+^{\mathrm{cls}} \cdot W = 0$ and $B_-^{\mathrm{cls}} \cdot W = 2q$.*
5. *$\sum_{j=1}^{m_w} B_{+,j} = 1 - q - B_{+, m_w}$, hence $c_1(B_+^{\mathrm{cls}}) = q - 1 + B_{+, m_w}$.*
6. *For every $j \in \{1, \dots, m_w\}$, $4q \mid (4p B_{+,j} - 4q w_{0,j})$.*

*Proof.*
Define $r_{-1}(z) := z$, $r_0(z) := 1$, and $r_{r+1}(z) := r_{r-1}(z) - k_r r_r(z)$ for $0 \le r \le m$. Induction on $r$ gives
$$r_r(z) = (-1)^{r-1}(Q_{r-1} z - P_{r-1}) \qquad (0 \le r \le m+1),$$
since $r_0(z) = 1$, $r_1(z) = z - k_0$, and $r_{r-1}(z) - k_r r_r(z) = (-1)^r((Q_{r-2} + k_r Q_{r-1})z - (P_{r-2} + k_r P_{r-1}))$.

*(1)* Evaluating at $z = a_0 = p/q$ gives $r_r(a_0) = t_r/q$, with $t_{r-1} - t_{r+1} = k_r t_r$, $t_m = 1$, and $t_{m+1} = 0$. Hence the weight expansion of $a_0$ has $k_r$ copies of $t_r/q$ in block $r$, and
$$\sum_{j=1}^{m_w} (2q w_{0,j})^2 = 4 \sum_{r=0}^m k_r t_r^2 = 4 \sum_{r=0}^m (t_{r-1} t_r - t_r t_{r+1}) = 4(t_{-1} t_0 - t_m t_{m+1}) = 4pq.$$

*(2)* Let $z = a_0 + \sigma s$ with $\sigma \in \{+1, -1\}$ and $s > 0$ small. For $0 \le r \le m-1$, we have $0 < r_{r+1}(a_0) < r_r(a_0)$, so for small $s$ the first $m$ steps of the Euclidean weight expansion keep quotients $k_0, \dots, k_{m-1}$ and remainders $r_1(z), \dots, r_m(z)$. At step $m$, $r_{m-1}(z) - k_m r_m(z) = r_{m+1}(z) = (-1)^m \sigma q s$.
- If $(-1)^m \sigma = +1$: $0 < qs < r_m(z)$ for small $s$, so step $m$ outputs $k_m$ copies of $r_m(z)$, and the tail starts with $qs$.
- If $(-1)^m \sigma = -1$: $r_{m-1}(z) - k_m r_m(z) = -qs < 0$ while $y := r_{m-1}(z) - (k_m - 1) r_m(z) = r_m(z) - qs \in (0, r_m(z))$. Step $m$ outputs $k_m - 1$ copies of $r_m(z)$ with remainder $y$, and step $m+1$ divides $r_m(z) = 1 \cdot y + qs$ (since $0 < qs < y$), outputting one copy of $y = r_m(z) - qs$, after which the tail starts with $qs$.

Since $r_r(a_0 + \sigma s) - r_r(a_0) = \sigma (-1)^{r-1} Q_{r-1} s$, dividing $\operatorname{head}(a_0 + \sigma s) - w_0$ by $s$ yields (2).

*(3)* Immediate from (2): $B_{+,j} + B_{-,j} = 0$ for $j < m_w$, and $B_{+,m_w} + B_{-,m_w} = -q$, so $B_+^{\mathrm{cls}} + B_-^{\mathrm{cls}} = -\sum_{j=1}^{m_w}(B_{+,j} + B_{-,j}) E_{n+j} = q E_N$.

*(4)* We have $B_+^{\mathrm{cls}} \cdot W = -\sum_{j=1}^{m_w} (2q w_{0,j}) B_{+,j} = -2\sum_{j=1}^{m_w} t_{r(j)} B_{+,j}$. For $r \ge 1$:
- for odd $r$: $+k_r t_r Q_{r-1} = (t_{r-1} - t_{r+1}) Q_{r-1} = t_{r-1} Q_{r-1} - t_{r+1} Q_{r-1}$;
- for even $r$: $-k_r t_r Q_{r-1} = -t_r(Q_r - Q_{r-2}) = t_r Q_{r-2} - t_r Q_r$.

Pairing $r = 2s - 1$ and $r = 2s$ gives $(t_{2s-2} Q_{2s-2} - t_{2s} Q_{2s-2}) + (t_{2s} Q_{2s-2} - t_{2s} Q_{2s}) = t_{2s-2} Q_{2s-2} - t_{2s} Q_{2s}$. Summing telescopes:
- if $m = 2\ell$ is even: $\sum_{j=1}^{m_w} t_{r(j)} B_{+,j} = t_0 Q_0 - t_m Q_m = q \cdot 1 - 1 \cdot q = 0$;
- if $m = 2\ell + 1$ is odd: the pairs up to $2\ell$ give $t_0 Q_0 - t_{2\ell} Q_{2\ell}$, step $r = m$ adds $t_{2\ell} Q_{2\ell} - t_{m+1} Q_{m-1} = t_{2\ell} Q_{2\ell}$, and the drop $-q$ at $j = m_w$ ($t_m = 1$) adds $-q$, giving $t_0 Q_0 - q = q - q = 0$.

Thus $B_+^{\mathrm{cls}} \cdot W = 0$. By (3), $B_-^{\mathrm{cls}} \cdot W = q(E_N \cdot W) - B_+^{\mathrm{cls}} \cdot W = q(2 t_m) - 0 = 2q$.

*(5)* Using $k_r Q_{r-1} = Q_r - Q_{r-2}$ for $r \ge 1$ (and $Q_{-1} = 0, Q_0 = 1$):
$$\sum_{r=0}^m (-1)^{r-1} k_r Q_{r-1} = \sum_{r=1}^m (-1)^{r-1} (Q_r - Q_{r-2}) = \begin{cases} 1 - Q_m + Q_{m-1} & (m \text{ even}), \\ 1 + Q_m - Q_{m-1} & (m \text{ odd}). \end{cases}$$
Subtracting $[m \text{ odd}]\, q$ (with $Q_m = q$) gives $\sum_{j=1}^{m_w} B_{+,j} = 1 - q + Q_{m-1} = 1 - q - B_{+,m_w}$ when $m$ is even, and $\sum_{j=1}^{m_w} B_{+,j} = 1 - Q_{m-1} = 1 - q - (Q_{m-1} - q) = 1 - q - B_{+,m_w}$ when $m$ is odd. Thus $c_1(B_+^{\mathrm{cls}}) = -\sum_{j=1}^{m_w} B_{+,j} = q - 1 + B_{+,m_w}$.

*(6)* For $j$ in block $r$, using (1) and (2):
$$4p B_{+,j} - 4q w_{0,j} = 4(-1)^{r-1} p Q_{r-1} - 4(-1)^{r-1}(p Q_{r-1} - q P_{r-1}) - [m \text{ odd},\ j=m_w]\, 4pq$$
$$= 4q (-1)^{r-1} P_{r-1} - [m \text{ odd},\ j=m_w]\, 4pq \in 4q\mathbb{Z}. \qquad \square$$

---

## 3. The $F$-Frame Coordinates and Congruences

For each $j \in \{1, \dots, m_w\}$, set
$$G^{(j)} := \Phi(E_{n+j}), \qquad g_{j,i} := G^{(j)} \cdot E_i \quad (i \in \{1, \dots, N\} \setminus \{i_1\}),$$
and denote the last class by $G := G^{(m_w)} = \Phi(E_N)$. We also label the classes in block $r$ as $G_{r,1}, \dots, G_{r, k_r}$ ($0 \le r \le m$), so $G = G_{m, k_m}$. Throughout, indices $i$ range over $I := \{1, \dots, N\} \setminus \{i_1\}$.

**Lemma 2 (PROVED).** *The classes $G^{(1)}, \dots, G^{(m_w)}$, $PA$, $PB_\pm$, and $Y$ satisfy:*
1. *$G^{(1)}, \dots, G^{(m_w)}$ are pairwise orthogonal exceptional classes ($G^{(j)} \cdot G^{(k)} = -\delta_{jk}$, $c_1(G^{(j)}) = 1$) with $G^{(j)} \cdot F = 2q w_{0,j} \ge 2$. For every $j$ and every $i \in I$, $0 \le g_{j,i} \le 2q w_{0,j}$.*
2. *In particular, $G_i \in \{0, 1, 2\}$ for all $i \in I$, and $\#\{i \in I : G_i = 1\} = 5$.*
3. *$PA = F + \sum_{j=1}^{m_w} (2q w_{0,j}) G^{(j)}$ and $PB_\pm = -\sum_{j=1}^{m_w} B_{\pm,j} G^{(j)}$. For every $i \in I$,*
   $$0 \le PA_i = \sum_{j=1}^{m_w} (2q w_{0,j}) g_{j,i} \le 4pq,$$
   *with $PA_i = 0 \iff g_{j,i} = 0\ (\forall j)$ and $PA_i = 4pq \iff g_{j,i} = 2q w_{0,j}\ (\forall j)$.*
4. *For every $i \in I$, $PA_i \in 2\mathbb{Z}$, $Y_i \in 2\mathbb{Z}$, $Y_i \equiv PA_i \pmod{4p}$, and $Y_i \equiv -PA_i \pmod{4q}$. Consequently, $Y_i \in \{0, 4pq\} \implies PA_i \in \{0, 4pq\}$.*
5. *$PB_+ + PB_- = q G$, $PB_+ \cdot F = 0$, $PB_- \cdot F = 2q$, $PB_+ \cdot G = B_{+, m_w}$, and $c_1(PB_+) = q - 1 + B_{+, m_w}$.*
6. *Using Theorem F(i)–(ii) ($\kappa_- \le 0$): $0 \le PB_{-,i} \le 2q$ for every $i \in I$. Hence $PB_{+,i} \le 0$ whenever $G_i = 0$, $PB_{+,i} \ge 0$ whenever $G_i = 2$, and*
   $$\sum_{i \in I,\ G_i = 0} (-PB_{+,i}) + \sum_{i \in I,\ G_i = 2} PB_{+,i} = q - 1.$$

*Proof.*
*(1)* Since $\Phi$ is an isometry preserving $c_1$ and the set of exceptional classes $\mathcal{E}_K$ (Karshon–Kessler Lemma 2.16), the $G^{(j)} = \Phi(E_{n+j})$ are pairwise orthogonal exceptional classes with $G^{(j)} \cdot F = E_{n+j} \cdot W = 2q w_{0,j} \ge 2$. Fix $i \in I$. Since $E_i \cdot F = 0 \neq G^{(j)} \cdot F$, we have $G^{(j)} \neq E_i$, so $g_{j,i} = G^{(j)} \cdot E_i \ge 0$ (Karshon–Kessler Lemma 2.15). Since $N \ge 3$, pick any $k \in I \setminus \{i\}$ and let $R$ be the Cremona reflection in $C := L - E_{i_1} - E_i - E_k$. Then $(F - E_i) \cdot C = -1$, so $R(F - E_i) = (F - E_i) - C = E_k$. Since $(F - E_i) \cdot F = 0 \neq G^{(j)} \cdot F$, $R(G^{(j)}) \in \mathcal{E}_K \setminus \{E_k\}$, so again by Karshon–Kessler Lemma 2.15, $2q w_{0,j} - g_{j,i} = G^{(j)} \cdot (F - E_i) = R(G^{(j)}) \cdot E_k \ge 0$.

*(2)* Since $G \cdot F = 2$, we have $G_0 - G_{i_1} = 2$. Then
$$-1 = G^2 = G_0^2 - (G_0 - 2)^2 - \sum_{i \in I} G_i^2 = 4 G_0 - 4 - \sum_{i \in I} G_i^2,$$
$$1 = c_1(G) = 3 G_0 - (G_0 - 2) - \sum_{i \in I} G_i = 2 G_0 + 2 - \sum_{i \in I} G_i.$$
Thus $\sum_{i \in I} G_i(2 - G_i) = 2(2 G_0 + 1) - (4 G_0 - 3) = 5$. Since $G_i \in \{0, 1, 2\}$, each term is $1$ if $G_i = 1$ and $0$ otherwise; hence $\#\{i \in I : G_i = 1\} = 5$.

*(3)* From $A = W + \sum_{j=1}^{m_w} (2q w_{0,j}) E_{n+j}$ and $B_\pm^{\mathrm{cls}} = -\sum_{j=1}^{m_w} B_{\pm,j} E_{n+j}$, applying $\Phi$ gives the stated formulas. Pairing with $E_i$ ($i \in I$, where $F \cdot E_i = 0$) gives $PA_i = \sum_{j=1}^{m_w} (2q w_{0,j}) g_{j,i}$. Since $2q w_{0,j} > 0$, $0 \le g_{j,i} \le 2q w_{0,j}$, and $\sum_{j=1}^{m_w} (2q w_{0,j})^2 = 4pq$ (Lemma 1(1)), both extremes hold iff every term is at its corresponding extreme.

*(4)* By Lemma 1(1), $A - W = \sum_{j=1}^{m_w} (2q w_{0,j}) E_{n+j}$ has all coordinates even. Since $\Phi$ is an integer matrix, $PA - F = \Phi(A - W)$ has all coordinates even; as $F_i = 0$ for $i \in I$, $PA_i \in 2\mathbb{Z}$. Since $PB_+$ is integral, $Y_i = PA_i + 4p PB_{+,i} \in 2\mathbb{Z}$ and $Y_i \equiv PA_i \pmod{4p}$. Furthermore,
$$(A + 4p B_+^{\mathrm{cls}}) - 2W = -A - \sum_{j=1}^{m_w} (4p B_{+,j} - 4q w_{0,j}) E_{n+j} = -A + 4q C_+$$
for an integral class $C_+$ by Lemma 1(6). Applying $\Phi$ gives $Y - 2F = -PA + 4q \Phi(C_+)$, whence $Y_i \equiv -PA_i \pmod{4q}$ for all $i \in I$.

Now write $PA_i = 2 a_i$ ($0 \le a_i \le 2pq$) and $Y_i = 2 y_i$. Then $y_i \equiv a_i \pmod{2p}$ and $y_i \equiv -a_i \pmod{2q}$. If $Y_i \in \{0, 4pq\}$, then $y_i \in \{0, 2pq\}$, so both $2p$ and $2q$ divide $a_i$. Since $\gcd(p,q) = 1$, $2pq = \operatorname{lcm}(2p, 2q)$ divides $a_i$; as $0 \le a_i \le 2pq$, this forces $a_i \in \{0, 2pq\}$, i.e. $PA_i \in \{0, 4pq\}$.

*(5)* Immediate from Lemma 1(3)–(5) and $\Phi$-invariance of pairings and $c_1$, noting $PB_+ \cdot G = B_+^{\mathrm{cls}} \cdot E_N = B_{+, m_w}$.

*(6)* Let $i \in I$. If $PA_i > 0$, row $E_i$ on the left side has $(c_\mu, c_s) = (PA_i, PB_{-,i})$, so $-PB_{-,i}/PA_i \le \kappa_- \le 0$ (Theorem F(ii)), giving $PB_{-,i} \ge 0$; if $PA_i = 0$, then by (3) every $g_{j,i} = 0$, so $PB_{-,i} = 0$. Similarly, if $PA_i < 4pq$, row $F - E_i$ on the left has $(c_\mu, c_s) = (4pq - PA_i, 2q - PB_{-,i})$, so $-(2q - PB_{-,i})/(4pq - PA_i) \le \kappa_- \le 0$, giving $PB_{-,i} \le 2q$; if $PA_i = 4pq$, then by (3) every $g_{j,i} = 2q w_{0,j}$, so $PB_{-,i} = -\sum_j B_{-,j}(2q w_{0,j}) = B_-^{\mathrm{cls}} \cdot W = 2q$.

From $PB_{+,i} = q G_i - PB_{-,i}$ it follows that $PB_{+,i} \le 0$ when $G_i = 0$ and $PB_{+,i} \ge 0$ when $G_i = 2$. Finally, because $PB_+ \cdot F = 0$, we have $(PB_+)_0 = (PB_+)_{i_1} =: \pi_0$; using $G_0 - G_{i_1} = 2$,
$$PB_+ \cdot G = 2\pi_0 - \sum_{i \in I} G_i PB_{+,i}, \qquad c_1(PB_+) = 2\pi_0 - \sum_{i \in I} PB_{+,i}.$$
Subtracting and using (5) yields
$$-(q - 1) = (PB_+ \cdot G) - c_1(PB_+) = \sum_{i \in I} (1 - G_i) PB_{+,i} = \sum_{i \in I,\ G_i = 0} PB_{+,i} - \sum_{i \in I,\ G_i = 2} PB_{+,i},$$
which rearranges to the claimed identity. $\square$

---

## 4. The Test Class $D$ and Proof of Theorem T(1) ($\kappa_+ > \frac{1}{4p}$)

Define the test class $D$ according to the parity of $m$:
$$D := \begin{cases} G_{m, k_m - 1} - G_{m, k_m} & \text{if } m \text{ is odd}, \\[4pt] G_{m-1, k_{m-1}} - \sum_{s=1}^{k_m} G_{m, s} & \text{if } m \text{ is even}. \end{cases}$$
Both definitions are valid because $k_m \ge 2$ (for $m$ odd) and $m \ge 2$ (for $m$ even, so block $m - 1 \ge 1$ exists).

**Lemma 3 (PROVED).** *The class $D$ satisfies:*
1. *$D \cdot F = 0$ (so $D_0 = D_{i_1}$), $PA \cdot D = 0$, $PB_+ \cdot D = q$, $Y \cdot D = 4pq$, and $G \cdot D = 1$.*
2. *In the $F$-frame coordinates,*
   $$\sum_{i \in I,\ G_i = 0} D_i(D_i - 1) + \sum_{i \in I,\ G_i = 1} D_i^2 + \sum_{i \in I,\ G_i = 2} D_i(D_i + 1) = 1.$$
   *Consequently: $D_i \in \{0, 1\}$ whenever $G_i = 0$; $D_i \in \{0, -1\}$ whenever $G_i = 2$; and there is a unique index $i_* \in I$ with $G_{i_*} = 1$ and $D_{i_*} \in \{-1, 1\}$ (while $D_i = 0$ for the other four indices with $G_i = 1$).*
3. *With $D_i^- := \max(-D_i, 0)$, one has $D_0 + \sum_{i \in I} D_i^- = 1$, and*
   $$\sum_{i \in I,\ D_i = 1} Y_i + \sum_{i \in I,\ D_i = -1} (4pq - Y_i) = 0.$$
4. *For every $i \in I$ with $D_i \neq 0$, we have $0 < PA_i < 4pq$ and $Y_i \notin \{0, 4pq\}$.*
5. *Using Lemma 2(6): at the unique index $i_*$ of (2), $-D_{i_*} PB_{+, i_*} \ge 1$; in particular, $PB_{+, i_*} \neq 0$.*

*Proof.*
*(1)* Pairwise orthogonality of the $G^{(j)}$ gives $PA \cdot D = 0$ (since $PA \cdot G^{(j)} = A \cdot E_{n+j} = 0$) and $G \cdot D = G_{m, k_m} \cdot (-G_{m, k_m}) = 1$ in both cases.
- If $m$ is odd: $D \cdot F = 2 t_m - 2 t_m = 0$, and since $PB_+ \cdot G^{(j)} = B_+^{\mathrm{cls}} \cdot E_{n+j} = B_{+,j}$, Lemma 1(2) gives $PB_+ \cdot D = B_{+, m_w - 1} - B_{+, m_w} = Q_{m-1} - (Q_{m-1} - q) = q$.
- If $m$ is even: $t_{m-1} = k_m t_m = k_m$, so $D \cdot F = 2 t_{m-1} - k_m(2 t_m) = 0$, and Lemma 1(2) gives $PB_+ \cdot D = (-1)^{m-2} Q_{m-2} - k_m (-1)^{m-1} Q_{m-1} = Q_{m-2} + k_m Q_{m-1} = Q_m = q$.

Hence $Y \cdot D = PA \cdot D + 4p(PB_+ \cdot D) = 4pq$.

*(2)* Since $D_0 = D_{i_1}$ and $G_0 - G_{i_1} = 2$, we have
$$D^2 = -\sum_{i \in I} D_i^2, \qquad c_1(D) = 2 D_0 - \sum_{i \in I} D_i, \qquad 1 = G \cdot D = 2 D_0 - \sum_{i \in I} G_i D_i.$$
- If $m$ is odd: $D^2 = -2$ and $c_1(D) = 0$, so $\sum_{i \in I} D_i^2 = 2$ and $\sum_{i \in I} D_i = 2 D_0$. Subtracting $\sum G_i D_i = 2 D_0 - 1$ gives $\sum_{i \in I} D_i(1 - G_i) = 1$, and subtracting that from $\sum D_i^2 = 2$ gives $2 - 1 = 1$.
- If $m$ is even: $D^2 = -(k_m + 1)$ and $c_1(D) = 1 - k_m$, so $\sum_{i \in I} D_i^2 = k_m + 1$ and $\sum_{i \in I} D_i = 2 D_0 + k_m - 1$. Subtracting $\sum G_i D_i = 2 D_0 - 1$ gives $\sum_{i \in I} D_i(1 - G_i) = k_m$, and subtracting that from $\sum D_i^2 = k_m + 1$ gives $(k_m + 1) - k_m = 1$.

In both cases,
$$\sum_{i \in I} \big(D_i^2 - D_i(1 - G_i)\big) = \sum_{G_i = 0} D_i(D_i - 1) + \sum_{G_i = 1} D_i^2 + \sum_{G_i = 2} D_i(D_i + 1) = 1.$$
For any integer $x$, $x(x - 1)$ and $x(x + 1)$ are even and non-negative, while $x^2 \ge 0$. Because the total sum is $1$, every term in the first and third sums must vanish (forcing $D_i \in \{0, 1\}$ when $G_i = 0$ and $D_i \in \{0, -1\}$ when $G_i = 2$), and exactly one term in the middle sum equals $1$, with all others $0$.

*(3)* By (2), $D_i \in \{-1, 0, 1\}$ for all $i \in I$, and
$$2 D_0 - 1 = \sum_{i \in I} G_i D_i = D_{i_*} - 2 \sum_{G_i = 2} (-D_i).$$
If $D_{i_*} = 1$, then $\sum_{i \in I} D_i^- = \sum_{G_i = 2} (-D_i)$ and $2 D_0 - 1 = 1 - 2 \sum D_i^-$, so $D_0 + \sum D_i^- = 1$. If $D_{i_*} = -1$, then $\sum_{i \in I} D_i^- = 1 + \sum_{G_i = 2} (-D_i)$ and $2 D_0 - 1 = -1 - 2(\sum D_i^- - 1) = 1 - 2 \sum D_i^-$, so again $D_0 + \sum D_i^- = 1$.

Now compute $Y \cdot D$ in the $F$-frame using $Y_0 - Y_{i_1} = Y \cdot F = 4pq$ and $D_0 = D_{i_1}$:
$$4pq = Y \cdot D = 4pq D_0 - \sum_{D_i = 1} Y_i + \sum_{D_i = -1} Y_i = 4pq\Big(D_0 + \sum_{i \in I} D_i^-\Big) - \sum_{D_i = 1} Y_i - \sum_{D_i = -1} (4pq - Y_i).$$
Substituting $D_0 + \sum_{i \in I} D_i^- = 1$ cancels $4pq$ and gives the identity.

*(4)* Since $D$ is an integral linear combination of the $G^{(j)}$ with $D \cdot F = 0$, if $PA_i = 0$ then all $g_{j,i} = 0$ (Lemma 2(3)), so $D_i = 0$; if $PA_i = 4pq$ then all $g_{j,i} = 2q w_{0,j}$, so $D_i = D \cdot F = 0$. Hence $D_i \neq 0 \implies 0 < PA_i < 4pq$, and Lemma 2(4) then gives $Y_i \notin \{0, 4pq\}$.

*(5)* Since $(PB_+)_0 = (PB_+)_{i_1}$ and $D_0 = D_{i_1}$,
$$q = PB_+ \cdot D = -\sum_{i \in I} D_i PB_{+,i} = -D_{i_*} PB_{+,i_*} + \sum_{G_i = 0} D_i (-PB_{+,i}) + \sum_{G_i = 2} (-D_i) PB_{+,i}.$$
By (2) and Lemma 2(6), $D_i \in \{0, 1\}$ and $-PB_{+,i} \ge 0$ for $G_i = 0$, while $-D_i \in \{0, 1\}$ and $PB_{+,i} \ge 0$ for $G_i = 2$. Hence the two sums are bounded above by $\sum_{G_i = 0}(-PB_{+,i}) + \sum_{G_i = 2} PB_{+,i} = q - 1$, leaving $-D_{i_*} PB_{+,i_*} \ge q - (q - 1) = 1$. $\square$

### Proof of Theorem T(1) (PROVED)

Consider the identity of Lemma 3(3):
$$\sum_{i \in I,\ D_i = 1} Y_i + \sum_{i \in I,\ D_i = -1} (4pq - Y_i) = 0.$$
The sum is non-empty (it includes $i_*$). By Lemma 2(4) and Lemma 3(4), every summand is a nonzero even integer. Hence at least one summand is $\le -2$:
- If $D_i = 1$ and $Y_i \le -2$, then $0 < PA_i \le 4pq - 2$ (as $PA_i$ is even) and $PA_i + 4p PB_{+,i} = Y_i \le -2$. Row $E_i$ on the right gives
  $$\kappa_+ \ge \frac{-PB_{+,i}}{PA_i} \ge \frac{PA_i + 2}{4p\, PA_i} = \frac{1}{4p} + \frac{1}{2p\, PA_i} \ge \frac{1}{4p} + \frac{1}{4p(2pq - 1)}.$$
- If $D_i = -1$ and $4pq - Y_i \le -2$, then $0 < 4pq - PA_i \le 4pq - 2$ and $(4pq - PA_i) - 4p PB_{+,i} = 4pq - Y_i \le -2$. Row $F - E_i$ on the right gives
  $$\kappa_+ \ge \frac{PB_{+,i}}{4pq - PA_i} \ge \frac{(4pq - PA_i) + 2}{4p(4pq - PA_i)} \ge \frac{1}{4p} + \frac{1}{4p(2pq - 1)}. \qquad \square$$

---

## 5. Proof of Theorem T(2) ($\kappa_- = 0$)

For any class $v \in F^\perp$ (so $v_0 = v_{i_1}$), denote by $\vec{v} := (v_i)_{i \in I} \in \mathbb{Z}^{N-1}$ its coordinate vector on $I$, with support $\operatorname{supp}(\vec{v}) := \{i \in I : v_i \neq 0\}$. For $u, v \in F^\perp$, the Lorentzian pairing reduces to the negative Euclidean dot product:
$$u \cdot v = u_0 v_0 - u_{i_1} v_{i_1} - \sum_{i \in I} u_i v_i = -\langle \vec{u}, \vec{v} \rangle, \qquad \|\vec{v}\|^2 = -v^2.$$
In particular, $|\operatorname{supp}(\vec{v})| \le \|\vec{v}\|^2$, and whenever $\langle \vec{u}, \vec{v} \rangle \neq 0$, their supports intersect, so $|\operatorname{supp}(\vec{v}) \setminus \operatorname{supp}(\vec{u})| \le \|\vec{v}\|^2 - 1$.

**Lemma 4 (support bound for $PB_+$, PROVED).** *$|\operatorname{supp}(\vec{PB}_+)| \le \sum_{r=1}^m k_r$.*

*Proof.*
*Case 1: $m = 1$.* By Lemma 1(2), $B_+$ vanishes on block $0$ and equals $(1, \dots, 1, 1 - k_1)$ on block $1$ ($k_1 = q \ge 2$). Thus
$$PB_+ = -\sum_{c=1}^{k_1 - 1} G_{1,c} + (k_1 - 1) G_{1, k_1} = \sum_{c=1}^{k_1 - 1} D_{1,c}, \qquad D_{1,c} := G_{1, k_1} - G_{1,c}.$$
Each $D_{1,c}$ lies in $F^\perp$ with $\|\vec{D}_{1,c}\|^2 = -D_{1,c}^2 = 2$, and for $2 \le c \le k_1 - 1$ we have $\langle \vec{D}_{1,c}, \vec{D}_{1,1} \rangle = -D_{1,c} \cdot D_{1,1} = -(G_{1, k_1})^2 = 1 \neq 0$. Therefore $|\operatorname{supp}(\vec{D}_{1,1})| \le 2$, and each remaining $\vec{D}_{1,c}$ adds at most $2 - 1 = 1$ coordinate to the union of supports, giving $|\operatorname{supp}(\vec{PB}_+)| \le 2 + (k_1 - 2) = k_1$.

*Case 2: $m \ge 2$.* Define the following classes in $F^\perp$:
- For every even $r \in \{2, 4, \dots, 2\lfloor m/2 \rfloor\}$:
  $$U_r := G_{r-1, k_{r-1}} - \sum_{b=1}^{k_r} G_{r,b} - [r < m]\, G_{r+1, k_{r+1}},$$
  $$D_{r-1, a} := G_{r-1, a} - G_{r-1, k_{r-1}} \qquad (1 \le a \le k_{r-1} - 1).$$
- If $m$ is odd ($m \ge 3$):
  $$D_{m, c} := G_{m, k_m} - G_{m, c} \qquad (1 \le c \le k_m - 1).$$

Every class listed lies in $F^\perp$: for $U_r$, $U_r \cdot F = 2(t_{r-1} - k_r t_r - [r < m] t_{r+1}) = 0$ (as $t_{m+1} = 0$), and each $D_{*,*}$ is a difference within a single block.

We claim that $PB_+$ is an integral linear combination of these classes, specifically:
$$PB_+ = -\sum_{\substack{r=2 \\ r \text{ even}}}^{2\lfloor m/2 \rfloor} \left( Q_{r-2} \sum_{a=1}^{k_{r-1} - 1} (U_r + D_{r-1, a}) + (Q_{r-2} + Q_{r-3})\, U_r \right) + [m \text{ odd}]\, Q_{m-1} \sum_{c=1}^{k_m - 1} D_{m,c}.$$
Let us verify the coefficient of every $G_{s,j}$ on the right-hand side against $-B_{+,j}$ from Lemma 1(2) (recall $Q_{-1} = 0, Q_0 = 1$, $k_r Q_{r-1} + Q_{r-2} = Q_r$):
- *Block $0$:* does not appear ($-B_+ = 0$).
- *Odd block $s = r - 1 < m$ ($r$ even):* for $a < k_{r-1}$, $G_{r-1, a}$ appears only in $-Q_{r-2}(U_r + D_{r-1,a})$ with coefficient $-Q_{r-2}$. For $a = k_{r-1}$, $G_{r-1, k_{r-1}}$ gets $-(Q_{r-2} + Q_{r-3})$ from the $r$-term; if $r = 2$ then $Q_{-1} = 0$ so this is $-Q_0$; if $r \ge 4$, the $(r-2)$-term has $-G_{r-1, k_{r-1}}$ inside every $U_{r-2}$, contributing $+((k_{r-3} - 1) Q_{r-4} + (Q_{r-4} + Q_{r-5})) = +Q_{r-3}$, for a total of $+Q_{r-3} - Q_{r-2} - Q_{r-3} = -Q_{r-2}$. Both match $-B_{+,j} = (-1)^{r-1} Q_{r-2}$.
- *Even block $s = r \le m$:* each $G_{r,b}$ appears only in the $r$-term (inside $U_r$ with sign $-1$), with total coefficient $+((k_{r-1} - 1) Q_{r-2} + (Q_{r-2} + Q_{r-3})) = +Q_{r-1}$, matching $-B_{+,j} = (-1)^r Q_{r-1}$.
- *Odd block $s = m$ ($m \ge 3$):* for $c < k_m$, $G_{m,c}$ appears only in $+Q_{m-1} D_{m,c}$ with coefficient $-Q_{m-1}$, matching $-B_{+,j}$. For $c = k_m$, $G_{m, k_m}$ receives $+Q_{m-2}$ from the $(m-1)$-term and $+(k_m - 1) Q_{m-1}$ from the $D_{m,c}$ sum, giving $Q_{m-2} + (k_m - 1) Q_{m-1} = Q_m - Q_{m-1} = q - Q_{m-1}$, matching $-B_{+, m_w}$.

Hence $\operatorname{supp}(\vec{PB}_+)$ is contained in the union of the supports of the generators $U_r, D_{r-1,a}, D_{m,c}$. Compute their norms and pairwise inner products in $\mathbb{Z}^{N-1}$:
- $\|\vec{U}_r\|^2 = -U_r^2 = k_r + 1 + [r < m]$, and $\|\vec{D}_{r-1,a}\|^2 = \|\vec{D}_{m,c}\|^2 = 2$.
- For every even $r \ge 4$: $U_{r-2}$ and $U_r$ share only $G_{r-1, k_{r-1}}$ (with signs $-1$ and $+1$), so $\langle \vec{U}_{r-2}, \vec{U}_r \rangle = -U_{r-2} \cdot U_r = -1 \neq 0$.
- For every even $r \le m$ and $1 \le a \le k_{r-1} - 1$: $D_{r-1, a}$ and $U_r$ share only $G_{r-1, k_{r-1}}$ (signs $-1$ and $+1$), so $\langle \vec{D}_{r-1, a}, \vec{U}_r \rangle = -1 \neq 0$.
- If $m \ge 3$ is odd and $1 \le c \le k_m - 1$: $D_{m,c}$ and $U_{m-1}$ share only $G_{m, k_m}$ (signs $+1$ and $-1$), so $\langle \vec{D}_{m,c}, \vec{U}_{m-1} \rangle = -1 \neq 0$.

Now accumulate supports in order: first $\vec{U}_2$, then $\vec{U}_4, \dots, \vec{U}_{2\lfloor m/2 \rfloor}$ (each sharing at least one coordinate with the preceding $\vec{U}_{r-2}$), then all $\vec{D}_{r-1, a}$ (each sharing a coordinate with $\vec{U}_r$, thus adding at most $2 - 1 = 1$ new coordinate), and if $m$ is odd, all $\vec{D}_{m,c}$ (each sharing a coordinate with $\vec{U}_{m-1}$, thus adding at most $1$ new coordinate).
- *If $m = 2\ell \ge 2$ is even:* the $\vec{U}_r$ contribute at most $k_2 + 1$ (if $\ell = 1$) or $(k_2 + 2) + \sum_{s=2}^{\ell-1}(k_{2s} + 1) + k_{2\ell} = \sum_{s=1}^\ell k_{2s} + \ell$ (if $\ell \ge 2$), i.e. $\sum_{s=1}^\ell k_{2s} + \ell$ in all cases. Adding all $\vec{D}_{2s-1, a}$ adds at most $\sum_{s=1}^\ell (k_{2s-1} - 1) = \sum_{s=1}^\ell k_{2s-1} - \ell$. The $\ell$'s cancel, giving $\sum_{r=1}^m k_r$.
- *If $m = 2\ell + 1 \ge 3$ is odd:* the $\vec{U}_r$ ($r = 2, \dots, 2\ell$) contribute at most $(k_2 + 2) + \sum_{s=2}^\ell (k_{2s} + 1) = \sum_{s=1}^\ell k_{2s} + \ell + 1$. Adding all $\vec{D}_{2s-1, a}$ adds at most $\sum_{s=1}^\ell k_{2s-1} - \ell$, and adding all $\vec{D}_{m,c}$ adds at most $k_m - 1$. The total is $\sum_{r=1}^m k_r$. $\square$

Next we bound the number of strict head coordinates $S_{\mathrm{strict}} := \{i \in I : 0 < PA_i < 4pq\}$ from below using the Hodge index theorem (Lorentzian signature) on $H_2(\mathbb{C}P^2 \# n \overline{\mathbb{C}P}^2; \mathbb{R})$.

**Lemma 5 (Hodge index bound, PROVED).** *$|S_{\mathrm{strict}}| \ge 5 + \sum_{r=1}^m k_r$.*

*Proof.* Set $Z_0 := \{i \in I : PA_i = 0\}$, $Z_1 := \{i \in I : PA_i = 4pq\}$, and $r_0 := |Z_0| + |Z_1|$ (note $Z_0 \cap Z_1 = \emptyset$ since $4pq > 0$). Define $r_0$ classes in the $F$-frame by
$$C_i := \begin{cases} E_i & (i \in Z_0), \\ F - E_i & (i \in Z_1), \end{cases}$$
and pull them back to $\widetilde{C}_i := \Phi^{-1}(C_i)$. For distinct $i, i' \in Z_0 \cup Z_1 \subset I$, direct pairing gives $C_i \cdot C_{i'} = -\delta_{i, i'}$ and $c_1(C_i) = 1$; hence the $\widetilde{C}_i$ satisfy $\widetilde{C}_i \cdot \widetilde{C}_{i'} = -\delta_{i, i'}$ and $c_1(\widetilde{C}_i) = 1$.

Moreover, every $\widetilde{C}_i$ is orthogonal to $A$ and to all $E_{n+j}$ ($1 \le j \le m_w$):
- If $i \in Z_0$, then $A \cdot \widetilde{C}_i = PA \cdot E_i = PA_i = 0$, and by Lemma 2(3), $E_{n+j} \cdot \widetilde{C}_i = G^{(j)} \cdot E_i = g_{j,i} = 0$ for all $j$.
- If $i \in Z_1$, then $A \cdot \widetilde{C}_i = PA \cdot (F - E_i) = 4pq - PA_i = 0$, and by Lemma 2(3), $E_{n+j} \cdot \widetilde{C}_i = G^{(j)} \cdot (F - E_i) = 2q w_{0,j} - g_{j,i} = 0$ for all $j$.

Therefore every $\widetilde{C}_i$ lies in the subspace $V := \{E_{n+1}, \dots, E_{n+m_w}\}^\perp = H_2(\mathbb{C}P^2 \# n \overline{\mathbb{C}P}^2; \mathbb{R})$, which has Lorentzian signature $(1, n)$. Let $U := \operatorname{span}_{\mathbb{R}}\{\widetilde{C}_i : i \in Z_0 \cup Z_1\} \subset V$. Since the $\widetilde{C}_i$ have Gram matrix $-I_{r_0}$, $U$ is negative definite of dimension $r_0$. Hence $n' := n - r_0 \ge 0$, and $U^\perp \subset V$ has signature $(1, n')$.

Let $K_V := -3L + \sum_{t=1}^n E_t \in V$. Since $\widetilde{C}_i \in V$ is orthogonal to all $E_{n+j}$, $K_V \cdot \widetilde{C}_i = K \cdot \widetilde{C}_i = -c_1(\widetilde{C}_i) = -1$. Thus the orthogonal projection of $K_V$ onto $U^\perp$ is
$$K^\perp := K_V - \sum_{i \in Z_0 \cup Z_1} \widetilde{C}_i \in U^\perp,$$
which satisfies $(K^\perp)^2 = K_V^2 - \sum_{i \in Z_0 \cup Z_1} \widetilde{C}_i^2 = (9 - n) - (-r_0) = 9 - n'$. Also $A \in U^\perp$ satisfies $A^2 = 4pq > 0$ and $A \cdot K^\perp = A \cdot K_V = -c_1(A) = -2(p+q)$.

Write $K^\perp = \frac{A \cdot K^\perp}{A^2} A + w$ with $w \in U^\perp$ and $w \cdot A = 0$. Because $U^\perp$ has signature $(1, n')$ and $A^2 > 0$, the orthogonal complement of $\mathbb{R} A$ in $U^\perp$ is negative definite (trivial if $n' = 0$), so $w^2 \le 0$. Hence
$$0 \ge w^2 = (K^\perp)^2 - \frac{(A \cdot K^\perp)^2}{A^2} = (9 - n') - \frac{(p+q)^2}{pq} = 7 - n' - \frac{p}{q} - \frac{q}{p}.$$
Since $p > q \ge 2$ and $\gcd(p, q) = 1$, $p/q$ is not an integer, so $p/q < k_0 + 1$ and $q/p < 1$. Thus $\frac{p}{q} + \frac{q}{p} < k_0 + 2$, whence $n' + k_0 > 5$. As $n', k_0 \in \mathbb{Z}$, we obtain $n' + k_0 \ge 6$. Finally,
$$|S_{\mathrm{strict}}| = (N - 1) - r_0 = (n - r_0) + k_0 - 1 + \sum_{r=1}^m k_r = (n' + k_0 - 1) + \sum_{r=1}^m k_r \ge 5 + \sum_{r=1}^m k_r. \qquad \square$$

### Proof of Theorem T(2) (PROVED)

1. Every $i \in I$ with $G_i = 1$ belongs to $S_{\mathrm{strict}}$: by Lemma 2(3), $PA_i \ge 2 G_i = 2 > 0$ and $4pq - PA_i \ge 2(2 - G_i) = 2 > 0$. Since $\#\{i \in I : G_i = 1\} = 5$ (Lemma 2(2)), Lemma 5 gives
   $$\#\{i \in S_{\mathrm{strict}} : G_i \in \{0, 2\}\} = |S_{\mathrm{strict}}| - 5 \ge \sum_{r=1}^m k_r.$$
2. Next, $\operatorname{supp}(\vec{PB}_+) \subset S_{\mathrm{strict}}$: if $PA_i = 0$ then all $g_{j,i} = 0$, so $PB_{+,i} = 0$; if $PA_i = 4pq$ then all $g_{j,i} = 2q w_{0,j}$, so $PB_{+,i} = -\sum_j B_{+,j}(2q w_{0,j}) = B_+^{\mathrm{cls}} \cdot W = 0$.
3. By Lemma 4, $|\operatorname{supp}(\vec{PB}_+)| \le \sum_{r=1}^m k_r$, and by Lemma 3(5), the index $i_* \in S_{\mathrm{strict}}$ satisfies $G_{i_*} = 1$ and $i_* \in \operatorname{supp}(\vec{PB}_+)$. Therefore
   $$\#\{i \in S_{\mathrm{strict}} : G_i \in \{0, 2\} \text{ and } PB_{+,i} \neq 0\} \le |\operatorname{supp}(\vec{PB}_+)| - 1 \le \left(\sum_{r=1}^m k_r\right) - 1 < \#\{i \in S_{\mathrm{strict}} : G_i \in \{0, 2\}\}.$$
4. By pigeonhole, there exists $i \in S_{\mathrm{strict}}$ with $G_i \in \{0, 2\}$ and $PB_{+,i} = 0$. By Lemma 2(5), $PB_{-,i} = q G_i - PB_{+,i} = q G_i$. Also $Y_i = PA_i$, so Lemma 2(4) gives $PA_i \equiv -PA_i \pmod{4q}$, hence $2q \mid PA_i$; since $0 < PA_i < 4pq$, we have $PA_i = 2q m_0$ for an integer $m_0 \in \{1, \dots, 2p - 1\}$.
   - If $G_i = 0$: row $E_i$ on the left has $c_\mu = PA_i = 2q m_0 > 0$ and $c_s = PB_{-,i} = 0$, giving $\kappa_- \ge 0$ (with $m_L = m_0$).
   - If $G_i = 2$: row $F - E_i$ on the left has $c_\mu = 4pq - PA_i = 2q(2p - m_0) > 0$ and $c_s = 2q - PB_{-,i} = 0$, giving $\kappa_- \ge 0$ (with $m_L = 2p - m_0$).

Combining $\kappa_- \ge 0$ with $\kappa_- \le 0$ (Theorem F(ii)) proves $\kappa_- = 0$. $\square$

---

*Remark 1 (independent algebraic proof of $\kappa_- > -\frac{1}{4p}$, PROVED).* Even without Theorem F(ii) ($\kappa_- \le 0$), Lemma 4, or Lemma 5, the weaker bound $\kappa_- \ge -\frac{1}{4p} + \frac{1}{4p(2pq - 1)}$ (which already suffices for Theorem F(iii)–(iv) and Corollary 1) follows directly by the exact method of §4 applied to $\widetilde{Z} := -Z = 4p PB_- - PA$ and the opposite-parity test class
$$D_L := \begin{cases} G_{m, k_m - 1} - G_{m, k_m} & \text{if } m \text{ is even}, \\[4pt] G_{m-1, k_{m-1}} - \sum_{s=1}^{k_m} G_{m, s} & \text{if } m \text{ is odd}. \end{cases}$$
(Note $m - 1 \ge 0$ exists even when $m = 1$, since $k_0 \ge 1$.) By Lemma 1(2) and $Z = Y - 4pq G$: $\widetilde{Z} \cdot F = 4pq$, $\widetilde{Z}_i \equiv -Y_i \pmod{4pq}$ (so $\widetilde{Z}_i \in \{0, 4pq\} \implies PA_i \in \{0, 4pq\}$), $D_L \cdot F = 0$, $G \cdot D_L = 1$, $PB_- \cdot D_L = q$ (hence $\widetilde{Z} \cdot D_L = 4pq$), and $D_L$ satisfies the identical equation $\sum_{G_i=0} D_{L,i}(D_{L,i}-1) + \sum_{G_i=1} D_{L,i}^2 + \sum_{G_i=2} D_{L,i}(D_{L,i}+1) = 1$, yielding $\sum_{D_{L,i}=1} \widetilde{Z}_i + \sum_{D_{L,i}=-1} (4pq - \widetilde{Z}_i) = 0$. Since every summand is a nonzero even integer, at least one summand is $\le -2$, giving $\kappa_- \ge -\frac{1}{4p} + \frac{1}{4p(2pq - 1)}$.

*Remark 2 (why $q = 1$ escapes on the right).* When $q = 1$ ($a_0 = p \in \mathbb{Z}_{\ge 2}$), the continued fraction has $m = 0$, so $B_+ = 0$ and $Y = PA$ always lies in the box $[0, 4p]$; indeed, by Theorem 6 (`PROOF_rational.md` §3f), $\kappa_+ = \frac{1}{4p}$ on every $q = 1$ residual domain. Every step of our proof of $\kappa_+ > \frac{1}{4p}$ uses $m \ge 1$ (equivalently $q \ge 2$) precisely to construct $D$ with $PB_+ \cdot D = q > 0$.

---

## 6. Exact Computational Checks (`verify_T.py`)

Although every theorem and lemma above is proved completely without computer assistance, all intermediate identities, inequalities, and decompositions were independently verified in exact integer/Fraction arithmetic by [`verify_T.py`](./verify_T.py):

| Scope | Count | Verified |
|---|---|---|
| Coprime pairs $2 \le q \le 45$, $q < p \le 90$ | 1,778 pairs | All Lemma 1 identities against `frame.side_data` and `frame.wexp` |
| Residual fibre classes, $\operatorname{per} \le 32$ (`files/tlattice.log`) | 127 classes | Lemmas 2–5, $PB_+$ decomposition, $D$-$G$ identity, Theorem T(1)–(2) |
| Residual fibre classes, $\operatorname{per} \in \{36, 38, 40, 42\}$ (`files/t36_42.jsonl`) | 195 classes | Lemmas 2–5, $PB_+$ decomposition, $D$-$G$ identity, Theorem T(1)–(2) |
| Exhaustive abstract reduced $A \in \bar{C}$ with $W \sim F$, $p + q \le 15$ | 96 classes | Lemmas 2–5, Theorem T(1)–(2) |
| Stress cases: Hirzebruch `(31;11)`, `(179;59)`, `(1045;349)` ($m=6$), $F_0$-class `(41;21,20)` (has $PA_i = 0$), small-$n$ classes, Fibonacci FAM up to $610/377$ ($m=12$) | 21 classes | Lemmas 2–5, Theorem T(1)–(2) |
| Random abstract $W \sim F$ classes (reverse Cremona walks) | 1,939 classes | Lemmas 2–5, Theorem T(1)–(2) |

Zero failures across all checks.

---

## 7. Status

- **PROVED:**
  - **Lemma 1:** Explicit formulas and identities for $w_0$, $B_+$, $B_-$, $B_\pm^{\mathrm{cls}} \cdot W$, $c_1(B_+^{\mathrm{cls}})$, and $4q \mid (4p B_{+,j} - 4q w_{0,j})$ for all coprime $p > q \ge 2$.
  - **Lemma 2:** Positivity $0 \le g_{j,i} \le 2q w_{0,j}$, five $1$'s of $G$, extreme characterization of $PA_i \in \{0, 4pq\}$, congruences $Y_i \equiv PA_i \pmod{4p}$ and $Y_i \equiv -PA_i \pmod{4q}$, and the unconditional identity $\sum_{G_i=0}(-PB_{+,i}) + \sum_{G_i=2} PB_{+,i} = q - 1$.
  - **Lemma 3:** Structural $D$-$G$ identity for the test class $D$, forcing $D_0 + \sum D_i^- = 1$, $\sum_{D_i=1} Y_i + \sum_{D_i=-1}(4pq - Y_i) = 0$, and $-D_{i_*} PB_{+,i_*} \ge 1$ at the unique index $i_*$ with $G_{i_*} = 1$, $D_{i_*} = \pm 1$.
  - **Lemma 4:** Explicit generator decomposition of $PB_+$ in $F^\perp$ and sharp support bound $|\operatorname{supp}(\vec{PB}_+)| \le \sum_{r=1}^m k_r$.
  - **Lemma 5:** Hodge index lower bound $|S_{\mathrm{strict}}| \ge 5 + \sum_{r=1}^m k_r$ (handling arbitrary $n$ and arbitrary $(-1)$-curves in $A^\perp$).
  - **Theorem T (Conjecture T of `PROOF_rational.md` §3g):** For every residual rational convex toric domain with $q \ge 2$ satisfying (6.3), $\kappa_+ \ge \frac{1}{4p} + \frac{1}{4p(2pq - 1)} > \frac{1}{4p}$ and $\kappa_- = 0$ (attained with $c_\mu = 2q m_L$, $1 \le m_L \le 2p - 1$).
  - **Remark 1:** Independent algebraic proof of $\kappa_- \ge -\frac{1}{4p} + \frac{1}{4p(2pq - 1)}$ without using $\kappa_- \le 0$, Lemma 4, or Lemma 5.
  - **Corollary 1:** Every residual rational convex toric domain (monotone or not) with $q \ge 2$ has no infinite staircase (modulo Theorem F of `PROOF_rational.md` §3g).
  - **Corollary 2:** CGHMP Conjecture 1.23 holds for all rational convex toric domains (modulo `PROOF_rational.md` Theorems 4, 6, F, and hence `PROOF.md` and `PROOF_integer.md`).
- **CHECKED:**
  - All lemmas, identities, generator decompositions, and bounds in [`verify_T.py`](./verify_T.py) across 1,778 coprime pairs $(p,q)$ and 2,378 residual/abstract fibre classes up to $m = 12$ ($610/377$).
- **OPEN:**
  - Nothing of Conjecture T remains open. (Independent human refereeing of this proof, as well as of `PROOF_rational.md`, `PROOF.md`, and `PROOF_integer.md`, remains.)
  - Auxiliary open questions outside Conjecture T: whether $\kappa_+ = 1/(2(q\lfloor p/q\rfloor + p))$ holds with equality for all members of the family $(p+2q; p, q^4)$ (Proposition FAM only needs the lower bound, which is proved), and an explicit closed-form lattice polygon witness $\Lambda_\pm$ for Proposition T-L (no longer needed to settle Conjecture T).
