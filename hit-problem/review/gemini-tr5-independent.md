# Independent computation: Tr_5 in degrees 20, 44 and 92 (Gemini, gemini-4-neon-xhigh via the Antigravity CLI, 4 December 2026)

Gemini was given, for n = 20, 44 and 92, our A-annihilated element f and invariant q (from `fast/inv/`, as
written by `fast/transfer_fast.py 5 N domain`), an excerpt of the TeX source of arXiv:2507.10108 with the recursive form of Chơn and Hà's
transfer formula, and the question: is Tr_5(f) zero or nonzero? It was told Sum's Conjecture 1.7 and that the domain
is one-dimensional in these degrees (which it took as given), but no answer. It wrote its own lambda algebra, transfer
and minimal resolution in Python, chose the ordering of Λ by tests, and did not see this folder's code. It found
Tr_5(f) = h_0 g_d ≠ 0 in all three degrees, with explicit chains c_n such that δ(c_n) = φ_5(f) + λ_0 g_d, and
dim Ext^{5,97} = 1 from its own minimal resolution. Its section 1 questions three formulas in the excerpt; they appear
as quoted in the paper's TeX source. Its code is not reproduced here. Below: its closing message (the first lines are
progress notes), then its full report, verbatim except that local file links are replaced by file names.

---

I am running the degree $n = 92$ boundary check for $\mathrm{Tr}_5(f)$ in the background (20,000 of 29,039 basis words of $\Lambda^{4, 97}$ processed so far at ~253 MB RSS); waiting for it to finish.
The $n = 20$ and $n = 44$ computations finished quickly (finding $\dim \mathrm{Ext}^{5, 49} = 1$, $h_0 g_2 \ne 0$, and $\mathrm{Tr}_5(f) = h_0 g_2$), and $\mathrm{Ext}^{4, 96}$ is currently finishing in the background; waiting for completion.
All independent cross-checks passed, including explicit bounding chains proving $\mathrm{Tr}_5(f_n) = h_0 g_i$ for $n = 20, 44, 92$. Now waiting for the fast Steenrod minimal resolution (`steenrod_ext_fast.py`) to finish computing $\dim \mathrm{Ext}^{s, t}$ through $(5, 97)$.
Waiting for the 20-$GL_5$-transvection check on $f_{92}$ and the Steenrod minimal resolution (`steenrod_ext_fast.py`) through $(5, 97)$ to finish.
All 20 elementary $GL_5(\mathbb{F}_2)$ transvections on $f_{92}$ passed (preserving primitivity and $(g_* f_{92})(q_{92}) = 1$). Waiting for the Steenrod minimal resolution through $(5, 97)$ to finish.
All computations have been carried out from scratch using pure Python (standard library only, peak RSS $\le 702\text{ MB}$) and are documented in full in `out_report.md`.

### Summary of Findings

| $n$ | Bidegree | $f$ $\mathcal{A}$-annihilated | $f(q)$ | $\dim \mathrm{Ext}^{4, 4+n}$ | $\dim \mathrm{Ext}^{5, 5+n}$ | $h_0 g_i \ne 0$ | $\mathrm{Tr}_5(f)$ | Class detected |
|---:|---:|:---:|---:|---:|---:|:---:|:---:|:---:|
| $20$ | $(5, 25)$ | Yes | $1$ | $1$ ($g_1$) | $1$ | Yes | **Nonzero** | $h_0 g_1$ |
| $44$ | $(5, 49)$ | Yes | $1$ | $1$ ($g_2$) | $1$ | Yes | **Nonzero** | $h_0 g_2$ |
| $92$ | $(5, 97)$ | Yes | $1$ | $1$ ($g_3$) | $1$ | Yes | **Nonzero** | $h_0 g_3$ |

- **Main answer:** $\mathrm{Tr}_5(f)$ is **nonzero** in all three degrees $n = 20, 44,$ and $92$, and in each case $\mathrm{Tr}_5(f_n) = h_0 g_i$ generates the one-dimensional group $\mathrm{Ext}_{\mathcal{A}}^{5, 5+n}(\mathbb{F}_2, \mathbb{F}_2)$. This **refutes N. Sum's Conjecture 1.7** (arXiv:2408.06669v3) in both $n = 44$ and $n = 92$: both $h_0 g_2 \in \mathrm{Ext}^{5, 49}$ and $h_0 g_3 \in \mathrm{Ext}^{5, 97}$ are nonzero and lie in $\mathrm{im}(\mathrm{Tr}_5)$.
- **Convention & `.tex` issues:** In `source_formula_2507.10108.tex`, Eq. (1) has a typo ($\lambda_\ell \to \lambda_t$), line 35 has a typo ($a^{(t)} \to a^{(t-j)}$), and Eq. (2) uses the opposite-algebra differential (`right_adm`, $2i_j \ge i_{j+1}$) relative to Eq. (1), line 13, and Corollary 1 (`left_adm`, $i_j \le 2i_{j+1}$). Using the consistent pair `("left_adm", "left")` (and cross-checking against its opposite-algebra twin `("right_adm", "right")`), all axioms, known $\mathrm{Ext}$ classes, $\mathrm{Tr}_1$–$\mathrm{Tr}_3$ isomorphisms, $\mathrm{Tr}_4$ ($d_0$ detected, $g_1$ not detected), and $\mathrm{Tr}_5$ ($Ph_1$ and $Ph_2$ not detected; $h_0^5, h_0 d_0, h_0^4 h_4, h_1 d_0$ detected) pass.
- **Zero-trust certificates & cross-checks:**
  - Non-boundary certificates $\psi_n \in (\Lambda^{5, 5+n})^*$ (supports of size $22, 124, 591$) directly verified against all basis words of $\Lambda^{4, 5+n}$ (`414`, `3,519`, `29,039`).
  - Explicit bounding chains $c_n \in \Lambda^{4, 5+n}$ ($30, 88, 1{,}290$ terms) directly verified to satisfy $\delta(c_n) = \varphi_5(f_n) + \lambda_0 g_i$.
  - $\dim \mathrm{Ext}^{5, 97} = 1$ established via an independent minimal $\mathcal{A}$-projective resolution in the Milnor basis through $(5, 97)$ (`steenrod_ext_fast.py`, $346.2\text{s}$, $182.7\text{ MB}$ RSS), which matches $\Lambda$ identically across all tested bidegrees.
  - All $GL_5(\mathbb{F}_2)$ generators preserve primitivity of $f_n$, pairing $(g_* f_n)(q_n) = 1$, and cohomology class $[\varphi_5(f_n)]$; an independent forward-spliced transfer implementation agrees identically on $f_{20}, f_{44}, f_{92}$.

### Scripts Created
- `lambda_alg.py`, `transfer.py`
- `test_task1.py`, `test_task2.py`
- `run_task3.py`, `run_task4.py`, `run_task5.py`
- `steenrod_ext_fast.py`, `cross_checks.py`
- Full report: `out_report.md`

---

# Independent Computation of Singer's Algebraic Transfer $\mathrm{Tr}_5$ in Degrees $n = 20, 44, 92$

## Executive Summary

Using independent Python code written from scratch (Python 3.13.7, standard library only; peak memory $\le 702\text{ MB}$, well under the $3\text{ GB}$ limit), we find:

| Internal degree $n$ | Bidegree $(s, t)$ | $f$ $\mathcal{A}$-annihilated? | $f(q)$ | $\dim \mathrm{Ext}_{\mathcal{A}}^{4, 4+n}$ | $\dim \mathrm{Ext}_{\mathcal{A}}^{5, 5+n}$ | $h_0 g_i \ne 0$? | $\mathrm{Tr}_5(f)$ in $\mathrm{Ext}^{5, 5+n}$ | Class detected |
|---:|---:|:---:|---:|---:|---:|:---:|:---:|:---:|
| $20$ | $(5, 25)$ | Yes | $1$ | $1$ ($g_1$) | $1$ | Yes | **Nonzero** | $h_0 g_1$ |
| $44$ | $(5, 49)$ | Yes | $1$ | $1$ ($g_2$) | $1$ | Yes | **Nonzero** | $h_0 g_2$ |
| $92$ | $(5, 97)$ | Yes | $1$ | $1$ ($g_3$) | $1$ | Yes | **Nonzero** | $h_0 g_3$ |

**Main conclusion:** Taking as given that the domain of $\mathrm{Tr}_5$ is one-dimensional in internal degrees $n = 20, 44, 92$, the Singer algebraic transfer $\mathrm{Tr}_5$ is **nonzero (hence an isomorphism)** in all three degrees $n = 20, 44,$ and $92$, detecting $h_0 g_1 \in \mathrm{Ext}^{5, 25}$, $h_0 g_2 \in \mathrm{Ext}^{5, 49}$, and $h_0 g_3 \in \mathrm{Ext}^{5, 97}$, respectively. This **refutes N. Sum's Conjecture 1.7** (arXiv:2408.06669v3) in both $n = 44$ and $n = 92$.

Every claim above is backed by **zero-trust certificates** checked independently of the Gaussian elimination solver:
- Explicit dual functionals $\psi_n \in (\Lambda^{5, 5+n})^*$ satisfying $\psi_n(\varphi_5(f_n)) = 1$ and $\psi_n(\delta(w)) = 0$ for **every** admissible basis word $w \in \Lambda^{4, 5+n}$.
- Explicit bounding chains $c_n \in \Lambda^{4, 5+n}$ satisfying $\delta(c_n) = \varphi_5(f_n) + \lambda_0 g_i$ directly in $\Lambda$, proving $[\varphi_5(f_n)] = h_0 g_i$.
- Complete agreement across two independent transfer implementations (bottom-up recursive Corollary 1 vs. forward-spliced connecting homomorphisms $\Delta$), both opposite-algebra conventions of $\Lambda$, $GL_5(\mathbb{F}_2)$ invariance checks, and an independent minimal $\mathcal{A}$-projective resolution in the Milnor basis computing $\dim \mathrm{Ext}^{s, t}$ through $(5, 97)$.

---

## 1. Convention Choice and Diagnosis of `source_formula_2507.10108.tex`

### Issues identified in `source_formula_2507.10108.tex`
Inspecting `source_formula_2507.10108.tex` from first principles (Koszul duality from the Steenrod algebra $\mathcal{A}$) revealed three errors / mismatches:

1. **Typo in Eq. (1) (line 6):**
   $$\lambda_k \lambda_\ell = \sum_{t \ge 0} \binom{t - \ell - 1}{2t - k} \lambda_{k+\ell-t} \lambda_\ell$$
   The last factor $\lambda_\ell$ breaks internal degree homogeneity ($k + 2\ell - t \ne k + \ell$); it must be $\lambda_t$, valid for $k > 2\ell$.
2. **Opposite-algebra mismatch in Eq. (2) (line 10):**
   Eq. (1) [fixed], the admissibility condition on line 13 ($i_j \le 2i_{j+1}$), and Corollary 1 / the explicit $k=3$ formula (lines 31, 50–84) all belong to the **left-admissible** convention (`left_adm`), where $\lambda_1 \lambda_0 = 0$ and $\delta(\lambda_2) = \lambda_0 \lambda_1$. However, Eq. (2) writes
   $$\delta(\lambda_k) = \sum_{t \ge 0} \binom{k - 1 - t}{t + 1} \lambda_{k - 1 - t} \lambda_t,$$
   which belongs to the **opposite** algebra (`right_adm`, $2i_j \ge i_{j+1}$). Pairing Eq. (2) with Eq. (1) gives $\delta(\lambda_2) = \lambda_1 \lambda_0 = 0$, breaking $H(\Lambda)$ immediately.
3. **Typo on line 35:** $(a^{(t)})\mathrm{Sq}_*^j = \binom{t-j}{j} a^{(t)}$ omits $-j$ in the exponent on the RHS (it is written correctly as $a_t^{(i_t - j_t)}$ in Eq. (3) on line 41).

### Adopted consistent convention (`left_adm`, left-multiplied transfer)
We adopt the **left-admissible** Lambda algebra (`left_adm`), matching Koszul duality directly with $\mathcal{A}$ and matching Eq. (1) [fixed], line 13, and Corollary 1 of `source_formula_2507.10108.tex`:
- **Generators & bidegrees:** $\lambda_i$ ($i \ge 0$) has filtration $s = 1$, stem $i$, internal degree $t = i + 1$. A word $\lambda_{i_1}\cdots \lambda_{i_s}$ has filtration $s$, stem $n = \sum i_r$, and $t = s + n$.
- **Admissible basis:** $i_r \le 2 i_{r+1}$ for all $1 \le r \le s - 1$.
- **Adem relation (for $k > 2\ell$):**
  $$\lambda_k \lambda_\ell = \sum_{t = \lceil k/2 \rceil}^{k - \ell - 1} \binom{t - \ell - 1}{2t - k} \lambda_{k + \ell - t} \lambda_t \pmod 2.$$
- **Differential ($\delta: \Lambda^{s, t} \to \Lambda^{s+1, t}$, lowering stem by 1):**
  $$\delta(\lambda_k) = \sum_{t = 0}^{\lfloor (k-2)/2 \rfloor} \binom{k - 1 - t}{t + 1} \lambda_t \lambda_{k - 1 - t} \pmod 2, \qquad \delta(uv) = \delta(u)v + u\delta(v).$$
- **Chain-level transfer (Corollary 1, `factor_order="left"`):**
  $$\varphi_1(a_1^{(t)}) = \lambda_t, \qquad \varphi_k\big(a_k^{(t_k)} \cdots a_1^{(t_1)}\big) = \sum_{i \ge t_1} \lambda_i \cdot \varphi_{k-1}\!\Big(\big(a_k^{(t_k)} \cdots a_2^{(t_2)}\big)\mathrm{Sq}_*^{i - t_1}\Big).$$

Note that in `left_adm`, the subspaces $\Lambda(m) = \mathrm{span}\{\lambda_{i_1}\cdots\lambda_{i_s} \text{ admissible} : i_1 \le m\}$ are dg-subcomplexes ($\delta(\Lambda(m)) \subseteq \Lambda(m)$), giving a block-triangular structure exploited for fast, low-memory bitmask linear algebra.

We also implemented the exact opposite algebra `right_adm` ($2i_r \ge i_{r+1}$, reversed Adem relation, Eq. (2) differential) and both transfer multiplication orders (`"left"` and `"right"`). Testing all four combinations on all primitives in $H_n(BV_2)$ ($n \le 10$) and $H_n(BV_3)$ ($n \le 8$) confirms:

| `(Lambda convention, transfer order)` | Primitives map to cycles? | Failure stems |
|---|:---:|---|
| `("left_adm", "left")` | **PASS (all cycles)** | None |
| `("right_adm", "left")` | FAIL | $k=2$: stems $[3, 7, 8]$; $k=3$: stems $[3, 4, 6, 7, 8]$ |
| `("right_adm", "right")` | **PASS (all cycles)** | None (exact opposite-algebra twin of `("left_adm", "left")`) |
| `("left_adm", "right")` | FAIL | $k=2$: stems $[3, 7, 8]$; $k=3$: stems $[3, 4, 6, 7, 8]$ |

---

## 2. Task 1 & Task 2 Test Results

### Task 1: Lambda Algebra Axioms & Known $\mathrm{Ext}$ Values (`test_task1.py`)
All checks passed for both `left_adm` and `right_adm` (0.03s each for axioms; 0.04s–0.06s for known $\mathrm{Ext}$ checks):
- **Associativity:** $(\lambda_a \lambda_b)\lambda_c = \lambda_a(\lambda_b \lambda_c)$ for all $0 \le a, b, c \le 12$.
- **$\delta^2 = 0$:** verified on $\lambda_k$ for all $0 \le k \le 50$, and on all admissible words of length $2$ ($n \le 20$), length $3$ ($n \le 15$), and length $4$ ($n \le 12$).
- **Leibniz/Adem compatibility:** $\delta(\lambda_k)\lambda_\ell + \lambda_k\delta(\lambda_\ell) = \delta(\mathrm{red}(\lambda_k\lambda_\ell))$ for all $k + \ell \le 30$.
- **Exact anti-isomorphism:** word reversal maps `left_adm` identically to `right_adm` for both product and differential.
- **Known $\mathrm{Ext}_{\mathcal{A}}^{s, t}(\mathbb{F}_2, \mathbb{F}_2)$ checks (all matched):**
  - $\mathrm{Ext}^{1, t}$ for $t = 1..21$: $1$ at $t = 1, 2, 4, 8, 16$ ($h_0, h_1, h_2, h_3, h_4$) and $0$ elsewhere.
  - $h_0 h_1 = 0$ at $(2,3)$; $h_1^2$ at $(2,4)$ ($\dim 1$); $h_0 h_2$ at $(2,5)$ ($\dim 1$); $h_1 h_2 = 0$ at $(2,6)$; $h_2^2$ at $(2,8)$ ($\dim 1$); $h_0 h_3$ at $(2,9)$ ($\dim 1$); $h_1 h_3$ at $(2,10)$ ($\dim 1$); $h_2 h_3 = 0$ at $(2,12)$.
  - $c_0$ at $(3, 11)$ [stem 8]: $\dim = 1$ ($\Lambda$ dims $7 \to 17 \to 25$).
  - $Ph_1$ at $(5, 14)$ [stem 9]: $\dim = 1$ ($\Lambda$ dims $58 \to 79 \to 70$).
  - $d_0$ at $(4, 18)$ [stem 14]: $\dim = 1$ ($\Lambda$ dims $52 \to 140 \to 255$).
  - $g = g_1$ at $(4, 24)$ [stem 20]: $\dim = 1$ ($\Lambda$ dims $97 \to 362 \to 937$).
- **Full $\dim \mathrm{Ext}^{s, s+n}$ table for $s = 1..5$, stem $n = 0..15$** (100% agreement across `left_adm`, `right_adm`, and independent Milnor minimal resolution):
  ```
  n:   0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
  s=1: 1 1 0 1 0 0 0 1 0 0  0  0  0  0  0  1
  s=2: 1 0 1 1 0 0 1 1 1 0  0  0  0  0  1  1
  s=3: 1 0 0 1 0 0 0 1 1 1  0  0  0  0  1  1
  s=4: 1 0 0 0 0 0 0 1 0 1  0  0  0  0  1  1
  s=5: 1 0 0 0 0 0 0 0 0 1  0  1  0  0  1  2
  ```

### Task 2: Transfer Validation (`test_task2.py`, `cross_checks.py`)
All tests passed under `("left_adm", "left")` (0.17s total; also cross-checked under `("right_adm", "right")`):
- **Primitives map to cycles:** verified for every basis vector of $P_{\mathcal{A}} H_n(BV_k)$ across all tested $(k, n)$ below.
- **$\mathrm{Tr}_1$ isomorphism (stems $0..31$):** $\mathrm{rank}(\mathrm{Tr}_1) = \dim \mathrm{Ext}^{1, 1+n}$ for all $0 \le n \le 31$ (detects $h_0, \dots, h_5$).
- **$\mathrm{Tr}_2$ isomorphism (stems $0..20$):** $\mathrm{rank}(\mathrm{Tr}_2) = \dim \mathrm{Ext}^{2, 2+n}$ for all $0 \le n \le 20$ (nonzero stems $n \in \{0, 2, 3, 6, 7, 8, 14, 15, 16, 18\}$, all $\dim = \mathrm{rank} = 1$).
- **$\mathrm{Tr}_3$ isomorphism (stems $0..20$):** $\mathrm{rank}(\mathrm{Tr}_3) = \dim \mathrm{Ext}^{3, 3+n}$ for all $0 \le n \le 20$ (nonzero stems $n \in \{0, 3, 7, 8, 9, 14, 15, 17, 18, 19\}$, including $c_0$ at $n = 8$, all $\dim = \mathrm{rank} = 1$).
- **$\mathrm{Tr}_4$ spot checks:**
  - Stem $9$ ($h_1 c_0$ at $(4, 13)$): $\dim P_{\mathcal{A}} = 46$, $\dim \mathrm{Ext} = 1$, $\mathrm{rank}(\mathrm{Tr}_4) = 1$ (detected).
  - Stem $14$ ($d_0$ at $(4, 18)$): $\dim P_{\mathcal{A}} = 50$, $\dim \mathrm{Ext} = 1$, $\mathrm{rank}(\mathrm{Tr}_4) = 1$ (detected).
  - Stem $20$ ($g_1$ at $(4, 24)$): $\dim P_{\mathcal{A}} = 55$, $\dim \mathrm{Ext} = 1$, $\mathrm{rank}(\mathrm{Tr}_4) = 0$ (**NOT detected**, matching Bruner–Ha–Hung 2005!).
- **$\mathrm{Tr}_5$ checks (including $Ph_1$):**
  - Stem $9$ ($Ph_1$ at $(5, 14)$): $\dim P_{\mathcal{A}} H_9(BV_5) = 191$, $\dim \mathrm{Ext}^{5, 14} = 1$, $\mathrm{rank}(\mathrm{Tr}_5) = 0$ — **confirms $\mathrm{Tr}_5$ does NOT detect $Ph_1$** (Singer 1989).
  - Stem $11$ ($Ph_2$ at $(5, 16)$): $\dim P_{\mathcal{A}} H_{11}(BV_5) = 315$, $\dim \mathrm{Ext}^{5, 16} = 1$, $\mathrm{rank}(\mathrm{Tr}_5) = 0$ (does not detect $Ph_2$).
  - Stem $0$ ($h_0^5$ at $(5, 5)$): $\dim \mathrm{Ext} = 1$, $\mathrm{rank}(\mathrm{Tr}_5) = 1$ (detected).
  - Stem $14$ ($h_0 d_0$ at $(5, 19)$): $\dim \mathrm{Ext} = 1$, detected by $a^{(0)} \otimes P_{\mathcal{A}} H_{14}(BV_4)$.
  - Stem $15$ ($h_0^4 h_4, h_1 d_0$ at $(5, 20)$): $\dim \mathrm{Ext} = 2$, both classes detected.
- **Additional structural checks:**
  - $GL_3(\mathbb{F}_2)$ permutations and elementary transvections preserve $[\varphi_3(z)] \in \mathrm{Ext}^{3, 11}$ on all primitives.
  - Recursive `transfer_elem` matches the explicit closed-form $k=3$ formula (lines 76–84 of `source_formula_2507.10108.tex`) identically.
  - A completely independent forward-spliced implementation (`transfer_forward_splice`, applying $\Delta: H_*(B\mathbb{Z}/2 \times X) \to \Lambda_1 \otimes H_*(X)$ step-by-step from $k$ down to $1$) matches `transfer_elem` identically on all $28$ monomials of $H_6(BV_3)$ and on $f_{20}$, $f_{44}$, and $f_{92}$ (0.36s for $f_{92}$).

---

## 3. Task 3: Primitivity of $f$ and Pairings $f(q)$ (`run_task3.py`, `cross_checks.py`)

All three files `degN_dual.txt` and `degN_q.txt` have zero duplicate entries, strictly positive exponents ($\ge 1$), and exact total degree $n$ on every monomial.

| $n$ | $|f|$ | $|q|$ | $\mathrm{Sq}_*^{2^j}(f) = 0$ for all $2^j \le n$? | All $\mathrm{Sq}_*^j(f) = 0$ ($1 \le j \le n$)? | $|f \cap q|$ | Common monomial | $f(q) \bmod 2$ | Time (`run_task3.py`) |
|---:|---:|---:|:---:|:---:|---:|---|---:|---:|
| $20$ | $40$ | $40$ | Yes ($2^j \in \{1,2,4,8,16\}$) | Yes | $1$ | `(1, 1, 3, 3, 12)` | **$1$** | $0.002\text{s}$ |
| $44$ | $478$ | $107$ | Yes ($2^j \in \{1..32\}$) | Yes | $1$ | `(1, 3, 7, 7, 26)` | **$1$** | $0.063\text{s}$ |
| $92$ | $6914$ | $60$ | Yes ($2^j \in \{1..64\}$) | (follows from $2^j$) | $1$ | `(1, 15, 7, 7, 62)` | **$1$** | $0.218\text{s}$ |

Peak RSS for `run_task3.py`: $16.3\text{ MB}$.

**Extra $GL_5(\mathbb{F}_2)$ check on data (`cross_checks.py`):** For all three degrees $n = 20, 44, 92$, every generator of $GL_5(\mathbb{F}_2)$—all $4$ adjacent transpositions and all $20$ elementary transvections $x_i \mapsto x_i + x_j$—preserves primitivity of $f_n$ and satisfies $(g_* f_n)(q_n) = 1$, i.e., $f_n(g^* q_n + q_n) = 0$, consistent with $q_n$ representing a $GL_5$-invariant class in the hit quotient.

---

## 4. Task 4: Chain-Level Transfer $\varphi_5(f)$ and Non-Vanishing in $\mathrm{Ext}^{5, 5+n}$ (`run_task4.py`, `cross_checks.py`)

| $n$ | $|\varphi_5(f)|$ (time) | $\delta(\varphi_5(f))$ (time) | $\dim \Lambda^{4, 5+n}$ | $\dim \Lambda^{5, 5+n}$ | $\mathrm{rank}(\delta_4)$ (time) | $\mathrm{Tr}_5(f)$ in $\mathrm{Ext}^{5, 5+n}$ | Nonzero cert $|\mathrm{supp}(\psi_n)|$ (verify time) | Boundary cert $|c_n|$ for $\varphi_5(f) + \lambda_0 g_i = \delta(c_n)$ | Total time / Peak RSS |
|---:|---:|---:|---:|---:|---:|:---:|---:|---:|---:|
| $20$ | $33$ ($0.001\text{s}$) | $0$ ($0.000\text{s}$) | $414$ | $1{,}124$ | $324$ ($0.005\text{s}$) | **NONZERO** | $22$ ($0.002\text{s}$) | $30$ terms (verified) | $0.010\text{s}$ / $15.9\text{ MB}$ |
| $44$ | $151$ ($0.005\text{s}$) | $0$ ($0.002\text{s}$) | $3{,}519$ | $20{,}451$ | $3{,}119$ ($0.130\text{s}$) | **NONZERO** | $124$ ($0.074\text{s}$) | $88$ terms (verified) | $0.240\text{s}$ / $33.6\text{ MB}$ |
| $92$ | $88$ ($0.111\text{s}$) | $0$ ($0.004\text{s}$) | $29{,}039$ | $348{,}544$ | $27{,}364$ ($19.19\text{s}$) | **NONZERO** | $591$ ($13.17\text{s}$) | $1{,}290$ terms (verified) | $33.20\text{s}$ / $701.9\text{ MB}$ |

### Independent verification of Task 4 results
1. **Zero-trust non-boundary certificate $\psi_n$:** For each $n \in \{20, 44, 92\}$, we constructed an explicit linear functional $\psi_n \in (\Lambda^{5, 5+n})^*$ and checked *directly from `alg.diff_word(w)` without touching the echelon matrix* that $\psi_n(\delta(w)) = 0$ for all $\dim \Lambda^{4, 5+n}$ basis words $w$ while $\psi_n(\varphi_5(f_n)) = 1$. This mathematically proves $\varphi_5(f_n) \notin \mathrm{im}(\delta_4)$ independently of any linear-algebra solver bug.
2. **Zero-trust class identification certificate $c_n$:** Using the 4-term $\mathrm{Sq}^0$-family cycle representatives of $g_1, g_2, g_3$ (Section 5), we extracted explicit chains $c_n \in \Lambda^{4, 5+n}$ and directly verified $\delta(c_n) = \varphi_5(f_n) + \lambda_0 g_i$ in $\Lambda^{5, 5+n}$, proving $\mathrm{Tr}_5(f_n) = h_0 g_i$.
3. **$GL_5(\mathbb{F}_2)$ invariance at the chain level:** Coordinate permutations `(4,3,2,1,0)` and `(1,2,3,4,0)` as well as elementary transvection $(0 \to 1)$ all map $f_n$ to cycles differing from $\varphi_5(f_n)$ by verified explicit boundaries in $\Lambda^{4, 5+n}$ (transvection bounding chains: 18 terms for $n=20$, 39 terms for $n=44$, 1,440 terms for $n=92$).
4. **Opposite-algebra verification:** Under `("right_adm", "right")`, $\varphi_5^{\text{right}}(f_n)$ equals the exact word-reversal of $\varphi_5^{\text{left}}(f_n)$ for all $n \in \{20, 44, 92\}$ ($0.001\text{s}$, $0.020\text{s}$, $0.242\text{s}$) and is an exact cycle.

---

## 5. Task 5: $\dim \mathrm{Ext}^{5, 5+n}$ ($n = 20, 44, 92$) and Non-Vanishing of $h_0 g_i$ (`run_task5.py`, `steenrod_ext_fast.py`)

### Direct Lambda algebra computations (`run_task5.py`, overall peak RSS $628.7\text{ MB}$)
- **$n = 20$:**
  - $\mathrm{Ext}^{4, 24}$: $\Lambda$ dims $97 \to 362 \to 937$, $\dim \ker = 83$, $\mathrm{rank}(\delta_3) = 82 \implies \mathbf{\dim \mathrm{Ext}^{4, 24} = 1}$ ($0.01\text{s}$, $16.0\text{ MB}$).
    4-term generator $g_1$: $\lambda_3\lambda_3\lambda_9\lambda_5 + \lambda_3\lambda_5\lambda_3\lambda_9 + \lambda_3\lambda_5\lambda_6\lambda_6 + \lambda_3\lambda_9\lambda_5\lambda_3$.
  - $\mathrm{Ext}^{5, 25}$: $\Lambda$ dims $414 \to 1{,}124 \to 2{,}305$, $\dim \ker = 325$, $\mathrm{rank}(\delta_4) = 324 \implies \mathbf{\dim \mathrm{Ext}^{5, 25} = 1}$ ($0.02\text{s}$, $16.9\text{ MB}$).
  - $h_0 g_1 = [\lambda_0 \cdot g_1] = [g_1 \cdot \lambda_0]$ is **nonzero** and generates $\mathrm{Ext}^{5, 25}$, and $\mathrm{Tr}_5(f_{20}) = h_0 g_1$.
- **$n = 44$:**
  - $\mathrm{Ext}^{4, 48}$: $\Lambda$ dims $412 \to 3{,}299 \to 18{,}747$, $\dim \ker = 382$, $\mathrm{rank}(\delta_3) = 381 \implies \mathbf{\dim \mathrm{Ext}^{4, 48} = 1}$ ($0.15\text{s}$, $32.8\text{ MB}$).
    4-term generator $g_2 = \mathrm{Sq}^0(g_1)$: $\lambda_7\lambda_7\lambda_{19}\lambda_{11} + \lambda_7\lambda_{11}\lambda_7\lambda_{19} + \lambda_7\lambda_{11}\lambda_{13}\lambda_{13} + \lambda_7\lambda_{19}\lambda_{11}\lambda_7$.
  - $\mathrm{Ext}^{5, 49}$: $\Lambda$ dims $3{,}519 \to 20{,}451 \to 91{,}560$, $\dim \ker = 3{,}120$, $\mathrm{rank}(\delta_4) = 3{,}119$, $\mathrm{rank}(\delta_5) = 17{,}331 \implies \mathbf{\dim \mathrm{Ext}^{5, 49} = 1}$ ($2.67\text{s}$, $208.8\text{ MB}$).
  - **$h_0 g_2 = [\lambda_0 \cdot g_2] = [g_2 \cdot \lambda_0]$ is NONZERO in $\mathrm{Ext}^{5, 49}$**, generates $\mathrm{Ext}^{5, 49}$, and $\mathrm{Tr}_5(f_{44}) = h_0 g_2$.
- **$n = 92$ (in $\Lambda$):**
  - $\mathrm{Ext}^{4, 96}$: $\Lambda$ dims $1{,}701 \to 28{,}132 \to 334{,}023$, $\dim \ker = 1{,}639$, $\mathrm{rank}(\delta_3) = 1{,}638$, $\mathrm{rank}(\delta_4) = 26{,}493 \implies \mathbf{\dim \mathrm{Ext}^{4, 96} = 1}$ ($23.32\text{s}$, $555.0\text{ MB}$).
    4-term generator $g_3 = \mathrm{Sq}^0(g_2)$: $\lambda_{15}\lambda_{15}\lambda_{39}\lambda_{23} + \lambda_{15}\lambda_{23}\lambda_{15}\lambda_{39} + \lambda_{15}\lambda_{23}\lambda_{27}\lambda_{27} + \lambda_{15}\lambda_{39}\lambda_{23}\lambda_{15}$.
  - In $\Lambda^{5, 97}$ ($\mathrm{rank}(\delta_4) = 27{,}364/29{,}039$, $22.23\text{s}$, $573.4\text{ MB}$): **$h_0 g_3 = [\lambda_0 \cdot g_3] = [g_3 \cdot \lambda_0]$ is NONZERO in $\mathrm{Ext}^{5, 97}$**, and $\mathrm{Tr}_5(f_{92}) = h_0 g_3$.

### Exact $\dim \mathrm{Ext}^{5, 97}$ via Independent Minimal Steenrod Resolution (`steenrod_ext_fast.py`)
Directly computing $\mathrm{rank}(\delta_5: \Lambda^{5, 97} \to \Lambda^{6, 97})$ in $\Lambda$ involves $348{,}544 \to 3{,}258{,}826$ admissible words, which would exceed the $3\text{ GB}$ budget with direct elimination. Instead, we computed a full minimal projective resolution $P_5 \to P_4 \to P_3 \to P_2 \to P_1 \to P_0 \to \mathbb{F}_2$ over the mod-2 Steenrod algebra $\mathcal{A}$ in the Milnor basis through internal degree $t \le 97$ (where $\dim \mathcal{A}_{97} = 1{,}073$), using precomputed left-multiplication matrices of the $7$ algebra generators $\mathrm{Sq}^{2^a}$ ($a = 0..6$) and an inductive tree basis of $\mathcal{A}_d$:

- Precomputation ($\mathrm{Sq}^{2^a}$ actions + tree basis for $d \le 97$): $2.87\text{s}$, RSS $28.9\text{ MB}$.
- $P_1$ ($t \le 97$): $7$ generators ($1.55\text{s}$, $30.1\text{ MB}$).
- $P_2$ ($t \le 97$): $21$ generators ($30.40\text{s}$, $45.2\text{ MB}$).
- $P_3$ ($t \le 97$): $36$ generators ($109.04\text{s}$, $77.2\text{ MB}$).
- $P_4$ ($t \le 97$): $50$ generators ($107.81\text{s}$, $143.3\text{ MB}$).
- $P_5$ ($t \le 97$): $64$ generators ($94.55\text{s}$, $182.7\text{ MB}$).
- Total time: **$346.21\text{s}$**, Peak RSS: **$182.7\text{ MB}$** (asserting $d_s \circ d_{s+1} = 0$ and strict minimality at every $(s, t)$).
- **Cross-check vs. $\Lambda$:** Exact $100\%$ agreement on all $80$ bidegrees $(s, s+n)$ with $1 \le s \le 5, 0 \le n \le 15$, AND on $(4, 24), (5, 25), (4, 48), (5, 49), (4, 96)$.
- **Exact dimensions confirmed:**
  $$\dim \mathrm{Ext}^{4, 24} = 1,\quad \dim \mathrm{Ext}^{5, 25} = 1,\quad \dim \mathrm{Ext}^{4, 48} = 1,\quad \dim \mathrm{Ext}^{5, 49} = 1,\quad \dim \mathrm{Ext}^{4, 96} = 1,\quad \mathbf{\dim \mathrm{Ext}^{5, 97} = 1}.$$

Combining $\dim \mathrm{Ext}^{5, 97} = 1$ with our certified result $0 \ne h_0 g_3 = \mathrm{Tr}_5(f_{92}) \in \mathrm{Ext}^{5, 97}$ establishes $\mathrm{Ext}^{5, 97} = \mathbb{F}_2\{h_0 g_3\} = \mathrm{im}(\mathrm{Tr}_5)$.

---

## 6. Subtle Observations & Anything Suspicious

1. **Errors in `source_formula_2507.10108.tex`:** As detailed in Section 1, Eq. (1) has a typo ($\lambda_\ell$ instead of $\lambda_t$), Eq. (2) uses the opposite convention from Eq. (1)/line 13/Corollary 1, and line 35 has a typo ($a^{(t)}$ instead of $a^{(t-j)}$). In addition, naively expanding the localized Dickson-type invariants $v_r$ from Theorem 1 as full Laurent series without truncating negative exponents at intermediate steps fails to send $H_*(BV_3)$ primitives to cycles (e.g., on $a_1^{(1)}a_2^{(3)}a_3^{(2)} + a_1^{(2)}a_2^{(3)}a_3^{(1)} \in P_{\mathcal{A}} H_6(BV_3)$, $\delta \ne 0$), because $\mathrm{Sq}^j$ acting on negative powers $x_2^{-m}$ creates spurious positive-exponent terms. Splicing the polynomial connecting homomorphisms (Corollary 1) is the exact chain-level formula.
2. **Why $\varphi_5(f_n)$ might superficially look zero if truncated to $\Lambda(0)$:** In all three degrees, $\varphi_5(f_n)$ contains **no** $\lambda_0$-leading words at all: the first index $i_1$ ranges over $[1..5]$ for $n=20$ (33 terms), $[1..11]$ for $n=44$ (151 terms), and $[7..31]$ for $n=92$ (88 terms). This reflects the fact that all exponents in $f_n$ are $\ge 1$ (indeed $g_i \notin \mathrm{im}(\mathrm{Tr}_4)$, so $h_0 g_i$ cannot arise from $a^{(0)} \otimes z$). Nevertheless, $\varphi_5(f_n)$ is cohomologous to $\lambda_0 g_i \in \Lambda(0)$ via the explicit boundary $\delta(c_n) = \varphi_5(f_n) + \lambda_0 g_i$ ($|c_{20}|=30, |c_{44}|=88, |c_{92}|=1290$). Any heuristic that only checks terms beginning with $\lambda_0$ would falsely obtain $0$.
3. **Why $n = 44, 92$ do not follow from $n = 20$ by Kameko's $\mathrm{Sq}^0$:** In five variables, Kameko's $\mathrm{Sq}^0$ sends stem $n \mapsto 2n + 5$ (mapping $h_0 g_1$ at $(5, 25)$ to $h_1 g_2$ at $(5, 50)$), whereas $h_0 g_1, h_0 g_2, h_0 g_3$ lie in stems $n = 20, 44, 92$ ($n \mapsto 2n + 4$). Thus the non-vanishing of $\mathrm{Tr}_5$ at $n = 44$ and $n = 92$ is genuinely independent of $n = 20$.
4. **Input data integrity:** No anomalies were found in `deg{20,44,92}_dual.txt` or `deg{20,44,92}_q.txt`. All $f_n$ are exact $\mathcal{A}$-primitives, pair to $1$ with $q_n$ (on a single common monomial), and pass all $GL_5(\mathbb{F}_2)$ generator checks. (As instructed, we took the literature result that the domain of $\mathrm{Tr}_5$ in degrees $20, 44, 92$ is 1-dimensional as given.)

---

## 7. Code Inventory (All Written From Scratch, Python Stdlib Only)

- `lambda_alg.py` — Mod-2 Lambda algebra (`left_adm` and `right_adm`), Adem reduction, differential $\delta$, admissible bases, sparse echelon solver.
- `transfer.py` — Dual Steenrod squares $\mathrm{Sq}_*^j$, primitive basis solver, recursive Chon–Ha transfer $\varphi_k$, $GL_k(\mathbb{F}_2)$ actions, file parser.
- `test_task1.py` — Axiom verification and known $\mathrm{Ext}^{s, t}$ checks.
- `test_task2.py` — Convention comparison, $\mathrm{Tr}_1$–$\mathrm{Tr}_3$ isomorphism checks, $\mathrm{Tr}_4$ and $\mathrm{Tr}_5$ ($Ph_1$, $Ph_2$, $h_0^5$) checks, $GL_3$ invariance, explicit $k=3$ formula match.
- `run_task3.py` — $\mathcal{A}$-annihilation and $f(q)$ pairing checks for $n = 20, 44, 92$.
- `run_task4.py` — Chain-level $\varphi_5(f_n)$, boundary testing, zero-trust dual certificates $\psi_n$, and $GL_5$ permutation invariance for $n = 20, 44, 92$.
- `run_task5.py` — Direct $\Lambda$-algebra computation of $\mathrm{Ext}^{4, 4+n}$ ($n=20,44,92$), $\mathrm{Ext}^{5, 5+n}$ ($n=20,44$), and identification of $h_0 g_i$ with $\mathrm{Tr}_5(f_n)$.
- `steenrod_ext_fast.py` — Independent minimal $\mathcal{A}$-projective resolution in the Milnor basis through $(5, 97)$, confirming $\dim \mathrm{Ext}^{5, 97} = 1$.
- `cross_checks.py` — Forward-spliced $\Delta$ transfer implementation, full $GL_5(\mathbb{F}_2)$ checks on data, explicit bounding chains $\delta(c_n) = \varphi_5(f_n) + \lambda_0 g_i$, transvection invariance certificates, and opposite-convention verification.
