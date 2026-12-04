# Referee report: Tr_6 in degree 36 (Gemini, gemini-4-neon-xhigh via the Antigravity CLI, 3 December 2026)

The referee was given `lambda_transfer.py` (before the changes it suggested), `ext.py`, the degree-36 README sections, and excerpts of arXiv:2507.10108 (the transfer formula) and arXiv:2509.09455 (the conjecture on t), but not the data files. It ran the code and its own checks. Reproduced verbatim except that local file links are replaced by file names.

**Follow-up (Claude).** Suggestions 3 and 5 were adopted: `validate` now compares H(Lambda) with ext.py for s <= 6 and stems <= 36, runs the left-multiplication failure test and a GL_k-invariance test; `36` now checks the data files, asserts cycles for all GL images (including the reversal of the variables, i.e. another peeling order) and checks the spike classes. Its check 1 came out differently from its guess: no spike monomial occurs in zeta_1 or zeta_2 (so all spike classes are zero in the coinvariants; consistent, but it does not single out e_1), and neither zeta has a monomial with all exponents odd, so both lie in the kernel of Kameko's map. Check 4: dim (QP_6)_36^GL_6 = 2 is computed by rank6_36.py (and stated by Phuc); weight vectors are compared left-lexicographically as Python tuples. An independent re-implementation was run separately (see gemini-tr6-independent.md if present).

---

### 1. Lambda algebra (`lmul`, `rmul`, `d`, `homology`) — **Verdict: OK**

- **Relation and differential:** `lambda_transfer.py` uses the standard BCQRS/Ravenel convention (admissible words satisfy $2i_j \ge i_{j+1}$):
  $$\lambda_i\lambda_{2i+1+n} = \sum_{j \ge 0} \binom{n-j-1}{j} \lambda_{i+n-j}\lambda_{2i+1+j} \quad (i, n \ge 0), \qquad d(\lambda_n) = \sum_{j \ge 1} \binom{n-j}{j}\lambda_{n-j}\lambda_{j-1},$$
  where the combinatorial convention $\binom{a}{b}=0$ for $a<0$ gives $\lambda_i\lambda_{2i+1}=0$ at $n=0$. (This is exact as the opposite algebra $(A^!)^{\mathrm{op}}$ of Priddy's Koszul dual of the Steenrod algebra $\mathcal{A}$, with $\lambda_{k-1} \leftrightarrow (\mathrm{Sq}^k)^*$.)
- **Binomial test and reduction:** ``odd`` is exact mod 2 by Lucas's theorem (`(b & ~a) == 0` with `a, b >= 0` implies $0 \le b \le a$).
  - ``lmul`` terminates and is exact by induction on $(\operatorname{len}(J),\, (i+\sum J) - i)$: total stem is conserved and $i + n - j > i$ strictly since $0 \le j \le n-1$ (and for $n=0$, `range(0)` yields $0$).
  - ``rmul`` terminates and is exact by induction on $(\operatorname{len}(K), m)$: every $(a,b)\in\mathrm{lmul}(K[-1],(m,))$ has $b = 2K[-1]+1+j < 2K[-1]+1+n = m$ strictly (since $j \le (n-1)/2 < n$).
  - ``reduce_word``, ``d``, ``Elim``, and ``homology`` are sound (including `Elim.reduce(..., full=True)` and boundary cases $n=0$, $s=1$).
- **Independent checks run:** verified associativity and `lmul`/`rmul`/`reduce_word` agreement ($a,b,c < 12$), $d^2=0$ ($n \le 30$), Leibniz compatibility on Adem relations ($i<10, n<15$), `python3 lambda_transfer.py validate` (passed in 27s), and cross-checked $H^6(\Lambda)_n$ against `ext.py` (`ext.resolve(6, 42)` took 1.6s): exact match for stems $0..25$ and stem $36$ ($\dim \mathrm{Ext}_{\mathcal{A}}^{6,42} = 1$).

---

### 2. The chain-level transfer and convention dictionary — **Verdict: OK**

- **Word reversal is the exact dictionary:** Let $\Lambda^{\mathrm{op}}$ be the Wang/Priddy/Chơn–Hà convention (admissible: $i_j \le 2i_{j+1}$, relation $\lambda_k * \lambda_\ell = \sum_t \binom{t-\ell-1}{2t-k}\lambda_{k+\ell-t} * \lambda_t$ for $k > 2\ell$, differential $d^{\mathrm{op}}(\lambda_k) = \sum_{t\ge 0}\binom{k-1-t}{t+1}\lambda_t * \lambda_{k-1-t}$).
  *(Note: `source_formula_2507.10108.tex` has two typos in stating $\Lambda^{\mathrm{op}}$: eq. (ct1) prints $\lambda_{k+\ell-t}\lambda_\ell$ instead of $\lambda_{k+\ell-t}\lambda_t$, and eq. (ct2) prints the Ravenel-order $\lambda_{k-1-t}\lambda_t$ instead of $\lambda_t\lambda_{k-1-t}$, which in $\Lambda^{\mathrm{op}}$ would give $d(\lambda_2)=\lambda_1*\lambda_0=0$. The code does not inherit either typo.)*
  Reversing words $\mathrm{rev}(\lambda_{i_1}*\cdots*\lambda_{i_s}) = \lambda_{i_s}\cdots\lambda_{i_1}$ is a bijective algebra anti-isomorphism AND an exact chain isomorphism $(\Lambda^{\mathrm{op}}, d^{\mathrm{op}}) \xrightarrow{\cong} (\Lambda^{\mathrm{Rav}}, d^{\mathrm{Rav}})$ (characteristic 2, no signs in the Leibniz rule). It induces the canonical algebra isomorphism $H^*(\Lambda^{\mathrm{op}})\xrightarrow{\cong} H^*(\Lambda^{\mathrm{Rav}})$ (and $\Lambda$ has no nontrivial bigraded algebra automorphisms since each $\Lambda^{1,i}=\mathbb{F}_2\lambda_i$ is 1-dimensional; in 1-dimensional $\mathrm{Ext}^{6,42}=\mathbb{F}_2 t$, any isomorphism is the identity anyway).
- **Direct first-principles verification of ``phi`` as Singer's transfer:**
  For any right $\mathcal{A}$-module $M$, the Priddy Koszul complex $M \otimes \Lambda^{\mathrm{Rav}}$ with differential
  $$d(m \otimes \lambda_I) = \sum_{j \ge 1} (m\,\mathrm{Sq}_*^j) \otimes (\lambda_{j-1}\cdot \lambda_I) + m \otimes d^{\mathrm{Rav}}(\lambda_I)$$
  is a right $\Lambda^{\mathrm{Rav}}$-DG-module computing $\mathrm{Ext}_{\mathcal{A}}^*(\mathbb{F}_2, M) \cong \mathrm{Ext}_{\mathcal{A}}^*(M^*, \mathbb{F}_2)$ (with $H^0 = P_{\mathcal{A}} M$). Dualizing Singer's defining short exact sequence $0 \to P_1 \to \widehat{P}_1^{\ge -1} \to \Sigma^{-1}\mathbb{F}_2 \to 0$ gives $0 \to \Sigma^{-1}N \to \widehat{M}_1^{\ge -1}\otimes N \to M_1\otimes N \to 0$. Because $(a_1^{(t_1)})\mathrm{Sq}_*^{t_1+1} = a_1^{(-1)}$, the snake-lemma connecting homomorphism sends
  $$(a_1^{(t_1)} \otimes y) \otimes \lambda_I \;\longmapsto\; \sum_{i \ge t_1} (y\,\mathrm{Sq}_*^{i-t_1}) \otimes (\lambda_i \cdot \lambda_I).$$
  Because subsequent connecting homomorphisms multiply on the *left* (right $\Lambda^{\mathrm{Rav}}$-linearity), peeling off $a_1^{(t_1)}$ first leaves $\lambda_{i_1}$ on the *right*:
  $$\varphi_k^{\mathrm{Rav}}(a_1^{(t_1)}\cdots a_k^{(t_k)}) = \sum_{i \ge t_1} \varphi_{k-1}^{\mathrm{Rav}}\!\big((a_2^{(t_2)}\cdots a_k^{(t_k)})\,\mathrm{Sq}_*^{i-t_1}\big)\cdot \lambda_i,$$
  which is literally `phi` (and is literally $\mathrm{rev}\circ\varphi_k^{\mathrm{op}}$; verified term-by-term in Python against an independent $\Lambda^{\mathrm{op}}$ implementation for $k=1..4, n<10$). Also verified in Python: `phi` is $\mathrm{GL}_k$-invariant on homology ($k=2,3,4, n<10$), satisfies exact chain-level Kameko/$\mathrm{Sq}^0$ compatibility $\varphi_k(a^{(2T+1)}) = \mathrm{Sq}^0(\varphi_k(a^{(T)}))$, and peeling `T[-1]` instead of `T[0]` gives the same homology class (conjugate by a permutation in $\mathrm{GL}_k$).
- **Could a wrong convention still pass every validation listed?**
  - **Every plausible convention error fails `validate` immediately:**
    - Multiplying by $\lambda_i$ on the left in $\Lambda^{\mathrm{Rav}}$ fails the cycle test at $(k,n)=(2,3)$: $a_1^{(1)}a_2^{(2)}+a_1^{(2)}a_2^{(1)} \mapsto \lambda_1\lambda_2$ with $d(\lambda_1\lambda_2)=\lambda_1^2\lambda_0\neq 0$. *(Minor docstring inaccuracy at `lambda_transfer.py`: `validate` verifies right-multiplication gives cycles, but does not actually execute a left-multiplication failure test.)*
    - Mixing $\Lambda^{\mathrm{op}}$ relations with Ravenel's differential fails $H(\Lambda)=\mathrm{Ext}$ at $(s,n)=(2,1)$.
    - Replacing $\mathrm{Sq}_*^j$ by $\chi(\mathrm{Sq}^j)_*$ fails the cycle test at $(k,n)=(2,7)$.
    - Replacing $\binom{t-j}{j}$ by $\binom{t}{j}$ fails immediately at $k=2, n=2$.
  - **Harmless variations** (peeling variables in another order, or using $\Lambda^{\mathrm{op}}$ consistently with left-multiplication and $d^{\mathrm{op}}$) pass because they induce the exact same map $\mathrm{Tr}_k$ on homology.
  - **Residual limitation of `validate` itself:** `validate` does not cross-check $H^6(\Lambda)$ against `ext.py` (only $s\le 5, n\le 24$), checks $k=4,5,6$ only in 1-dimensional Ext bidegrees (and $k=6$ only up to stem 17), and does not test $\mathrm{GL}_k$-invariance inside `validate`. Thus `validate` alone would not rule out a bug confined strictly to $k \ge 6, n > 17$; confidence comes from the first-principles proof above together with the fact that the recursion is uniform in $(k,n)$ and $k=3, n=40$ already exercises stems up to 40 and $\mathrm{Sq}_*^{16}$.

---

### 3. Dual Steenrod action and primitivity test — **Verdict: OK**

- **Dual action:** From $\mathrm{Sq}^j(x^n) = \binom{n}{j}x^{n+j}$, pairing with the dual basis $a^{(t)}$ gives
  $$\langle (a^{(t)})\mathrm{Sq}_*^j, x^n\rangle = \binom{n}{j}\delta_{t,n+j} = \binom{t-j}{j}\delta_{t-j,n} \implies (a^{(t)})\mathrm{Sq}_*^j = \binom{t-j}{j} a^{(t-j)},$$
  which vanishes whenever $2j > t$. *(Note: `source_formula_2507.10108.tex` has a typo omitting `-j` in the superscript, corrected in its eq. (ct3) and in the code.)* By the Cartan formula, ``sqstar`` is exact, generates distinct tuples (no duplicate mod-2 issues), and satisfies the right-module Adem relations (verified in Python for $a,b < 8$).
- **Primitivity test:** Since $\mathcal{A}$ is generated by $\{\mathrm{Sq}^{2^r} : r \ge 0\}$, the augmentation ideal satisfies $\mathcal{A}^+ = \sum_{r\ge 0}\mathrm{Sq}^{2^r}\mathcal{A}$, so $x \in H_n(BV_k)$ is $\mathcal{A}$-annihilated iff $x\,\mathrm{Sq}_*^{2^r} = 0$ for all $r \ge 0$. By instability of $P_k$ (equivalently $2j_m \le t_m \Rightarrow 2j \le n$), $\mathrm{Sq}_*^j$ vanishes identically on $H_n(BV_k)$ for $2j > n$, so checking `2 * j <= n` ($j = 1,2,4,8,16$ at $n=36$) in ``is_primitive`` and ``primitives`` is exact for homogeneous inputs.
- **Minor code caveat:** ``is_primitive`` sets `n = sum(next(iter(X)))`, implicitly assuming all tuples in `X` have the same degree and length; `degree36` never explicitly asserts `len(t) == 6 and sum(t) == 36` on the loaded files.

---

### 4. Logic of the dual basis and transfer conclusions — **Verdict: OK** *(with an explicit distinction between unconditional and conditional parts)*

- **Dual basis:** Over $\mathbb{F}_2$, given $f_a(\zeta_b) = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, setting $e_1 = f_1 + f_2$ and $e_2 = f_2$ yields $e_a(\zeta_b) = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$. Let $V = (QP_6)_{36}$ and $G = \mathrm{GL}_6(\mathbb{F}_2)$; then $V^* = P_{\mathcal{A}} H_{36}(BV_6)$, and the canonical finite-dimensional pairing $(V^*)_G \times V^G \to \mathbb{F}_2$, $\langle [f], v\rangle = f(v)$, is well-defined and non-degenerate. **Provided** $[\zeta_1],[\zeta_2]$ actually form a *basis* of $V^G = (QP_6)_{36}^{\mathrm{GL}_6}$ (in particular, both are genuinely $\mathrm{GL}_6$-invariant and $\dim V^G = 2$), $\dim (V^*)_G = 2$ and the coinvariant classes $[e_1] = [f_1 + f_2]$, $[e_2] = [f_2]$ are **uniquely** the dual basis of $[\zeta_1], [\zeta_2]$.
- **Ontoness ($t \in \mathrm{im}\,\mathrm{Tr}_6$):** **Unconditional on $\zeta_1, \zeta_2$ or $\dim V^G = 2$.** Once $f_2 \in P_{\mathcal{A}} H_{36}(BV_6)$ maps to a non-boundary cycle $\varphi_6(f_2)$ in $H^6(\Lambda)_{36} = \mathrm{Ext}_{\mathcal{A}}^{6,42} \cong \mathbb{F}_2\cdot t$, its homology class must equal the unique nonzero element $t$, so $\mathrm{Tr}_6([f_2]) = t$ and $\mathrm{Tr}_6$ is onto.
- **$\mathrm{Tr}_6(e_1)=0$, $(\varepsilon_1,\varepsilon_2)=(0,1)$, and $\dim \ker \mathrm{Tr}_6 = 1$:** Since $\varphi_6(f_1+f_2)$ is a boundary, $\mathrm{Tr}_6([f_1+f_2])=0$. Together with $\mathrm{Tr}_6([f_2]) = t$, **conditional on $[\zeta_1],[\zeta_2]$ being a basis of $(QP_6)_{36}^{\mathrm{GL}_6}$**, this gives $\mathrm{Tr}_6(e_1)=0$, $\mathrm{Tr}_6(e_2)=t$, $(\varepsilon_1,\varepsilon_2)=(0,1)$, and $\ker\mathrm{Tr}_6 = \mathbb{F}_2 e_1$ (1-dimensional). Note that if $\dim(QP_6)_{36}^{\mathrm{GL}_6}$ were $>2$, ontoness would survive, but $\dim\ker\mathrm{Tr}_6$ would be $>1$ and $e_a(\zeta_b)=\delta_{ab}$ would no longer uniquely determine $[e_1],[e_2]$ in $(V^*)_G$.

---

### 5. What could still make the conclusion wrong, and specific checks to run — **Verdict: UNSURE** *(for the full claim without the omitted data/scripts)*

The algebra and chain-level transfer engine in `lambda_transfer.py` and `ext.py` check out completely. What could still invalidate part or all of the claim lies in the **uninspected external inputs and a few defensive gaps**:

1. **Missing data files and unexecuted `degree36` / certificates:** `data/phuc36_dual.txt`, `data/phuc36_zeta.txt`, `data/tr6_36_boundary.txt`, and `data/tr6_36_cocycle.txt` were not provided. Also, ``read_blocks`` + `set(...)` (`L257–L258`) silently deduplicates repeated lines rather than adding mod 2, and never checks `len(t) == 6 and sum(t) == 36` on every tuple.
2. **Uncertified upper bound $\dim (QP_6)_{36}^{\mathrm{GL}_6} \le 2$:** Per `readme_excerpt.md`, `verify_rank6.py` certifies invariance and independence ($\dim \ge 2$), while $\dim \le 2$ rests solely on the uninspected `rank6_36.py` and Phúc's paper. A missed third invariant would break both "one-dimensional kernel" and the unique identification of $(\varepsilon_1,\varepsilon_2)$.
3. **Invariance certificate modulo Singer's criterion:** `readme_excerpt.md` states `phuc36_invariance.txt` checks $g(\zeta_i)+\zeta_i$ is hit *modulo monomials below the minimal spike weight $(4,2,1,1,1)$*. That $(4,2,1,1,1)$ really is the left-lexicographically minimal spike weight vector of degree 36 ($\mu(36)=4$, spike $x_1^{31}x_2^3x_3x_4$) is true, so Singer's criterion applies — *provided* `verify_rank6.py` computes binary weight vectors and compares them strictly (`<`) in **left**-lexicographic order. A bug there could allow a non-invariant $\zeta_i$, invalidating the coinvariant pairing.
4. **Labeling / transcription match with Phúc `arXiv:2509.09455v12`:** Swapping $\zeta_1 \leftrightarrow \zeta_2$ or mis-transcribing either polynomial would flip $(\varepsilon_1,\varepsilon_2)$ to $(1,0)$ or corrupt the pairing. Note also that `source_conjecture_2509.09455.tex` does not include the proposition defining $\zeta_1, \zeta_2, \varepsilon_1, \varepsilon_2$.
5. **Minor omission in the $\mathrm{GL}_6$ check (`L275–L281`):** For each `gf`, the code checks `is_primitive(gf)` and `r != 0`, without asserting `not d_elt(phi_elt(gf))` (a non-cycle also has `r != 0`).

#### Specific additional checks to run before accepting the full claim

1. **Direct spike / Kameko check on `phuc36_zeta.txt` (fast, conceptual cross-check of $\varepsilon_1=0$ and $\zeta_1/\zeta_2$ labeling):**
   In degree $15$ ($36 = 2\cdot 15 + 6$), direct computation here gave $\dim(QP_6)_{15}^{\mathrm{GL}_6} = 1$, dual to the single spike $s_{15} = a_1^{(15)}$ (which maps to $h_0^5 h_4$). Under the $\mathrm{GL}_6$-equivariant Kameko up-map $a^{(I)} \mapsto a^{(2I+1)}$, $s_{15}$ maps to the single degree-36 spike $s_{36} = a_1^{(31)}a_2^{(1)}a_3^{(1)}a_4^{(1)}a_5^{(1)}a_6^{(1)}$, whose transfer is $\mathrm{Sq}^0(h_0^5 h_4) = h_1^5 h_5 = 0$ (explicitly, $\varphi_6((1,1,1,1,1,31)) = \lambda_{31}\lambda_1^5 = d(\lambda_{31}\lambda_2\lambda_2\lambda_1\lambda_1)$). More generally, **all 7** degree-36 spike orbits `(31,3,1,1,0,0)`, `(31,1,1,1,1,1)`, `(15,15,3,3,0,0)`, `(15,15,3,1,1,1)`, `(15,7,7,7,0,0)`, `(15,7,7,3,3,1)`, `(7,7,7,7,7,1)` are primitive and map to $0$ under $\mathrm{Tr}_6$ (verified directly in Python). Therefore, under $(\varepsilon_1,\varepsilon_2)=(0,1)$:
   - Check that **no spike monomial appears in `zeta_2`** ($s(\zeta_2)=0$ for every spike $s$; any spike in `zeta_2` would contradict $\varepsilon_2=1$!).
   - Check whether $x_1^{31}x_2 x_3 x_4 x_5 x_6$ appears in `zeta_1` (confirming $\widetilde{\mathrm{Sq}}^0_*([\zeta_1])\neq 0$, hence $[s_{36}] = e_1$ in coinvariants — giving a 1-line independent proof of $\mathrm{Tr}_6(e_1)=0$ and confirming $\zeta_1, \zeta_2$ are not swapped!).
2. **Independent certificate checker in $\Lambda^{\mathrm{op}}$:** Write a tiny standalone verifier implementing $\Lambda^{\mathrm{op}}$ ($i_j \le 2i_{j+1}$, left-multiplication $\varphi_6^{\mathrm{op}}$, $d^{\mathrm{op}}$) from scratch and check on the actual data files that:
   - `f_1, f_2, zeta_1, zeta_2` have no duplicate lines and every tuple has length $6$, non-negative entries, sum $36$;
   - `is_primitive(f_1)` and `is_primitive(f_2)` hold and $f_a(\zeta_b) = [[1,1],[0,1]]$;
   - `d^{\mathrm{op}}(\mathrm{rev}(z)) == \varphi_6^{\mathrm{op}}(f_1+f_2)$ for `data/tr6_36_boundary.txt`;
   - `rev(c)` from `data/tr6_36_cocycle.txt` vanishes on $d^{\mathrm{op}}(w)$ for all $10{,}651$ admissible words $w \in \Lambda^{\mathrm{op}}_{5,37}$, and $\mathrm{rev}(c)(\varphi_6^{\mathrm{op}}(f_2)) = 1$.
3. **Tighten `degree36` and `validate`:**
   - In `lambda_transfer.py`, also assert `not d_elt(yg)`, check `g(e_1)` maps to a boundary (`r == 0`), check `(g^* f_a)(\zeta_b) == f_a(\zeta_b)` for each generator $g$, and evaluate `phi` with a different variable peeling order (e.g. `T[-1]`) on `e_1` and `f_2`.
   - In `validate`, add $H^6(\Lambda)_n = \mathrm{Ext}^{6,6+n}$ against `ext.py` up to $n = 36$ (already verified here for $n \le 25$ and $n=36$ in 8s) and a $\mathrm{GL}_k$-invariance test on homology.
4. **Audit the omitted invariant-side scripts and source text:** Inspect `verify_rank6.py` (specifically its weight-vector comparison for Singer's criterion), `rank6_36.py` (for the upper bound $\dim(QP_6)_{36}^{\mathrm{GL}_6} \le 2$), and compare `data/phuc36_zeta.txt` verbatim against `arXiv:2509.09455v12`.
