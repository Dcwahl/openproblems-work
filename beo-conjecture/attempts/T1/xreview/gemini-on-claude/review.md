# Referee Report on `answer-under-review.md` (T1)

Reviewed against [answer-under-review.md](../../claude/answer.md) and the four reference texts in [refs/](refs/): [2610.04096.txt](refs/2610.04096.txt), [2405.19506.txt](refs/2405.19506.txt) (CF26), [2107.02372.txt](refs/2107.02372.txt) (CEO23), and [2306.09745.txt](refs/2306.09745.txt) (CEO24).

---

## 1. Summary Table

| Item | Subject | Verdict | One-line reason |
|---:|---|---|---|
| 1 | Theorem A, steps A.1–A.4 | **CORRECT** | All steps and citations check out (minor redundancy in A.3: injectivity of $I \otimes Z$ is unused). |
| 2 | Lemma A.5, steps (a)–(g) | **GAP** | Step (d) quotes a false strict inequality (`i + j > 2p^r − 2`) from CF26 §2.3.1, which fails at `i + j = 2p^r − 2`; fixable via `≥` or full faithfulness on $\mathrm{Tilt}_r\,\mathrm{SL}_2$. Also missing overbar $\bar\lambda$ in (a). |
| 3 | Lemma S | **CORRECT** | Statement and proof (Frobenius kernel $G_{r-1}$, Steinberg block idempotent, weight count, linkage) are sound. |
| 4 | A.7 and A.8 (Lenzing's theorem) | **CORRECT** | A.7–A.8 are valid and Lenzing's theorem is stated accurately, though A.8 does not need it (an elementary proof exists). Minor $\bar\lambda$ typo in A.8 and notation error in Cor. A′. |
| 5 | Theorem B (B.1–B.6) | **CORRECT** | Countable exhaustion, constructibility of $S_m$ by a rank condition, monotonicity, and nested constructible intersection over uncountable $k$ are all rigorous. |
| 6 | Theorem C and (BB1)–(BB4) | **GAP** | C.1–C.5 and (BB1)–(BB4) are true, but (BB4) omits $K \otimes I(L) \cong I(K \otimes L)$ (needed in C.4 to identify $K \otimes \omega_0$ with $\omega_{0,\mathcal{C}_K}$); also an unstated 1-line check for taking $K$ uncountable and missing $\bar\mu$ in (BB2). |
| 7 | §6.2 (FPdim bound and loss of contradiction) | **CORRECT** | The bound $\mathrm{FPdim}\,Z(n) \ge (n!)^{1/(2n)} \sim \sqrt{n/e}$ and loss of Lemma 4.8's contradiction are right (minor wording slip: $g_I(1)$ spans the socle of $P_0(n')$, not generates it). |
| 8 | §6.3 (T1 $\Leftrightarrow$ BEO for f.g., fin. many simples, $p>2$) | **GAP** | The equivalence is true, but BEO $\Rightarrow$ T1 omits that finite generation forces $\mathcal{C} \to \mathrm{Ver}_{p^\infty}$ to factor through a *finite* $\mathrm{Ver}_{p^n}$, and T1 $\Rightarrow$ BEO leans on the unproved Remark 4.4 of 2610.04096 without specifying how Lemma 4.3 avoids projectives. |
| 9 | Sanity checks §7 (`Rep G_a`, finite group schemes, `Ver_{p^2}`) | **WRONG** | §7.1 (line 345) falsely claims "(b) holds for every $n \ge 2$" in $\mathrm{Rep}\,\mathbb{G}_a$ ($p > 2$): for $2 \le n < p$, $kS_n$ is semisimple so $M_n$ is projective; (b) holds only for $n \ge p$. The remaining checks are sound (modulo minor typos). |

---

## 2. Detailed Account of Errors, Gaps, and Specific Checks

### Global Extraction Artifact to Note (`\bar{\lambda}` vs `\lambda`)

In [2610.04096.txt](refs/2610.04096.txt) (lines 165–189, 860, 883–885, 930), plain-text extraction stripped the overbar from $\bar\lambda$ in the bijection $\lambda \mapsto \bar\lambda : \mathbb{P}^{r-1}_f \to \mathbb{P}^{r-1}_f$ (Lemma 2.2). In the actual paper, $\mathrm{supp}(\mathrm{St}_\lambda) = \{\bar\lambda\}$ and Lemma 4.6(2) is $\bar\lambda \in \mathrm{supp}(M)$. The attempt inherits the missing bar in Lemma A.5(a) (line 90), A.8 (line 139), (BB2) (line 212), and §§5, 7.2 (lines 264, 364). Because $\lambda \mapsto \bar\lambda$ is a bijection on $\mathbb{P}^{r-1}_f$ (Lemma 2.2) and Lemma 4.6 matches $\Theta_\lambda$ with $\bar\lambda$, this never invalidates a conclusion, but it should be corrected throughout.

---

### Item 2 — Lemma A.5 (**GAP**)

- **Verified positive points:**
  - *Fullness of $\mathrm{Tilt}\,\mathrm{SL}_2 \to \mathcal{D}_\lambda/\mathcal{K}_\lambda$ and factorization of $\Theta_\lambda|_{\mathcal{D}_\lambda}$* (step (c)): **Correct.** By CF26 Thm 5.3.5(2) ([2405.19506.txt](refs/2405.19506.txt#L1095-L1106)), the composite $\mathrm{Tilt}\,\mathrm{SL}_2 \xrightarrow{R_\lambda} \mathcal{D}_\lambda \to \mathcal{D}_\lambda/\mathcal{K}_\lambda$ equals the quotient $\mathrm{Tilt}\,\mathrm{SL}_2 \to (\mathrm{Tilt}\,\mathrm{SL}_2)/I_r$ (which is full) followed by the equivalence $(\mathrm{Tilt}\,\mathrm{SL}_2)/I_r \xrightarrow{\sim} \mathcal{D}_\lambda/\mathcal{K}_\lambda$, so it is full. Moreover $\mathcal{D}_\lambda$ is full in $\mathrm{Rep}\,E$ (CF26 §5.3.3, [2405.19506.txt](refs/2405.19506.txt#L1075-L1078)), and $\Theta_\lambda|_{\mathcal{D}_\lambda}$ factors as $\mathcal{D}_\lambda \to \mathcal{D}_\lambda/\mathcal{K}_\lambda \xrightarrow{\sim} (\mathrm{Tilt}\,\mathrm{SL}_2)/I_r \xrightarrow{\Sigma_r} \mathrm{Ver}_{p^r}$ by definition ([2610.04096.txt](refs/2610.04096.txt#L868-L872)) with $\Sigma_r$ faithful (CF26 §2.3.2 eq. (2.1), [2405.19506.txt](refs/2405.19506.txt#L256)).
  - *Locality of $\mathrm{End}_E(\mathrm{St}_\lambda) \cong A_{r-1}$* (step (g)): **Correct.** By [2610.04096.txt](refs/2610.04096.txt#L737-L746) Lemma 3.19(b),(c), $\mathrm{Pol}_r \xrightarrow{\sim} A_r\text{-mod} \xrightarrow{\sim} \mathrm{Rep}\,C_p^r$ is an equivalence sending $J(a)$ to $L(a)$ for $0 \le a < p^r$. For $a = p^{r-1}-1$, the $p$-adic digits are $(p-1,\dots,p-1,0)$, so $J(p^{r-1}-1) = J_p \boxtimes \cdots \boxtimes J_p \boxtimes J_1 \cong A_r/(z_{r-1})$ (as noted in the proof of Thm 3.18, [2610.04096.txt](refs/2610.04096.txt#L722)), whose endomorphism ring over the commutative algebra $A_r$ is $A_{r-1} = K[z_0,\dots,z_{r-2}]/(z_i^p)$ (and $A_0 = K$ for $r=1$), which is local. (Tiny typo in lines 104, 110: writes $k$ where Lemma A.5 is stated over $K$.)

- **What fails in step (d) (lines 98–101):**
  - The attempt quotes CF26 §2.3.1: *"$I_r(T_i, T_j) = 0$ unless $i + j > 2p^r - 2$."*
  - That statement **does** appear verbatim in [2405.19506.txt](refs/2405.19506.txt#L242-L244), **but CF26 §2.3.1 has a misprint (`>` instead of `≥`)**:
    - **Counterexample:** Take $i = j = p^r - 1$. Then $i + j = 2p^r - 2 \not> 2p^r - 2$, yet $T_{p^r - 1} = \mathrm{St}_r$ generates $I_r$, so $\mathrm{id}_{\mathrm{St}_r} \in I_r(T_{p^r-1}, T_{p^r-1})$ is non-zero.
    - More generally, take $i = 0$, $j = 2p^r - 2$ (or any $i+j = 2p^r - 2$). By self-duality of tilting modules and the tensor-ideal property, $I_r(T_i, T_j) \cong I_r(\mathbf{1}, T_i \otimes T_j)$. Since $T_{2p^r-2}$ is a direct summand of $T_i \otimes T_j$ (as the highest weight $i+j = 2p^r-2$ has multiplicity $1$) and $\mathrm{Hom}_{\mathrm{SL}_2}(\mathbf{1}, T_{2p^r-2}) \cong K$ (compare CF26 line 1334 for $r-1$), while $2p^r - 2 \ge p^r - 1$ puts $T_{2p^r-2}$ in $I_r$, we have $I_r(T_i, T_j) \ne 0$ whenever $i + j = 2p^r - 2$.
  - **Fix:** The true threshold is $I_r(T_i, T_j) = 0$ unless $i + j \ge 2p^r - 2$. (Indeed, using Donkin's tilting tensor product formula $T_{(p-1+a)+pb} \cong T_{p-1+a} \otimes T_b^{[1]}$ for $0 \le a \le p-1$, one checks inductively that $\mathrm{Hom}_{\mathrm{SL}_2}(\mathbf{1}, T_m) \ne 0$ if and only if $m = 2p^s - 2$ for some $s \ge 0$; for $s \le r-1$ we have $2p^s - 2 < p^r - 1$ and $I_r(\mathbf{1}, T_m) = 0$ by CF26 line 1179, so the smallest $m$ with $I_r(\mathbf{1}, T_m) \ne 0$ is $m = 2p^r - 2$.)
  - In Lemma A.5(d), $i = p^{r-1} - 1$ and $j \le p^r - 2$, so
    $$i + j \le p^r + p^{r-1} - 3 < 2p^r - 2$$
    strictly. Even simpler, both $\mathrm{St}_{r-1}$ and $T'_<$ lie in $\mathrm{Tilt}_r\,\mathrm{SL}_2$, on which $\mathrm{Tilt}_r\,\mathrm{SL}_2 \to (\mathrm{Tilt}\,\mathrm{SL}_2)/I_r$ is fully faithful (which is the immediately following, true sentence of CF26 §2.3.1, [2405.19506.txt](refs/2405.19506.txt#L244-L246)).
- Also restore $\bar\lambda$ in step (a) (line 90), or cite directly the proof of Lemma 4.6 ([2610.04096.txt](refs/2610.04096.txt#L887-L891)), which already uses $\Theta_\lambda(\mathrm{St}_{r-1}) \ne 0$ directly from $p^{r-1}-1 < p^r - 1$.

---

### Item 4 — A.7 and A.8 (**CORRECT**, with key simplification)

- **A.7:** Completely rigorous.
- **Is Lenzing's theorem stated correctly?** **Yes.** For any finitely presented module $T$ over a ring $R$ whose endomorphism ring $\mathrm{End}_R(T)$ is right perfect—in particular, any finite-dimensional module over a finite-dimensional algebra—every filtered colimit of objects in $\mathrm{add}(T)$ lies in $\mathrm{Add}(T)$ (and since $\mathrm{End}_R(T)$ is semiperfect, every object of $\mathrm{Add}(T)$ is a direct sum of indecomposable direct summands of $T$). (I did not check the exact theorem numbering in Lenzing's 1983 LNM 1006 paper, as it is not in `refs/`, but the mathematical statement is true.)
- **Does A.8 actually need Lenzing's theorem?** **No**, for two independent, completely elementary reasons:
  1. *Direct proof of (A6) $\Rightarrow$ (A5) without decomposing $\mathrm{St}_\lambda \otimes M$:* Decompose $T = \bigoplus_{0 \le a < p^r} \mathrm{St}_\lambda \otimes L(a) = T_{\mathrm{np}} \oplus T_{\mathrm{proj}}$ into non-projective and projective indecomposable summands. Every indecomposable summand $Y$ of $T_{\mathrm{np}}$ lies in $\mathcal{D}_\lambda$ and is non-projective, so $\Theta_\lambda(Y) \ne 0$ (by 2610.04096 Lemma 4.6), hence $\mathcal{K}_\lambda(Y,Y) \subsetneq \mathrm{End}_E(Y)$. Since $Y$ is indecomposable, $\mathrm{End}_E(Y)$ is local, so $\mathcal{K}_\lambda(Y,Y) \subset \mathrm{rad}\,\mathrm{End}_E(Y)$, giving $\mathcal{K}_\lambda(T_{\mathrm{np}}, T_{\mathrm{np}}) \subset \mathrm{rad}\,\mathrm{End}_E(T_{\mathrm{np}})$. Let $d$ be the nilpotency index of the finite-dimensional radical $\mathrm{rad}\,\mathrm{End}_E(T_{\mathrm{np}})$. Now assume $\mathrm{Ind}\,\Theta_\lambda(M) = \varinjlim_\alpha \Theta_\lambda(M_\alpha) = 0$. Compactness of $\Theta_\lambda(M_\alpha)$ gives, for every $\alpha$, some $\beta \ge \alpha$ with $\Theta_\lambda(M_\alpha \hookrightarrow M_\beta) = 0$, hence $f_{\alpha\beta} := \mathrm{St}_\lambda \otimes (M_\alpha \hookrightarrow M_\beta) \in \mathcal{K}_\lambda$. Iterating $d$ times ($\alpha_0 \le \alpha_1 \le \dots \le \alpha_d$) and decomposing $\mathrm{St}_\lambda \otimes M_{\alpha_i} = U_i \oplus P_i$ ($U_i \in \mathrm{add}(T_{\mathrm{np}})$, $P_i$ projective), the pure $U$-to-$U$ component of the $d$-fold composition vanishes because $(\mathrm{rad}\,\mathrm{End}_E(T_{\mathrm{np}}))^d = 0$, so $f_{\alpha_0 \alpha_d}$ **factors through a projective $kE$-module**. Taking the filtered colimit gives $\mathrm{Tor}_1^{kE}(k, \mathrm{St}_\lambda \otimes M) = \varinjlim_\alpha \mathrm{Tor}_1^{kE}(k, \mathrm{St}_\lambda \otimes M_\alpha) = 0$. Since $kE$ is a finite-dimensional local algebra with nilpotent maximal ideal $\mathfrak{m}$, $\mathrm{Tor}_1^{kE}(k, N) = 0$ immediately implies $N$ is free (lift a basis of $N/\mathfrak{m}N$ to $kE^{(I)} \to N$; surjectivity and injectivity both follow from nilpotency of $\mathfrak{m}$). Thus $\mathrm{St}_\lambda \otimes M$ is projective.
  2. *Self-contained 6-line proof of the required special case of Lenzing:* Let $R' = \mathrm{End}_{kE}(T)^{\mathrm{op}}$ (finite-dimensional). Since $T$ is finite-dimensional, $\mathrm{Hom}_{kE}(T, -)$ commutes with filtered colimits, so $\mathrm{Hom}_{kE}(T, \mathrm{St}_\lambda \otimes M) \cong \varinjlim_\alpha \mathrm{Hom}_{kE}(T, \mathrm{St}_\lambda \otimes M_\alpha)$ is a filtered colimit of f.g. projective $R'$-modules, hence flat over the Artinian (hence perfect) algebra $R'$, hence projective over $R'$. The evaluation map $\mathrm{Hom}_{kE}(T, -) \otimes_{R'} T \to \mathrm{id}$ is an isomorphism on $\mathrm{add}(T)$ and commutes with filtered colimits, so $\mathrm{St}_\lambda \otimes M \cong \mathrm{Hom}_{kE}(T, \mathrm{St}_\lambda \otimes M) \otimes_{R'} T \in \mathrm{Add}(T)$.
- **Minor blemishes:**
  - Line 139: $\mathrm{supp}(\mathrm{St}_\lambda) = \{\bar\lambda\}$, not $\{\lambda\}$.
  - Corollary A′ (line 144): writes `ω_0(u_Z)^{⊗p}` for the invariant vector in $\omega_0(Z^{\otimes p})$. Since $\omega_0$ is not monoidal, $\omega_0(u_Z)^{\otimes p}$ does not live in $\omega_0(Z^{\otimes p})$; it should be $\omega_0(u_Z^{\otimes p})(1) = g_Z(1)$.

---

### Item 6 — Theorem C and (BB1)–(BB4) (**GAP**)

- **Evaluation of the four flagged facts (BB1)–(BB4):**
  - **(BB1) (Chouinard's theorem for arbitrary modules):** **True as stated.** Chouinard's theorem (J. Pure Appl. Algebra 7, 1976) holds for arbitrary (not necessarily finitely generated) $kG$-modules.
  - **(BB2) (Infinite-dimensional $kE$-module detection):** **True as stated.** By the Benson–Carlson–Rickard extension of Dade's lemma to infinite-dimensional modules (Math. Proc. Camb. Phil. Soc. 120, 1996) / Friedlander–Pevtsova's $\pi$-support theory (Duke Math. J. 139, 2007) / BIKP (arXiv:1510.06773), a non-projective $kE$-module $M$ has some algebraically closed $K \supseteq k$ and $\nu \in \mathbb{P}^{r-1}(K)$ whose shifted cyclic subgroup $u_\nu : K[t]/(t^p) \to KE$ leaves $u_\nu^*(K \otimes_k M)$ non-projective. (Restricting to algebraically closed $K$ is harmless because base change from any field $L$ to $\overline{L}$ preserves Jordan block sizes over $L[t]/(t^p)$.) If $\nu$ lay in an $\mathbb{F}_p$-rational hyperplane $\sum a_i \nu_i = 0$, the shifted cyclic subgroup $u_\nu$ would agree modulo $J^2$ with one factoring through the corresponding hyperplane subgroup $F < E$, contradicting projectivity of $M|_F$. Hence $\nu \in \mathbb{P}^{r-1}_f(K)$. Choosing $\mu \in \mathbb{P}^{r-1}_f(K)$ with $\bar\mu = \nu$ (using [2610.04096.txt](refs/2610.04096.txt#L169) Lemma 2.2), we have $\nu \in \mathrm{supp}(\mathrm{St}_\mu) = \{\bar\mu\}$, and by the tensor-product property of $\pi$-supports for arbitrary modules (BCR / Friedlander–Pevtsova), $\nu \in \pi\text{-}\mathrm{supp}_{E,K}(\mathrm{St}_\mu \otimes_K (K \otimes_k M))$, so $\mathrm{St}_\mu \otimes_K (K \otimes_k M)$ is not projective. (Note: the gloss on line 212 omits the overbar on $\bar\mu$, which is harmless because $\mu \mapsto \bar\mu$ is a bijection on $\mathbb{P}^{r-1}_f(K)$.)
  - **(BB3) (Lenzing's theorem):** **True as stated**, and eliminable (see Item 4).
  - **(BB4) (Scalar extension):** **True as stated.** In fact, since $k$ is algebraically closed and $\mathcal{C} \simeq \mathrm{Comod}_{\mathrm{fin}}(A)$ for a cotriangular copseudo-Hopf algebra $(A,T,E)$ (CEO23 §2.5), base change $K \otimes_k -$ preserves injectivity of comodules (every injective comodule is a direct summand of a cofree comodule $V \otimes_k A$, and $K \otimes_k -$ sends cofree to cofree), so $T_K$ remains coflat and $\otimes$ on $\mathcal{C}_K$ is exact; rigidity of $\mathcal{C}_K$ follows by presenting any $Y \in \mathcal{C}_K$ as $\mathrm{coker}(K \otimes X_1 \to K \otimes X_2)$ and setting $Y^* = \ker(f^*)$; simple objects remain simple and exhaust the simples of $\mathcal{C}_K$ because $k = \bar k$ (Jacobson density on finite-dimensional subcoalgebras); and all results in `refs/` hold over any algebraically closed field of characteristic $p > 0$.

- **What fails / is missing in C.4 (lines 254–258):**
  1. **Gap between (BB4) and C.4:** (BB4) only assumes that "$K \otimes I$ is injective in $\mathrm{Ind}\,\mathcal{C}_K$ and contains $\mathbf{1}$", whereas C.4 (line 256) invokes Theorem A over $K$ *"with $I_K = K \otimes I$, the base-changed $\omega_0$, and $M_K = K \otimes M$."* To apply Theorem A with $\omega_{0,\mathcal{C}_K} = K \otimes_k \omega_0$ and $I_K = I(\mathbf{1}_K)$, one needs that $K \otimes_k I(L)$ is actually the **injective hull** $I(K \otimes_k L)$ in $\mathrm{Ind}\,\mathcal{C}_K$ for every simple $L$ (not merely an injective containing $\mathbf{1}$).
     - **Fix:** Add the 3-line verification: for every simple $L'$ of $\mathcal{C}$, writing $I(L) = \varinjlim Z$ and using compactness of $K \otimes_k L'$ in $\mathrm{Ind}\,\mathcal{C}_K$,
       $$\mathrm{Hom}_{\mathrm{Ind}\,\mathcal{C}_K}(K \otimes_k L', K \otimes_k I(L)) = \varinjlim_Z \mathrm{Hom}_{\mathcal{C}_K}(K \otimes_k L', K \otimes_k Z) \cong K \otimes_k \mathrm{Hom}_{\mathrm{Ind}\,\mathcal{C}}(L', I(L)),$$
       which is $K$ if $L' \cong L$ and $0$ otherwise. Since all simples of $\mathcal{C}_K$ have the form $K \otimes_k L'$, $\mathrm{soc}(K \otimes_k I(L)) = K \otimes_k L$, so the injective comodule $K \otimes_k I(L)$ is indeed the injective hull $I(K \otimes_k L)$. Consequently $K \otimes_k \omega_0 \cong \omega_{0,\mathcal{C}_K}$ and $I_K = K \otimes_k I$.
  2. **Minor unstated step in C.4 (line 255):** C.4 states that $K \supseteq k$ from (BB2) *"can be taken uncountable and algebraically closed"* without justification.
     - **Fix:** If $N = \mathrm{St}_\mu \otimes_{K_0} (K_0 \otimes_k M)$ is non-projective over $K_0 E_r$ and $K \supseteq K_0$ is an uncountable algebraically closed extension, then $K \otimes_{K_0} N$ remains non-projective over $K E_r$ (restricting to $K_0 E_r$, $N$ is a direct summand of $K \otimes_{K_0} N$ since $K_0$ splits off as a $K_0$-subspace of $K$).
  3. **Verified positive points in C.2, C.3, C.5:** C.2 (Young decomposition via CF26 Lemma 3.2.9 and $\mathrm{Ind}(\mathcal{C} \boxtimes \mathcal{C}) \simeq \mathrm{Comod}^\infty(A \otimes A)$ with injectives built from $I(L) \boxtimes I(L')$) is completely rigorous, as are C.3 (minimal $n_0 = p^r$, noting every proper Young subgroup lies inside some $S_a \times S_b$ and exterior tensor products of infinite-dimensional projectives remain projective) and C.5 (cofinality of $\{K \otimes Z_m\}$ in $K \otimes I$, Nullstellensatz descent $S_m(K) \ne \emptyset \Rightarrow S_m(k) \ne \emptyset$, and Lemma B.5).

---

### Item 8 — §6.3 (**GAP**)

The claimed equivalence — for finitely generated $\mathcal{C}$ with finitely many simples over $k$ of characteristic $p > 2$, T1 $\Leftrightarrow$ the BEO conjecture — is **true**, but two steps in lines 313–314 are underspecified:

1. **Missing step in BEO $\Rightarrow$ T1 (line 314):** The BEO conjecture ([2610.04096.txt](refs/2610.04096.txt#L34-L35), Conjecture 1.1) asserts only a tensor functor $F : \mathcal{C} \to \mathrm{Ver}_{p^\infty} = \bigcup_{n \ge 1} \mathrm{Ver}_{p^n}$, not directly to a finite $\mathrm{Ver}_{p^n}$. Line 314 jumps straight to "Cor 4.9 for the finite $\mathrm{Ver}_{p^n}$".
   - **Fix:** State explicitly where finite generation enters: if $X$ generates $\mathcal{C}$, then $F(X) \in \mathrm{Ver}_{p^n}$ for some finite $n \ge 1$; since $\mathrm{Ver}_{p^n}$ is a tensor subcategory of $\mathrm{Ver}_{p^\infty}$ (closed under tensor products, duals, direct sums, and subquotients) and $F$ is exact monoidal, $F$ factors through the finite tensor category $\mathrm{Ver}_{p^n}$. Then 2610.04096 Cor. 4.9 + CF26 Lemma 4.1.3(1) yield T1.
2. **Unproved citation in T1 $\Rightarrow$ BEO (line 313):** [2610.04096.txt](refs/2610.04096.txt#L855-L858) Remark 4.4 asserts without proof that Theorem 4.1(1) extends to categories with finitely many simples and no projectives. However, the proof of Lemma 4.3 ([2610.04096.txt](refs/2610.04096.txt#L822-L826)) explicitly uses the projective cover $P$ of $V_{\max}$ via $\mathrm{Hom}(P, L^{\otimes p^r})$.
   - **Fix:** Note that Lemma 4.3 carries over by replacing $\mathrm{Hom}(P, -)$ with $\omega_{V_{\max}}(-) = \mathrm{Hom}_{\mathrm{Ind}\,\mathcal{C}}(-, I(V_{\max}))^*$ (which is exact of dimension $[- : V_{\max}]$) via CF26 Prop. 5.2.3, and using CEO24 Lemma 8.2.2 + Remark 8.2.3 ([2306.09745.txt](refs/2306.09745.txt#L1556-L1572)) together with CEO23 Thm 1.1 to see that $\mathcal{C}_{\mathrm{ex}}$ is a Serre subcategory fibering over $\mathrm{Ver}_p$. Also for $p > 2$, $\mathrm{Ver}_p \boxtimes \mathrm{Ver}_{p^r} \to \mathrm{Ver}_{p^r}$ directly ($n = r$).
3. **Remark on the unipotent case (line 315):** The attempt writes *"I found no simplification of (F1) in this case."* While not a mathematical error, it misses that for $p > 2$, every tensor category with $\mathbf{1}$ as its only simple object is already known to be Tannakian (Coulembier–Etingof, appendix to arXiv:1901.00528, Thm 7.1), hence Frobenius exact, so T1 holds at $r = 1$ and (F1) holds at $n = p$.

---

### Item 9 — Sanity Checks §7 (**WRONG**)

- **False claim in §7.1 (line 345):** In the sanity check for $\mathrm{Rep}\,\mathbb{G}_a$ ($p > 2$), the attempt asserts:
  > *"(b) holds for every $n \ge 2$, consistent with Theorem C."*
  - **Why it is wrong (counterexample):** For $p > 2$ and any $2 \le n < p$ (e.g., $n = 2$), $p \nmid n!$, so $kS_n$ is **semisimple** by Maschke's theorem. Therefore **every** $kS_n$-module—in particular $M_n = k[x_1, \dots, x_n]$—is projective over $kS_n$! Thus the condition "$M_n$ is not a projective $kS_n$-module" fails for all $2 \le n < p$.
  - **Fix:** Replace "$n \ge 2$" with "$n \ge p$" (when $p \mid |S_n|$, the trivial direct summand $k \cdot 1 \subset M_n$ is non-projective, with minimal $n_0 = p$ corresponding to $r = 1$, matching step C.3).
- **Other checks and minor slips in §7:**
  - The rest of §7.1 ($\mathrm{Rep}\,\mathbb{G}_a$ generated by the 2-dim rep, $I = k[x]$, $\mathrm{Ext}^1(k,k)$ infinite-dimensional, $Z_d = k[x]_{<d}$, (A4)–(A6), and faithfulness of $kS_n$ on $k[x_1,\dots,x_n]$) is **correct** (minor wording slip in line 340: $\mathrm{Stab}(a)$ is *conjugate* to a proper Young subgroup).
  - §7.2 (finite group schemes and $\mathrm{Ver}_{p^2}$) is **correct** (minor nitpick in line 364: the finite-dimensional case of Chouinard's theorem—the restriction of (BB1) to finite-dimensional modules—is still used in 2610.04096 Lemma 4.8).
  - §7.3 ($\mathrm{Ver}_{p^2} \boxtimes \mathrm{Rep}\,\mathbb{G}_a$) is **correct**, except line 374 has a notation typo `C ⊠ (restriction to α_p)` instead of `Ver_{p^2} ⊠ (restriction to α_p)`.

---

### Minor Notes on CORRECT Items (Items 1, 3, 5, 7)

- **Item 1 (A.1–A.4):** All citations match `refs/` (`CF26` Thm 2.2.1, Prop 5.2.3, §3.2.2; `CEO23` §2.5). In A.3, line 74's observation that $I \otimes Z$ is injective is true but unused—line 75 only needs $I$ itself to be injective to split $I \otimes u_Z : I \hookrightarrow I \otimes Z$. In A.4 (line 85), passing to $\mathrm{Ind}$ is implicitly applied to the non-additive functor $X \mapsto \mathrm{Res}\,\omega_0(X^{\otimes n})$, which is valid since $\mathrm{Ind}$ is the free cocompletion under filtered colimits for arbitrary functors.
- **Item 3 (Lemma S):** All steps are valid; in particular, in the Steinberg-block step, the block idempotent $e \in Z(\mathrm{Dist}(G_{r-1}))$ is fixed *scheme-theoretically* by $\mathrm{SL}_2$ (not just by $\mathrm{SL}_2(k)$) because the scheme of central idempotents of a finite-dimensional algebra is finite étale ($2e-1$ is invertible since $(2e-1)^2=1$ in any characteristic), so $eT_j$ is genuinely a rational $\mathrm{SL}_2$-summand.
- **Item 5 (Theorem B):** All steps (B.1–B.6) are valid. Note that $S_m \subset U \subset \mathbb{A}^r$ is $k^\times$-invariant (scaling $\lambda \mapsto c\lambda$ conjugates $\iota_\lambda$ by a diagonal matrix in $\mathrm{SL}_2(k)$), so descending from $U(k)$ to $\mathbb{P}^{r-1}_f(k)$ preserves constructibility and intersections cleanly.
- **Item 7 (§6.2):** The inequalities $\dim \mathrm{End}_{\mathcal{C}}(Y) = \dim\mathrm{Hom}_{\mathcal{C}}(\mathbf{1}, Y \otimes Y^*) \le \mathrm{length}(Y \otimes Y^*) \le \mathrm{FPdim}(Y)^2$ and resulting bound $\mathrm{FPdim}\,Z(n) \ge (n!)^{1/(2n)} \sim \sqrt{n/e}$ are completely valid (and note that in $\mathrm{Rep}\,\mathbb{G}_a$, $kS_n$ acts faithfully on $k[x_1,\dots,x_n]$ via the $n!$ distinct translates of $x_1^0 x_2^1 \cdots x_n^{n-1}$). Minor wording slip in line 298: $g_I(1)$ spans the *socle* of the direct summand $P_0(n') \subset M_{n'}$, rather than generating $P_0(n')$.

---

## 3. Overall Judgement on Theorems A, B, and C

- **Theorem A: Accept with minor changes.**
  All equivalences `(A1) ⇔ (A2) ⇔ (A3) ⇔ (A4) ⇔ (A5) ⇔ (A6)` are true. Moreover, the conditional hedge on `(A6) ⇒ (A5)` (*"given Lenzing's theorem"*) should be **removed**, as it admits either a short direct proof using nilpotency of $\mathrm{rad}\,\mathrm{End}_E(T_{\mathrm{np}})$ and $\mathrm{Tor}_1^{kE}(k,-)=0$, or a 6-line self-contained proof of the finite-dimensional case of Lenzing. Fix Lemma A.5(d) by replacing CF26 §2.3.1's misprinted `i + j > 2p^r − 2` with `i + j ≥ 2p^r − 2` (or full faithfulness on $\mathrm{Tilt}_r\,\mathrm{SL}_2$), restore $\bar\lambda$ in A.5(a) and A.8, and fix the typos in A.5(e),(g) and Corollary A′.
- **Theorem B: Accept as stated.**
  The theorem and its proof (B.1–B.6) are completely rigorous. (Optionally add one sentence noting $k^\times$-invariance of $S_m \subset U$ when passing between $U(k)$ and $\mathbb{P}^{r-1}_f(k)$.)
- **Theorem C: Accept with minor changes** (conditional on (BB1), (BB2), and scalar extension (BB4), with (BB3) removed).
  Statements 1, 2, and 3 are all true and well-proved once (BB4) is amended to include $K \otimes I(L) \cong I(K \otimes L)$ (or the 3-line proof of this is included in C.4), the 1-line check for enlarging $K$ to be uncountable is added to C.4, $\bar\mu$ is restored in the gloss of (BB2), and (BB3) is dropped. (Also fix the error in §7.1 line 345 and the minor omissions in §6.3.)

---

## 4. Overlap with Existing Literature

- **Reduction to monomorphisms out of $\mathbf{1}$ (A.1) and Corollary A′ ($r=1$):** Already in [CEO23](refs/2107.02372.txt#L435-L449) Prop. 3.4(4) (and Coulembier, *Tannakian categories in positive characteristic*, Duke Math. J. 169, 2020), as the attempt notes.
- **Lemma S:** Follows directly from standard results on $\mathrm{SL}_2$-tilting modules and Frobenius kernels (Donkin's tilting tensor product formula; Jantzen, *Representations of Algebraic Groups*, Part II, Ch. 6, 10, E).
- **Lenzing's theorem (A.8 / BB3):** Standard in infinite-dimensional representation theory (Lenzing, LNM 1006, 1983; Bass's characterization of perfect rings, Trans. AMS 95, 1960).
- **B.5 Lemma:** Standard algebraic geometry (an irreducible variety over an uncountable algebraically closed field is not a countable union of proper closed subsets).
- **C.2–C.3 (Young decomposition and reduction to $E_r$):** Direct infinite-dimensional analogues of [2610.04096.txt](refs/2610.04096.txt#L898-L926) Lemma 4.8 (and `[Cou26b, Lemma 3.2.4]` cited there), combined with Chouinard's theorem for arbitrary modules (Chouinard, J. Pure Appl. Algebra 7, 1976).
- **Detection of projectivity for infinite-dimensional $kE$-modules (BB2):** Standard support theory for infinitely generated modules (Benson–Carlson–Rickard, Math. Proc. Camb. Phil. Soc. 120, 1996; Friedlander–Pevtsova, Duke Math. J. 139, 2007; Benson–Iyengar–Krause–Pevtsova, arXiv:1510.06773).
- **Equivalence T1 $\Leftrightarrow$ BEO for f.g. categories with finitely many simples ($p > 2$) (§6.3):** Implicit in [2610.04096.txt](refs/2610.04096.txt#L855-L858) Remark 4.4 + Cor. 4.9 + CF26 Lemma 4.1.3(1).
- **Unipotent case (§6.3 line 315):** Known to be Tannakian for $p > 2$ (Coulembier–Etingof, appendix to arXiv:1901.00528, Thm 7.1).
- **What appears genuinely new relative to `refs/`:** The split-monomorphism criterion (Lemma A.5) combined with the ind-injective hull $I(\mathbf{1})$ to obtain the finite-level criterion (A4), the constructibility + uncountability argument (Theorem B), and its use in Theorem C (C.4–C.5) to bypass non-closed $\pi$-support points of the infinite-dimensional module $M_{p^r}$.
