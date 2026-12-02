# Referee Report: Review of `writeup-under-review.md`

Files reviewed: [writeup-under-review.md](writeup-under-review.md), [check_cls.py.txt](check_cls.py.txt), and [2409.11336.txt](refs/2409.11336.txt).

---

## 1. Summary Table

| Item | Verdict | One-line reason |
|---|---|---|
| 1. Proposition 1 | **CORRECT** | Every step holds under the Setting hypotheses (implicitly using $0 \notin S$ and $S \neq \emptyset$ in Step 2). |
| 2. Proposition 2 | **GAP** | Step 1/2 uses the paper's $H(e^{ik})$ convention while Step 5 uses $[x^\eta]\varphi_z(x)$ (which needs $[x^{-\eta}]$ or $x=e^{-ik}$); Step 2 also omits Hermiticity and boundary symmetry. |
| 3. The $L=3$ example | **CORRECT** | Satisfies Eq. (11) at all 7 candidate sites; only the label "smallest example" needs qualification ($V \neq 0$, direction $(1,1)$, $L \ge 3$). |
| 4. Proposition 3 | **GAP** | Step 2 fails if $m = 0$ (not excluded by Setting or Prop. 3) and implicitly relies on $S = -S$; for $m \ge 1$ the proof is valid. |
| 5. Interpretation | **GAP** | Leading with "the conjecture is false" is uncharitable to the authors' clear $L\to\infty$ intent, and the write-up omits App. A's $z\in\mathbb{Z}$ discussion and whether an $\ell^2$ flat band even exists on $\mathbb{Z}^2$. |
| 6. The script `check_cls.py.txt` | **GAP** | Real-space $H\psi=0$ check is sound and independent, but `no_interior_state` is weaker than Prop. 3, passes vacuously for $(3,1)$ at $L=3,5$, and the standalone $L=3$ check does not affect `ok`. |
| 7. Scope | **GAP** | Excluding infinite-range hopping is essential (Prop. 1 fails for exponentially decaying hoppings), but $d \ge 3$ in Props. 2–3, finite periodic $\eta$-cylinders, and $\ell^2(\mathbb{Z}^d)$ flat-band existence should also be delimited. |
| 8. Novelty and status | **CANNOT CHECK** | Cannot verify post-2025 literature or inspect Ref. [28]; Prop. 2 is confirmed as 1D Read (2017) [Ref. 36], while Props. 1 and 3 are elementary folklore-level arguments. |

---

## 2. Detailed Item-by-Item Review

### Item 1 — Proposition 1 (Full lattice: no CLS) — **CORRECT**

Every step in [writeup-under-review.md](writeup-under-review.md#L32-L45) is valid:
- **Choice of $\theta$ (Step 2):** Identifying $\Lambda \cong \mathbb{Z}^d \subset \mathbb{R}^d$ ($d \ge 1$ since $S \neq \emptyset$ and $0 \notin S$), injectivity of a linear functional $\theta : \mathbb{R}^d \to \mathbb{R}$ on the finite sets $\operatorname{supp}\psi$ and $S$ only requires avoiding finitely many proper hyperplanes $(a-b)^\perp$ ($a \neq b$). Such a $\theta$ exists. (Injectivity on $\operatorname{supp}\psi$ is actually only needed for uniqueness of $s_0$; any maximizer $s_0$ works.)
- **$\min_S \theta < 0$ (Step 2):** Using $0 \notin S$ and $S = -S$ from the Setting ([writeup-under-review.md](writeup-under-review.md#L26)), any $l \in S$ satisfies $l \neq -l$ and $-l \in S$, so injectivity on $S$ gives $\theta(l) \neq \theta(-l) = -\theta(l)$, hence $\theta(l) \neq 0$. Since $S \neq \emptyset$ and $S = -S$, one of $\theta(l), \theta(-l)$ is strictly negative, so $\min_S \theta < 0$. *(Minor expositional polish: cite $0 \notin S$ and $S \neq \emptyset$ explicitly alongside $S = -S$.)*
- **Steps 3–5:** With $s_0 = \arg\max_{\operatorname{supp}\psi}\theta$, $l_0 = \arg\min_S \theta$, and $n^* = s_0 - l_0$, we have $\theta(n^*) = \theta(s_0) - \theta(l_0) > \theta(s_0)$, so $n^* \notin \operatorname{supp}\psi$ and $((V-E)\psi)(n^*) = 0$. Any $l \in S$ with $n^* + l \in \operatorname{supp}\psi$ satisfies $\theta(s_0) - \theta(l_0) + \theta(l) = \theta(n^* + l) \le \theta(s_0) \implies \theta(l) \le \theta(l_0)$, forcing $l = l_0$ by injectivity on $S$ and $n^* + l = s_0$. Hence $0 = ((H-E)\psi)(n^*) = -t(l_0)\psi(s_0) \neq 0$, a contradiction. (This holds for arbitrary complex $V : \Lambda \to \mathbb{C}$ and $E \in \mathbb{C}$ as well.)

---

### Item 2 — Proposition 2 (Odd-width strip: $E=0$ CLS exists) — **GAP**

The theorem statement is true, and the Laurent-polynomial and clearing-denominators strategy is sound:
- **Laurent entries (Step 1):** Because $(z, \eta) \in \mathbb{Z}^2$ and $S$ is finite, each entry of $H(x)$ is a finite linear combination of powers $x^{\pm l_\eta}$, hence lies in $\mathbb{C}[x, x^{-1}]$.
- **Clearing denominators (Step 4):** Over the field $\mathbb{C}(x)$, $\det H(x) = 0$ yields a nonzero $\varphi \in \mathbb{C}(x)^L$ with $H(x)\varphi = 0$. Multiplying by a nonzero common denominator $D(x) \in \mathbb{C}[x] \setminus \{0\}$ preserves $\varphi \neq 0$ and $H(x)\varphi = 0$ identically as an algebraic identity in $\mathbb{C}[x, x^{-1}]^L$ (even if $D(x)$ has roots on $|x|=1$).
- **Primitive CLS / rank-1 free module (Step 6):** Algebraically **correct**. The ring $R = \mathbb{C}[x, x^{-1}]$ is a PID (localization of $\mathbb{C}[x]$ at $\{x^k\}$). Given a 1D kernel $W = \mathbb{C}(x)\cdot\varphi_0$ with $\varphi_0 \in R^L$ whose entries have $\gcd_R = 1$, Bézout's identity in $R$ gives $\sum_z c_z (\varphi_0)_z = 1$ ($c_z \in R$). Thus for any $u = r\varphi_0 \in W \cap R^L$ ($r \in \mathbb{C}(x)$), $r = \sum_z c_z u_z \in R$, so $W \cap R^L = R\cdot\varphi_0$ is free of rank 1. *(Minor polish: state why $R$ is a PID/UFD, and note that "the vector whose entries have gcd 1" is unique only up to units $c x^m$ of $R$, i.e., nonzero scaling and $\eta$-translation.)*

However, there are **two genuine gaps** in the proof ([writeup-under-review.md](writeup-under-review.md#L50-L58)):

1. **Fourier sign error between Steps 1–2 and Step 5 (broken step + explicit counterexample):**
   - **What fails:** Step 1 does not write out the formula for $H(x)$, saying only "Fourier transform in $\eta$, with $x = e^{ik}$", and Step 2 invokes the paper's Bloch matrix $H(e^{ik})$. In the paper's convention ([2409.11336.txt](refs/2409.11336.txt#L141-L147), Eq. (3); Eqs. (12) and (15)), the off-diagonal entries are $H(x)_{z, z+l_z} = -\sum t(l)\, x^{+l_\eta}$. Expanding $[x^m](H(x)\varphi(x))_z = 0$ then gives
     $$V(z)\,[x^m]\varphi_z(x) - \sum_{l \in S} t(l)\,[x^{m - l_\eta}]\varphi_{z+l_z}(x) = 0.$$
     Setting $\psi(z, \eta) := [x^\eta]\varphi_z(x)$ (Step 5) produces $V(z)\psi(z,\eta) - \sum t(l)\psi(z+l_z, \eta - l_\eta) = 0$ — the $\eta$-reflected Hamiltonian, **not** $H\psi = 0$!
   - **Explicit counterexample ($L=3$, Eq. (11)/(12), $V=(-1,0,1)$):** With the paper's $H_{1,1}(x)$ ($x=e^{ik}$),
     $$H_{1,1}(x) = \begin{pmatrix} -1 & -(1+x) & 0 \\ -(1+x^{-1}) & 0 & -(1+x) \\ 0 & -(1+x^{-1}) & 1 \end{pmatrix}, \qquad \varphi(x) = \begin{pmatrix} -x - x^2 \\ x \\ 1 + x \end{pmatrix} \in \ker H_{1,1}(x).$$
     Applying Step 5 literally ($\psi(z,\eta) = [x^\eta]\varphi_z(x)$) gives $\psi(-1,1)=\psi(-1,2)=-1$, $\psi(0,1)=1$, $\psi(1,0)=\psi(1,1)=1$, for which Eq. (11) yields $(H\psi)(-1,2) = (-1)(-1) - \psi(0,2) - \psi(0,3) = +1 \neq 0$ (and $(H\psi)(1,0) = +1 \neq 0$).
   - *(Notably, [check_cls.py.txt](check_cls.py.txt#L64-L73) silently avoids this bug by defining $H(x)_{z,z+l_z} = -x^{-l_\eta}$, i.e., $x = e^{-ik}$ in the paper's $H(k)$.)*
   - **Fix:** Write out $H(x)$ explicitly. Either keep the paper's $H(x)_{z,z+l_z} = -\sum t(l)x^{+l_\eta}$ ($x=e^{ik}$) and change Step 5 to $\psi(z,\eta) := [x^{-\eta}]\varphi_z(x)$, **or** define $H(x)_{z,z+l_z} = -\sum t(l)x^{-l_\eta}$ ($x = e^{-ik}$) so that $\varphi_z(x) = \sum_\eta \psi(z,\eta)x^\eta$ and Step 5 stands.

2. **Omitted hypotheses in Step 2 (Hermiticity and boundary symmetry):**
   - **What fails:** Neither the Setting nor Proposition 2 states Hermiticity ($[t(-l)]^* = t(l)$ and $V(z) \in \mathbb{R}$; only imported implicitly by "satisfy the paper's conditions"). Anti-$\mathcal{PT}$ symmetry $U H(k)^* U^{-1} = -H(k)$ alone implies $\det H(k)^* = (-1)^L \det H(k) = -\det H(k)$, which only forces $\det H(k) \in i\mathbb{R}$, not $0$ (counterexample: $L=1$, $H = [i]$). Hermiticity is essential to make $\det H(k) \in \mathbb{R}$ (or to guarantee real eigenvalues pairing into $\pm E$). Step 2 also implicitly uses that open boundaries $|z| \le h$ are symmetric under $z \mapsto -z$, so $R_k$ preserves the finite strip.
   - **Fix:** State explicitly in the Setting/Prop. 2 that $V$ is real and odd and $H$ is Hermitian ($[t(-l)]^* = t(l)$ with $l_z$ odd), and add one clause noting that open boundaries on $|z| \le h$ are reflection-symmetric under $z \mapsto -z$, so $H(e^{ik})$ is Hermitian and anti-$\mathcal{PT}$-symmetric, forcing $\det H(e^{ik}) = 0$.

---

### Item 3 — The $L = 3$ Example — **CORRECT**

With $z \in \{-1, 0, 1\}$, $V(-1)=-1, V(0)=0, V(1)=1$, and open boundary conditions in $z$, Eq. (11) ([2409.11336.txt](refs/2409.11336.txt#L231-L241)) reads:
- Row $z = -1$: $(H\psi)(-1,\eta) = -\psi(-1,\eta) - \psi(0,\eta) - \psi(0,\eta+1)$.
- Row $z = 0$: $(H\psi)(0,\eta) = -\psi(-1,\eta) - \psi(-1,\eta-1) - \psi(1,\eta) - \psi(1,\eta+1)$.
- Row $z = +1$: $(H\psi)(1,\eta) = \psi(1,\eta) - \psi(0,\eta) - \psi(0,\eta-1)$.

The state in [writeup-under-review.md](writeup-under-review.md#L62) has support $\{(-1,0), (-1,1), (0,1), (1,1), (1,2)\}$ with $\psi(-1,0)=\psi(-1,1)=-1$ and $\psi(0,1)=\psi(1,1)=\psi(1,2)=1$.

Checking every site where at least one term in $(H\psi)(z,\eta)$ can be nonzero:
- **Row $z = -1$:** Terms access $\psi(-1,\eta)$ ($\eta \in \{0,1\}$), $\psi(0,\eta)$ ($\eta = 1$), $\psi(0,\eta+1)$ ($\eta = 0$). Candidates: $\eta \in \{0,1\}$.
  - $(-1,0)$: $-(-1) - 0 - 1 = 0$.
  - $(-1,1)$: $-(-1) - 1 - 0 = 0$.
- **Row $z = 0$:** Terms access $\psi(-1,\eta)$ ($\eta \in \{0,1\}$), $\psi(-1,\eta-1)$ ($\eta \in \{1,2\}$), $\psi(1,\eta)$ ($\eta \in \{1,2\}$), $\psi(1,\eta+1)$ ($\eta \in \{0,1\}$). Candidates: $\eta \in \{0,1,2\}$.
  - $(0,0)$: $-(-1) - 0 - 0 - 1 = 0$.
  - $(0,1)$: $-(-1) - (-1) - 1 - 1 = 0$.
  - $(0,2)$: $-0 - (-1) - 1 - 0 = 0$.
- **Row $z = +1$:** Terms access $\psi(1,\eta)$ ($\eta \in \{1,2\}$), $\psi(0,\eta)$ ($\eta = 1$), $\psi(0,\eta-1)$ ($\eta = 2$). Candidates: $\eta \in \{1,2\}$.
  - $(1,1)$: $1 - 1 - 0 = 0$.
  - $(1,2)$: $1 - 0 - 1 = 0$.

At all other sites on the strip, every term in $(H\psi)(z,\eta)$ vanishes identically. Thus $H\psi = 0$ is **verified**.

*(Minor qualification on the "smallest example" wording at [writeup-under-review.md](writeup-under-review.md#L11) and [L60](writeup-under-review.md#L60): 5 sites is the minimum support specifically for direction $(1,1)$ at $L=3$ with a **nonzero** odd potential $V=(-v,0,v)$. Smaller $E=0$ CLSs exist if those qualifiers are dropped: $L=1$ gives a trivial 1-site CLS; $L=3$, direction $(1,1)$, $V=0$ gives a 2-site CLS $\psi(-1,0)=-1, \psi(1,1)=1$; and $L=3$, direction $(3,1)$, $V=(-1,0,1)$ gives a 3-site CLS $\psi(-1,0)=-1, \psi(0,0)=1, \psi(1,0)=1$ because the $l_z = \pm 3$ hops exit the strip.)*

---

### Item 4 — Proposition 3 (Every CLS reaches within $m-1$ rows of both edges) — **GAP**

Let us check Step 2 of [writeup-under-review.md](writeup-under-review.md#L77-L81): *"At row $z_1 + m$, the potential and $E$ terms vanish. The only hoppings that reach into the support are those with $l_z = -m$, and all of them land in row $z_1$."*

- **When $m \ge 1$, this step is valid:** By $(T\psi)(z,\eta) = \sum_{l \in S, |z+l_z|\le h} t(l)\psi(z+l_z,\eta+l_\eta)$ evaluated at row $z = z_1 + m$ (which lies in $[-h, h]$ since $-h < z_1 + m \le h$, and outside $\operatorname{supp}\psi$ since $z_1 + m > z_1$), the $(V-E)\psi$ term vanishes. A hopping term is nonzero only if $z_1 + m + l_z \le z_1$, i.e., $l_z \le -m$. Because $S = -S$ (from the Setting), $\min_{l \in S} l_z = -\max_{l \in S} l_z = -m$, so:
  1. no $l \in S$ has $l_z < -m$ (so only $l_z = -m$ reaches into $\operatorname{supp}\psi$, landing in row $z_1$), and
  2. $\{l \in S : l_z = -m\}$ is nonempty (needed for Step 4 to say the hopping sequence is nonzero).
  Step 4 (distinct $l$ with the same $l_z$ have distinct $l_\eta$ because $(z,\eta)$ are coordinates) and Step 5 (convolution of two nonzero finitely supported sequences on $\mathbb{Z}$ has a nonzero extreme coefficient) then correctly yield a contradiction, and the bottom edge is symmetric with $l_z = +m$.

- **GAP — the $m = 0$ case breaks Step 2:**
  - **What fails:** Proposition 3 is stated for arbitrary $E$ and arbitrary $S$ from the Setting (without assuming the paper's odd-$l_z$ condition Eq. (7)). Nothing in the Setting or Proposition 3 excludes $m = 0$ (all hoppings purely equipotential, $l_z = 0$ for all $l \in S$). When $m = 0$, row $z_1 + m = z_1$ lies **inside** $\operatorname{supp}\psi$, so Step 2 (*"At row $z_1 + m$, the potential and $E$ terms vanish"*) is **false**. (The stated bounds $\max z \ge h+1$ and $\min z \le -h-1$ happen to hold vacuously only because when $m = 0$ each row decouples into a 1D Bravais chain, which has no CLS by Proposition 1.)
  - **Also implicit:** Step 2 silently relies on $S = -S$ (without it, $\min_S l_z$ could be strictly less than $-m$, allowing hoppings with $l_z < -m$ from row $z_1 + m$ to overshoot into rows $< z_1$, or $\{l_z = -m\}$ could be empty).
  - **Fix:** Add the explicit hypothesis $m \ge 1$ (or add a one-line remark handling $m = 0$ via Proposition 1 row-by-row), and cite $S = -S$ in Step 2 to justify $\min_S l_z = -m$ and nonemptiness of $\{l \in S : l_z = -m\}$.

*(Two minor expositional notes: (i) "Its extent in $z$ is therefore at least $L - 2m + 1$" means the span $\max z - \min z \ge 2h - 2m + 2 = L - 2m + 1$ — which is $L - 1$ for $m = 1$, consistent with "$\eta$-extent is $L-1$" on [L107](writeup-under-review.md#L107) — whereas the number of rows spanned is $\max z - \min z + 1 \ge L - 2m + 2$. Clarifying "$\max z - \min z$" avoids an apparent off-by-one. (ii) Line [L83](writeup-under-review.md#L83), "That matches the paper's numerics, which see flat-band states localized along $z$ in the bulk", is worded backward: the paper's numerics display Bloch states $|\psi_{E=0}(k)\rangle$ localized in the bulk along $z$, and Prop. 3 shows why those bulk-localized Bloch states cannot be superposed into a bulk CLS.)*

---

### Item 5 — Interpretation — **GAP**

#### What the paper actually says about where the flat band exists
- **Sec. III ([2409.11336.txt](refs/2409.11336.txt#L190-L202)):** *"For an odd number of available $z$ values, the Hamiltonian $H(k)$ has an odd number of eigenvalues for each $k$. Consequently, there is necessarily zero eigenvalues, $E(k) = 0$, for all momenta $k$, i.e., a flat band, which is located at the middle of the spectrum. ... For a finite system of size $L$ along the $z$ direction, this implies an odd number of equipotential lines (value of $z$ is fixed on each of the lines): $z \in [-(L-1)/2, (L-1)/2]$. This implies an odd number of energy bands $E(k)$."*
- **Sec. IV ([L303-L308](refs/2409.11336.txt#L303-L308), [L313-L319](refs/2409.11336.txt#L313-L319), [L347-L351](refs/2409.11336.txt#L347-L351)):** *"The Hamiltonians are defined on the square lattice wrapped around a cylinder in the $(z,k)$ space, assuming periodicity along the $k$ direction. Along the $z$ direction (the potential), we assume the cylinder large but finite. We denote the size along $z$ as $L$ and refer to it as the system size in what follows."* ... *"However, we conjecture that flat bands under consideration do not have CLS, as could potentially be shown by extending the same argument used for the Wannier-Stark flat bands [28]."* ... *"system size $L = 201$ with open boundary condition along the $z$ direction ... a flat band is present at $E = 0$ due to the choice of the odd system size $L$."*
- **Conclusion ([L533-L536](refs/2409.11336.txt#L533-L536), [L549-L550](refs/2409.11336.txt#L549-L550)):** *"If such a Hamiltonian is anti-symmetric under simultaneous reflection and time-reversal a flat band emerges at $E = 0$ for odd lattice sizes along the potential direction."* ... *"We conjectured the absence of CLS for the $E = 0$ flat band considered."*
- **Appendix A ([L635-L637](refs/2409.11336.txt#L635-L637), [L721-L727](refs/2409.11336.txt#L721-L727)):** *"$z = \vec{E}\cdot\vec{n}/F$ only, where the constant $F$ ensures that $z$ is integer and takes all possible values from $\mathbb{Z}$ [28, 30]."* ... *"Together with a center of reflection $z = 0$, we have an odd number of degrees of freedom for a fixed momentum, therefore the block Hamiltonian $H(\vec{k})$ contains an odd number of independent eigenvectors. Therefore, there is an eigenvalue which has to be its own negation: $E(\vec{k}) = -E(\vec{k})$, and therefore there is an eigenvalue $E(\vec{k}) = 0$ for all $\vec{k}$, i.e., a flat band."*

#### Assessment
1. **Is the flat band defined on finite odd-width strips?** Strictly mathematically, **yes**: the paper's eigenvalue-parity existence proof ("odd number of eigenvalues") only works for finite odd $L$, and all its numerics are on finite odd-width strips/cylinders ($L=201$, open BC in $z$).
2. **Does the paper consider the infinite system in $z$, and does the flat band exist there?**
   - The paper **does** gesture at $z \in \mathbb{Z}$ in Appendix A (improperly treating $\mathbb{Z} = \{0\} \cup \{\pm 1, \pm 2, \dots\}$ as having an "odd number of degrees of freedom" to claim an $E=0$ eigenvector), and in Sec. IV it treats the strip as *"large but finite"*, performs finite-size scaling in $L$, and explicitly invokes the infinite-lattice Wannier–Stark proof [28] as the blueprint for proving its conjecture.
   - **On $\ell^2(\mathbb{Z}^2)$, an $E=0$ flat band does *not* exist unconditionally for all $k$:** for $V \equiv 0$, $H_{1,1}(k)\psi = 0$ gives $|\psi_{z+1}| = |\psi_{z-1}|$ ($k \neq \pm\pi$), so no $\ell^2(\mathbb{Z})$ eigenvector exists; likewise, for the subcritical Aubry–André potential ($\lambda < 4|\cos(k/2)|$, golden-ratio $\beta$), $H_{1,1}(k)$ on $\ell^2(\mathbb{Z})$ has purely absolutely continuous spectrum, so $E = 0$ is not an $\ell^2(\mathbb{Z})$ eigenvalue at $|k| < k_c$.
   - Conversely, on $H_{1,1}(k)$ an $\ell^2(\mathbb{Z})$ flat band at $E=0$ **does** exist across all $k$ for unbounded odd potentials with $|V(z)| \to \infty$ (Sec. IV C) and for bounded odd potentials whose asymptotics gap out $0$ (e.g., $\lambda\arctan(z/\xi)$ with $\lambda\pi/2 > 4$): after gauging $1+e^{ik} \mapsto t_k = 2\cos(k/2) > 0$ ($k \neq \pm\pi$), Weyl's limit-point theorem gives a unique nonzero real $\ell^2(\mathbb{Z}_+)$ solution $\varphi^+$ of $V(z)\varphi_z - t_k(\varphi_{z+1}+\varphi_{z-1}) = 0$; its anti-$\mathcal{PT}$ partner $\varphi^-_z := (-1)^z \varphi^+_{-z}$ solves the same recurrence and matches $\varphi^+$ at $z=0$ ($\varphi^-_0 = \varphi^+_0$) and $z=1$ ($\varphi^-_1 = -\varphi^+_{-1} = \varphi^+_1$, because $V(0)=0 \implies \varphi^+_1 + \varphi^+_{-1}=0$), so $\varphi^- \equiv \varphi^+ \in \ell^2(\mathbb{Z})$. (At $k=\pm\pi$, $\delta_{z,0}$ is an $E=0$ eigenstate.)
3. **Is calling the literal conjecture "false" fair?** The bulk / $L\to\infty$ reading is clearly the intended one: the authors contrast their model with *"short-ranged translationally invariant Hamiltonians"* (Read [36]), treat the cylinder as *"large but finite"*, and point to the infinite-lattice Wannier–Stark argument [28]. Leading with **"the conjecture is false"** on finite strips reads as an overly adversarial "gotcha" — on a fixed finite strip, the system *is* a 1D translationally invariant model with an $L$-site unit cell, and its CLSs are edge-pinned finite-size artifacts (Prop. 3). Conversely, pointing out the tension between the authors' finite-odd-$L$ existence proof and the absence of bulk CLSs is genuinely valuable and worth highlighting constructively.

#### Suggested wording for a public post
> **Summary.** For finite-range hoppings, the Mallick–Andreanov conjecture is **true in its intended bulk / thermodynamic-limit sense** (and holds much more generally), with a subtle **finite-size caveat** on the odd-width strips where the paper's existence proof operates:
> - **Bulk / infinite lattice (intended regime): Conjecture confirmed.** On any Bravais lattice $\mathbb{Z}^d$ with finite-range hopping, *no* eigenstate of any energy has finite support, for any on-site potential $V$ (Proposition 1). On strips of finite odd width $L$, every compact eigenstate of any energy must reach within $m-1$ rows of both $z$-edges (Proposition 3), so its $z$-span grows at least as $L - 2m + 1$ and no bounded-size CLS survives as $L \to \infty$. *(Note also that the paper's odd-dimension existence proof applies only at finite odd $L$; on $\ell^2(\mathbb{Z}^2)$, an $E=0$ flat band exists for all $k$ in the unbounded/gapped-asymptotics regimes, but not in the delocalized regime of bounded potentials where $E=0$ lies in the continuous spectrum.)*
> - **Fixed finite odd-width strips: edge-pinned CLSs do exist.** On any finite odd-width strip (where the paper constructs the $E=0$ flat band via eigenvalue parity), the strip is itself a 1D finite-range translationally invariant system with an $L$-site unit cell, so by the 1D case of Read [36] its $E=0$ flat band hosts CLSs (Proposition 2) — for instance, a 5-site state at $L=3$, direction $(1,1)$, $V=(-1,0,1)$. By Proposition 3, all such CLSs are boundary-pinned finite-size states rather than bulk CLSs.

---

### Item 6 — The Script `check_cls.py.txt` — **GAP**

Line-by-line audit of [check_cls.py.txt](check_cls.py.txt):
- **Real-space `H psi = 0` verification (`apply_H`, [L106-L120](check_cls.py.txt#L106-L120)):** **Sound and genuinely independent of the Fourier convention.** `HOPS` ([L39-L42](check_cls.py.txt#L39-L42)) matches Eqs. (11) and (14) verbatim. `apply_H` evaluates $(H\psi)(z,\eta)$ directly in exact `Fraction` arithmetic over all rows $-h \le z \le h$ and $\eta \in [\min\eta - \text{spread} - 1,\; \max\eta + \text{spread} + 1]$ (which strictly covers every site where $(H\psi)(z,\eta)$ can be nonzero). Because `cls_from_kernel` filters `if c != 0:` ([L96](check_cls.py.txt#L96)) and `apply_H` calls `min(etas)` ([L113](check_cls.py.txt#L113)), an empty/zero `psi` would raise `ValueError` rather than pass vacuously; and if `bloch_matrix` had used the opposite Fourier sign (as the write-up's Prop. 2 accidentally did), `apply_H` would catch it immediately.
- **Bloch kernel extraction (`bloch_matrix`, `cls_from_kernel`, [L63-L103](check_cls.py.txt#L63-L103)):** Internally consistent (`H(x)[z, z+dz] = -x^(-de)` matches $\varphi_z(x) = \sum_\eta \psi(z,\eta)x^\eta$). *(Minor: multiplying by `x ** (4 * L)` at [L94](check_cls.py.txt#L94) is redundant because `polys` are already in $\mathbb{Q}[x]$ with nonnegative powers after `lcm`/`gcd`, and would raise `PolynomialError` only if a negative power $<-4L$ ever appeared; also `cls_from_kernel` inspects only `row(0)` of the nullspace, which suffices when `dim == 1`.)*
- **Bugs / gaps in `no_interior_state` ([L123-L144](check_cls.py.txt#L123-L144)) and `main` ([L147-L190](check_cls.py.txt#L147-L190)):**
  1. **Vacuous pass for $(3,1)$ at $L = 3, 5$:** When $h < m$ ($L=3 \Rightarrow h=1 < 3$ and $L=5 \Rightarrow h=2 < 3$), `rows_in` ([L127](check_cls.py.txt#L127)) is empty, so `if not rows_in: return True` ([L128-L129](check_cls.py.txt#L128-L129)) returns `True` vacuously and prints `yes` in the script's 22-case table (though these two rows are not in the write-up's excerpted 6-row table).
  2. **`no_interior_state` tests a strictly weaker claim than Proposition 3:** It builds exact equations for $(H\psi)(z,\eta) = 0$ over all rows $|z| \le h$ and $\eta \in [-\text{spread}-1, \text{window}+\text{spread}]$, accurately testing what its docstring says: *"no nonzero $E = 0$ state supported in $|z| \le h - m$, $0 \le \eta < \text{window}$"*. However, Proposition 3 forbids states avoiding *either* edge individually ($z \le h - m$ or $z \ge -h + m$), whereas `no_interior_state` only rules out states avoiding *both* edges simultaneously ($|z| \le h - m$), and only for $E = 0$ within $\text{window} = 6$ (narrower than the actual primitive CLS's $\eta$-extent for $L \ge 9$ in $(1,1)$).
  3. **Standalone $L=3$ example not included in exit status:** Lines [L182-L187](check_cls.py.txt#L182-L187) check `apply_H(psi3, ...)` and print the boolean, but do not fold it into `ok`, so a failure there would still print `ALL CHECKS PASSED` and exit `0`.
  - **Fix:** (1) Return `None` (or print `"vacuous"`) when `not rows_in`; (2) test `z <= h - m` (one-sided edge avoidance) rather than only `abs(z) <= h - m`; (3) assert `psi` is nonempty with all nonzero entries, and update `ok` with the `psi3` check.

---

### Item 7 — Scope — **GAP**

- **What the paper means by "arbitrary range of hopping":** In [2409.11336.txt](refs/2409.11336.txt#L54-L57), [L75-L77](refs/2409.11336.txt#L75-L77), [L546-L548](refs/2409.11336.txt#L546-L548), and [L713-L715](refs/2409.11336.txt#L713-L715), the authors refer interchangeably to *"arbitrary range of hopping"*, *"arbitrary long-range hopping"*, and *"longer-range hoppings"* (illustrating with next-nearest-neighbor diagonal hops $\vec{l} = \pm(1,1)$). In tight-binding flat-band terminology this normally means arbitrary *finite* range, though their Eq. (7) algebraically permits decaying infinite-range hoppings too.
- **Why excluding infinite-range hopping is genuinely essential (counterexample to Prop. 1):** Proposition 1 **fails** even for *exponentially decaying* infinite-range hoppings satisfying the paper's exact Hermiticity and anti-$\mathcal{PT}$ conditions! On $\Lambda = \mathbb{Z}$, take the real, symmetric, odd-step, exponentially decaying hopping with Fourier symbol
  $$\hat{t}(e^{ik}) = \frac{e^{ik} + e^{-ik}}{e^{2ik} + e^{-2ik} + 4} = \frac{2\cos k}{2\cos(2k) + 4}$$
  (so $t(-l)=t(l) \in \mathbb{R}$, $t(l)=0$ for all even $l$, and $|t(l)| \sim (2-\sqrt{3})^{|l|/2}$). Define the 7-site state $\psi$ via $\hat{\psi}(x) = (x^2 + x^{-2} + 4)(1 + x - x^{-1}) = x^3 + x^2 + 3x + 4 - 3x^{-1} + x^{-2} - x^{-3}$. Then $\widehat{T\psi}(x) = \hat{t}(x)\hat{\psi}(x) = (x+x^{-1})(1+x-x^{-1}) = x^2 + x + x^{-1} - x^{-2}$. Defining the bounded, strictly odd potential $V(\pm 2) = \pm 1$, $V(\pm 1) = \pm \tfrac{1}{3}$, and $V(n) = 0$ otherwise gives $H\psi = V\psi - T\psi = 0$ identically on all of $\mathbb{Z}$!
- **Additional scope gaps that should be stated explicitly:**
  1. **Dimension $d \ge 3$ (paper App. A):** Proposition 1 holds for all $d \ge 1$, but the written proofs of Propositions 2 and 3 work strictly in $d = 2$ (univariate $\mathbb{C}[x, x^{-1}]$ and $\eta \in \mathbb{Z}$). Both actually generalize cleanly to slabs $|z| \le h$ in $\mathbb{Z}^d$ ($d \ge 3$): multivariate Laurent polynomials vanishing on $(S^1)^{d-1}$ vanish identically, $\mathbb{C}[x_1^{\pm 1}, \dots, x_{d-1}^{\pm 1}]$ is still a UFD (so a 1D kernel over $\mathbb{C}(x_1,\dots,x_{d-1})$ still meets $R^L$ in a free rank-1 module generated by the coprime-entry vector), and a convolution on $\mathbb{Z}^{d-1}$ still has a nonzero extreme coefficient. The write-up should either state that Props. 2–3 are proved for $d = 2$ or include this brief generalization.
  2. **Finite periodic $\eta$-cylinders:** The paper allows *"either periodic or infinite system along $\vec{w}$"* ([L153](refs/2409.11336.txt#L153)). On a finite circumference $N_\eta$, every state has finite support; the write-up appropriately works with infinite $\eta$ ("no boundary in $\eta$"), which should be noted as excluding fixed finite-circumference cylinders.
  3. **Existence of the $E=0$ flat band on $\ell^2(\mathbb{Z}^d)$:** Proposition 1 rules out CLSs on $\mathbb{Z}^d$, but does not address when an $\ell^2$ flat band at $E=0$ actually exists on $\mathbb{Z}^d$ (see Item 5).
  4. **Hermiticity, real $V$, and $m \ge 1$:** Should be explicitly stated in the Setting / hypotheses of Propositions 2 and 3.

---

### Item 8 — Novelty and Status — **CANNOT CHECK**

- **Whether another paper has settled this specific conjecture:** **Cannot check.** The Mallick–Andreanov paper is recent (arXiv:2409.11336v2, June 2025; PRB 2025), and I do not know for sure of any subsequent work that cites and resolves this conjecture.
- **Status of Propositions 1–3 relative to known literature:**
  - **Proposition 2:** As the write-up accurately acknowledges ([L17](writeup-under-review.md#L17)), this is indeed the 1D specialization of **N. Read, "Compactly supported Wannier functions and algebraic $K$-theory," Phys. Rev. B 95, 115309 (2017)** (cited in the paper itself as Ref. [36], [2409.11336.txt](refs/2409.11336.txt#L957-L958)).
  - **Propositions 1 and 3:** The extreme-point / Minkowski-sum argument for Proposition 1 is elementary unique-continuation folklore for finite-range discrete Schrödinger operators on a Bravais lattice $\mathbb{Z}^d$, and Proposition 3 is its direct strip analogue. Because Ref. [28] (Mallick et al., *Phys. Rev. Research* 3, 013174 (2021)) is not included in `refs/`, I cannot verify how closely Proposition 1 overlaps with the Wannier–Stark proof in Ref. [28].

---

## 3. Overall Judgement

**Not yet fit to post publicly as written, but close — it will be solid and genuinely useful once the targeted fixes below are applied.**

The core mathematics (Propositions 1, 2, 3, and the $L=3$ example) is **true**, elementary, and provides a clean resolution of the Mallick–Andreanov conjecture in the finite-range setting. However, posting it as-is would expose an actual sign error in Proposition 2's proof, an unaddressed $m=0$ edge case in Proposition 3, a partially vacuous check in `check_cls.py`, and a headline framing ("the conjecture is false") that is unfair to the authors' clearly intended thermodynamic-limit meaning.

### Required fixes before posting
1. **Fix Proposition 2's Fourier sign convention:** Write out $H(x)$ explicitly and match Step 5 to it (either keep the paper's $x = e^{ik}$ and change Step 5 to $\psi(z,\eta) := [x^{-\eta}]\varphi_z(x)$, or define $H(x)_{z,z+l_z} = -\sum t(l)x^{-l_\eta}$ as in `check_cls.py`). Explicitly state Hermiticity (real $V$, $[t(-l)]^*=t(l)$) and symmetry of open boundaries $|z| \le h$ in Step 2, and note in Step 6 that $\mathbb{C}[x,x^{-1}]$ is a PID/UFD and the primitive CLS is unique up to nonzero scaling and $\eta$-translation.
2. **Fix Proposition 3's $m=0$ gap:** Require $m \ge 1$ (or dispose of $m = 0$ in one line via Proposition 1 on each decoupled row), cite $S = -S$ in Step 2, clarify that "extent" means $\max z - \min z$, and tighten the bulk-numerics sentence on line 83.
3. **Reframe the headline answer fairly:** Lead with the fact that the conjecture is **true in its intended bulk / $L \to \infty$ sense** (Propositions 1 and 3), and present Proposition 2 constructively as a finite-strip caveat (noting also Appendix A's $z\in\mathbb{Z}$ remark and that an $\ell^2(\mathbb{Z}^2)$ flat band does not exist unconditionally in the delocalized regime).
4. **Qualify "smallest example":** Specify that the 5-site state is minimal for $L = 3$, direction $(1,1)$, with a nonzero odd potential $V = (-v, 0, v)$.
5. **Tighten Scope:** Clarify that finite-range hopping is essential (not merely a convenience), specify $d=2$ vs $d \ge 3$ for Props. 2–3, and note the exclusion of finite periodic $\eta$-cylinders.
6. **Patch `check_cls.py`:** Handle empty `rows_in` without printing `"yes"`, test one-sided edge avoidance (`z <= h - m`) in `no_interior_state`, assert `psi` is nonempty, and include the standalone $L=3$ verification in `ok`.
