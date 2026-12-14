# Proof of Self-Similarity Hypothesis (A3) for the Staircase Family

*Part of the proof of PROOF.md, Step 7. Written by Gemini (gemini-4-neon-xhigh), 2026-12-14, and revised once after a Gemini referee (`../review/gemini-A3.md`). Also refereed by Claude Opus (`../review/opus-symmetry.md`). Not checked by a person. The script `renorm.py` mentioned in Section 6 is `scripts/renorm.py` in this repository. Its agreement with this document (n0 = 0, period L_R, scale eps0) is checked for all 349 table values in `scripts/experiments/symmetry/`.*

References to the companion files: [framework.md](framework.md) and [coboundary.md](coboundary.md).

---

## 0. Executive Summary

**Main Result (PROVED).** Hypothesis **(A3)** holds with **`n_0 = 0`** for **every** non-integer rational $r = p/q > 2$ in the quadratic-irrational staircase family—that is, every reduced fraction $r = p/q > 2$ ($q \ge 2$, $\gcd(p,q)=1$) for which $D := p^2 - 4q^2$ is **not a perfect square** (equivalently, $a$ with $a + 1/a = r$ is irrational; the excluded square-$D$ cases are precisely $r = s/t + t/s = (s^2+t^2)/(st)$ where $a = s/t \in \mathbb{Q}$ and $\delta = \{qa\} = 0$).

Specifically:

1. **Exact scale $\varepsilon$ (Route 1 — Lemma 2.1, PROVED).** Let $O := \mathbb{Z} + \mathbb{Z}\delta = \mathcal{O}_D$ be the quadratic order of discriminant $D = p^2 - 4q^2$ in $K = \mathbb{Q}(\sqrt{D})$ (note: $O$ can be strictly smaller than the maximal order $\mathcal{O}_K$ when $D$ has a square conductor $f > 1$, e.g. $r = 17/5$, $D = 189 = 3^2 \cdot 21$). Let $u_O > 1$ be the fundamental unit of $O$, and define the **fundamental totally positive unit $< 1$ of $O$**:
   $$\varepsilon_0 := \begin{cases} u_O^{-1} & \text{if } N(u_O) = +1, \\ u_O^{-2} & \text{if } N(u_O) = -1, \end{cases} \qquad \text{equivalently}\quad \varepsilon_0 = \frac{X_0 - Y_0\sqrt{D}}{2},$$
   where $(X_0, Y_0) \in \mathbb{Z}_{>0}^2$ is the minimal positive integer solution to $X^2 - D Y^2 = +4$. The group of totally positive units of $O$ is $O^\times_+ = \langle \varepsilon_0 \rangle$.
2. **Induced rotation (Route 2 — Theorem 2.2, PROVED).** For $\varepsilon \in (0,1)$, the first-return map of $R_\delta$ to $[0,\varepsilon)$ is conjugate to $R_\delta$ under $y \mapsto \varepsilon y$ **if and only if** $\varepsilon \in O^\times_+ \cap (0,1) = \{\varepsilon_0^n : n \ge 1\}$. When $N(u_O) = -1$ (e.g. $r = 9/4, 7/3, 11/3, 17/6$), the single-period scale $u_O^{-1} \in (0,1)$ conjugates the induced rotation to $R_{-\delta} = R_{1-\delta} \neq R_\delta$, so $\varepsilon_0 = u_O^{-2}$ (two periods) is both necessary and sufficient.
3. **Exact excursion-sum identity (Route 3 — Theorem 3.4, PROVED).** For **every** $\varepsilon \in O^\times_+ \cap (0,1)$ (in particular $\varepsilon = \varepsilon_0$), the excursion-sum step function satisfies
   $$(\mathcal{R}_\varepsilon F)(y) := \sum_{k=0}^{h_\varepsilon(y)-1} F(R_\delta^k(\varepsilon y)) = F(y) \qquad \text{for every } y \in [0,1).$$
   Two clean arithmetic facts drive the entire proof:
   - **No-small-approximation / palindromic anti-symmetry (Lemma 3.1):** because $1/a < 1 < a$ guarantees an integer strictly between $A + B/a$ and $A + Ba$ for all $A, B \in \mathbb{Z}$ with $B \neq 0$, neither $\{ka\} > 1 - \varepsilon$ nor $\{k/a\} < \varepsilon$ can occur for $1 \le k \le qY - 1$. Hence the summands of $S(n)$ satisfy $s(k) + s(qY - k) = 0$ term by term, so $S(qY) = 0$, killing any potential jump of $\mathcal{R}_\varepsilon F$ at $y = A = 1 - \delta$.
   - **Universal height separation (Lemmas 1.1, 2.1, 3.2, 3.3):** multiplication by $\varepsilon^{-1} = \bar{\varepsilon}$ permutes the $2(q-1)$ marked points modulo $O$ preserving weights, and the universal chain of inequalities
     $$\varepsilon \bar{x}_i < \varepsilon H(x_i) \le \varepsilon H_1 \le 1 < \bar{x}_j \qquad (\text{for all } i, j)$$
     forces each jump $x_i$ of $F$ to pull back to a unique excursion jump at $y = x_{\pi(i)}$ with the same weight $w_i$. Right-continuity and mean-zero integration over the exact Rokhlin tower partition finish $\mathcal{R}_\varepsilon F = F$.
4. **Pure periodicity with $n_0 = 0$ (Theorem 4.1, PROVED).** Under additive 2-IET Rauzy induction on $([0,1-\delta), [1-\delta,1))$, the matrix $M \in \mathrm{SL}(2,\mathbb{Z})$ defined by $M\binom{1-\delta}{\delta} = \varepsilon_0^{-1}\binom{1-\delta}{\delta}$ has strictly positive entries and factors uniquely into $LP$ elementary Rauzy steps, returning at level $LP$ to $(R_\delta, F)$ with $n_0 = 0$. Moreover $\delta = [0;\overline{a_1,\dots,a_s}]$ is purely periodic with $N(u_O) = (-1)^s$, and $LP = \sum_{j=1}^s a_j$ ($s$ even) or $2\sum_{j=1}^s a_j$ ($s$ odd).
5. **Unconditional completion of Reports 1 and 3 (Corollary 4.2, PROVED).** Combining Theorems 2.2, 3.4, and 4.1 with Theorems 1–3 of [coboundary.md](coboundary.md) proves **(H)**, primitivity **(A4)**, $\det(xI - A(y)) = \det(xI - A(1/y))$, $\mathrm{tr}(A(1)^n) = |N(1 - \varepsilon_0^n)| + 2 + k_n$, $\rho(A(y)) = \rho(A(1/y))$, evenness and real-analyticity of $P(s)$, $\lambda_- = -\lambda_+$, and $\mu = P'(0) = 0$ **unconditionally for the entire quadratic-irrational staircase family**.

**Status summary:** All theorems and lemmas below are **PROVED**. There are **no mathematical gaps** in the proof of **(A3)** or in Corollary 4.2 (see §6 for two external scope boundaries / **GAP**s outside this manuscript and [coboundary.md](coboundary.md): the upstream identification $c_\pm = \lambda_\pm / \log(1/\varepsilon_0)$ and code-level equivalence with the external script `renorm.py`).

---

## 1. Setting, Reduction from $S(n)$ to $(R_\delta, F)$, and (A1), (A2), (A5)

Let $r = p/q > 2$ with $p, q \in \mathbb{Z}$, $\gcd(p, q) = 1$, $q \ge 2$, $p > 2q$, and assume $D := p^2 - 4q^2$ is **not a perfect square**.

> **Remark on the non-square condition.** If $D = p^2 - 4q^2 = m^2$ is a square, then $a = (p+m)/(2q) \in \mathbb{Q}$ is rational (writing $a = s/t$ in lowest terms with $s > t \ge 1$ gives $p = s^2 + t^2$, $q = st$, $r = s/t + t/s$, e.g. $r = 5/2, 10/3, 13/6$). Then $qa = s^2 \in \mathbb{Z}$, $\delta = \{qa\} = 0$, and $R_\delta = \mathrm{id}$. Thus the quadratic-irrational staircase family consists precisely of non-integer rationals $r = p/q > 2$ with $D$ non-square.

Note the sharp lower bound on $D$: since $p \ge 2q + 1$ and $q \ge 2$, $D = p^2 - 4q^2 \ge 4q + 1 \ge 9$. Since $9$ is a square, $D \equiv p^2 \equiv 0, 1 \pmod 4$, and $p^2 - 4q^2 = 12$ forces $p = 2p_1$, $p_1^2 - q^2 = 3$, $(p_1, q) = (2, 1)$ (contradicting $q \ge 2$), we always have
$$D \ge 13 \qquad (\text{attained at } r = 7/3).$$

Define:
- $K := \mathbb{Q}(\sqrt{D})$, with Galois conjugation $z \mapsto \bar{z}$ ($\sqrt{D} \mapsto -\sqrt{D}$), norm $N(z) = z\bar{z}$, and $\tau(z) := -\bar{z}$.
- $a := \frac{p + \sqrt{D}}{2q} > 1$ and $\bar{a} := \frac{1}{a} = \frac{p - \sqrt{D}}{2q} \in (0, 1)$, so $a + \bar{a} = p/q$, $a\bar{a} = 1$, and $qa^2 - pa + q = 0$.
- $N_0 := \lfloor qa \rfloor \in \mathbb{Z}$ and $\delta := \{qa\} = qa - N_0 \in (0, 1)$, with conjugate $\bar{\delta} = q\bar{a} - N_0$.
- $m_0 := \delta + \bar{\delta} = p - 2N_0 \in \mathbb{Z}$ and $k_0 := \delta\bar{\delta} = q^2 - pN_0 + N_0^2 \in \mathbb{Z}$, so $\delta^2 - m_0 \delta + k_0 = 0$ with discriminant $m_0^2 - 4k_0 = p^2 - 4q^2 = D$.
- $A := 1 - \delta \in (0, 1)$, $H_0 := -\bar{\delta}$, $H_1 := H_0 + 1$, and $H(u) := H_0 + \mathbf{1}[u \ge A]$ on $[0, 1)$.
- $R_\delta(u) := \{u + \delta\}$ on $[0, 1)$.
- For $x \in (0, 1)$, $h_x(u) := \mathbf{1}[u \ge x] - (1 - x)$ on $[0, 1)$, and
  $$x_j^+ := \{j\bar{a}\}, \quad w_j^+ := +1, \qquad x_j^- := \{-ja\}, \quad w_j^- := -1 \qquad (1 \le j \le q-1),$$
  $$F(u) := \sum_{j=1}^{q-1} \Big( h_{x_j^+}(u) - h_{x_j^-}(u) \Big).$$
- For $k \ge 1$, $s(k) := (\{ka\} - \tfrac{1}{2}) + (\{k\bar{a}\} - \tfrac{1}{2}) = \{ka\} + \{k\bar{a}\} - 1$, so $S(n) = C_a(n) + C_{1/a}(n) = \sum_{k=1}^n s(k)$.

### Lemma 1.1 (Order $O$, distinctness of jumps, (A1), (A2), and sharpened (A5)) — PROVED

1. **Order.** $O := \mathbb{Z} + \mathbb{Z}\delta = \mathbb{Z} + \mathbb{Z}(qa) = \mathbb{Z} + \mathbb{Z}(q\bar{a})$ is the quadratic order $\mathcal{O}_D = \left\{\frac{X + Y\sqrt{D}}{2} : X, Y \in \mathbb{Z},\ X \equiv DY \pmod 2\right\}$ of discriminant $D = p^2 - 4q^2$, stable under Galois conjugation.
2. **Distinctness.** Every $x_j^\pm \notin O$ ($1 \le j \le q-1$). All $2(q-1)$ jump points $\{x_j^+, x_j^-\}$ are pairwise distinct and disjoint from $O \cap [0,1)$ (in particular from $\{0, A\}$ and from $R_\delta^k(0), R_\delta^k(\varepsilon A)$ for every $\varepsilon \in O$ and $k \in \mathbb{Z}$). Hence there are exactly $2q$ level-0 cells.
3. **(A1).** $m_0 = \delta + \bar{\delta} \in \mathbb{Z}$ and $H_0 = -\bar{\delta} = \sqrt{D} - \delta > \sqrt{13} - 1 > 2.6 > 1$.
4. **(A2).** $\{\tau(x_j^-)\} = x_j^+$, $\{\tau(x_j^+)\} = x_j^-$ with opposite weights, and $\overline{x_j^\pm} \notin \mathbb{Z}$.
5. **Sharpened (A5).** Every jump point $x_i \in \{x_j^+, x_j^- : 1 \le j \le q-1\}$ satisfies
   $$1 < \bar{x}_i < H(x_i).$$

*Proof.*
(1) Since $\delta = qa - N_0$ and $qa + q\bar{a} = p \in \mathbb{Z}$, the $\mathbb{Z}$-modules $\mathbb{Z} + \mathbb{Z}\delta$, $\mathbb{Z} + \mathbb{Z}(qa)$, and $\mathbb{Z} + \mathbb{Z}(q\bar{a})$ coincide. Since $\delta^2 = m_0 \delta - k_0 \in O$ and $\bar{\delta} = m_0 - \delta \in O$, $O$ is a Galois-stable ring. Because $\delta = (m_0 + \sqrt{D})/2$ and $m_0 = p - 2N_0 \equiv p \equiv p^2 - 4q^2 = D \pmod 2$, the map $(u, v) \mapsto (2u + vm_0, v)$ identifies $u + v\delta \in O$ with $(X + Y\sqrt{D})/2 \in \mathcal{O}_D$.

(2) If $x_j^- = \lceil ja \rceil - ja \in O = \mathbb{Z} + \mathbb{Z}(qa)$, then $ja = s + tqa$ ($s,t \in \mathbb{Z}$), forcing $j = tq$ by irrationality of $a$, impossible for $1 \le j \le q-1$. Replacing $a$ by $\bar{a}$ proves $x_j^+ \notin O$. For pairwise distinctness: $x_j^+ = x_{j'}^+ \implies (j-j')\bar{a} \in \mathbb{Z} \implies j = j'$; $x_j^- = x_{j'}^- \implies (j-j')a \in \mathbb{Z} \implies j = j'$; and $x_j^+ = x_{j'}^- \implies j\bar{a} + j'a = jp/q + (j'-j)a \in \mathbb{Z}$, forcing $j'=j$ by irrationality of $a$ and then $jp/q \in \mathbb{Z}$, contradicting $\gcd(p,q)=1$ and $1 \le j \le q-1$. Since $0, A = 1-\delta, \varepsilon A + k\delta \in O$, none of these points can equal any $x_j^\pm$.

(3) Immediate from $\delta - \bar{\delta} = q(a - \bar{a}) = \sqrt{D}$, so $H_0 = -\bar{\delta} = \sqrt{D} - \delta > \sqrt{13} - 1 > 1$.

(4) $\tau(x_j^-) = -\overline{\lceil ja \rceil - ja} = j\bar{a} - \lceil ja \rceil \equiv j\bar{a} \pmod 1$, so $\{\tau(x_j^-)\} = x_j^+$, and similarly $\{\tau(x_j^+)\} = x_j^-$, pairing weights $-1$ and $+1$. Their conjugates $\overline{x_j^+} = ja - \lfloor j\bar{a} \rfloor$ and $\overline{x_j^-} = \lceil ja \rceil - j\bar{a}$ are irrational, hence not in $\mathbb{Z}$.

(5) Fix $1 \le j \le q-1$. Since $1/a < 1 < a$, we have $j\bar{a} < j < ja$.
- *Lower bound $1 < \bar{x}_i$:* From $j\bar{a} < j \in \mathbb{Z}$ we get $\lfloor j\bar{a} \rfloor \le j - 1$, hence
  $$\overline{x_j^+} = ja - \lfloor j\bar{a} \rfloor \ge ja - (j - 1) = 1 + j(a - 1) > 1.$$
  From $ja > j \in \mathbb{Z}$ we get $\lceil ja \rceil \ge j + 1$, hence
  $$\overline{x_j^-} = \lceil ja \rceil - j\bar{a} \ge (j + 1) - j\bar{a} = 1 + j(1 - 1/a) > 1.$$
- *Upper bound $\bar{x}_i < H(x_i)$:* Recall $H(x) = -\bar{\delta} + \mathbf{1}[x \ge 1-\delta] = N_0 - q\bar{a} + \mathbf{1}[x + \delta \ge 1]$.
  - *Type $+$ ($x = x_j^+ = \{j\bar{a}\}$):*
    $$\overline{x_j^+} < H(x_j^+) \iff ja - \lfloor j\bar{a} \rfloor < N_0 - q\bar{a} + \mathbf{1}[\{j\bar{a}\} + \{qa\} \ge 1] \iff ja + q\bar{a} < \lfloor qa + j\bar{a} \rfloor,$$
    using $\lfloor u + v \rfloor = \lfloor u \rfloor + \lfloor v \rfloor + \mathbf{1}[\{u\} + \{v\} \ge 1]$. Writing $k := q - j \in \{1, \dots, q-1\}$ and $q\bar{a} = p - qa$, we have
    $$ja + q\bar{a} = p - ka < p - k < p - k\bar{a} = qa + j\bar{a},$$
    because $k\bar{a} < k < ka$. Since $p - k \in \mathbb{Z}$, we obtain $ja + q\bar{a} < p - k \le \lfloor qa + j\bar{a} \rfloor$.
  - *Type $-$ ($x = x_j^- = \{-ja\}$):*
    $$\overline{x_j^-} < H(x_j^-) \iff \lceil ja \rceil - j\bar{a} < N_0 - q\bar{a} + \mathbf{1}[\{-ja\} + \{qa\} \ge 1] \iff (q-j)\bar{a} < N_0 - \lceil ja \rceil + \mathbf{1}[\{qa\} + \{-ja\} \ge 1].$$
    Since $qa = N_0 + \{qa\}$ and $ja = \lceil ja \rceil - \{-ja\}$ with $\{qa\}, \{-ja\} \in (0, 1)$ and $(q-j)a \notin \mathbb{Z}$, we have
    $$(q-j)a = (N_0 - \lceil ja \rceil) + (\{qa\} + \{-ja\}), \qquad \lfloor (q-j)a \rfloor = N_0 - \lceil ja \rceil + \mathbf{1}[\{qa\} + \{-ja\} \ge 1].$$
    Putting $k := q - j \in \{1, \dots, q-1\}$, the inequality $k\bar{a} < k < ka$ yields $k\bar{a} < k \le \lfloor ka \rfloor$. $\blacksquare$

### Lemma 1.2 (Sawtooth reduction and backward-orbit sum) — PROVED

1. For every $1 \le j \le q-1$ and every $u \in [0, 1) \setminus \{x_j^+\}$,
   $$\{u + ja\} + \{j\bar{a} - u\} - 1 = h_{x_j^+}(u) - h_{x_j^-}(u).$$
2. For every $m \ge 1$, $s(qm) = 0$. For every $M \ge 1$ and every $Y \ge 1$,
   $$S(qM) = \sum_{m=0}^{M-1} F(R_\delta^m(0)), \qquad \sum_{m=1}^{Y} F(\{-m\delta\}) = -S(qY).$$

*Proof.*
(1) Since $ja \notin \mathbb{Z}$, we have $x_j^- = \{-ja\} = 1 - \{ja\} \in (0, 1)$. For any $u \in [0, 1)$, $u + \{ja\} = u + 1 - x_j^- \in (0, 2)$ satisfies $u + \{ja\} \ge 1 \iff u \ge x_j^-$. Hence
$$\{u + ja\} = u + (1 - x_j^-) - \mathbf{1}[u \ge x_j^-] = u - h_{x_j^-}(u).$$
Similarly, for $u \in [0, 1) \setminus \{x_j^+\}$, $x_j^+ - u \in (-1, 1) \setminus \{0\}$ is negative iff $u > x_j^+$, so
$$\{j\bar{a} - u\} = \{x_j^+ - u\} = x_j^+ - u + \mathbf{1}[u > x_j^+] = 1 - u + (\mathbf{1}[u \ge x_j^+] - (1 - x_j^+)) = 1 - u + h_{x_j^+}(u).$$
Adding these two equations and subtracting $1$ gives (1).

(2) For $k = qm$ ($m \ge 1$), $ka + k\bar{a} = mp \in \mathbb{Z}$ with $ka \notin \mathbb{Z}$, so $\{ka\} + \{k\bar{a}\} = 1$ and $s(qm) = 0$. For any $m \in \mathbb{Z}$, $u := \{m\delta\}$ belongs to $O \cap [0,1)$ and therefore avoids $\{x_j^+\}$ by Lemma 1.1(2). Using $qa \equiv \delta \pmod 1$ and $q\bar{a} = p - qa \equiv -\delta \pmod 1$, we have for $1 \le j \le q - 1$:
$$\{(qm + j)a\} = \{u + ja\}, \qquad \{(qm + j)\bar{a}\} = \{j\bar{a} - u\}.$$
Summing (1) over $j = 1, \dots, q-1$ gives
$$F(\{m\delta\}) = \sum_{j=1}^{q-1} \Big( \{(qm + j)a\} + \{(qm + j)\bar{a}\} - 1 \Big).$$
For $m \ge 0$, this equals $\sum_{j=1}^{q} s(qm + j)$, and summing over $0 \le m \le M-1$ yields $S(qM) = \sum_{m=0}^{M-1} F(R_\delta^m(0))$.

For $-m$ with $m \ge 1$, put $k := qm - j$. As $j$ runs over $1, \dots, q-1$, $k$ runs over $q(m-1) + 1, \dots, qm - 1$. Since $ka, k\bar{a} \notin \mathbb{Z}$, $\{-ka\} + \{-k\bar{a}\} - 1 = (1 - \{ka\}) + (1 - \{k\bar{a}\}) - 1 = -s(k)$. Thus $F(\{-m\delta\}) = -\sum_{j=1}^{q-1} s(qm - j)$, and summing over $m = 1, \dots, Y$ (using $s(qm) = 0$) gives $\sum_{m=1}^{Y} F(\{-m\delta\}) = -S(qY)$. $\blacksquare$

---

## 2. Identification of $\varepsilon$ and Induced-Rotation Self-Similarity (Routes 1 & 2)

### Lemma 2.1 (Totally positive units of $O$ and the universal height bound) — PROVED

1. An element $\eta = \frac{X + Y\sqrt{D}}{2} \in O$ belongs to $O^\times$ iff $X^2 - DY^2 = \pm 4$. The group of totally positive units $O^\times_+ := \{\eta \in O^\times : \eta > 0,\ \bar{\eta} > 0\}$ is infinite cyclic:
   $$O^\times_+ = \langle \varepsilon_0 \rangle, \qquad \varepsilon_0 = \frac{X_0 - Y_0\sqrt{D}}{2} \in (0, 1),$$
   where $(X_0, Y_0) \in \mathbb{Z}_{>0}^2$ is the minimal positive integer solution of $X^2 - DY^2 = +4$. Explicitly, if $u_O > 1$ is the fundamental unit of $O$, then $\varepsilon_0 = u_O^{-1}$ when $N(u_O) = +1$, and $\varepsilon_0 = u_O^{-2}$ when $N(u_O) = -1$.
2. Every $\varepsilon \in O^\times_+ \cap (0, 1)$ has the form $\varepsilon = \frac{X - Y\sqrt{D}}{2}$ with $X, Y \in \mathbb{Z}_{>0}$, $X^2 - DY^2 = 4$, and $\bar{\varepsilon} = \varepsilon^{-1} = \frac{X + Y\sqrt{D}}{2}$. Writing
   $$\varepsilon = u - Y\delta = c - Y(qa),$$
   we have $u = \frac{X + Ym_0}{2} \in \mathbb{Z}$, $c = \frac{X + Yp}{2} = u + YN_0 \in \mathbb{Z}$, and
   $$c(c - Yp) = 1 - Y^2 q^2 \equiv 1 \pmod q.$$
3. **Universal height bound.** For every $\varepsilon \in O^\times_+ \cap (0, 1)$,
   $$H_1 \le \frac{1}{\varepsilon} \qquad (\text{with equality iff } Y = 1).$$
   Consequently, for every pair of jump points $x_i, x_j$,
   $$\varepsilon \bar{x}_i < \varepsilon H(x_i) \le \varepsilon H_1 \le 1 < \bar{x}_j.$$

*Proof.*
(1) Since $O$ is a Galois-stable ring of algebraic integers, $\eta \in O^\times \iff N(\eta) = \pm 1 \iff X^2 - DY^2 = \pm 4$ (and conversely $X^2 - DY^2 = \pm 4$ automatically enforces $X \equiv DY \pmod 2$). Because $D > 0$ is non-square, the Pell equation $x^2 - Dy^2 = 1$ has a positive integer solution $(x, y)$, giving $(X, Y) = (2x, 2y)$ with $X^2 - DY^2 = 4$, so $O^\times_+ \cap (0, 1)$ is nonempty. For $\varepsilon = (X - Y\sqrt{D})/2 \in O^\times_+ \cap (0, 1)$, we have $\varepsilon^{-1} = \bar{\varepsilon} = (X + Y\sqrt{D})/2 > 1$, so $X = \varepsilon + \bar{\varepsilon} > 0$ and $Y\sqrt{D} = \bar{\varepsilon} - \varepsilon > 0$, hence $X, Y \in \mathbb{Z}_{>0}$ and $\bar{\varepsilon}$ strictly increases with $Y$. Thus $O^\times_+ \cap (0, 1)$ has a unique largest element $\varepsilon_0$ (minimal $Y_0 \ge 1$). If $\eta \in O^\times_+ \cap (0, 1)$ satisfies $\varepsilon_0^{n+1} < \eta \le \varepsilon_0^n$, then $\eta\varepsilon_0^{-n} \in O^\times_+ \cap (\varepsilon_0, 1]$, forcing $\eta = \varepsilon_0^n$. Since $O^\times = \{\pm u_O^k : k \in \mathbb{Z}\}$, the minimal totally positive unit $> 1$ is $u_O$ when $N(u_O) = +1$ and $u_O^2$ when $N(u_O) = -1$, giving $\varepsilon_0$.

(2) From $\delta = (m_0 + \sqrt{D})/2$ and $qa = (p + \sqrt{D})/2$, we obtain $\varepsilon + Y\delta = (X + Ym_0)/2 = u \in \mathbb{Z}$ and $\varepsilon + Yqa = (X + Yp)/2 = c = u + YN_0 \in \mathbb{Z}$. Taking the norm of $\varepsilon = c - Yqa$:
$$1 = N(\varepsilon) = (c - Yqa)(c - Yq\bar{a}) = c^2 - cYp + Y^2q^2 \implies c(c - Yp) = 1 - Y^2q^2 \equiv 1 \pmod q.$$

(3) We consider $Y = 1$ and $Y \ge 2$ separately:
- If $Y = 1$, then $X^2 - D = 4$ and $X \equiv D \equiv p \pmod 2$, so $(p + X)/2 \in \mathbb{Z}$. Since $\sqrt{D} = X - 2\varepsilon$,
  $$qa = \frac{p + \sqrt{D}}{2} = \frac{p + X}{2} - \varepsilon.$$
  As $0 < \varepsilon < 1$, this gives $\lfloor qa \rfloor = (p+X)/2 - 1$ and $\delta = \{qa\} = 1 - \varepsilon$. Therefore
  $$H_1 = \sqrt{D} + 1 - \delta = \sqrt{D} + \varepsilon = \frac{X + \sqrt{D}}{2} = \frac{1}{\varepsilon}.$$
- If $Y \ge 2$, since $D \ge 13 > 1$ we have $\sqrt{D} > 1$, so
  $$H_1 = \sqrt{D} + 1 - \delta < \sqrt{D} + 1 < 2\sqrt{D} \le Y\sqrt{D} < \frac{X + Y\sqrt{D}}{2} = \frac{1}{\varepsilon}.$$
Combining $H_1 \le 1/\varepsilon$ with Lemma 1.1(5) ($1 < \bar{x}_i < H(x_i) \le H_1$) gives $\varepsilon \bar{x}_i < \varepsilon H(x_i) \le \varepsilon H_1 \le 1 < \bar{x}_j$. $\blacksquare$

---

Recall from [framework.md](framework.md) (§2) the natural extension objects: $\Psi(z) = (z, \bar{z})$, $\Gamma = \Psi(O)$, $V = [0, 1) \times \mathbb{R}$, $T(u, v) = (u + \delta - m, v + \bar{\delta} - m)$ where $m = \lfloor u + \delta \rfloor = \mathbf{1}[u \ge A]$, and $t(u, v) = (u - v)/(\delta - \bar{\delta})$. By Lemma 2.1 of report 1, for every $Z \in V$, $(Z + \Gamma) \cap V = \{T^k Z : k \in \mathbb{Z}\}$, $t(T^k Z) = t(Z) + k$, and $v(T^k Z)$ is strictly decreasing in $k$ (dropping by $H(u) \ge H_0 > 1$ at each step).

### Theorem 2.2 (Necessary and sufficient characterisation of self-similarity scales for $R_\delta$) — PROVED

Let $\varepsilon \in (0, 1)$. The first-return map of $R_\delta$ to $[0, \varepsilon)$ is conjugate to $R_\delta$ via $y \mapsto \varepsilon y$ **if and only if** $\varepsilon \in O^\times_+ \cap (0, 1)$.

For any $\varepsilon = u - Y\delta \in O^\times_+ \cap (0, 1)$, letting $D_\varepsilon := \mathrm{diag}(\varepsilon, 1/\varepsilon)$, the first-return time $h_\varepsilon(y)$ of $\varepsilon y$ to $[0, \varepsilon)$ is
$$h_\varepsilon(y) = \begin{cases} b_0 := u - Ym_0 & \text{if } y \in [0, A), \\ b_1 := u - Y(m_0 - 1) = b_0 + Y & \text{if } y \in [A, 1), \end{cases}$$
and satisfies $D_\varepsilon(T(y, 0)) = T^{h_\varepsilon(y)}(\varepsilon y, 0)$ for all $y \in [0, 1)$, as well as
$$b_0(1 - \delta) + b_1 \delta = \bar{\varepsilon} = \frac{1}{\varepsilon}.$$

*Proof.*
**($\Leftarrow$)** Suppose $\varepsilon \in O^\times_+ \cap (0, 1)$, so $\bar{\varepsilon} = 1/\varepsilon > 1$, $D_\varepsilon(\Psi(z)) = \Psi(\varepsilon z)$, and $D_\varepsilon \Gamma = \Gamma$. Fix $y \in [0, 1)$ and set $P := (y, 0) \in V$, so $D_\varepsilon P = (\varepsilon y, 0) \in [0, \varepsilon) \times \{0\} \subset V$. Put $m := \mathbf{1}[y \ge A]$, so $TP = (R_\delta(y), -H(y)) = P + \Psi(\delta - m)$. Then
$$D_\varepsilon(TP) = (\varepsilon R_\delta(y), -H(y)/\varepsilon) = D_\varepsilon P + \Psi(\varepsilon(\delta - m)) \in (D_\varepsilon P + \Gamma) \cap V.$$
Hence $D_\varepsilon(TP) = T^h(D_\varepsilon P)$ for a unique $h \in \mathbb{Z}$. Since $v(T^h(D_\varepsilon P)) = -H(y)/\varepsilon < 0 = v(D_\varepsilon P)$ and $k \mapsto v(T^k(D_\varepsilon P))$ is strictly decreasing, we have $h \ge 1$.

To show $h$ is the *first* return time of $\varepsilon y$ to $[0, \varepsilon)$, suppose to the contrary that $1 \le k < h$ satisfies $R_\delta^k(\varepsilon y) = u(T^k(D_\varepsilon P)) \in [0, \varepsilon)$. Put $Z := D_\varepsilon^{-1}(T^k(D_\varepsilon P))$. Then $u(Z) = u(T^k(D_\varepsilon P))/\varepsilon \in [0, 1)$, so $Z \in (P + D_\varepsilon^{-1}\Gamma) \cap V = (P + \Gamma) \cap V$; hence $Z = T^c P$ for some $c \in \mathbb{Z}$. Because $1 \le k < h$ and $v$ decreases strictly along $T$-orbits,
$$v(D_\varepsilon(TP)) < v(T^k(D_\varepsilon P)) < v(D_\varepsilon P).$$
Multiplying by $\varepsilon > 0$ gives $v(TP) < v(T^c P) < v(P)$, impossible for any integer $c$ since $v(T^c P) \ge v(P)$ for $c \le 0$ and $v(T^c P) \le v(TP)$ for $c \ge 1$. Thus $h = h_\varepsilon(y)$ is the first return time, and $R_\delta^{h_\varepsilon(y)}(\varepsilon y) = u(D_\varepsilon(TP)) = \varepsilon R_\delta(y)$.

To compute $h_\varepsilon(y)$ explicitly, apply $t$ to $D_\varepsilon(TP) - D_\varepsilon P = \Psi(\varepsilon(\delta - m))$: since $t(\Psi(\alpha + \beta\delta)) = \beta$, $h_\varepsilon(y)$ is the $\delta$-coefficient of $\varepsilon(\delta - m) = (u - Y\delta)(\delta - m)$. Using $\delta^2 = m_0\delta - k_0$:
- For $m = 0$: $\varepsilon\delta = Yk_0 + (u - Ym_0)\delta$, so $h_\varepsilon(y) = u - Ym_0 = b_0$.
- For $m = 1$: $\varepsilon(\delta - 1) = (Yk_0 - u) + (u - Ym_0 + Y)\delta$, so $h_\varepsilon(y) = u - Y(m_0 - 1) = b_0 + Y = b_1$.

Finally,
$$b_0(1 - \delta) + b_1\delta = b_0 + (b_1 - b_0)\delta = (u - Ym_0) + Y\delta = u - Y(m_0 - \delta) = u - Y\bar{\delta} = \bar{\varepsilon} = \frac{1}{\varepsilon}.$$

**($\Rightarrow$)** Conversely, suppose $\varepsilon \in (0, 1)$ has the property that the first-return map of $R_\delta$ to $[0, \varepsilon)$ is $R_\delta^{h(y)}(\varepsilon y) = \varepsilon R_\delta(y)$ for all $y \in [0, 1)$.
- Evaluating at $y = 0$ gives $R_\delta^{h(0)}(0) = \varepsilon\delta$, so $\varepsilon\delta \in \mathbb{Z} + \mathbb{Z}\delta = O$.
- Evaluating at $y = A = 1 - \delta$ gives $R_\delta^{h(A)}(\varepsilon A) = \varepsilon R_\delta(A) = 0$, so $\varepsilon(1 - \delta) \in \mathbb{Z} + \mathbb{Z}\delta = O$.
- Adding the two gives $\varepsilon = \varepsilon\delta + \varepsilon(1 - \delta) \in O$.
- Next, for every $y \in [0, A)$, the relation $R_\delta^{h(y)}(\varepsilon y) = \varepsilon R_\delta(y) = \varepsilon(y + \delta)$ gives $\varepsilon y + h(y)\delta \equiv \varepsilon y + \varepsilon\delta \pmod 1$, i.e. $h(y)\delta \equiv \varepsilon\delta \pmod 1$. Since $\delta \notin \mathbb{Q}$, at most one integer $n$ satisfies $n\delta \equiv \varepsilon\delta \pmod 1$, so $h(y) \equiv b_0 \in \mathbb{Z}_{>0}$ is constant on all of $[0, A)$. Similarly, for every $y \in [A, 1)$, $R_\delta(y) = y + \delta - 1$ gives $h(y)\delta \equiv \varepsilon(\delta - 1) \pmod 1$, forcing $h(y) \equiv b_1 \in \mathbb{Z}_{>0}$ on all of $[A, 1)$.
- The $b_0 + b_1$ intervals $R_\delta^k([0, \varepsilon A))$ ($0 \le k < b_0$) and $R_\delta^k([\varepsilon A, \varepsilon))$ ($0 \le k < b_1$) are pairwise disjoint (by definition of first return and injectivity of $R_\delta$) and their union is $R_\delta$-invariant of positive Lebesgue measure $\ge \varepsilon$; by ergodicity of the irrational rotation $R_\delta$, this union has Lebesgue measure $1$. Hence
  $$1 = \varepsilon\big(b_0(1 - \delta) + b_1\delta\big) \implies \varepsilon^{-1} = b_0(1 - \delta) + b_1\delta \in O.$$
  Thus $\varepsilon \in O^\times$, so $N(\varepsilon) \in \{+1, -1\}$.
- Finally, rule out $N(\varepsilon) = -1$: if $N(\varepsilon) = -1$, then $\bar{\varepsilon} = -1/\varepsilon < 0$. Setting $D_\varepsilon := \mathrm{diag}(\varepsilon, -1/\varepsilon)$, we still have $D_\varepsilon \Gamma = \Gamma$, while $D_\varepsilon(T^{-1}(y, 0)) = (\varepsilon R_\delta^{-1}(y), -H(R_\delta^{-1}(y))/\varepsilon)$ has negative second coordinate. Repeating the no-intermediate-return proof from ($\Leftarrow$) (multiplying the strict $v$-inequalities by $-\varepsilon < 0$ reverses them and still places $v(T^c P)$ strictly between $0 = v(P)$ and $v(T^{-1}P) > 0$, impossible) shows that the first forward return of $R_\delta$ to $[0, \varepsilon)$ satisfies $R_\delta^{h'(y)}(\varepsilon y) = \varepsilon R_\delta^{-1}(y) = \varepsilon R_{1-\delta}(y)$. Since $\delta$ is irrational, $\delta \neq 1 - \delta$, so $R_{1-\delta} \neq R_\delta$, contradiction. Hence $N(\varepsilon) = +1$, i.e. $\varepsilon \in O^\times_+ \cap (0, 1)$. $\blacksquare$

---

## 3. Proof of Exact Excursion-Sum Self-Similarity $\mathcal{R}_\varepsilon F = F$ (Route 3)

Throughout this section, fix **any** $\varepsilon = \frac{X - Y\sqrt{D}}{2} = u - Y\delta = c - Y(qa) \in O^\times_+ \cap (0, 1)$.

### Lemma 3.1 (No-small-approximation lemma, $x_i > \varepsilon$, and $S(qY) = 0$) — PROVED

1. There are **no** integers $m \in \mathbb{Z}$ and $1 \le k \le qY - 1$ such that $0 < m - ka < \varepsilon$.
2. There are **no** integers $n \in \mathbb{Z}$ and $1 \le k \le qY - 1$ such that $0 < k\bar{a} - n < \varepsilon$.
3. Every jump point satisfies $x_i > \varepsilon$.
4. For every $1 \le k \le qY - 1$, $s(k) + s(qY - k) = 0$. Consequently,
   $$S(qY) = 0.$$

*Proof.*
Note first that $Y\sqrt{D} = \bar{\varepsilon} - \varepsilon = 1/\varepsilon - \varepsilon$, so $\varepsilon + Y\sqrt{D} = 1/\varepsilon$. Also $\bar{\varepsilon} = c - Yq\bar{a} = (c - Yp) + Yqa$.

(1) Suppose $z := m - ka$ satisfies $0 < z < \varepsilon$ with $m \in \mathbb{Z}$ and $1 \le k \le qY - 1$. Its conjugate is
$$\bar{z} = m - k\bar{a} = (m - ka) + k(a - \bar{a}) = z + k\frac{\sqrt{D}}{q}.$$
Since $z > 0$ and $k \ge 1$, we have $\bar{z} > 0$; since $z < \varepsilon$ and $k < qY$, we have $\bar{z} < \varepsilon + Y\sqrt{D} = 1/\varepsilon$. Set $w := \bar{\varepsilon} z = \varepsilon^{-1} z$. Then
$$0 < w < 1 \qquad \text{and} \qquad 0 < \bar{w} = \varepsilon\bar{z} < 1.$$
On the other hand, using $a\bar{a} = 1$ and $q\bar{a} = p - qa$:
$$w = (c - Yq\bar{a})(m - ka) = cm - cka - Ym(p - qa) + Ykq = A_1 + B_1 a,$$
where $A_1 := cm - Ymp + Ykq \in \mathbb{Z}$ and $B_1 := Ymq - ck \in \mathbb{Z}$, with conjugate $\bar{w} = A_1 + B_1/a$.
- If $B_1 = 0$, then $w = A_1 \in \mathbb{Z}$, contradicting $w \in (0, 1)$.
- If $B_1 \ge 1$, since $1/a < 1 < a$ we have $\bar{w} = A_1 + B_1/a < A_1 + B_1 < A_1 + B_1 a = w$, placing the integer $A_1 + B_1$ strictly inside $(0, 1)$, contradiction.
- If $B_1 \le -1$, similarly $w = A_1 + B_1 a < A_1 + B_1 < A_1 + B_1/a = \bar{w}$, again placing the integer $A_1 + B_1$ inside $(0, 1)$, contradiction.

(2) Suppose $z := k\bar{a} - n$ satisfies $0 < z < \varepsilon$ with $n \in \mathbb{Z}$ and $1 \le k \le qY - 1$. Its conjugate is $\bar{z} = ka - n = z + k\sqrt{D}/q$, so again $0 < \bar{z} < \varepsilon + Y\sqrt{D} = 1/\varepsilon$. Setting $w := \bar{\varepsilon} z$, we again have $w, \bar{w} \in (0, 1)$. Using $q\bar{a}^2 = p\bar{a} - q$:
$$w = (c - Yq\bar{a})(k\bar{a} - n) = ck\bar{a} - cn - Yk(p\bar{a} - q) + Ynq\bar{a} = A_2 + B_2\bar{a},$$
where $A_2 := Ykq - cn \in \mathbb{Z}$ and $B_2 := (c - Yp)k + Ynq \in \mathbb{Z}$, with conjugate $\bar{w} = A_2 + B_2 a$. The identical contradiction with $1/a < 1 < a$ proves (2).

(3) Since $Y \ge 1$, every $j \in \{1, \dots, q-1\}$ satisfies $1 \le j \le qY - 1$. By (1), $x_j^- = \lceil ja \rceil - ja \ge \varepsilon$; by (2), $x_j^+ = j\bar{a} - \lfloor j\bar{a} \rfloor \ge \varepsilon$. Since $x_j^\pm \notin O$ (Lemma 1.1(2)) while $\varepsilon \in O$, strict inequality $x_i > \varepsilon$ holds for all $i$.

(4) From $\varepsilon = c - qYa$ and $qYa + qY\bar{a} = Yp$, we have
$$qYa = c - \varepsilon, \qquad qY\bar{a} = (Yp - c) + \varepsilon.$$
Fix $1 \le k \le qY - 1$ and put $k' := qY - k \in \{1, \dots, qY - 1\}$. Neither $\{ka\} = 1 - \varepsilon$ nor $\{k\bar{a}\} = \varepsilon$ can occur, because either would force $(qY - k)a \in \mathbb{Z}$ or $(qY - k)\bar{a} \in \mathbb{Z}$, contradicting irrationality of $a, \bar{a}$. Hence:
- $\{k'a\} = \{-\{ka\} - \varepsilon\}$ equals $1 - \{ka\} - \varepsilon$ if $\{ka\} < 1 - \varepsilon$, and $2 - \{ka\} - \varepsilon$ if $\{ka\} > 1 - \varepsilon$. Thus $\{ka\} + \{k'a\} - 1 = \mathbf{1}[\{ka\} > 1 - \varepsilon] - \varepsilon$.
- $\{k'\bar{a}\} = \{\varepsilon - \{k\bar{a}\}\}$ equals $\varepsilon - \{k\bar{a}\}$ if $\{k\bar{a}\} < \varepsilon$, and $1 + \varepsilon - \{k\bar{a}\}$ if $\{k\bar{a}\} > \varepsilon$. Thus $\{k\bar{a}\} + \{k'\bar{a}\} - 1 = \varepsilon - \mathbf{1}[\{k\bar{a}\} < \varepsilon]$.

Adding these two identities cancels $\pm\varepsilon$ identically:
$$s(k) + s(qY - k) = \mathbf{1}[\{ka\} > 1 - \varepsilon] - \mathbf{1}[\{k\bar{a}\} < \varepsilon].$$
Since $\{ka\} > 1 - \varepsilon \iff 0 < \lceil ka \rceil - ka < \varepsilon$ and $\{k\bar{a}\} < \varepsilon \iff 0 < k\bar{a} - \lfloor k\bar{a} \rfloor < \varepsilon$, both indicators vanish by (1) and (2). Hence $s(k) + s(qY - k) = 0$ for every $1 \le k \le qY - 1$. Summing over $1 \le k \le qY - 1$ gives $2\sum_{k=1}^{qY-1} s(k) = 0$, and since $s(qY) = 0$ (Lemma 1.2(2)), $S(qY) = 0$. $\blacksquare$

### Lemma 3.2 (Weight-preserving permutation of marked points under $D_\varepsilon^{-1}$) — PROVED

Multiplication by $\varepsilon^{-1} = \bar{\varepsilon}$ induces a weight-preserving bijection $\pi$ on the index set of the $2(q-1)$ jump points modulo $O$:
$$\varepsilon^{-1} x_j^- \equiv x_{(jc)\bmod q}^- \pmod O \quad (\text{weight } -1), \qquad \varepsilon^{-1} x_j^+ \equiv x_{(j(c - Yp))\bmod q}^+ \pmod O \quad (\text{weight } +1).$$
Equivalently, for each jump index $i$ there is a unique $\gamma_i \in O$ such that
$$\varepsilon^{-1} x_i + \gamma_i = x_{\pi(i)} \qquad \text{and hence} \qquad \varepsilon\bar{x}_i + \overline{\gamma_i} = \bar{x}_{\pi(i)}.$$

*Proof.*
By Lemma 2.1(2), $c(c - Yp) \equiv 1 \pmod q$, so $\gcd(c, q) = \gcd(c - Yp, q) = 1$, and multiplication by $c$ and by $c - Yp$ (its inverse mod $q$) are bijections of $\{1, \dots, q-1\}$ onto itself.

- *Type $-$:* Write $x_j^- = \lceil ja \rceil - ja$. Since $\varepsilon^{-1} \in O$ and $\lceil ja \rceil \in \mathbb{Z}$, $\varepsilon^{-1}\lceil ja \rceil \in O$. Using $\varepsilon^{-1} = c - Yq\bar{a}$ and $a\bar{a} = 1$:
  $$\varepsilon^{-1}(-ja) = (c - Yq\bar{a})(-ja) = -jca + jYq \equiv -jca \pmod O.$$
  Let $j' := (jc) \bmod q \in \{1, \dots, q-1\}$, so $jc - j' = qs$ ($s \in \mathbb{Z}$). Then $-jca = -j'a - s(qa) \equiv -j'a \equiv x_{j'}^- \pmod O$.
- *Type $+$:* Write $x_j^+ = j\bar{a} - \lfloor j\bar{a} \rfloor$. Using $\varepsilon^{-1} = (c - Yp) + Yqa$ and $a\bar{a} = 1$:
  $$\varepsilon^{-1}(j\bar{a}) = ((c - Yp) + Yqa)(j\bar{a}) = j(c - Yp)\bar{a} + jYq \equiv j(c - Yp)\bar{a} \pmod O.$$
  Let $j'' := (j(c - Yp)) \bmod q \in \{1, \dots, q-1\}$, so $j(c - Yp) - j'' = qt$ ($t \in \mathbb{Z}$). Then $j(c - Yp)\bar{a} = j''\bar{a} + t(q\bar{a}) \equiv j''\bar{a} \equiv x_{j''}^+ \pmod O$.

The difference $\gamma_i := x_{\pi(i)} - \varepsilon^{-1} x_i \in O$ is uniquely determined, and conjugating gives $\varepsilon\bar{x}_i + \overline{\gamma_i} = \bar{x}_{\pi(i)}$. $\blacksquare$

### Lemma 3.3 (Exact jump classification of $\mathcal{R}_\varepsilon F$) — PROVED

1. **No jump at $y = A$:** $\mathcal{R}_\varepsilon F$ is constant in an open neighbourhood of $y = A = 1 - \delta$.
2. **Exact jump bijection on $(0, 1) \setminus \{A\}$:** For each jump point $x_i$ of $F$, there is a **unique** pair $(y, k)$ with $y \in [0, 1)$, $0 \le k < h_\varepsilon(y)$, and $R_\delta^k(\varepsilon y) = x_i$, namely $y = x_{\pi(i)} \in (0, 1) \setminus \{A\}$ (with a unique $k = k_i \in \{1, \dots, h_\varepsilon(x_{\pi(i)}) - 1\}$).

*Proof.*
(1) By Lemma 1.1(2), for every $k \in \mathbb{Z}$ we have $R_\delta^k(\varepsilon A) \in O \cap [0, 1)$, so $R_\delta^k(\varepsilon A)$ never equals any jump point $x_i$. Also $R_\delta^0(\varepsilon A) = \varepsilon A \in (0, \varepsilon)$ is nonzero, and for $1 \le k < b_1 = h_\varepsilon(A)$, $R_\delta^k(\varepsilon A) \notin [0, \varepsilon)$ so $R_\delta^k(\varepsilon A) \neq 0$. Therefore, for a sufficiently small $\eta > 0$, every term $y \mapsto F(R_\delta^k(\varepsilon y))$ ($0 \le k < b_1$) is constant on $(A - \eta, A + \eta)$. Since $h_\varepsilon(y) = b_0$ on $(A - \eta, A)$ and $h_\varepsilon(y) = b_1 = b_0 + Y$ on $[A, A + \eta)$, the jump of $\mathcal{R}_\varepsilon F$ across $A$ is
$$(\mathcal{R}_\varepsilon F)(A^+) - (\mathcal{R}_\varepsilon F)(A^-) = \sum_{k=b_0}^{b_1 - 1} F(R_\delta^k(\varepsilon A)).$$
Using $\varepsilon\delta = Yk_0 + b_0\delta$ (from the proof of Theorem 2.2), we compute
$$\varepsilon A + b_0\delta = \varepsilon - \varepsilon\delta + b_0\delta = \varepsilon - Yk_0 \equiv \varepsilon \pmod 1,$$
so $R_\delta^{b_0}(\varepsilon A) = \varepsilon$. Hence for $0 \le j \le Y - 1$, since $\varepsilon = u - Y\delta \equiv -Y\delta \pmod 1$,
$$R_\delta^{b_0 + j}(\varepsilon A) = \{\varepsilon + j\delta\} = \{(j - Y)\delta\}.$$
Setting $m := Y - j$ and applying Lemma 1.2(2) and Lemma 3.1(4):
$$\sum_{k=b_0}^{b_1 - 1} F(R_\delta^k(\varepsilon A)) = \sum_{m=1}^{Y} F(\{-m\delta\}) = -S(qY) = 0.$$
Thus $\mathcal{R}_\varepsilon F$ is constant on $(A - \eta, A + \eta)$.

(2) Fix a jump point $x_i$. We first establish a bijection between pairs $(y, k)$ with $y \in [0, 1)$, $0 \le k < h_\varepsilon(y)$, $R_\delta^k(\varepsilon y) = x_i$, and elements $\gamma' \in O$ satisfying
$$y := \varepsilon^{-1} x_i + \gamma' \in [0, 1) \qquad \text{and} \qquad 0 \le \overline{\gamma'} < H(y). \tag{$\dagger$}$$
- Given $(y, k)$, put $Z := T^k(\varepsilon y, 0) \in V$. Then $u(Z) = x_i$ and $Z \in (\varepsilon y, 0) + \Gamma$, so $(\varepsilon y, 0) - Z = \Psi(\gamma)$ for a unique $\gamma \in O$, giving $\varepsilon y = x_i + \gamma$ and $v(Z) = -\bar{\gamma}$. By Theorem 2.2, $T^0(\varepsilon y, 0) = (\varepsilon y, 0)$ has $v = 0$ and $T^{h_\varepsilon(y)}(\varepsilon y, 0) = D_\varepsilon(T(y, 0))$ has $v = -H(y)/\varepsilon$. Strict monotonicity of $k \mapsto v(T^k(\varepsilon y, 0))$ gives
  $$0 \le k < h_\varepsilon(y) \iff -\frac{H(y)}{\varepsilon} < -\bar{\gamma} \le 0 \iff 0 \le \bar{\gamma} < \frac{H(y)}{\varepsilon}.$$
  Putting $\gamma' := \varepsilon^{-1}\gamma \in O$ (so $\overline{\gamma'} = \varepsilon\bar{\gamma}$ since $N(\varepsilon) = +1$) yields ($\dagger$).
- Conversely, given $\gamma' \in O$ satisfying ($\dagger$), put $\gamma := \varepsilon\gamma' \in O$ and $Z := (x_i, -\bar{\gamma}) \in V$. Then $(\varepsilon y, 0) - Z = \Psi(\gamma) \in \Gamma$, so $Z = T^k(\varepsilon y, 0)$ for a unique $k \in \mathbb{Z}$, and $0 \le \overline{\gamma'} < H(y)$ reverses the equivalences above to give $0 \le k < h_\varepsilon(y)$ and $R_\delta^k(\varepsilon y) = x_i$.

Now classify all $\gamma' \in O$ satisfying ($\dagger$). Set $P^* := (x_{\pi(i)}, \bar{x}_{\pi(i)}) \in \Omega$. By Lemma 3.2, $P^* = D_\varepsilon^{-1}(\Psi(x_i)) + \Psi(\gamma_i)$. For any $\gamma' \in O$ with $y = \varepsilon^{-1} x_i + \gamma' \in [0, 1)$, the point
$$Q := D_\varepsilon^{-1}(\Psi(x_i)) + \Psi(\gamma') = (y, \varepsilon\bar{x}_i + \overline{\gamma'})$$
lies in $(P^* + \Gamma) \cap V$, so $Q = T^m(P^*)$ for a unique $m \in \mathbb{Z}$. Condition ($\dagger$) is equivalent to
$$\varepsilon\bar{x}_i \le v(T^m P^*) < H(u(T^m P^*)) + \varepsilon\bar{x}_i. \tag{$\ddagger$}$$
We check ($\ddagger$) for all $m \in \mathbb{Z}$, using Lemmas 1.1(5) and 2.1(3) ($\varepsilon\bar{x}_i < 1 < \bar{x}_{\pi(i)} < H(x_{\pi(i)})$ and $\varepsilon\bar{x}_i > 0$):
- **$m = 0$:** $v(P^*) = \bar{x}_{\pi(i)}$ satisfies $\varepsilon\bar{x}_i < 1 < \bar{x}_{\pi(i)} < H(x_{\pi(i)}) < H(x_{\pi(i)}) + \varepsilon\bar{x}_i$. Thus $m = 0$ ($\gamma' = \gamma_i$, $y = x_{\pi(i)}$) **satisfies** ($\ddagger$). Moreover $\overline{\gamma_i} = \bar{x}_{\pi(i)} - \varepsilon\bar{x}_i > 0$, so $\gamma_i \neq 0$, whence $k_i \ge 1$.
- **$m \ge 1$:** $v(T^m P^*) \le v(TP^*) = \bar{x}_{\pi(i)} - H(x_{\pi(i)}) < 0 < \varepsilon\bar{x}_i$, so ($\ddagger$) **fails**.
- **$m \le -1$:** Since $T(T^m P^*) = T^{m+1} P^*$ and $m + 1 \le 0$,
  $$v(T^m P^*) = v(T^{m+1} P^*) + H(u(T^m P^*)) \ge v(P^*) + H(u(T^m P^*)) = \bar{x}_{\pi(i)} + H(u(T^m P^*)) > \varepsilon\bar{x}_i + H(u(T^m P^*)),$$
  so ($\ddagger$) **fails**.

Hence $m = 0$, i.e. $y = x_{\pi(i)}$, is the unique solution. $\blacksquare$

### Theorem 3.4 (Pointwise excursion-sum self-similarity) — PROVED

For every $\varepsilon \in O^\times_+ \cap (0, 1)$ and every $y \in [0, 1)$,
$$(\mathcal{R}_\varepsilon F)(y) = F(y).$$

*Proof.*
We show that $G(y) := (\mathcal{R}_\varepsilon F)(y) - F(y)$ is locally constant on $[0, 1)$:
- **At $y = 0$:** For $y$ in a small $[0, \eta)$, $h_\varepsilon(y) = b_0$ is constant. For $k = 0$, $R_\delta^0(\varepsilon y) = \varepsilon y \in [0, \min_i x_i)$ (for $\eta$ small), where $F$ is constant. For $1 \le k < b_0$, $R_\delta^k(0) = \{k\delta\} \in (O \cap (0, 1))$ avoids all $x_i$ (Lemma 1.1(2)), so $y \mapsto F(R_\delta^k(\varepsilon y))$ is constant on $[0, \eta)$. Thus $G$ is constant on $[0, \eta)$.
- **At $y = A$:** By Lemma 3.3(1) and $A \notin \{x_i\}$, $G$ is constant on a neighbourhood of $A$.
- **At $y \in (0, 1) \setminus (\{A\} \cup \{x_i\})$:** By Lemma 3.3(2), $R_\delta^k(\varepsilon y)$ avoids all $x_i$ for $0 \le k < h_\varepsilon(y)$ (and never equals $0$, since $0 \in [0, \varepsilon)$ and $R_\delta^k(\varepsilon y) \notin [0, \varepsilon)$ for $1 \le k < h_\varepsilon(y)$, while $\varepsilon y > 0$ at $k=0$). Hence $G$ is constant on a neighbourhood of $y$.
- **At $y = x_j$:** Near $x_j$, $h_\varepsilon$ is constant (as $x_j \neq A$). By Lemma 3.3(2) and the bijectivity of $\pi$ (Lemma 3.2) together with pairwise distinctness of $\{x_i\}$ (Lemma 1.1(2)), there is a unique index $i = \pi^{-1}(j)$ and a unique step $k_i \in \{1, \dots, h_\varepsilon(x_j) - 1\}$ such that $R_\delta^{k_i}(\varepsilon x_j) = x_i$; all other terms $k \neq k_i$ are locally constant near $x_j$. Near $x_j$, $R_\delta^{k_i}(\varepsilon y) = x_i + \varepsilon(y - x_j)$ increases across $x_i$ with slope $\varepsilon > 0$. Since $F$ is right-continuous at $x_i$ with jump $w_i = w_{\pi(i)} = w_j$, the $k_i$-th term is right-continuous at $x_j$ with jump $w_j$—matching $F$ at $x_j$. Hence $G$ is constant on a neighbourhood of $x_j$.

Since $[0, 1)$ is connected, $G(y) \equiv C$ for a single constant $C \in \mathbb{R}$. To evaluate $C$, integrate over $[0, 1)$:
$$\int_0^1 (\mathcal{R}_\varepsilon F)(y)\,dy = \int_0^A \sum_{k=0}^{b_0-1} F(R_\delta^k(\varepsilon y))\,dy + \int_A^1 \sum_{k=0}^{b_1-1} F(R_\delta^k(\varepsilon y))\,dy = \frac{1}{\varepsilon}\left( \sum_{k=0}^{b_0-1} \int_{R_\delta^k([0, \varepsilon A))} F + \sum_{k=0}^{b_1-1} \int_{R_\delta^k([\varepsilon A, \varepsilon))} F \right).$$
The intervals $\{R_\delta^k([0, \varepsilon A)) : 0 \le k < b_0\} \cup \{R_\delta^k([\varepsilon A, \varepsilon)) : 0 \le k < b_1\}$ are pairwise disjoint subsets of $[0, 1)$ (by first-return minimality and injectivity of $R_\delta$), and by Theorem 2.2 their total Lebesgue measure is $\varepsilon(b_0(1-\delta) + b_1\delta) = \varepsilon \cdot (1/\varepsilon) = 1$. Therefore they partition $[0, 1)$ up to a null set, giving
$$\int_0^1 (\mathcal{R}_\varepsilon F)(y)\,dy = \frac{1}{\varepsilon} \int_0^1 F(x)\,dx.$$
Finally, $\int_0^1 h_x(u)\,du = (1 - x) - (1 - x) = 0$ for every $x$, so $\int_0^1 F = 0$, hence $C = \int_0^1 G = 0$. Therefore $(\mathcal{R}_\varepsilon F)(y) = F(y)$ for all $y \in [0, 1)$. $\blacksquare$

---

## 4. Pure Periodicity from Level $n_0 = 0$ under Rauzy Induction & Unconditional Consequences

We now connect the induced-map identity at scale $\varepsilon_0$ to step-by-step Rauzy renormalisation and simple continued fractions.

Consider the 2-interval exchange representation of $R_\delta$ on $[0, 1)$ with intervals $I_0 = [0, L_0)$, $I_1 = [L_0, L_0 + L_1)$ of lengths $(L_0, L_1) = (1 - \delta, \delta)$. One step of **additive 2-IET Rauzy induction** induces on $[0, \max(L_0, L_1))$ (keeping the left endpoint $0$ fixed):
- **Type $A$ ($L_0 > L_1$):** $(L_0, L_1) \mapsto (L_0 - L_1, L_1) = M_A^{-1}(L_0, L_1)$, where $M_A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
- **Type $B$ ($L_1 > L_0$):** $(L_0, L_1) \mapsto (L_0, L_1 - L_0) = M_B^{-1}(L_0, L_1)$, where $M_B = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$.

### Theorem 4.1 (Pure periodicity from level $n_0 = 0$ and CF period relation) — PROVED

1. Let $M \in \mathrm{SL}(2, \mathbb{Z})$ be the matrix defined by
   $$M \begin{pmatrix} 1 - \delta \\ \delta \end{pmatrix} = \frac{1}{\varepsilon_0} \begin{pmatrix} 1 - \delta \\ \delta \end{pmatrix}$$
   (the transpose of the standard multiplication matrix of $\varepsilon_0^{-1} = \bar{\varepsilon}_0$ in the $\mathbb{Z}$-basis $\{1 - \delta, \delta\}$ of $O$). Then every entry of $M$ is a **strictly positive** integer, and $M$ admits a unique factorization $M = M_{s_1} M_{s_2} \cdots M_{s_L}$ ($s_t \in \{A, B\}$, $L \ge 2$, ending with $s_{L-1} s_L = BA$).
2. Starting from $(L_0^{(0)}, L_1^{(0)}) = (1 - \delta, \delta)$, additive 2-IET Rauzy induction executes the exact sequence $s_1, \dots, s_L$, producing at level $LP = L$ the subinterval $[0, \varepsilon_0)$ with $(L_0^{(L)}, L_1^{(L)}) = \varepsilon_0 (1 - \delta, \delta)$ and—after rescaling by $1/\varepsilon_0$—the exact level-0 state $(R_\delta, F)$ with **$n_0 = 0$**.
3. The simple continued fraction of $\delta$ is purely periodic from level $0$: $\delta = [0; \overline{a_1, \dots, a_s}]$ ($s \ge 1$ minimal). Moreover $N(u_O) = (-1)^s$, and:
   - if $s$ is even ($N(u_O) = +1$), $M = M_A^{a_1 - 1} M_B^{a_2} \cdots M_A^{a_{s-1}} M_B^{a_s} M_A$ and $LP = \sum_{j=1}^s a_j$;
   - if $s$ is odd ($N(u_O) = -1$), denoting the doubled block by $(c_1, \dots, c_{2s}) := (a_1, \dots, a_s, a_1, \dots, a_s)$, we have $M = M_A^{c_1 - 1} M_B^{c_2} \cdots M_A^{c_{2s-1}} M_B^{c_{2s}} M_A$ (which for $s = 1$ specializes cleanly to $M = M_A^{a_1 - 1} M_B^{a_1} M_A$) and $LP = 2\sum_{j=1}^s a_j$.

*Proof.*
(1) Solve $\begin{pmatrix} 1-\delta & \delta \\ 1-\bar{\delta} & \bar{\delta} \end{pmatrix} \begin{pmatrix} \alpha \\ \beta \end{pmatrix} = \begin{pmatrix} x \\ \bar{x} \end{pmatrix}$ (determinant $\bar{\delta} - \delta = -\sqrt{D} < 0$) to obtain $\alpha = \frac{\bar{x}\delta - x\bar{\delta}}{\delta - \bar{\delta}}$ and $\beta = \frac{(1-\bar{\delta})x - (1-\delta)\bar{x}}{\delta - \bar{\delta}}$. Setting $x = \bar{\varepsilon}_0(1-\delta)$ (row 1 of $M$) and $x = \bar{\varepsilon}_0 \delta$ (row 2 of $M$), and using $H_0 = -\bar{\delta} > 1$, $\delta \in (0,1)$, and $0 < \varepsilon_0 < \bar{\varepsilon}_0$:
$$\begin{aligned}
m_{11} &= \frac{\varepsilon_0(1 + H_0)\delta + \bar{\varepsilon}_0(1 - \delta)H_0}{\sqrt{D}} > 0, &
m_{12} &= \frac{(1 - \delta)(1 + H_0)(\bar{\varepsilon}_0 - \varepsilon_0)}{\sqrt{D}} > 0, \\
m_{21} &= \frac{H_0 \delta (\bar{\varepsilon}_0 - \varepsilon_0)}{\sqrt{D}} > 0, &
m_{22} &= \frac{(1 + H_0)\bar{\varepsilon}_0 \delta + (1 - \delta)\varepsilon_0 H_0}{\sqrt{D}} > 0.
\end{aligned}$$
Thus $M \in \mathrm{SL}(2, \mathbb{Z}_{>0})$.

We next recall why every $N = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}(2, \mathbb{Z}_{\ge 0})$ factors uniquely into $M_A, M_B$: if $N \neq I$, we cannot have $a < c$ and $b > d$ (since then $c \ge a+1, b \ge d+1 \implies bc - ad \ge a + d + 1 \ge 1$, contradicting $ad - bc = 1$), nor can we have $a > c$ and $b < d$ (since then $a \ge c+1, d \ge b+1 \implies ad - bc \ge b + c + 1$, forcing $b = c = 0$ and $N = I$). Hence either row 1 $\ge$ row 2 (uniquely peeling $M_A$ on the left) or row 2 $\ge$ row 1 (uniquely peeling $M_B$ on the left), strictly reducing the entry sum until $I$ is reached. This gives the unique factorization $M = M_{s_1} \cdots M_{s_L}$.

To see that $s_{L-1} s_L = BA$, consider the conjugate eigenvector $w_0 := \begin{pmatrix} 1 - \bar{\delta} \\ \bar{\delta} \end{pmatrix} = \begin{pmatrix} 1 + H_0 \\ -H_0 \end{pmatrix}$ of $M$ (with eigenvalue $\varepsilon_0$), and put $w_t := M_{s_t}^{-1} \cdots M_{s_1}^{-1} w_0$, so $w_L = M^{-1} w_0 = \varepsilon_0^{-1} w_0$. On the quadrant $\{x > 0, y < 0\}$, $M_A^{-1}(x, y)^T = (x - y, y)^T$ always satisfies $x' > |y'|$, whereas $M_B^{-1}(x, y)^T = (x, y - x)^T$ always satisfies $x' < |y'|$. Since $w_L = \varepsilon_0^{-1}(1 + H_0, -H_0)^T$ has $x_L > |y_L|$, we must have $s_L = A$. Then $w_{L-1} = M_A w_L = \varepsilon_0^{-1}(1, -H_0)^T$ satisfies $x_{L-1} = \varepsilon_0^{-1} < H_0 \varepsilon_0^{-1} = |y_{L-1}|$ (because $H_0 > 1$), forcing $s_{L-1} = B$.

(2) Set $M^{(t)} := M_{s_{t+1}} \cdots M_{s_L} \in \mathrm{SL}(2, \mathbb{Z}_{\ge 0})$ ($0 \le t \le L$, $M^{(L)} = I$) and $(L_0^{(t)}, L_1^{(t)})^T := \varepsilon_0 M^{(t)} (1-\delta, \delta)^T$. For $0 \le t < L$, if $s_{t+1} = A$, then row 1 of $M^{(t)}$ equals row 1 + row 2 of $M^{(t+1)}$, which strictly dominates row 2 of $M^{(t)}$ (as $M^{(t+1)}$ has no zero row); multiplying by $\varepsilon_0(1-\delta, \delta)^T > 0$ yields $L_0^{(t)} > L_1^{(t)}$, so the $(t+1)$-th Rauzy step is indeed Type $A$. Symmetrically, $s_{t+1} = B$ forces $L_1^{(t)} > L_0^{(t)}$, so the step is Type $B$. At $t = L$, the induced domain is $[0, L_0^{(L)} + L_1^{(L)}) = [0, \varepsilon_0)$. By transitivity of first-return maps and Birkhoff excursion sums along nested intervals $[0, \varepsilon_0) = [0, \ell^{(L)}) \subset \cdots \subset [0, \ell^{(0)}) = [0, 1)$, the induced map and step function at level $L$, rescaled by $1/\varepsilon_0$, equal $(R_\delta, \mathcal{R}_{\varepsilon_0} F) = (R_\delta, F)$ by Theorems 2.2 and 3.4.

(3) Since $1/\delta > 1$ and $-1 < 1/\bar{\delta} = -1/H_0 < 0$, $1/\delta$ is reduced; by Galois's theorem, $1/\delta = [\overline{a_1, \dots, a_s}]$ ($s \ge 1$ minimal), i.e. $\delta = [0; \overline{a_1, \dots, a_s}]$. Put $C := \prod_{j=1}^s \begin{pmatrix} a_j & 1 \\ 1 & 0 \end{pmatrix} \in \mathrm{GL}(2, \mathbb{Z})$, $\det C = (-1)^s$, and $C\binom{1}{\delta} = \lambda\binom{1}{\delta}$ with $\lambda > 1$. Since $C$ preserves $O = \mathbb{Z} + \mathbb{Z}\delta$, we have $\lambda \in O^\times$ with $N(\lambda) = (-1)^s$.

Let $P := \begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = M_A^{-1}$ (so $P\binom{1}{\delta} = \binom{1-\delta}{\delta}$) and $J := \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, noting $\begin{pmatrix} a & 1 \\ 1 & 0 \end{pmatrix} = M_A^a J$ and $JM_A^b J = M_B^b$. Setting $C_{\mathrm{even}} := C$ ($s$ even) or $C^2$ ($s$ odd), of even length $2m \in \{s, 2s\}$ with partial quotients $(c_1, \dots, c_{2m})$ (namely $(a_1, \dots, a_s)$ when $s = 2m$ is even, and $(a_1, \dots, a_s, a_1, \dots, a_s)$ when $s = m$ is odd):
$$M_{\mathrm{CF}} := P C_{\mathrm{even}} P^{-1} = M_A^{c_1 - 1} M_B^{c_2} \cdots M_A^{c_{2m-1}} M_B^{c_{2m}} M_A \in \mathrm{SL}(2, \mathbb{Z}_{>0}),$$
with eigenvalue $\lambda_{\mathrm{even}} \in \{\lambda, \lambda^2\} \subset O^\times_+ \cap (1, \infty)$. On the other hand, since $M$ ends in $BA$ (part (1)), we can write $M = M_A^{d_1 - 1} M_B^{d_2} \cdots M_A^{d_{2r-1}} M_B^{d_{2r}} M_A$ with $r \ge 1$ and all $d_j \ge 1$, so $M_A M M_A^{-1} = \prod_{j=1}^{2r} \begin{pmatrix} d_j & 1 \\ 1 & 0 \end{pmatrix}$ fixes $1/\delta$. By uniqueness of the simple continued fraction, $2r$ is a multiple of $2m$, so $M$ is a positive power of $M_{\mathrm{CF}}$. Conversely, $\lambda_{\mathrm{even}} \in O^\times_+ \cap (1, \infty)$ is a positive power of $\varepsilon_0^{-1}$, so $M_{\mathrm{CF}}$ is a positive power of $M$. Therefore $M = M_{\mathrm{CF}}$ and $\varepsilon_0^{-1} = \lambda_{\mathrm{even}}$, giving the stated formulas for $M$ and $LP$.

Finally, check $N(u_O) = (-1)^s$: if $s$ is odd, $N(\lambda) = -1$ immediately forces $N(u_O) = -1$ (and $u_O = \lambda$ since $\lambda^2 = \varepsilon_0^{-1} = u_O^2$). Conversely, suppose $N(u_O) = -1$ and let $B = \begin{pmatrix} b_{11} & b_{12} \\ b_{21} & b_{22} \end{pmatrix} \in \mathrm{GL}(2, \mathbb{Z})$ satisfy $B\binom{1}{\delta} = u_O\binom{1}{\delta}$ ($\det B = -1$). From $u_O > 1 > -\bar{u}_O > 0$ and $H_0 > 1$:
- $b_{12} = (u_O - \bar{u}_O)/\sqrt{D} > 0$, $b_{11} = (u_O H_0 + \bar{u}_O \delta)/\sqrt{D} > 0$, $b_{21} = H_0 \delta(u_O - \bar{u}_O)/\sqrt{D} > 0$, and $b_{11} b_{22} = b_{12} b_{21} - 1 \ge 0 \implies b_{22} \ge 0$.
- Conjugating the two rows gives $b_{11} - b_{12} H_0 = \bar{u}_O > -1 \implies b_{11} \ge b_{12}$ (as integers) and $b_{21} - b_{22} H_0 = (-\bar{u}_O) H_0 > 0 \implies b_{21} > b_{22}$.
- Since $b_{11}(1/\delta) + b_{12} = u_O(1/\delta) > u_O = b_{21}(1/\delta) + b_{22}$ and $\det B = -1$, we also have $b_{11} \ge b_{21}$ and $b_{12} \ge b_{22}$ ($b_{11} \le b_{21}$ and $b_{12} \le b_{22}$ contradicts the strict inequality; if $b_{11} < b_{21}$ and $b_{12} > b_{22}$, then $-\det B = b_{12}b_{21} - b_{11}b_{22} \ge b_{11} + b_{22} + 1 \ge 2$; if $b_{11} > b_{21}$ and $b_{12} < b_{22}$, then $\det B = b_{11}b_{22} - b_{12}b_{21} \ge b_{12} + b_{21} + 1 \ge 3$, contradicting $\det B = -1$).

Any $B \in \mathrm{GL}(2, \mathbb{Z}_{\ge 0})$ satisfying the invariant $b_{11} \ge b_{21} \ge 1$, $b_{12} \ge b_{22} \ge 0$, $b_{11} \ge b_{12} \ge 1$, $b_{21} \ge b_{22}$ factors into $\prod_{j=1}^k \begin{pmatrix} c_j & 1 \\ 1 & 0 \end{pmatrix}$ ($c_j \ge 1$) by induction on $b_{11} + b_{21}$: if $b_{22} = 0$, $b_{12}b_{21}=1$ gives $B = \begin{pmatrix} b_{11} & 1 \\ 1 & 0 \end{pmatrix}$; if $b_{21} = b_{22} \ge 1$, $\gcd(b_{21},b_{22})=1$ gives $b_{21}=b_{22}=1$ and $b_{11}=b_{12}+1$, so $B = \begin{pmatrix} b_{12} & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$; if $b_{21} > b_{22} \ge 1$, putting $q := \lfloor b_{11}/b_{21} \rfloor \ge 1$, $r_1 := b_{11} - qb_{21}$, $r_2 := b_{12} - qb_{22}$ yields $B = \begin{pmatrix} q & 1 \\ 1 & 0 \end{pmatrix} B'$ with $B' = \begin{pmatrix} b_{21} & b_{22} \\ r_1 & r_2 \end{pmatrix}$ satisfying the same invariant (as $r_1 \ge 1$ since $b_{21} \ge 2$ cannot divide $\pm 1$, $r_2 b_{21} = r_1 b_{22} \mp 1 \in [0, b_{21}b_{22}]$, and $r_2 b_{21} \le r_1(b_{21}-1)+1 \le r_1 b_{21}$). Since $\det B = -1$, $k$ is odd, so $1/\delta$ has an odd period $k$; hence its minimal period $s \mid k$ is odd. $\blacksquare$

> **Remark on why general Galois pairs can have $n_0 > 0$ (explaining `s6_find` in framework.md and coboundary.md).** Notice how cleanly our proof pinpoints the mechanism behind `s6_find` in [coboundary.md](coboundary.md): for a general Galois pair $(\alpha, \bar{\alpha})$ satisfying (A1), the *rotation* $R_\delta$ is still purely periodic from level $0$, and multiplication by $\varepsilon_0^{-1}$ still permutes the marked points. However, if **(A5)** fails for some jump $x_i$, then $m = 0$ fails ($\ddagger$) in Lemma 3.3(2), so $\mathcal{R}_{\varepsilon_0} F$ has shifted jump points; one must iterate induction $n_0 > 0$ times until the rescaled conjugates enter $(0, H(\cdot))$ before periodicity sets in. In the staircase family $\alpha = a > 1$, $\bar{\alpha} = 1/a$, the universal inequalities $1 < \bar{x}_i < H(x_i) \le H_1 \le 1/\varepsilon_0$ eliminate $n_0 > 0$ completely.

### Corollary 4.2 (Unconditional spectral symmetry for the entire staircase family) — PROVED

For **every** non-integer rational $r = p/q > 2$ with $p^2 - 4q^2$ non-square (using the scale $\varepsilon_0$ of Lemma 2.1):
1. Hypotheses **(A1)**, **(A2)**, and **(A3)** hold with $n_0 = 0$.
2. By Theorems 1, 2, and 3 of [coboundary.md](coboundary.md), the coboundary identity **(H)** holds, the substitution matrix $A(1)$ is primitive **(A4)**, the characteristic polynomial is symmetric:
   $$\det(xI - A(y)) = \det(xI - A(1/y)) \qquad (x \in \mathbb{C},\ y > 0),$$
   with trace formula $\mathrm{tr}(A(1)^n) = |N(1 - \varepsilon_0^n)| + 2 + k_n$ for all $n \ge 1$, and in particular $\rho(A(y)) = \rho(A(1/y))$ for all $y > 0$, the pressure $P(s) = \log\rho(A(e^s))$ is even and real-analytic on $\mathbb{R}$, $\lambda_- = -\lambda_+$, and $\mu = P'(0) = 0$. $\blacksquare$

> **Remark reconciling conventions and scope with [coboundary.md](coboundary.md).**
> 1. *Sign convention ($F$ vs $-F$):* Here $s(k) = \{ka\} + \{k\bar{a}\} - 1$ yields jump weights $w(\{j\bar{a}\}) = +1$ and $w(\{-ja\}) = -1$, whereas [coboundary.md](coboundary.md) (Lemma 1 Step 5) assigns $w(\{-ja\}) = +1$ and $w(\{j\bar{a}\}) = -1$, i.e. the negated step function $-F$ (which swaps $A(y)$ with $A(1/y)$). Because hypotheses `(A1)–(A3)` and all conclusions of Theorems 1–3 in [coboundary.md](coboundary.md) are invariant under $F \mapsto -F$, Corollary 4.2 holds verbatim under either convention.
> 2. *Notation ($D, K, O, D_\varepsilon$):* Here $D := p^2 - 4q^2$ is the (possibly non-squarefree) discriminant of the order $O := \mathbb{Z} + \mathbb{Z}\delta = \mathcal{O}_D$, while [coboundary.md](coboundary.md) writes $K = \mathbb{Q}(\sqrt{D_{\mathrm{sf}}})$ with a squarefree integer $D_{\mathrm{sf}} > 1$ (denoted $D$ in its Setting) and uses $D$ for the hyperbolic map $\mathrm{diag}(\varepsilon, 1/\varepsilon)$ (denoted $D_\varepsilon$ here). Writing $D = f^2 D_{\mathrm{sf}}$ ($f \ge 1$, $D_{\mathrm{sf}} > 1$ squarefree), we have $K = \mathbb{Q}(\sqrt{D}) = \mathbb{Q}(\sqrt{D_{\mathrm{sf}}})$, and since [coboundary.md](coboundary.md) defines $\mathcal{O} := \mathbb{Z} + \mathbb{Z}\delta$ directly without requiring $\mathcal{O} = \mathcal{O}_K$, non-maximal orders $O = \mathcal{O}_D$ ($f > 1$) satisfy all hypotheses and proofs of [coboundary.md](coboundary.md) verbatim.
> 3. *Scope boundary to $c_- = -c_+$:* Corollary 4.2 proves $\lambda_- = -\lambda_+$ for the first-return substitution matrix $A(y)$ (identified with $LP$ steps of additive 2-IET Rauzy induction in Theorem 4.1). Relating $\lambda_\pm$ to the asymptotic running maximum/minimum growth rates $c_\pm$ of $S(n)$ via $c_\pm = \lambda_\pm / \log(1/\varepsilon_0)$ lies upstream of this manuscript and [coboundary.md](coboundary.md) (see §6); once supplied, $c_- = -c_+$ follows immediately.

---

## 5. Explicit Sanity Checks

Below we check the four requested cases ($r = 7/2, 11/5, 13/5, 9/4$) plus a non-maximal-order case ($r = 17/5$, conductor $f = 3$), comparing every quantity against [framework.md](framework.md) (§6).

### Summary table

| $r = p/q$ | $D$ | $N_0$ | $m_0, k_0$ | $N(u_O)$ | $(X_0, Y_0)$ | $\varepsilon_0$ | $b_0, b_1$ | $c \bmod q$ | $\mathrm{CF}(\delta)$ | $LP$ | Rauzy word $M$ | $\mathrm{tr}\,A(1)$ |
|---|---|---|---|---:|---|---:|---|---|---|---:|---|---:|
| $7/2$ | $33$ | $6$ | $-5, -2$ | $+1$ | $(46, 8)$ | $0.021749$ | $43, 51$ | $1$ | $[0;\overline{2,1,2,5}]$ | $10$ | $ABA^2B^5A$ | $48$ |
| $11/5$ | $21$ | $7$ | $-3, -3$ | $+1$ | $(5, 1)$ | $0.208712$ | $4, 5$ | $3$ | $[0;\overline{1,3}]$ | $4$ | $B^3 A$ | $5$ |
| $13/5$ | $69$ | $10$ | $-7, -5$ | $+1$ | $(25, 3)$ | $0.040064$ | $23, 26$ | $2$ | $[0;\overline{1,1,1,7}]$ | $10$ | $BAB^7 A$ | $25$ |
| $9/4$ | $17$ | $6$ | $-3, -2$ | $-1$ | $(66, 16)$ | $0.015155$ | $57, 73$ | $1$ | $[0;\overline{1,1,3}]$ | $10$ | $BA^3BAB^3A$ | $72$ |
| $17/5$ | $189 = 9\cdot 21$ | $15$ | $-13, -5$ | $+1$ | $(110, 8)$ | $0.009092$ | $107, 115$ | $3$ | $[0;\overline{2,1,2,13}]$ | $18$ | $ABA^2B^{13}A$ | $110$ |

*(Every entry across all five rows has been independently verified in exact $\mathbb{Q}(\sqrt{D})$ arithmetic; every entry in the four main cases matches [framework.md](framework.md) lines 279 and 296–299 identically.)*

### Example 1: $r = 7/2$ ($N(u_O) = +1$, $q = 2$, $\pi = \mathrm{id}$)
- $D = 49 - 16 = 33$, $a = (7+\sqrt{33})/4 \approx 3.186141$, $\bar{a} = 1/a \approx 0.313859$, $qa = (7+\sqrt{33})/2 \approx 6.372281$, $N_0 = 6$.
- $\delta = (-5+\sqrt{33})/2 \approx 0.372281$, $m_0 = -5$, $k_0 = -2$, $H_0 = (5+\sqrt{33})/2 \approx 5.372281$, $H_1 \approx 6.372281$.
- Fundamental unit of $O = \mathcal{O}_{33}$: $u_O = 23 + 4\sqrt{33} = (46 + 8\sqrt{33})/2$ ($23^2 - 16\cdot 33 = 529 - 528 = +1$, so $N(u_O) = +1$). Thus $\varepsilon_0 = 23 - 4\sqrt{33} = 3 - 8\delta = 51 - 8(qa) \approx 0.021749$ (matches report 1's $0.02175$).
- Return times: $b_0 = u - Ym_0 = 3 - 8(-5) = 43$, $b_1 = b_0 + Y = 51$. Check $43(1-\delta) + 51\delta = 43 + 8\delta = 23 + 4\sqrt{33} = 1/\varepsilon_0$.
- Matrix $M$: $M = \begin{pmatrix} 27 & 32 \\ 16 & 19 \end{pmatrix}$ ($\det = 513 - 512 = 1$, $\mathrm{tr} = 46 = X_0$, column sums $43, 51$), factoring uniquely as $M = M_A M_B M_A^2 M_B^5 M_A$ ($LP = 10$), matching $\delta = [0;\overline{2,1,2,5}]$.
- Jumps ($q-1 = 1$): $x_1^+ = 1/a \approx 0.313859$ ($\overline{x_1^+} = a \approx 3.186 < H_0$), $x_1^- = 4 - a \approx 0.813859$ ($\overline{x_1^-} = 4 - 1/a \approx 3.686 < H_1$). Since $c = 51 \equiv 1 \pmod 2$, $\pi = \mathrm{id}$ fixes both marked points (explaining $k_1 = k_2 = 2$ and $\mathrm{tr}\,A(1) = |2 - 46| + 2 + 2 = 48$, $\mathrm{tr}\,A(1)^2 = |2 - 2114| + 2 + 2 = 2116$).
- Palindromic anti-symmetry at $qY = 16$: the sequence $s(1), \dots, s(16)$ is
  $$-\tfrac{1}{2},\ 0,\ +\tfrac{1}{2},\ 0,\ +\tfrac{1}{2},\ 0,\ -\tfrac{1}{2},\ 0,\ +\tfrac{1}{2},\ 0,\ -\tfrac{1}{2},\ 0,\ -\tfrac{1}{2},\ 0,\ +\tfrac{1}{2},\ 0,$$
  visibly satisfying $s(k) + s(16 - k) = 0$ for all $1 \le k \le 15$ and $S(16) = 0$.
- Height separation: $\varepsilon_0 \overline{x_1^+} \approx 0.0693 < \varepsilon_0 \overline{x_1^-} \approx 0.0802 < 1 < 3.186$.

### Example 2: $r = 11/5$ (the tight boundary case $Y = 1$, $H_1 = 1/\varepsilon_0$, computed in full)
- $D = 121 - 100 = 21$, $a = (11+\sqrt{21})/10 \approx 1.558258$, $\bar{a} \approx 0.641742$, $qa = (11+\sqrt{21})/2 \approx 7.791288$, $N_0 = 7$.
- $\delta = (-3+\sqrt{21})/2 \approx 0.791288$, $A = 1 - \delta = (5 - \sqrt{21})/2 \approx 0.208712$, $m_0 = -3$, $k_0 = -3$, $H_0 \approx 3.791288$, $H_1 = (5+\sqrt{21})/2 \approx 4.791288$.
- Fundamental unit of $O = \mathcal{O}_{21}$: $u_O = (5 + \sqrt{21})/2$ ($N(u_O) = (25-21)/4 = +1$). Thus $X_0 = 5$, $Y_0 = 1$, and
  $$\varepsilon_0 = \frac{5 - \sqrt{21}}{2} = 1 - \delta = A = 8 - qa \approx 0.208712, \qquad \frac{1}{\varepsilon_0} = \frac{5 + \sqrt{21}}{2} = H_1 \text{ (exact equality!)}.$$
- Return times: $b_0 = 1 - (-3) = 4$, $b_1 = 5$. Matrix $M = \begin{pmatrix} 1 & 1 \\ 3 & 4 \end{pmatrix} = M_B^3 M_A$ ($LP = 4$), matching $\delta = [0;\overline{1,3}]$.
- Palindromic anti-symmetry at $qY = 5$: $s(1..5) = (+\tfrac{1}{5}, -\tfrac{3}{5}, +\tfrac{3}{5}, -\tfrac{1}{5}, 0)$, so $s(1)+s(4) = s(2)+s(3) = 0$ and $S(5) = 0$.
- Permutation $\pi$: $c = 8 \equiv 3 \pmod 5$ and $c - Yp = -3 \equiv 2 \pmod 5$, so $\pi$ is a $4$-cycle $(1 \to 3 \to 4 \to 2 \to 1)$ on Type $-$ and its inverse $(1 \to 2 \to 4 \to 3 \to 1)$ on Type $+$. Thus $k_1 = k_2 = 0$, matching $\mathrm{tr}\,A(1) = |2 - 5| + 2 + 0 = 5$ and $\mathrm{tr}\,A(1)^2 = |2 - 23| + 2 + 0 = 23$.
- Complete verification of $\mathcal{R}_{\varepsilon_0} F = F$ on all $10$ level-0 cells (ordered endpoints $0 < A < x_2^+ < x_3^- < x_1^- < x_4^+ < x_1^+ < x_4^- < x_2^- < x_3^+ < 1$; note $F(0) = \sum_{j=1}^4 (\{j\bar{a}\} + \{ja\} - 1) = S(4) = 0$):

| Cell | Endpoints | $F$ | $h$ | Itinerary of $\varepsilon_0 I_c$ | $F$-values along excursion | $\mathcal{R}_{\varepsilon_0} F$ | Jump crossed at left endpoint |
|---|---|---:|---:|---|---|---:|---|
| $I_0$ | $[0, A)$ | $0$ | $4$ | $0, 7, 5, 3$ | $0, 0, 0, 0$ | $0$ | — |
| $I_1$ | $[A, x_2^+)$ | $0$ | $5$ | $0, 7, 5, 3, 1$ | $0, 0, 0, 0, 0$ | $0$ | $y=A$: appends $I_1$ ($F=-S(5)=0$) |
| $I_2$ | $[x_2^+, x_3^-)$ | $+1$ | $5$ | $0, 7, 6, 3, 1$ | $0, 0, 1, 0, 0$ | $+1$ | $k=2$: $x_1^+ \mapsto x_2^+$ ($+1$) |
| $I_3$ | $[x_3^-, x_1^-)$ | $0$ | $5$ | $0, 7, 6, 4, 1$ | $0, 0, 1, -1, 0$ | $0$ | $k=3$: $x_1^- \mapsto x_3^-$ ($-1$) |
| $I_4$ | $[x_1^-, x_4^+)$ | $-1$ | $5$ | $0, 8, 6, 4, 1$ | $0, -1, 1, -1, 0$ | $-1$ | $k=1$: $x_2^- \mapsto x_1^-$ ($-1$) |
| $I_5$ | $[x_4^+, x_1^+)$ | $0$ | $5$ | $0, 8, 6, 4, 2$ | $0, -1, 1, -1, 1$ | $0$ | $k=4$: $x_2^+ \mapsto x_4^+$ ($+1$) |
| $I_6$ | $[x_1^+, x_4^-)$ | $+1$ | $5$ | $0, 9, 6, 4, 2$ | $0, 0, 1, -1, 1$ | $+1$ | $k=1$: $x_3^+ \mapsto x_1^+$ ($+1$) |
| $I_7$ | $[x_4^-, x_2^-)$ | $0$ | $5$ | $0, 9, 6, 4, 3$ | $0, 0, 1, -1, 0$ | $0$ | $k=4$: $x_3^- \mapsto x_4^-$ ($-1$) |
| $I_8$ | $[x_2^-, x_3^+)$ | $-1$ | $5$ | $0, 9, 7, 4, 3$ | $0, 0, 0, -1, 0$ | $-1$ | $k=2$: $x_4^- \mapsto x_2^-$ ($-1$) |
| $I_9$ | $[x_3^+, 1)$ | $0$ | $5$ | $0, 9, 7, 5, 3$ | $0, 0, 0, 0, 0$ | $0$ | $k=3$: $x_4^+ \mapsto x_3^+$ ($+1$) |

Every cell agrees identically, $k = 0$ stays strictly inside $I_0 = [0, \varepsilon_0)$ (confirming $x_i > \varepsilon_0$), and the tightest height bound is $\varepsilon_0 \overline{x_4^-} \approx 0.9252 < 1 < 1.3583 \approx \overline{x_1^-}$.

### Example 3: $r = 13/5$ ($N(u_O) = +1$, $q = 5$, $\pi$ a $4$-cycle)
- $D = 169 - 100 = 69$, $a = (13+\sqrt{69})/10 \approx 2.130662$, $qa = (13+\sqrt{69})/2 \approx 10.653312$, $N_0 = 10$.
- $\delta = (-7+\sqrt{69})/2 \approx 0.653312$, $m_0 = -7$, $k_0 = -5$, $H_0 \approx 7.653312$, $H_1 \approx 8.653312$.
- Fundamental unit of $O = \mathcal{O}_{69}$: $u_O = (25 + 3\sqrt{69})/2$ ($25^2 - 9\cdot 69 = 625 - 621 = +4$, $N(u_O) = +1$). Thus $\varepsilon_0 = (25 - 3\sqrt{69})/2 = 2 - 3\delta = 32 - 3(qa) \approx 0.040064$ (matches report 1's $0.04006$).
- Return times: $b_0 = 2 - 3(-7) = 23$, $b_1 = 26$; $M = \begin{pmatrix} 8 & 9 \\ 15 & 17 \end{pmatrix} = M_B M_A M_B^7 M_A$ ($LP = 10$), matching $\delta = [0;\overline{1,1,1,7}]$.
- Permutation $\pi$: $c = 32 \equiv 2 \pmod 5$, $c - Yp = -7 \equiv 3 \pmod 5$: $4$-cycles $(1 \to 2 \to 4 \to 3 \to 1)$ on Type $-$ and $(1 \to 3 \to 4 \to 2 \to 1)$ on Type $+$. Thus $k_1 = k_2 = 0$, matching $\mathrm{tr}\,A(1) = |2 - 25| + 2 = 25$ and $\mathrm{tr}\,A(1)^2 = |2 - 623| + 2 = 623$.
- Height separation: $\max_i \varepsilon_0 \bar{x}_i = \varepsilon_0 \overline{x_4^+} \approx 0.3014 < 1 < 2.1307 \approx \overline{x_1^+}$.

### Example 4: $r = 9/4$ ($N(u_O) = -1$, requiring $\varepsilon_0 = u_O^{-2}$)
- $D = 81 - 64 = 17$, $a = (9+\sqrt{17})/8 \approx 1.640388$, $qa = (9+\sqrt{17})/2 \approx 6.561553$, $N_0 = 6$.
- $\delta = (-3+\sqrt{17})/2 \approx 0.561553$, $m_0 = -3$, $k_0 = -2$, $H_0 \approx 3.561553$, $H_1 \approx 4.561553$.
- Simple continued fraction: $\delta = [0;\overline{1,1,3}]$, odd period $s = 3$.
- Fundamental unit of $O = \mathcal{O}_{17}$: $u_O = 4 + \sqrt{17}$ ($4^2 - 17 = -1$, $N(u_O) = -1$). At the single-period scale $u_O^{-1} = \sqrt{17} - 4 \approx 0.123106$, Theorem 2.2 shows the induced map of $R_\delta$ is conjugate to $R_{1-\delta} \neq R_\delta$.
- Taking two periods gives $\varepsilon_0 = u_O^{-2} = 33 - 8\sqrt{17} = (66 - 16\sqrt{17})/2 = 9 - 16\delta = 105 - 16(qa) \approx 0.015155$ (matches report 1's $0.01515$).
- Return times: $b_0 = 9 - 16(-3) = 57$, $b_1 = 57 + 16 = 73$; $M = \begin{pmatrix} 25 & 32 \\ 32 & 41 \end{pmatrix} = M_B M_A^3 M_B M_A M_B^3 M_A$ ($LP = 2(1+1+3) = 10$).
- Permutation $\pi$: $c = 105 \equiv 1 \pmod 4$, so $\pi = \mathrm{id}$ fixes all $6$ marked points ($k_1 = k_2 = 6$), matching $\mathrm{tr}\,A(1) = |2 - 66| + 2 + 6 = 72$ and $\mathrm{tr}\,A(1)^2 = |2 - 4354| + 2 + 6 = 4360$.
- Height separation: $\max_i \varepsilon_0 \bar{x}_i = \varepsilon_0 \overline{x_3^+} \approx 0.0594 < 1 < 1.3904 \approx \overline{x_1^-}$.

### Example 5 (Non-maximal order check): $r = 17/5$ ($D = 189 = 3^2 \cdot 21$, conductor $f = 3$)
- $D = 17^2 - 4 \cdot 5^2 = 189 = 3^2 \cdot 21$, $a = (17 + \sqrt{189})/10 \approx 3.074773$, $\bar{a} = (17 - \sqrt{189})/10 \approx 0.325227$, $qa = (17 + \sqrt{189})/2 \approx 15.373864$, $N_0 = 15$.
- $\delta = (-13 + \sqrt{189})/2 \approx 0.373864$, $A = 1 - \delta = (15 - \sqrt{189})/2 \approx 0.626136$, $m_0 = 17 - 30 = -13$, and $k_0 = 5^2 - 17 \cdot 15 + 15^2 = 25 - 255 + 225 = -5$ (check: $m_0^2 - 4k_0 = 169 + 20 = 189 = D$). Thus $H_0 = -\bar{\delta} = (13 + \sqrt{189})/2 \approx 13.373864$ and $H_1 = (15 + \sqrt{189})/2 \approx 14.373864$.
- Exact simple continued fraction of $1/\delta = -\bar{\delta}/5 = (13 + \sqrt{189})/10 \approx 2.674773$:
  - $a_1 = 2$, remainder $(\sqrt{189} - 7)/10$, reciprocal $10/(\sqrt{189} - 7) = (7 + \sqrt{189})/14 \approx 1.481981$;
  - $a_2 = 1$, remainder $(\sqrt{189} - 7)/14$, reciprocal $14/(\sqrt{189} - 7) = (7 + \sqrt{189})/10 \approx 2.074773$;
  - $a_3 = 2$, remainder $(\sqrt{189} - 13)/10$, reciprocal $10/(\sqrt{189} - 13) = (13 + \sqrt{189})/2 \approx 13.373864$;
  - $a_4 = 13$, remainder $(\sqrt{189} - 13)/2 = \delta$, whose reciprocal returns to $1/\delta$.
  Hence $\delta = [0; \overline{2, 1, 2, 13}]$ (even period $s = 4$) and $LP = 2 + 1 + 2 + 13 = 18$.
- Non-maximal order $O = \mathcal{O}_{189} = \mathbb{Z}[\frac{1 + 3\sqrt{21}}{2}] \subsetneq \mathcal{O}_K$ ($K = \mathbb{Q}(\sqrt{21})$): the maximal-order fundamental unit $u_K = (5 + \sqrt{21})/2$ ($N(u_K) = +1$) and its square $u_K^2 = (23 + 5\sqrt{21})/2$ do **not** lie in $O$ (their $\sqrt{21}$-coefficients in $(X + Y\sqrt{21})/2$ are not divisible by $f = 3$). The period matrix
  $$C = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 13 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 107 & 8 \\ 40 & 3 \end{pmatrix}$$
  has eigenvalue $u_O = 107 + 8\delta = 55 + 4\sqrt{189} = 55 + 12\sqrt{21} = u_K^3 = (110 + 8\sqrt{189})/2$ ($N(u_O) = 55^2 - 16\cdot 189 = +1$), the fundamental unit of $O$. Thus $(X_0, Y_0) = (110, 8)$ and $\varepsilon_0 = u_O^{-1} = 55 - 4\sqrt{189} = 3 - 8\delta = 123 - 8(qa) \approx 0.009092$.
- Return times and matrix $M$: $b_0 = u - Y_0 m_0 = 3 - 8(-13) = 107$, $b_1 = b_0 + Y_0 = 115$, and
  $$M = P C P^{-1} = \begin{pmatrix} 67 & 72 \\ 40 & 43 \end{pmatrix} = M_A M_B M_A^2 M_B^{13} M_A \qquad (\det M = 2881 - 2880 = 1,\ \mathrm{tr}\,M = 110 = X_0,\ \text{column sums } 107, 115,\ LP = 18).$$
- Permutation $\pi$, traces, and spectral quantities: $c = 123 \equiv 3 \pmod 5$ and $c - Y_0 p = -13 \equiv 2 \pmod 5$, so $\pi$ is a $4$-cycle $(1 \to 3 \to 4 \to 2 \to 1)$ on Type $-$ and $(1 \to 2 \to 4 \to 3 \to 1)$ on Type $+$. Thus $k_1 = k_2 = 0$, matching $\mathrm{tr}\,A(1) = |2 - 110| + 2 + 0 = 110$ and $\mathrm{tr}\,A(1)^2 = |2 - 12098| + 2 + 0 = 12098$. Exact computation of $A(y)$ on the $10$ level-0 cells confirms Perron root $\rho(A(1)) = 1/\varepsilon_0$ and extremal cycle means $\lambda_+ = 2$, $\lambda_- = -2$.
- Exact cell-level verification: the $2q = 10$ level-0 cells are ordered $0 < x_4^+ < x_1^+ < A < x_2^+ < x_4^- < x_3^- < x_2^- < x_1^- < x_3^+ < 1$ with $F$-values $(-1, 0, +1, +1, +2, +1, 0, -1, -2, -1)$. By Theorem 2.2, $u_K^{-1} \notin O$ cannot conjugate the induced rotation of $R_\delta$ to $R_\delta$ (directly, the first return of $0$ to $[0, u_K^{-1})$ occurs at $k = 3$ with $R_\delta^3(0)/u_K^{-1} \approx 0.582576 \notin \{\delta, 1 - \delta\}$), whereas $\varepsilon_0 = u_O^{-1}$ satisfies Theorems 2.2 and 3.4 identically—confirmed by exact $\mathbb{Q}(\sqrt{189})$ arithmetic at the left endpoint and midpoint of all $10$ level-0 cells, with exact jump hits $R_\delta^{k_i}(\varepsilon_0 x_{\pi(i)}) = x_i$ at $(x_{\pi(i)}, k_i, x_i) = (x_4^+, 90, x_2^+)$, $(x_1^+, 24, x_3^+)$, $(x_2^+, 49, x_1^+)$, $(x_4^-, 93, x_3^-)$, $(x_3^-, 72, x_1^-)$, $(x_2^-, 50, x_4^-)$, $(x_1^-, 29, x_2^-)$, $(x_3^+, 73, x_4^+)$, palindromic anti-symmetry $s(k) + s(40 - k) = 0$ for $1 \le k \le 39$ with $S(40) = 0$, and height separation $\max_i \varepsilon_0 \bar{x}_i = \varepsilon_0 \overline{x_4^-} \approx 0.1064 < 1 < 3.0748 \approx \overline{x_1^+}$.

---

## 6. Proof Audit and Scope Notes

| Result | Label | Notes / Edge Cases |
|---|---|---|
| Lemma 1.1 (Order $O = \mathcal{O}_D$, distinctness, (A1), (A2), $1 < \bar{x}_i < H(x_i)$) | **PROVED** | Explicitly excludes square $D$ ($r = s/t + t/s$, $a \in \mathbb{Q}$, $\delta = 0$). |
| Lemma 1.2 (Sawtooth reduction & backward sum) | **PROVED** | Exact for all non-integer $r = p/q > 2$ with $D = p^2-4q^2$ non-square; uses Lemma 1.1(2). |
| Lemma 2.1 ($O^\times_+ = \langle \varepsilon_0 \rangle$ and $H_1 \le 1/\varepsilon$) | **PROVED** | Works for both maximal ($f=1$) and non-maximal ($f>1$) orders $\mathcal{O}_D$; $H_1 = 1/\varepsilon$ iff $Y = 1$. |
| Theorem 2.2 (IFF characterisation of induced-rotation scales $\varepsilon$) | **PROVED** | Proves $\varepsilon_0 = u_O^{-2}$ is necessary and sufficient when $N(u_O) = -1$. |
| Lemma 3.1 (No-small-approximation, $x_i > \varepsilon$, $s(k)+s(qY-k)=0$, $S(qY)=0$) | **PROVED** | Holds for every $\varepsilon \in O^\times_+ \cap (0, 1)$, not only $\varepsilon_0$. |
| Lemma 3.2 (Weight-preserving permutation $\pi$ of marked points) | **PROVED** | Uses only $c(c - Yp) \equiv 1 \pmod q$. |
| Lemma 3.3 (Exact jump bijection of $\mathcal{R}_\varepsilon F$) | **PROVED** | Uses $S(qY)=0$ at $y=A$ and $\varepsilon\bar{x}_i < 1 < \bar{x}_{\pi(i)} < H(x_{\pi(i)})$ elsewhere. |
| Theorem 3.4 (Pointwise identity $\mathcal{R}_\varepsilon F = F$ on $[0, 1)$) | **PROVED** | Pointwise everywhere (including $0, A, x_j$), not merely a.e. |
| Theorem 4.1 (Purely periodic additive 2-IET Rauzy induction with $n_0 = 0$, CF period) | **PROVED** | Proves $M \in \mathrm{SL}(2, \mathbb{Z}_{>0})$, $LP = \sum a_j$ or $2\sum a_j$ (including $s = 1$), and $N(u_O) = (-1)^s$. |
| Corollary 4.2 (Unconditional completion of coboundary.md Theorems 1–3) | **PROVED** | Relies on Theorems 1–3 of [coboundary.md](coboundary.md) (see convention remark after Corollary 4.2). |

**Internal gaps:** None in the mathematical proof of **(A3)** (neither in the induced-map formulation nor in additive 2-IET Rauzy induction) or in Corollary 4.2.

**External scope boundaries (marked explicitly as GAPs outside this manuscript and [coboundary.md](coboundary.md)):**
1. **GAP — Upstream identification of $c_\pm$ with $\lambda_\pm$:** Corollary 4.2 establishes $\lambda_- = -\lambda_+$ for the first-return substitution matrix $A(y)$ (identified with $LP$ steps of additive 2-IET Rauzy induction in Theorem 4.1). Neither this manuscript, [coboundary.md](coboundary.md), nor [framework.md](framework.md) contains the separate upstream proof that the asymptotic running maximum/minimum growth rates $c_\pm$ of $S(n)$ equal $\lambda_\pm / \log(1/\varepsilon_0)$; once that Ostrowski-numeration / max-cycle-mean identification is supplied, $c_- = -c_+$ follows immediately.
2. **GAP — Code-level equivalence with `renorm.py`:** The external script `renorm.py` (`GEN2`) referenced in [framework.md](framework.md) is not present in the inputs given to the author; Theorem 4.1 establishes $n_0 = 0$ directly for additive 2-IET Rauzy induction, and equivalence with `renorm.py` relies on the "Equivalently" characterization stated in [framework.md](framework.md).
