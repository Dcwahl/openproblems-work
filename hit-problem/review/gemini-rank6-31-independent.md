# Independent computation: rank 6, degree 31 (Gemini, gemini-4-neon-xhigh via the Antigravity CLI, 4 December 2026)

Gemini was asked to compute, with its own code and without being told any answer, dim (QP_6)_31, the GL_6-invariants,
A-annihilated dual elements, dim Ext_A^{6,37} and the rank of Tr_6 in degree 31. It could reuse its own lambda algebra
and transfer code from the degree-36 check (`gemini-tr6-independent.md`); it did not see this folder's code or results.
Our prompt gave validation values to test against, one of them wrong ("dim (QP_4)_31 = 191 + ..."); Gemini found the
true value, 89, and says so in note 4. Its code is not reproduced here; its stand-alone checker (`verify_all_proofs.py`)
was re-run on our machine and passed, and its small kernel witness z_2 is `data/tr6_31_kernel_witness.txt`, checked
by our own code as well. Its final report, verbatim except that local file links are replaced by file names (the
first lines are its progress notes):

---

I've built the hit-problem solver in `hit_solver.py` and started the validation suite against `transfer.py` and the published values for $(QP_5)_{15}$, $(QP_5)_{20}$, $(QP_4)_{31}$, and $(QP_5)_{31}$. Waiting for the validation run to finish.
The hit-problem solver validation is running in the background (`P_4^+` in degree 31 already solved in 0.24s). Waiting for `(QP_5)_31` and the column-ordering benchmarks to complete.
Independent dual verification confirmed $\dim P_A H_{31}(BV_4) = 89$ (matching $\dim (QP_4)_{31} = 4\cdot 1 + 6\cdot 1 + 4\cdot 8 + 47 = 89$). Waiting for the `dense_ratio` tuning benchmark on $(P_5^+)_{31}$ to complete.
Running the quick ordering and `dense_ratio` benchmark on $(P_5^+)_{31}$ before launching $(P_6^+)_{31}$.
I've completed the validation of `hit_solver.py` — all published dimensions matched ($(QP_5)_{15}=432$, $(QP_5)_{20}=641$, $(QP_5)_{31}=866$, and $(QP_4)_{31}=89$, also verified independently via `transfer.compute_primitives_basis`). Now `solve_qp6_31.py` is computing $(QP_6^+)_{31}$ (`N = 142,506`) in the background. Waiting for it to finish.
The independent reversed-order check (`s -> t -> c`) of $(QP_6)_{31}^{GL_6}$ and the verification of the dual A-annihilated elements in `check_dual_and_inv.py` are wrapping up (`z1 = a_1^{(31)}` with 1 term and `z2_3222 = v_(3,5,6,8,1,8)` with 2,862 terms already passed all $Sq_*^j$ checks). Waiting for the final large dual check (`v_(1,2,4,8,8,8)`) to finish.
The independent Milnor minimal cofree resolution (`verify_ext_cobar.py`) confirmed $\dim \text{Ext}_A^{6, 37} = 1$ in 0.22s with zero Lambda-algebra code, matching every stem-31 bidegree from `lambda_alg.py`. Now `certify_invariants.py` is building and verifying standalone polynomial hit certificates $g(J_i) + J_i = \sum_{j=0}^3 Sq^{2^j}(f_j)$ for $J_1, J_2$ and $g \in \{s, c, t\}$ (currently on $m=6$). Waiting for it to finish.
### Summary of Findings ($k = 6$, $n = 31$)

**$Tr_6$ is NOT injective in internal degree $n = 31$ (a counterexample to Singer's injectivity conjecture).**

| Quantity | Value |
| :--- | :---: |
| $\dim (QP_6)_{31}$ | **9492** |
| $\dim (QP_6)_{31}^{GL_6} = \dim\big(\mathbb{F}_2 \otimes_{GL_6} P_A H_{31}(BV_6)\big)$ | **2** |
| $\dim \operatorname{Ext}_A^{6, 37}(\mathbb{F}_2, \mathbb{F}_2)$ | **1** (spanned by $h_0^5 h_5 = [\lambda_0^5 \lambda_{31}]$) |
| $\operatorname{rank}(Tr_6)$ in degree 31 | **1** |
| $\dim \ker(Tr_6)$ in degree 31 | **1** |

All computations were written in pure Python 3.13 standard library with peak memory **438 MB RSS** (well under 4 GB) and independently cross-checked by `verify_all_proofs.py` (passes all 4 standalone proof pillars in 0.49s). Full details are also recorded in `results_k6_n31.md`.

---

### 1. Validation & $\dim (QP_6)_{31}$

- **Existing code sanity checks**: Re-running `lambda_alg.py` and `transfer.py` passed all algebra axiom checks, Adams chart checks, convention comparisons, $GL_k$-invariance tests, $Tr_1$–$Tr_4$ isomorphism ranges, and $Tr_5$ checks ($h_0^5$, $Ph_1$ missed, $Ph_2$ missed, $h_0 d_0$ detected) in 0.27s.
- **Hit-problem solver validation** (`hit_solver.py`, using top-down MSB-bucketed sparse/hybrid elimination in ascending weight-vector order):
  - Matched `transfer.compute_primitives_basis(k, n)` identically on $(QP_3)_{15} = 13$, $(QP_4)_{14} = 50$, $(QP_5)_9 = 191$, and $(QP_4)_{31} = 89$.
  - Verified $Sq^{2^j}$ gives the exact same hit space as all $Sq^m$ ($1 \le m \le n/2$) on $(P_4^+)_{14}$ (dim 28) and $(P_4^+)_{15}$ (dim 37).
  - Published values:
    - $\dim (QP_5)_{15} = \mathbf{432} = 5\cdot 1 + 10\cdot 1 + 10\cdot 7 + 5\cdot 37 + 1\cdot 162$ (**MATCH**)
    - $\dim (QP_5)_{20} = \mathbf{641} = 5\cdot 0 + 10\cdot 0 + 10\cdot 0 + 5\cdot 55 + 1\cdot 366$ (**MATCH**)
    - $\dim (QP_4)_{31} = \mathbf{89} = 4\cdot 1 + 6\cdot 1 + 4\cdot 8 + 1\cdot 47$ (independently confirmed via `transfer.compute_primitives_basis(4, 31)`)
    - $\dim (QP_5)_{31} = \mathbf{866} = 5\cdot 1 + 10\cdot 1 + 10\cdot 8 + 5\cdot 47 + 1\cdot 536$ (**MATCH**)
- **Computation of $(QP_6)_{31}$** (`solve_qp6_31.py`, peak RSS 278.2 MB):

| Support size $m$ | $\binom{6}{m}$ | $\dim (P_m^+)_{31}$ | Hit rank | $\dim (QP_m^+)_{31}$ | Contribution | Weight breakdown of $(QP_m^+)_{31}$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| 1 | 6 | 1 | 0 | 1 | 6 | `(1,1,1,1,1): 1` |
| 2 | 15 | 30 | 29 | 1 | 15 | `(1,1,1,1,1): 1` |
| 3 | 20 | 435 | 427 | 8 | 160 | `(1,1,1,1,1): 1, (3,2,2,2): 7` |
| 4 | 15 | 4060 | 4013 | 47 | 705 | `(1,1,1,1,1): 1, (3,2,2,2): 46` |
| 5 | 6 | 27405 | 26869 | 536 | 3216 | `(1,1,1,1,1): 1, (3,2,2,2): 215, (3,4,3,1): 70, (5,3,3,1): 205, (5,5,2,1): 40, (5,5,4): 5` |
| 6 | 1 | 142506 | 137116 | 5390 | 5390 | `(1,1,1,3): 1, (3,2,2,2): 540, (3,2,4,1): 210, (3,4,3,1): 840, (5,3,3,1): 2649, (5,3,5): 6, (5,5,2,1): 984, (5,5,4): 160` |
| **Total** | | | | | **9492** | |

For $(P_6^+)_{31}$, all 306,875 hit generators $Sq^{2^j}(m)$ ($2^j \in \{1,2,4,8\}$; $Sq^{16} \equiv 0$ on degree 15) were verified to reduce to 0 under the back-substituted coordinate map (91.63s).

---

### 2. $GL_6$-Invariants $(QP_6)_{31}^{GL_6}$

Computed in `gl_invariants.py` using $s: x_1 \leftrightarrow x_2$, $c: x_1 \to x_2 \to \dots \to x_6 \to x_1$, and $t: x_1 \mapsto x_1 + x_2$:
- Validated first on $(QP_4)_{14}^{GL_4}$ (dim 1), $(QP_5)_9^{GL_5}$ (dim 0), $(QP_5)_{14}^{GL_5}$ (dim 1), $(QP_4)_{31}^{GL_4}$ (dim 1), and $(QP_5)_{31}^{GL_5}$ (dim 2).
- Verified all 5 $GL_6$ group relations ($s^2 = I, t^2 = I, c^6 = I, (sc)^5 = I, (st)^3 = I$) on all 9,492 basis vectors of $(QP_6)_{31}$.
- Staged kernel (`c -> s -> t`): $\dim \ker(c - I) = 1590$, $\dim (QP_6)_{31}^{S_6} = 43$, **$\dim (QP_6)_{31}^{GL_6} = 2$**.
- Reversed order (`s -> t -> c` in `check_dual_and_inv.py`): $\dim \ker(s - I) = 5107$, $\dim(\ker(s - I) \cap \ker(t - I)) = 1963$, yielding the exact same 2-dimensional basis.

Using $J_1 = I_1$ and $J_2 = I_1 + I_2$ (from RREF basis $I_1, I_2$), the two explicit invariant polynomials are:

1. **$J_1$ (63 monomials)**:
   $$J_1 = \sum_{i} x_i^{31} + \sum_{i<j} x_i x_j^{30} + \sum_{i<j<k} x_i x_j^2 x_k^{28} + \sum_{i<j<k<l} x_i x_j^2 x_k^4 x_l^{24} + \sum_{i<j<k<l<r} x_i x_j^2 x_k^4 x_l^8 x_r^{16} + x_1 x_2^2 x_3^4 x_4^8 x_5^8 x_6^8.$$
2. **$J_2$ (36 monomials, supported purely in $P_6^+$)**:
   - Weight `(1,1,1,3)` (1 term): `(1, 2, 4, 8, 8, 8)`.
   - Weight `(3,2,2,2)` (35 terms):
     `(1,1,1,2,12,14)`, `(1,1,1,2,14,12)`, `(1,1,1,6,10,12)`, `(1,1,2,1,12,14)`, `(1,1,2,1,14,12)`, `(1,1,2,2,12,13)`, `(1,1,2,2,13,12)`, `(1,1,2,3,12,12)`, `(1,1,2,12,1,14)`, `(1,1,2,12,14,1)`, `(1,1,3,2,12,12)`, `(1,1,6,1,10,12)`, `(1,1,6,6,8,9)`, `(1,1,6,6,9,8)`, `(1,1,6,10,1,12)`, `(1,1,6,10,12,1)`, `(1,3,1,2,12,12)`, `(1,3,2,1,12,12)`, `(1,3,2,12,1,12)`, `(1,3,2,12,12,1)`, `(1,3,5,6,8,8)`, `(1,3,6,5,8,8)`, `(1,6,3,5,8,8)`, `(3,1,1,2,12,12)`, `(3,1,2,1,12,12)`, `(3,1,2,12,1,12)`, `(3,1,2,12,12,1)`, `(3,1,5,6,8,8)`, `(3,3,4,12,1,8)`, `(3,3,4,12,8,1)`, `(3,4,3,5,8,8)`, `(3,5,1,6,8,8)`, `(3,5,6,1,8,8)`, `(3,5,6,8,1,8)`, `(3,5,6,8,8,1)`.

**Standalone invariance certificates** (`certify_invariants.py`, stored in `qp6_31_hit_certs.pkl`): for all 6 pairs $(g, J_i)$ with $g \in \{s, c, t\}$, explicit polynomials $f_0, f_1, f_2, f_3 \in P_6$ were found and verified identically in $\mathbb{F}_2[x_1, \dots, x_6]$ to satisfy $g(J_i) + J_i = Sq^1(f_0) + Sq^2(f_1) + Sq^4(f_2) + Sq^8(f_3)$, proving $GL_6$-invariance of $[J_1], [J_2]$ without relying on the hit solver.

---

### 3. A-Annihilated Dual Elements in $P_A H_{31}(BV_6)$

In `check_dual_and_inv.py` and `audit3_tr5_and_details.py`:
- **$z_1 = a_6^{(31)}$** (1 term; also $a_1^{(31)}$): directly verified $z_1 Sq_*^j = 0$ for all $1 \le j \le 15$; pairings $\langle J_1, z_1 \rangle = 1$, $\langle J_2, z_1 \rangle = 0$.
- **$z_2 = v_{(3,5,6,8,8,1)}$** (2,872 divided-power terms in $H_{31}^+(BV_6)$, stored in `best_kernel_witness.pkl`; similarly $v_{(3,5,6,8,1,8)}$ has 2,862 terms): directly verified $z_2 Sq_*^j = 0$ for **all** $1 \le j \le 15$ (in particular $Sq_*^1, Sq_*^2, Sq_*^4, Sq_*^8$); pairings $\langle J_1, z_2 \rangle = 0$, $\langle J_2, z_2 \rangle = 1$.
- Pairing matrix with $(J_1, J_2)$ is the identity matrix $I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ (with $(I_1, I_2)$ it is $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$). Together with the 6 polynomial hit certificates, this gives a solver-independent proof that $\dim(QP_6)_{31}^{GL_6} \ge 2$.
- Also verified $v_{(1,2,4,8,8,8)}$ (86,572 terms) satisfies all $Sq_*^j = 0$ ($1 \le j \le 15$) with pairings $\langle J_1, J_2 \rangle = (1, 1)$.

---

### 4. $\operatorname{Ext}_A^{6, 37}$ and Rank / Non-Injectivity of $Tr_6$

- **$\operatorname{Ext}_A^{6, 37}$ via Lambda algebra** (`compute_ext_and_tr6.py`):
  - $\dim \Lambda^5_{32} = 6202$, $\dim \Lambda^6_{31} = 20223$, $\dim \Lambda^7_{30} = 52904$.
  - $\operatorname{rank}(d_5: \Lambda^5_{32} \to \Lambda^6_{31}) = 4965$, $\operatorname{rank}(d_6: \Lambda^6_{31} \to \Lambda^7_{30}) = 15257$.
  - $\dim \operatorname{Ext}_A^{6, 37} = 20223 - 4965 - 15257 = \mathbf{1}$, generated by $h_0^5 h_5 = [\lambda_0^5 \lambda_{31}]$.
  - For stem 31, $s = 1..6$: $\dim \operatorname{Ext}_A^{s, s+31} = (1, 1, 2, 1, 2, 1)$.
- **Independent confirmation of $\operatorname{Ext}_A^{6, 37}$ (zero Lambda algebra)**: `verify_ext_cobar.py` builds a minimal cofree comodule resolution over the Milnor dual Steenrod algebra $A_*$ up to $s = 6, t = 37$ in 0.22s. It matches all 96 bidegrees for $s \le 6, n \le 15$ and confirms $\dim \operatorname{Ext}_A^{s, s+31} = (1, 1, 2, 1, 2, 1)$, so $\dim \operatorname{Ext}_A^{6, 37} = \mathbf{1}$. (By dimension count $2 > 1$ alone, $Tr_6$ cannot be injective.)
- **Chain-level $Tr_6$ computation** (`compute_ext_and_tr6.py`, `audit3_tr5_and_details.py`):
  - **$[z_1]$ (dual to $J_1$) $\mapsto h_0^5 h_5 \ne 0$**: $\phi_6(a_6^{(31)}) = \lambda_0^5 \lambda_{31}$ (1 term, nonzero cycle); $\phi_6(a_1^{(31)})$ (1,248 terms) is homologous to $\lambda_0^5 \lambda_{31}$ via a verified 1,531-term chain in $\Lambda^5_{32}$.
  - **$[z_2]$ (dual to $J_2$) $\mapsto 0 \in \operatorname{Ext}_A^{6, 37}$**:
    - For $z_2 = v_{(3,5,6,8,8,1)}$, $\phi_6(z_2)$ is a 106-term cycle in $\Lambda^6_{31}$ satisfying $d(\phi_6(z_2)) = 0$ and $\phi_6(z_2) = d(c)$ for an explicit, verified **76-term admissible chain** $c \in \Lambda^5_{32}$ (recorded in full in `results_k6_n31.md` and `best_kernel_witness.pkl`).
    - All 35 weight-`(3,2,2,2)` dual basis elements $v_f$ appearing in $J_2$, plus the cyclic shift and transvection of $v_{(3,5,6,8,1,8)}$, map to cycles in $\Lambda^6_{31}$ with verified coboundary chains in $\Lambda^5_{32}$.
    - Meanwhile $v_{(1,2,4,8,8,8)}$ (pairing $(1, 1)$ with $(J_1, J_2)$) maps to a 2,489-term cycle homologous to $\lambda_0^5 \lambda_{31}$ (1,688-term verified chain), consistent with $Tr_6(z_1 + z_2) = h_0^5 h_5$.
  - By contrast, in degree 31 at $k = 4$ and $k = 5$, $Tr_4$ (rank $1 = \dim\text{domain} = \dim \operatorname{Ext}^{4,35}$) and $Tr_5$ (rank $2 = \dim\text{domain} = \dim \operatorname{Ext}^{5,36}$, detecting $h_0^4 h_5$ and $n$) are both isomorphisms.

---

### 5. Surprises and Notable Observations

1. **Failure of Singer's injectivity conjecture at $k = 6, n = 31$**: While $Tr_4$ and $Tr_5$ are isomorphisms in degree 31 (with $Tr_5$ detecting $h_0^4 h_5$ and $n$), at $k = 6$ the transfer domain stays 2-dimensional while $\operatorname{Ext}_A^{6, 37}$ drops to 1-dimensional ($h_0 n = 0$), leaving the new invariant $J_2 \in (QP_6^+)_{31}^{GL_6}$ dual to a nontrivial kernel class $[z_2] \in \ker(Tr_6)$.
2. **Complete indecomposability of the kernel class**: Testing all partitions $(a, b) \in \{(1,5), (2,4), (3,3)\}$ and all degree splits $n_1 + n_2 = 31$ showed that $J_2$ pairs to $0$ with every tensor-product primitive in $P_A H_{n_1}(BV_a) \otimes P_A H_{n_2}(BV_b)$ — the kernel element $[z_2]$ is purely indecomposable in 6 variables.
3. **Cross-weight hit relations are essential for $J_2$**: Restricting $(P_6^+)_{31}$ to monomials and hit generators with weight $\le (3,2,2,2)$ leaves 551 free classes instead of the true 541 ($1 + 540$); 10 hit relations in weights $\le (3,2,2,2)$ come from higher-weight hit generators cancelling down, and $c(J_2) + J_2$ actually requires those higher-weight hit generators to witness $c$-invariance.
4. **Validation note on $(QP_4)_{31}$**: The prompt noted `dim (QP_4)_31 = 191 + ...`, whereas $191 = \dim (QP_5)_9$; the true value is $\dim (QP_4)_{31} = 89 = 4\cdot 1 + 6\cdot 1 + 4\cdot 8 + 47$, confirmed independently via both `hit_solver.py` and `transfer.compute_primitives_basis(4, 31)`.
