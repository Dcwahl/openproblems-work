# Proposition 8 and Remark 4: Gemini 4 Neon reports (2026-12-09)

Two questions from Claude, given to Gemini 4 Neon (via the Antigravity CLI, sandboxed, no repository access). The
reports are reproduced as received, with local file paths removed. Claude checked both independently:
* Report A proves Proposition 8 (crown.md §7). Claude checked the proof line by line, and `scripts/linstair.py` checks
  its identities exactly and its 2 × 2 step exhaustively.
* Report B refutes a working conjecture of ours (crown.md §7, Remark 4). `scripts/arc60.py` checks its example.

Report A's side remarks on a "[[6,1]]_5 code" concern the prompt's own sketch and are not used in crown.md.

## Report A: linear staircases have no three-cut 2-dimensional subquotient

**Answer: No example exists.** There is an unconditional, characteristic-free obstruction showing that in **every** 2-dimensional subquotient $U'/U$ of **any** linear staircase representation $W$ — over **any** field $F$, for **any** site dimension $k \ge 1$ (indeed, arbitrary, possibly unequal or infinite $\dim_F W_s$), and for **any** invertible gates (symplectic or not) — **at least one pair** among the induced actions of $x, y, z$ commutes. In particular, no three-cut $h : \Gamma \to \mathrm{SL}(2, F)$ (or even $\mathrm{GL}(2, F)$, including arbitrary character/sign twists and scalar extensions) can occur.

---

### 1. Re-derivation of the staircase relations for $\Gamma$

The six gates act on the site pairs
$$\tau_1:(6,1),\quad \phi_2:(1,2),\quad \tau_3:(2,3),\quad \phi_1:(3,4),\quad \tau_2:(4,5),\quad \phi_3:(5,6).$$
Using only that gates on disjoint pairs commute:
- $\{\tau_1, \tau_2, \tau_3\}$ lie on pairwise disjoint pairs $(6,1),(4,5),(2,3)$, so they pairwise commute.
- $\{\phi_1, \phi_2, \phi_3\}$ lie on pairwise disjoint pairs $(3,4),(1,2),(5,6)$, so they pairwise commute.
- Opposite pairs are disjoint: $[\tau_i, \phi_i] = 1$ for $i = 1, 2, 3$.

Put $\Phi = \phi_1\phi_2\phi_3$ and $T = \tau_1\tau_2\tau_3$. Because the $\phi_i$ commute pairwise and the $\tau_i$ commute pairwise, both $\Phi^{-1} = \phi_1^{-1}\phi_2^{-1}\phi_3^{-1}$ and $T = \tau_1\tau_2\tau_3$ are independent of factor ordering. With $L(x) = \phi_2^{-1}\tau_1$, $L(y) = \phi_3^{-1}\tau_2$, and $L(z) = \phi_1^{-1}\tau_3$:

1. **First word:**
   $$L(y)L(x)L(y)^{-1}L(z)L(y) = (\phi_3^{-1}\tau_2)(\phi_2^{-1}\tau_1)(\tau_2^{-1}\phi_3)(\phi_1^{-1}\tau_3)(\phi_3^{-1}\tau_2).$$
   Since $\tau_2$ commutes with $\phi_2^{-1}$ and $\tau_1$, $\tau_2\phi_2^{-1}\tau_1\tau_2^{-1} = \phi_2^{-1}\tau_1$.
   Since $\phi_3$ commutes with $\phi_1^{-1}$ and $\tau_3$, $\phi_3\phi_1^{-1}\tau_3\phi_3^{-1} = \phi_1^{-1}\tau_3$.
   What remains is $\phi_3^{-1}\phi_2^{-1}\tau_1\phi_1^{-1}\tau_3\tau_2$; applying $\tau_1\phi_1^{-1} = \phi_1^{-1}\tau_1$ and reordering within $\{\phi_i^{-1}\}$ and $\{\tau_i\}$ gives $\Phi^{-1}T$.

2. **Second and third words:** Rotating the ring by $+2 \pmod 6$ cycles $(\tau_1,\tau_3,\tau_2)$ and $(\phi_2,\phi_1,\phi_3)$, hence cycles $(L(x), L(z), L(y))$ while fixing $\Phi$ and $T$. Explicitly:
   - $L(x)L(z)L(x)^{-1}L(y)L(x) = \phi_2^{-1}\underbrace{\tau_1\phi_1^{-1}\tau_3\tau_1^{-1}}_{\phi_1^{-1}\tau_3}\underbrace{\phi_2\phi_3^{-1}\tau_2\phi_2^{-1}}_{\phi_3^{-1}\tau_2}\tau_1 = \phi_2^{-1}\phi_1^{-1}\tau_3\phi_3^{-1}\tau_2\tau_1 = \Phi^{-1}T$ (using $[\tau_3,\phi_3^{-1}]=1$).
   - $L(z)L(y)L(z)^{-1}L(x)L(z) = \phi_1^{-1}\underbrace{\tau_3\phi_3^{-1}\tau_2\tau_3^{-1}}_{\phi_3^{-1}\tau_2}\underbrace{\phi_1\phi_2^{-1}\tau_1\phi_1^{-1}}_{\phi_2^{-1}\tau_1}\tau_3 = \phi_1^{-1}\phi_3^{-1}\tau_2\phi_2^{-1}\tau_1\tau_3 = \Phi^{-1}T$ (using $[\tau_2,\phi_2^{-1}]=1$).

Hence all three words equal $\Phi^{-1}T$. (This is a pure group-word consequence of disjointness, so it holds equally under right action.)

---

### 2. Proof of non-existence (all fields $F$, all $k$, all invertible gates)

**Theorem.** Let $F$ be any field, $W = \bigoplus_{s=1}^6 W_s$ a direct sum of any six $F$-vector spaces, and $L(x) = \phi_2^{-1}\tau_1$, $L(y) = \phi_3^{-1}\tau_2$, $L(z) = \phi_1^{-1}\tau_3$ a linear staircase of invertible gates on $W$. Let $U \subseteq U' \subseteq W$ be $\Gamma$-invariant subspaces (invariant under $L(g)$ and $L(g)^{-1}$; invariance under inverses is automatic when $\dim_F W < \infty$) with $\dim_F(U'/U) = 2$, and let $\rho : \Gamma \to \mathrm{GL}_F(U'/U)$ be the induced representation. Then at least two of $\rho(x), \rho(y), \rho(z)$ commute. In particular, $\rho$ is never three-cut.

#### Step 1: One-step propagation constraints on $W$
Using standard left action $v \mapsto L(g)v$, define in $\mathrm{End}_F(W)$:
$$A = L(x) - I,\quad B = L(y) - I,\quad C = L(z) - I,$$
$$A' = L(x)^{-1} - I,\quad B' = L(y)^{-1} - I,\quad C' = L(z)^{-1} - I.$$
For $x$, we have $L(x) = \phi_2^{-1}\tau_1$ and $L(x)^{-1} = \tau_1^{-1}\phi_2$ with $\tau_1$ on $(6,1)$ and $\phi_2$ on $(1,2)$. Therefore:
- $A, A'$ vanish on $W_3 \oplus W_4 \oplus W_5$ and map $W$ into $W_6 \oplus W_1 \oplus W_2$.
- For $w \in W_2$, $\tau_1(w) = w$, so $L(x)(w) = \phi_2^{-1}(w) \in W_1 \oplus W_2$, hence $A(W_2) \subseteq W_1 \oplus W_2$.
- For $w \in W_6$, $\phi_2(w) = w$, so $L(x)^{-1}(w) = \tau_1^{-1}(w) \in W_6 \oplus W_1$, hence $A'(W_6) \subseteq W_6 \oplus W_1$.

Shifting indices by $+2 \pmod 6$ (i.e. checking $y$ and $z$ identically):
- $C, C'$ vanish on $W_5 \oplus W_6 \oplus W_1$, have image in $W_2 \oplus W_3 \oplus W_4$, with $C(W_4) \subseteq W_3 \oplus W_4$ and $C'(W_2) \subseteq W_2 \oplus W_3$.
- $B, B'$ vanish on $W_1 \oplus W_2 \oplus W_3$, have image in $W_4 \oplus W_5 \oplus W_6$, with $B(W_6) \subseteq W_5 \oplus W_6$ and $B'(W_4) \subseteq W_4 \oplus W_5$.

#### Step 2: Six triple-product identities in $\mathrm{End}_F(W)$
Chasing the subspaces above gives, identically on all of $W$:
$$\begin{aligned}
BAC(W) &\subseteq BA(W_2 \oplus W_3 \oplus W_4) = BA(W_2) \subseteq B(W_1 \oplus W_2) = 0, \\
ACB(W) &\subseteq AC(W_4 \oplus W_5 \oplus W_6) = AC(W_4) \subseteq A(W_3 \oplus W_4) = 0, \\
CBA(W) &\subseteq CB(W_6 \oplus W_1 \oplus W_2) = CB(W_6) \subseteq C(W_5 \oplus W_6) = 0,
\end{aligned}$$
and using the inverse propagation bounds:
$$\begin{aligned}
CA'B(W) &\subseteq CA'(W_4 \oplus W_5 \oplus W_6) = CA'(W_6) \subseteq C(W_6 \oplus W_1) = 0, \\
BC'A(W) &\subseteq BC'(W_6 \oplus W_1 \oplus W_2) = BC'(W_2) \subseteq B(W_2 \oplus W_3) = 0, \\
AB'C(W) &\subseteq AB'(W_2 \oplus W_3 \oplus W_4) = AB'(W_4) \subseteq A(W_4 \oplus W_5) = 0.
\end{aligned}$$

*(Convention check: under right action $v \mapsto vL(g)$, the exact same six matrix identities hold since a matrix is zero iff it kills all column vectors iff it kills all row vectors. Under the reflected staircase $L(x)=\tau_1\phi_2^{-1}$, $L(y)=\tau_3\phi_1^{-1}$, $L(z)=\tau_2\phi_3^{-1}$ with common word $T\Phi^{-1}$, the same six identities hold with $y$ and $z$ swapped.)*

Because any element $f \in F[\Gamma]$ acting as $0$ on $W$ satisfies $\rho(f)(u' + U) = L(f)(u') + U = U$, it also acts as $0$ on every subquotient $U'/U$. Fix a basis of $U'/U \cong F^2$ and set $X = \rho(x)$, $Y = \rho(y)$, $Z = \rho(z) \in \mathrm{GL}(2, F)$, $a = X - I$, $b = Y - I$, $c = Z - I$, and $a' = X^{-1} - I$, $b' = Y^{-1} - I$, $c' = Z^{-1} - I$. Then
$$bac = acb = cba = 0, \qquad ca'b = bc'a = ab'c = 0.$$

#### Step 3: Classification in $\mathrm{GL}(2, F)$
First observe that if $M \in \mathrm{GL}(2, F)$ has $\operatorname{rank}(M - I) = 1$, then $\det(I - M) = 0$, so $\operatorname{tr}(M) = 1 + \det(M)$. By Cayley–Hamilton,
$$0 = M^2 - (1 + \det M)M + (\det M)I = (M - (\det M)I)(M - I),$$
so $M(M - I) = (\det M)(M - I)$. Left-multiplying by $-(\det M)^{-1}M^{-1}$ gives (in every characteristic, including $\operatorname{char} F = 2$):
$$M^{-1} - I = -M^{-1}(M - I) = -(\det M)^{-1}(M - I). \tag{$\ast$}$$

Now inspect the ranks $(r_a, r_b, r_c) \in \{0, 1, 2\}^3$ of $(a, b, c)$:

- **Case 1 (some rank is $0$).** That generator equals $I$ and commutes with both others.
- **Case 2 (at least two ranks are $2$).** Two of $a, b, c$ are invertible in $M_2(F)$. Multiplying $bac=0$ (if $a,b$ invertible), $acb=0$ (if $a,c$ invertible), or $cba=0$ (if $b,c$ invertible) by their inverses forces the third difference to be $0$, reducing to Case 1.
- **Case 3 (one rank is $2$ and two ranks are $1$).** The six identities are invariant under cycling $(x, z, y)$, so assume WLOG $r_a = 2$ (hence $a$ is invertible) and $r_b = r_c = 1$.
  - $acb = 0 \implies cb = 0$ (multiply on the left by $a^{-1}$).
  - $bc'a = 0 \implies bc' = 0$ (multiply on the right by $a^{-1}$); by $(\ast)$, $c'$ is a nonzero scalar multiple of $c$, so $bc = 0$.
  - Thus $bc = 0 = cb$, so $YZ = (I+b)(I+c) = I+b+c = (I+c)(I+b) = ZY$.
- **Case 4 ($r_a = r_b = r_c = 1$).** By $(\ast)$, $a', b', c'$ are nonzero scalar multiples of $a, b, c$, so all six permutations of the triple product vanish:
  $$bac = acb = cba = 0 \qquad\text{and}\qquad cab = bca = abc = 0.$$
  Factor $m_x = a = u_x\alpha_x^T$, $m_y = b = u_y\alpha_y^T$, $m_z = c = u_z\alpha_z^T$ with nonzero $u_i \in F^2$ and nonzero $\alpha_i^T \in (F^2)^*$, and set $p_{ij} = \alpha_i^T u_j \in F$. For any permutation $(i, j, \ell)$ of $(x, y, z)$, the rank-1 matrix $u_i\alpha_\ell^T$ is nonzero, so $0 = m_i m_j m_\ell = p_{ij}p_{j\ell}(u_i\alpha_\ell^T)$ implies $p_{ij}p_{j\ell} = 0$.
  - From $bac = acb = cba = 0$: $p_{yx}p_{xz} = p_{xz}p_{zy} = p_{zy}p_{yx} = 0$. Since $F$ is a field, at least **two** of $\{p_{yx}, p_{xz}, p_{zy}\}$ equal $0$.
  - From $cab = bca = abc = 0$: $p_{zx}p_{xy} = p_{xy}p_{yz} = p_{yz}p_{zx} = 0$, so at least **two** of $\{p_{zx}, p_{xy}, p_{yz}\}$ equal $0$.
  - Together these give at least $4$ zeros distributed across the $3$ disjoint pairs $\{p_{xy}, p_{yx}\}$, $\{p_{yz}, p_{zy}\}$, $\{p_{zx}, p_{xz}\}$. By the pigeonhole principle, some pair $\{i, j\}$ satisfies $p_{ij} = p_{ji} = 0$. Then $m_i m_j = 0 = m_j m_i$, so $(I + m_i)(I + m_j) = (I + m_j)(I + m_i)$, and the corresponding two generators commute. $\blacksquare$

#### Immediate corollaries and remarks
- **Simpler $\mathrm{SL}(2, F)$ specialization:** When $X, Y, Z \in \mathrm{SL}(2, F)$, the three forward identities $bac = acb = cba = 0$ alone suffice: $\operatorname{rank}(M - I) = 1$ with $\det M = 1$ implies $(M - I)^2 = 0$ (unipotent), so $\operatorname{im}(M-I) = \ker(M-I)$ is the unique fixed line. In Case 3, $cb = 0 \implies \operatorname{im}(b) = \ker(c) \implies \ell_y = \ell_z \implies YZ = ZY$; in Case 4, at least two of $\{\ell_z = \ell_x,\, \ell_x = \ell_y,\, \ell_y = \ell_z\}$ hold, so $\ell_x = \ell_y = \ell_z$ and all three generators pairwise commute.
- **Character twists, projective gates, and field extensions:** Because the theorem covers all of $\mathrm{GL}(2, F)$ for every field $F$, rescaling the gates to act as nonzero scalars (rather than $1$) on their 4 untouched sites, twisting $h : \Gamma \to \mathrm{SL}(2, F)$ by any 1-dimensional character $\chi : \Gamma \to F^\times$ (in particular any sign character $x, y, z \mapsto \pm 1$), or passing to a subquotient of $W \otimes_F K$ for an extension field $K/F$ still forces a commuting pair.
- **Symplectic specialization:** For $W = S^\perp$ / $S$ and unipotent $h(a)$ with representative $M_a \in S^\perp \cap W_{\operatorname{supp}(a)}$, the identity $BAC = 0$ says geometrically that $(L(x)-I)(M_z) = (L(x)-I)((M_z)_2) \in W_1 \oplus W_2$ is disjoint from $W_4 \oplus W_5 \oplus W_6 \ni M_y$, forcing $\omega((h(x)-I)[M_z], [M_y]) = 0$.
- **Sharpness:** A *two-cut* 2-dimensional subrepresentation exists already at $k = 2$: take $\tau_1 = \phi_2 = \tau_3 = \phi_3 = I$ and let $\phi_1^{-1}$ on $(3,4)$ and $\tau_2$ on $(4,5)$ act on $W_4 = \mathbb{F}_5^2$ as any two generators of $\mathrm{SL}(2, 5)$ (and trivially on $W_3, W_5$). Then $W_4$ is invariant with $h(x) = I$ and $\langle h(y), h(z) \rangle = \mathrm{SL}(2, 5)$.

---

### 3. Verification of `sl25_three.npy` and the three known facts

**Dataset `sl25_three.npy`:**
- Contains $7680$ distinct triples in $\{0,\dots,4\}^{3\times 2\times 2}$. Every triple has all determinants $1 \bmod 5$, satisfies both relations of $\Gamma$, is three-cut, and generates the entire group $\mathrm{SL}(2, 5)$ (order $120$).
- Closed under all $8$ sign twists $(\pm 1, \pm 1, \pm 1)$. The $7680$ triples split evenly across $32$ trace triples ($240$ each):
  - $8$ trace triples in $\{2, 3\}^3$ ($1920$ homs total, of which $240$ are strictly unipotent with trace $(2, 2, 2)$): all $1920$ send $x, y, z$ to signs times unipotents with three distinct fixed lines, matching the prompt.
  - $24$ trace triples that are permutations of $\{1, 4\} \times \{2, 3\} \times \{2, 3\}$ ($5760$ homs total): one generator has trace $\pm 1 \pmod 5$ (order $3$ or $6$, no eigenvalues in $\mathbb{F}_5$) and the other two are $\pm$ unipotent.
- Under $\mathrm{PGL}(2, 5)$ conjugation, the $8$ sign twists, and the $3$ cyclic shifts $(x,y,z) \mapsto (z,x,y)$, the $7680$ triples are generated by $4$ representatives ($64$ $\mathrm{PGL}(2, 5)$-orbits of size $120$). Every pair $(U, V)$ in every triple has $\det(UV - VU) \in \{1, 4\} \pmod 5$, so no pair shares an eigenvector even over $\overline{\mathbb{F}}_5$.
- Direct consistency check of Step 2 on `sl25_three.npy`: $0$ of the $7680$ triples satisfy even a single forward identity among $BAC=0, ACB=0, CBA=0$. For the reversed orientation, $240$ satisfy each single identity (e.g., $120$ of trace $(3,2,2)$ and $120$ of trace $(4,2,2)$ satisfy $CAB=0$), while $0$ satisfy all three. Checking all $64$ scalar twists in $(\mathbb{F}_5^\times)^3$ also yields $0$ triples satisfying either cyclic triple of identities. (Also exhaustively verified Step 3 with $0$ violations across all $6^3 = 216$ triples in $\mathrm{GL}(2, \mathbb{F}_2)$ and all $48^3 = 110{,}592$ triples in $\mathrm{GL}(2, \mathbb{F}_3)$.)

**Known fact (1):** **Correct.** By definition, $L(x) = \phi_2^{-1}\tau_1$ acts as the identity on $W_3 \oplus W_4 \oplus W_5$, $L(y) = \phi_3^{-1}\tau_2$ on $W_1 \oplus W_2 \oplus W_3$, and $L(z) = \phi_1^{-1}\tau_3$ on $W_5 \oplus W_6 \oplus W_1$.

**Known fact (2):** **Conclusion is correct, with a few minor gaps/caveats in the stated sketch:**
- The intertwining equation $V_s h(a) = V_s$ on untouched sites forces rows of $V_s$ to be left *$+1$-eigenvectors* of $h(a)$. If $h(a) = -u$ with $u$ unipotent ($\operatorname{char} F \neq 2$), then $h(a)$ has no eigenvalue $+1$, so $V_s = 0$ immediately (stronger than rank $\le 1$).
- Writing each $h(a)$ as a sign times a unipotent covers only $1920$ of the $7680$ homs in `sl25_three.npy`, not the remaining $5760$ (nor arbitrary three-cut $h : \Gamma \to \mathrm{SL}(2, F)$). Moreover, over a general field $F$, "three-cut" alone does not forbid two generators of $\mathrm{SL}(2, F)$ from sharing an eigenvector — e.g. over $\mathbb{F}_7$, $\operatorname{diag}(2, 4)$ and $\bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)$ neither commute nor anticommute yet share the left eigenvector $(0, 1)$. (For `sl25_three.npy` itself, pairs indeed never share an eigenvector, and the trace-$\pm 1$ elements have no eigenvalues in $\mathbb{F}_5$, so the subrepresentation proof goes through there too.)
- In the unipotent case with $V_1 = V_3 = V_5 = 0$, the site-$6$ block of $\tau_1 V = \phi_2 V h(x)$ gives $P V_6 = V_6 h(x)$ (where $P$ is the $(6,6)$ block of $\tau_1$). If $V_6 \neq 0$, writing $V_6 = c_6 r_z^T$ indeed forces $r_z^T$ to be a left eigenvector of $h(x)$, contradiction; thus $V_6 = 0$, and cyclically $V_2 = V_4 = 0$, contradicting injectivity.
- Duality is correct: $L^*(g) = (L(g)^{-1})^T$ is again a linear staircase via $L^*(x) = \phi_2^T (\tau_1^{-1})^T$, with dual action $h^*(g) = (h(g)^{-1})^T \in \mathrm{SL}(2, F)$ still three-cut. Complete reducibility over $\mathbb{C}$ with unitary gates (via orthogonal complements) and Maschke's theorem for $p \nmid |L(\Gamma)|$ when $L(\Gamma)$ is finite are both correct — though by Section 2, non-split subquotients with $p \mid |L(\Gamma)|$ (and non-unitary maps over $\mathbb{C}$) are also impossible.

**Known fact (3):** **Mostly correct, with one overstated step:**
- For a $[[6,1]]_5$ stabilizer code $S \subset W = \mathbb{F}_5^{12}$ ($\dim S = 5$, isotropic), $S^\perp/S \cong \mathbb{F}_5^2$ is symplectic and any $S$-preserving symplectic map induces an element of $\mathrm{Sp}(2, 5) = \mathrm{SL}(2, 5)$ (with symplectic gates representing two-qudit Cliffords modulo Paulis).
- **Overstatement ("A logical operator supported on the arc complementary to the generator's 3-site arc is fixed, so $h(a)$ must be a transvection"):** For any partition $A \sqcup B = \{1,\dots,6\}$ into two 3-site arcs, letting $m(R) = \dim((S^\perp \cap W_R)/(S \cap W_R))$, one has $m(A) + m(B) = 12 - 2\dim S = 2$. A nontrivial logical operator on $B$ is guaranteed when $S \cap W_B = 0$ (no nontrivial stabilizer supported inside $B$, which forces $\dim(S^\perp \cap W_B) = 6 - 5 = 1 = m(B)$). Without that extra assumption, $m(B) = 0$ (and $m(A) = 2$) is possible — for example, the $[[3,1,2]]_5$ code on sites $(2,4,6)$ tensored with ancillas on $(1,3,5)$,
  $$S = \langle X_2 X_4 X_6,\; Z_2 Z_4 Z_6^3,\; Z_1,\; Z_3,\; Z_5 \rangle,$$
  is a valid $[[6,1]]_5$ code with $m(345) = m(123) = m(561) = 0$ and $m(612) = m(456) = m(234) = 2$. (Similarly, placing the logical qudit on site $1$ with $Z_2,\dots,Z_6$ gives $m(345)=0$ and allows $\phi_2^{-1}\tau_1$ to induce *any* element of $\mathrm{SL}(2, 5)$.) Also, strictly speaking, transvections have trace $+2$, matching the $240$ strictly unipotent triples in `sl25_three.npy` ($1920$ after allowing sign twists). Regardless, Section 2 rules out *all* $[[6,1]]_5$ codes without assuming $m(B) = 1$.
- **Factorization condition ($M = \phi_2^{-1}\tau_1 \iff M(W_2) \subseteq W_1 \oplus W_2$ for $M \in \mathrm{Sp}(W_6 \oplus W_1 \oplus W_2)$):** **Correct.** Necessity is immediate since $\tau_1|_{W_2} = \mathrm{id}_{W_2}$. Conversely, if $V_2 = M(W_2) \subseteq W_1 \oplus W_2$, then $V_2$ is nondegenerate symplectic of dimension $\dim W_2$, so $V_1 = V_2^\perp \cap (W_1 \oplus W_2)$ is nondegenerate of dimension $\dim W_1$ with $W_1 \oplus W_2 = V_1 \oplus^\perp V_2$. Choose any symplectomorphism $\alpha : W_1 \xrightarrow{\sim} V_1$, define $\psi \in \mathrm{Sp}(W_1 \oplus W_2)$ by $\psi|_{W_1} = \alpha$ and $\psi|_{W_2} = M|_{W_2}$, extend by $\mathrm{id}_{W_6}$, and set $\phi_2 = \psi^{-1}$ and $\tau_1 = \phi_2 M$. Then $\tau_1|_{W_2} = \mathrm{id}_{W_2}$, and since $\tau_1$ is symplectic it also preserves $W_2^\perp = W_6 \oplus W_1$, so $\tau_1$ is a symplectic gate on $(6,1)$ with $M = \phi_2^{-1}\tau_1$. *(For general non-symplectic $M \in \mathrm{GL}(W_6 \oplus W_1 \oplus W_2)$, the exact condition is $M(W_2) \subseteq W_1 \oplus W_2$ **and** $M^{-1}(W_6) \subseteq W_6 \oplus W_1$.)*

---

### 4. Bonus observation on higher-dimensional $\overline{\mathbb{F}}_5[\mathrm{SL}(2,5)]$-subquotients

The same triple-product identities restrict higher-dimensional subquotients of $W$. Over $\overline{\mathbb{F}}_5$, the complete list of nontrivial irreducible representations of $\mathrm{SL}(2, 5)$ is $\{\operatorname{Sym}^d(\overline{\mathbb{F}}_5^2) : d = 1, 2, 3, 4\}$ (dimensions $2, 3, 4, 5$). Checking the $4$ generating orbit representatives of `sl25_three.npy` over $\mathbb{F}_{25}$ (which contains all eigenvalues of every generator on $\operatorname{Sym}^d$, namely $1$ for unipotents and $6$th roots of unity for trace-$1$ elements) together with all singular/invertible scalar combinations in $(\overline{\mathbb{F}}_5^\times)^3$ shows **zero** solutions to either $BAC = ACB = CBA = 0$ or $CAB = BCA = ABC = 0$. Thus, in characteristic $5$, *no* character twist $\chi \otimes (\operatorname{Sym}^d \circ h)$ ($1 \le d \le 4$) of any $h$ in `sl25_three.npy` can occur as a subquotient of any linear staircase $W$.

---

### 5. What could not be completed / remains open

- The question asked in `PROMPT.md` (existence of a 2-dimensional three-cut subquotient $U'/U$ of a linear staircase $W$) is **fully resolved** in the negative with no remaining restrictions on $F$, $k$, or the gates.
- The broader **payoff** question — whether a linear staircase group $L(\Gamma) \subseteq \mathrm{GL}(W)$ can still admit an *abstract* surjective homomorphism $q : L(\Gamma) \twoheadrightarrow \mathrm{SL}(2, 5)$ with $q \circ L$ three-cut that does **not** factor through a 2-dimensional subquotient of $W$ (e.g., via an irreducible composition factor of $W$ in characteristic $p \neq 5$ of dimension $\ge 3$, or via an irreducible composition factor factoring through a larger group $H \twoheadrightarrow \mathrm{SL}(2, 5)$ with a nontrivial $p'$-normal subgroup), or whether a *non-linear* permutation/unitary staircase on $\mathcal{H}_1 \otimes \dots \otimes \mathcal{H}_6$ achieves a three-cut ring/crown decomposition — was not settled here. (For reference, already at $k = 1$ over $\mathbb{F}_5$, random linear staircases generate the full $36$-dimensional matrix algebra $M_6(\mathbb{F}_5)$.)


## Report B: the qubit-site arc lemma is false

The conjectured lemma is **false** for six qubits ($d = 2$). It fails even in the strongest non-degenerate regime: directly inside the $xz$-plane slice mentioned in the prompt, at $t = 60^\circ$, with axes
$$n_x = (1, 0, 0), \qquad n_y = (0, 1, 0), \qquad n_z = \left(\tfrac{1}{2}, 0, \tfrac{\sqrt{3}}{2}\right),$$
which are linearly independent and satisfy $n_x \cdot n_z = \tfrac{1}{2} \notin \{-1, 0, 1\}$. Every 3-arc sees its assigned Bloch component with full contrast ($\|\Lambda_A(n_A \cdot \sigma)\|_1 = 2$), every adjacent pair of sites sees nothing, and every single site is maximally mixed ($\tfrac{1}{2} I_2$).

---

### 1. Explicit Counterexample ($d = 2$, angle $60^\circ$)

Let $\omega = e^{2\pi i / 3}$, so $\bar{\omega} = \omega^2$, $\omega^3 = 1$, and $1 + \omega + \omega^2 = 0$. Write $X_j, Z_j$ for Pauli operators on site $j \in \{1,\dots,6\}$ and $\mathrm{SWAP}_{jk}$ for the unitary swapping qubits $j$ and $k$ (each tensored with identity elsewhere).

1. **On sites $(1, 3)$**, take the two Bell states
   $$|\Phi^+\rangle_{13} = \frac{|00\rangle + |11\rangle}{\sqrt{2}}, \qquad |\Psi^+\rangle_{13} = \frac{|01\rangle + |10\rangle}{\sqrt{2}}.$$

2. **On sites $(2, 4, 5, 6)$** (qubits ordered as $|q_2 q_4 q_5 q_6\rangle$), set
   $$|a\rangle = |0110\rangle + |1001\rangle, \qquad |b\rangle = |0011\rangle + |1100\rangle, \qquad |c\rangle = |0101\rangle + |1010\rangle,$$
   and define
   $$|\phi_+\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega |b\rangle + \omega^2 |c\rangle\bigr), \qquad |\phi_-\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega^2 |b\rangle + \omega |c\rangle\bigr).$$
   (These form an orthonormal basis of the two-dimensional spin-$0$ subspace of four qubits.)

3. **Encoding isometry.** First define $V_0 : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes 6}$ by
   $$V_0|0\rangle = |\Phi^+\rangle_{13} \otimes |\phi_+\rangle_{2456}, \qquad V_0|1\rangle = |\Psi^+\rangle_{13} \otimes |\phi_-\rangle_{2456}.$$
   To place the axes explicitly at $n_x = e_x$, $n_y = e_y$, $n_z = (\tfrac{1}{2}, 0, \tfrac{\sqrt{3}}{2})$, compose with the single-qubit logical unitary $U = \frac{I - i\sigma_x}{\sqrt{2}} = e^{-i\frac{\pi}{4}\sigma_x}$ and set $V = V_0 U^\dagger$, i.e.,
   $$V|0\rangle = \frac{1}{\sqrt{2}}\bigl(V_0|0\rangle + i V_0|1\rangle\bigr), \qquad V|1\rangle = \frac{1}{\sqrt{2}}\bigl(i V_0|0\rangle + V_0|1\rangle\bigr).$$
   ($V_0$ itself is already a counterexample with $n_x^{(0)} = (1,0,0)$, $n_y^{(0)} = (0,0,1)$, $n_z^{(0)} = (\tfrac{1}{2}, \tfrac{\sqrt
The conjectured lemma is **false** (already for qubits, $d = 2$), even under the strongest non-degeneracy conditions: $n_x, n_y, n_z$ linearly independent in $\mathbb{R}^3$, lying directly in the prompt's $xz$-plane test family at $t = 60^\circ$, with full logical contrast on all six 3-arcs, zero logical information on every adjacent pair of sites, and every single site maximally mixed ($\rho_i = \frac{1}{2}I_2$).

---

### Explicit Counterexample ($d = 2$, $t = 60^\circ$ in the $xz$-plane)

#### 1. Target axes
Take the three unit vectors
$$n_x = (1, 0, 0), \qquad n_y = (0, 1, 0), \qquad n_z = \left(\frac{1}{2},\, 0,\, \frac{\sqrt{3}}{2}\right).$$
They span $\mathbb{R}^3$, with $n_x \cdot n_y = n_y \cdot n_z = 0$ and
$$n_x \cdot n_z = \frac{1}{2} \notin \{-1, 0, 1\} \qquad (\angle(n_x, n_z) = 60^\circ).$$

#### 2. Encoding isometry $V : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes 6}$
Let $\omega = e^{2\pi i/3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$ (so $\omega^3 = 1$, $\overline{\omega} = \omega^2$, and $1 + \omega + \omega^2 = 0$).

Group the six ring qubits as $\{1, 3\}$ and $\{2, 4, 5, 6\}$.
- On qubits $(1, 3)$, take the two Bell states
  $$|\Phi^+\rangle_{13} = \frac{|00\rangle + |11\rangle}{\sqrt{2}}, \qquad |\Psi^+\rangle_{13} = \frac{|01\rangle + |10\rangle}{\sqrt{2}}.$$
- On qubits $(2, 4, 5, 6)$ (in that order), let
  $$|a\rangle = |0110\rangle + |1001\rangle, \qquad |b\rangle = |0011\rangle + |1100\rangle, \qquad |c\rangle = |0101\rangle + |1010\rangle,$$
  and define (a basis of the 2-dimensional spin-0 subspace of four qubits)
  $$|\phi_+\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega |b\rangle + \omega^2 |c\rangle\bigr), \qquad |\phi_-\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega^2 |b\rangle + \omega |c\rangle\bigr).$$

First define $V_0 : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes 6}$ by
$$V_0|0\rangle = |\Phi^+\rangle_{13} \otimes |\phi_+\rangle_{2456}, \qquad V_0|1\rangle = |\Psi^+\rangle_{13} \otimes |\phi_-\rangle_{2456}.$$
Because $|a\rangle, |b\rangle, |c\rangle$ are pairwise orthogonal of squared norm $2$, we have $\|\phi_\pm\|^2 = 1$ and $\langle \phi_+ | \phi_- \rangle = \frac{2}{6}(1 + \omega + \omega^2) = 0$. Since $\{|\Phi^+\rangle_{13}, |\Psi^+\rangle_{13}\}$ is also orthonormal, $V_0^\dagger V_0 = I_2$.

Finally, apply the single-qubit logical basis change $U = \frac{1}{\sqrt{2}}(I_2 - i\sigma_x) = e^{-i\frac{\pi}{4}\sigma_x}$ and set
$$V = V_0 U^\dagger,$$
explicitly:
$$V|0\rangle = \frac{1}{\sqrt{2}}\bigl(|\Phi^+\rangle_{13}|\phi_+\rangle_{2456} + i|\Psi^+\rangle_{13}|\phi_-\rangle_{2456}\bigr), \qquad V|1\rangle = \frac{1}{\sqrt{2}}\bigl(i|\Phi^+\rangle_{13}|\phi_+\rangle_{2456} + |\Psi^+\rangle_{13}|\phi_-\rangle_{2456}\bigr).$$
Clearly $V^\dagger V = U V_0^\dagger V_0 U^\dagger = I_2$.

*(Note: $V_0$ itself is already a valid counterexample for the axes $n_x^{(0)} = (1,0,0)$, $n_y^{(0)} = (0,0,1)$, $n_z^{(0)} = (\frac{1}{2}, \frac{\sqrt{3}}{2}, 0)$; rotating to $V = V_0 U^\dagger$ merely places the axes into the prompt's $xz$-plane family.)*

#### 3. Explicit reflection operators on all six 3-arcs
Let $X_j, Z_j$ denote Pauli $\sigma_x, \sigma_z$ on site $j$, and $\mathrm{SWAP}_{jk}$ swap qubits $j$ and $k$ (with identity on all unlisted sites). Define the unitary 3-cycle $C_{456} = \mathrm{SWAP}_{45}\mathrm{SWAP}_{56}$ on $\{4,5,6\}$ (so $C_{456}^3 = I$ and $C_{456}^2 = C_{456}^\dagger$) and its $\omega$-eigenprojector
$$P_\omega = \frac{1}{3}\bigl(I + \omega^2 C_{456} + \omega C_{456}^\dagger\bigr).$$
Direct expansion checks $P_\omega^\dagger = P_\omega$, $C_{456} P_\omega = \omega P_\omega$, $C_{456}^\dagger P_\omega = \omega^2 P_\omega$, and hence $P_\omega^2 = P_\omega$.

Now consider the six operators, each supported solely on its subscripted 3-arc:
$$\begin{aligned}
R_{345} &= X_3 \otimes \mathrm{SWAP}_{45}, & R_{612} &= X_1 \otimes \mathrm{SWAP}_{26}, \\
R_{123} &= Z_1 Z_3, & R_{456} &= I - 2 P_\omega, \\
R_{561} &= -X_1 \otimes \mathrm{SWAP}_{56}, & R_{234} &= -X_3 \otimes \mathrm{SWAP}_{24}.
\end{aligned}$$
Each of the six is Hermitian and satisfies $R_A^2 = I$ (for $R_{456}$, $(I - 2P_\omega)^2 = I - 4P_\omega + 4P_\omega^2 = I$).

#### 4. Analytic verification of the arc conditions
First check the permutation action on $|a\rangle, |b\rangle, |c\rangle$ (slot order $(2, 4, 5, 6)$):
- $\mathrm{SWAP}_{45}$ (slots $2 \leftrightarrow 3$) fixes $0110, 1001$ and exchanges $0011 \leftrightarrow 0101$, $1100 \leftrightarrow 1010$, so it fixes $|a\rangle$ and swaps $|b\rangle \leftrightarrow |c\rangle$.
- $\mathrm{SWAP}_{26}$ (slots $1 \leftrightarrow 4$) fixes $0110, 1001$ and exchanges $0011 \leftrightarrow 1010$, $1100 \leftrightarrow 0101$, so it also fixes $|a\rangle$ and swaps $|b\rangle \leftrightarrow |c\rangle$.
  Hence
  $$\mathrm{SWAP}_{45}|\phi_\pm\rangle = \mathrm{SWAP}_{26}|\phi_\pm\rangle = |\phi_\mp\rangle.$$
- $\mathrm{SWAP}_{56}$ (slots $3 \leftrightarrow 4$) fixes $0011, 1100$ and exchanges $0110 \leftrightarrow 0101$, $1001 \leftrightarrow 1010$, so it fixes $|b\rangle$ and swaps $|a\rangle \leftrightarrow |c\rangle$.
- $\mathrm{SWAP}_{24}$ (slots $1 \leftrightarrow 2$) fixes $0011, 1100$ and exchanges $0110 \leftrightarrow 1010$, $1001 \leftrightarrow 0101$, so it also fixes $|b\rangle$ and swaps $|a\rangle \leftrightarrow |c\rangle$.
  Since $|c\rangle + \omega|b\rangle + \omega^2|a\rangle = \omega^2(|a\rangle + \omega^2|b\rangle + \omega|c\rangle)$, we get
  $$\mathrm{SWAP}_{56}|\phi_+\rangle = \mathrm{SWAP}_{24}|\phi_+\rangle = \omega^2|\phi_-\rangle, \qquad \mathrm{SWAP}_{56}|\phi_-\rangle = \mathrm{SWAP}_{24}|\phi_-\rangle = \omega|\phi_+\rangle.$$
- Composing gives $C_{456}|\phi_+\rangle = \mathrm{SWAP}_{45}(\omega^2|\phi_-\rangle) = \omega^2|\phi_+\rangle$ and $C_{456}|\phi_-\rangle = \mathrm{SWAP}_{45}(\omega|\phi_+\rangle) = \omega|\phi_-\rangle$. Thus $P_\omega|\phi_+\rangle = 0$ and $P_\omega|\phi_-\rangle = |\phi_-\rangle$, so
  $$R_{456}|\phi_+\rangle = +|\phi_+\rangle, \qquad R_{456}|\phi_-\rangle = -|\phi_-\rangle.$$

Combining with $X_1|\Phi^+\rangle = X_3|\Phi^+\rangle = |\Psi^+\rangle$, $X_1|\Psi^+\rangle = X_3|\Psi^+\rangle = |\Phi^+\rangle$, and $Z_1 Z_3|\Phi^+\rangle = +|\Phi^+\rangle$, $Z_1 Z_3|\Psi^+\rangle = -|\Psi^+\rangle$ yields (using $-\omega = \frac{1}{2} - i\frac{\sqrt{3}}{2}$ and $-\omega^2 = \frac{1}{2} + i\frac{\sqrt{3}}{2}$):
$$\begin{aligned}
R_{345} V_0 &= R_{612} V_0 = V_0 \sigma_x, \\
R_{123} V_0 &= R_{456} V_0 = V_0 \sigma_z, \\
R_{561} V_0 &= R_{234} V_0 = V_0 \begin{pmatrix} 0 & -\omega \\ -\omega^2 & 0 \end{pmatrix} = V_0 \left(\frac{1}{2}\sigma_x + \frac{\sqrt{3}}{2}\sigma_y\right).
\end{aligned}$$

Now conjugate by $U = \frac{1}{\sqrt{2}}(I_2 - i\sigma_x)$, which satisfies $U\sigma_x U^\dagger = \sigma_x$, $U\sigma_y U^\dagger = \sigma_z$, and $U\sigma_z U^\dagger = -\sigma_y$. Since $R_A V_0 = V_0 L \implies R_A V = V (U L U^\dagger)$:
$$\begin{aligned}
R_{345} V &= R_{612} V = V \sigma_x = V(n_x \cdot \sigma), \\
(-R_{123}) V &= (-R_{456}) V = V \sigma_y = V(n_y \cdot \sigma), \\
R_{561} V &= R_{234} V = V\
The conjectured lemma is **false**. Below is an explicit, exact counterexample on six qubits ($d = 2$) lying directly in the $xz$-plane slice mentioned in the prompt, with linearly independent unit axes
$$n_x = (1, 0, 0), \qquad n_y = (0, 1, 0), \qquad n_z = \left(\frac{1}{2}, 0, \frac{\sqrt{3}}{2}\right),$$
so $n_x \cdot n_y = n_y \cdot n_z = 0$, while $n_x \cdot n_z = \frac{1}{2}$ (angle $t = 60^\circ$, neither parallel nor orthogonal). Every 3-arc sees its assigned axis with full contrast ($\|\Lambda_A(n_A \cdot \sigma)\|_1 = 2$), every adjacent pair of sites sees nothing, and every single qubit has reduced state $\frac{1}{2} I_2$ independent of the logical state.

---

### 1. Explicit counterexample

Write basis states of $(\mathbb{C}^2)^{\otimes 6}$ as $|q_1 q_2 q_3 q_4 q_5 q_6\rangle$, and let $\omega = e^{2\pi i / 3}$ (so $\omega^3 = 1$, $\overline{\omega} = \omega^2$, and $1 + \omega + \omega^2 = 0$).

On qubits $(2, 4, 5, 6)$ (listed in that order), partition the six Hamming-weight-$2$ bitstrings into three pairs:
$$|a\rangle = |0110\rangle + |1001\rangle, \qquad |b\rangle = |0011\rangle + |1100\rangle, \qquad |c\rangle = |0101\rangle + |1010\rangle,$$
and set (spanning the two-dimensional spin-$0$ / singlet subspace of four qubits)
$$|\phi_+\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega|b\rangle + \omega^2|c\rangle\bigr), \qquad |\phi_-\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega^2|b\rangle + \omega|c\rangle\bigr).$$
On qubits $(1, 3)$, take the orthonormal Bell states
$$|\Phi^+\rangle_{13} = \frac{1}{\sqrt{2}}\bigl(|00\rangle + |11\rangle\bigr), \qquad |\Psi^+\rangle_{13} = \frac{1}{\sqrt{2}}\bigl(|01\rangle + |10\rangle\bigr).$$

First define $V_0 : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes 6}$ by
$$V_0|0\rangle = |\Phi^+\rangle_{13} \otimes |\phi_+\rangle_{2456}, \qquad V_0|1\rangle = |\Psi^+\rangle_{13} \otimes |\phi_-\rangle_{2456}.$$
Then rotate the logical basis by the unitary $U = \frac{1}{\sqrt{2}}(I_2 - i\sigma_x) = e^{-i\frac{\pi}{4}\sigma_x}$ to define
$$V = V_0 U^\dagger.$$

---

### 2. Analytic proof that $V$ satisfies the hypothesis

**Step 1 ($V_0$ and $V$ are isometries).**
The vectors $|a\rangle, |b\rangle, |c\rangle$ are pairwise orthogonal with squared norm $2$, so
$$\langle \phi_\pm | \phi_\pm \rangle = \frac{2 + 2 + 2}{6} = 1, \qquad \langle \phi_+ | \phi_- \rangle = \frac{2(1 + \omega + \omega^2)}{6} = 0.$$
Since $|\Phi^+\rangle_{13}$ and $|\Psi^+\rangle_{13}$ are also orthonormal, $V_0^\dagger V_0 = I_2$, hence $V^\dagger V = U V_0^\dagger V_0 U^\dagger = I_2$.

**Step 2 (Action of swaps on $|\phi_\pm\rangle_{2456}$).**
Directly swapping the corresponding slots of $(q_2, q_4, q_5, q_6)$:
- $\mathrm{SWAP}_{45}$ (slots $2,3$) fixes $|a\rangle$ and exchanges $|b\rangle \leftrightarrow |c\rangle$, so
  $$\mathrm{SWAP}_{45}|\phi_+\rangle = |\phi_-\rangle, \qquad \mathrm{SWAP}_{45}|\phi_-\rangle = |\phi_+\rangle.$$
- $\mathrm{SWAP}_{26}$ (slots $1,4$) fixes $0110, 1001$ (hence $|a\rangle$) and swaps $0011 \leftrightarrow 1010$, $1100 \leftrightarrow 0101$ (hence $|b\rangle \leftrightarrow |c\rangle$), so
  $$\mathrm{SWAP}_{26}|\phi_+\rangle = |\phi_-\rangle, \qquad \mathrm{SWAP}_{26}|\phi_-\rangle = |\phi_+\rangle.$$
- $\mathrm{SWAP}_{56}$ (slots $3,4$) fixes $|b\rangle$ and exchanges $|a\rangle \leftrightarrow |c\rangle$, so
  $$\mathrm{SWAP}_{56}|\phi_+\rangle = \frac{1}{\sqrt{6}}\bigl(|c\rangle + \omega|b\rangle + \omega^2|a\rangle\bigr) = \omega^2 |\phi_-\rangle, \qquad \mathrm{SWAP}_{56}|\phi_-\rangle = \omega |\phi_+\rangle.$$
- $\mathrm{SWAP}_{24}$ (slots $1,2$) fixes $|b\rangle$ and swaps $0110 \leftrightarrow 1010$, $1001 \leftrightarrow 0101$ (hence $|a\rangle \leftrightarrow |c\rangle$), so
  $$\mathrm{SWAP}_{24}|\phi_+\rangle = \omega^2 |\phi_-\rangle, \qquad \mathrm{SWAP}_{24}|\phi_-\rangle = \omega |\phi_+\rangle.$$

Now let $C_{456} = \mathrm{SWAP}_{45}\,\mathrm{SWAP}_{56}$, which acts only on $\{4,5,6\}$ as a $3$-cycle permutation of qubits; hence $C_{456}$ is unitary with $C_{456}^3 = I$ and $C_{456}^2 = C_{456}^\dagger$. From the relations above,
$$C_{456}|\phi_+\rangle = \mathrm{SWAP}_{45}(\omega^2|\phi_-\rangle) = \omega^2|\phi_+\rangle, \qquad C_{456}|\phi_-\rangle = \mathrm{SWAP}_{45}(\omega|\phi_+\rangle) = \omega|\phi_-\rangle.$$
Set
$$P_\omega = \frac{1}{3}\bigl(I + \omega^2 C_{456} + \omega C_{456}^\dagger\bigr), \qquad R_{456} = I - 2P_\omega.$$
Then $P_\omega$ is supported on $\{4,5,6\}$, satisfies $P_\omega^\dagger = P_\omega$, $C_{456} P_\omega = \omega P_\omega$, $C_{456}^\dagger P_\omega = \omega^2 P_\omega$, and therefore $P_\omega^2 = P_\omega$. Thus $R_{456}$ is Hermitian and unitary ($R_{456}^2 = I$). Since
$$P_\omega|\phi_+\rangle = \frac{1 + \omega + \omega^2}{3}|\phi_+\rangle = 0, \qquad P_\omega|\phi_-\rangle = \frac{1 + 1 + 1}{3}|\phi_-\rangle = |\phi_-\rangle,$$
we have $R_{456}|\phi_+\rangle = +|\phi_+\rangle$ and $R_{456}|\phi_-\rangle = -|\phi_-\rangle$.

**Step 3 (Six arc-supported logical reflections).**
On $(1,3)$, both $X_1$ and $X_3$ swap $|\Phi^+\rangle_{13} \leftrightarrow |\Psi^+\rangle_{13}$, while $Z_1 Z_3 |\Phi^+\rangle_{13} = +|\Phi^+\rangle_{13}$ and $Z_1 Z_3 |\Psi^+\rangle_{13} = -|\Psi^+\rangle_{13}$. Define six Hermitian unitaries, each acting as the identity outside its subscripted 3-arc:
- $R_{345} = X_3 \otimes \mathrm{SWAP}_{45}$, $\quad R_{612} = X_1 \otimes \mathrm{SWAP}_{26}$,
- $R_{123} = Z_1 Z_3$, $\quad R_{456} = I - 2P_\omega$,
- $R_{561} = -X_1 \otimes \mathrm{SWAP}_{56}$, $\quad R_{234} = -X_3 \otimes \mathrm{SWAP}_{24}$.

Using $-\omega = \frac{1}{2} - i\frac{\sqrt{3}}{2}$ and $-\omega^2 = \frac{1}{2} + i\frac{\sqrt{3}}{2}$, their actions on $V_0$ are:
$$\begin{aligned}
R_{345} V_0 &= R_{612} V_0 = V_0 \sigma_x, \\
R_{123} V_0 &= R_{456} V_0 = V_0 \sigma_z, \\
R_{561} V_0 &= R_{234} V_0 = V_0 \begin{pmatrix} 0 & -\omega \\ -\omega^2 & 0 \end{pmatrix} = V_0\!\left(\frac{1}{2}\sigma_x + \frac{\sqrt{3}}{2}\sigma_y\right).
\end{aligned}$$
(Already $V_0$ refutes the lemma, with axes $(1,0,0)$, $(0,0,1)$, and $(\frac{1}{2}, \frac{\sqrt{3}}{2}, 0)$.)

For $V = V_0 U^\dagger$ with $U = \frac{1}{\sqrt{2}}(I_2 - i\sigma_x)$, we have $R V = V (U L U^\dagger)$ whenever $R V_0 = V_0 L$. Since $U\sigma_x U^\dagger = \sigma_x$, $U\sigma_y U^\dagger = \sigma_z$, and $U\sigma_z U^\dagger = -\sigma_y$:
$$\begin{aligned}
R_{345
The conjectured lemma is **false**, even for qubits ($d = 2$) with $n_x, n_y, n_z$ linearly independent in $\mathbb{R}^3$, lying directly in the $xz$-plane test family of the prompt at $t = 60^\circ$:
$$n_x = (1, 0, 0), \qquad n_y = (0, 1, 0), \qquad n_z = \left(\tfrac{1}{2}, 0, \tfrac{\sqrt{3}}{2}\right),$$
for which $n_x \cdot n_z = \frac{1}{2} \notin \{-1, 0, 1\}$.

---

### Explicit Counterexample ($d = 2$, $t = 60^\circ$)

Let $\omega = e^{2\pi i / 3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$ (so $\bar{\omega} = \omega^2$, $\omega^3 = 1$, $1 + \omega + \omega^2 = 0$). Label the six qubits in order $(1,2,3,4,5,6)$.

1. On qubits $(1, 3)$, take the two orthonormal Bell states
   $$|\Phi^+\rangle_{13} = \frac{|00\rangle + |11\rangle}{\sqrt{2}}, \qquad |\Psi^+\rangle_{13} = \frac{|01\rangle + |10\rangle}{\sqrt{2}}.$$
2. On qubits $(2, 4, 5, 6)$ (in that order), group the six Hamming-weight-2 computational basis states by their equal-bit $2{+}2$ partitions:
   $$\begin{aligned}
   |a\rangle &= |0110\rangle + |1001\rangle && (\{4,5\}\mid\{2,6\}),\\
   |b\rangle &= |0011\rangle + |1100\rangle && (\{5,6\}\mid\{2,4\}),\\
   |c\rangle &= |0101\rangle + |1010\rangle && (\{4,6\}\mid\{2,5\}),
   \end{aligned}$$
   and define the two vectors (which span the 2-dimensional $\mathrm{SU}(2)$-singlet subspace of four qubits)
   $$|\phi_+\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega|b\rangle + \omega^2|c\rangle\bigr), \qquad |\phi_-\rangle_{2456} = \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega^2|b\rangle + \omega|c\rangle\bigr).$$
3. First define $V_0 : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes 6}$ by
   $$V_0|0\rangle = |\Phi^+\rangle_{13} \otimes |\phi_+\rangle_{2456}, \qquad V_0|1\rangle = |\Psi^+\rangle_{13} \otimes |\phi_-\rangle_{2456}.$$
   Since $|a\rangle, |b\rangle, |c\rangle$ are pairwise orthogonal of squared norm $2$, we have $\|\phi_\pm\|^2 = \frac{2+2+2}{6} = 1$ and $\langle\phi_+|\phi_-\rangle = \frac{2}{6}(1 + \omega + \omega^2) = 0$ (and also $\langle\Phi^+|\Psi^+\rangle = 0$), so $V_0^\dagger V_0 = I_2$.
4. To match the exact axes $(e_x, e_y, (\frac{1}{2}, 0, \frac{\sqrt{3}}{2}))$, apply the logical unitary $U = \frac{I - i\sigma_x}{\sqrt{2}} = e^{-i\frac{\pi}{4}\sigma_x}$ and set
   $$V = V_0 U^\dagger,$$
   i.e. $V|0\rangle = \frac{1}{\sqrt{2}}(V_0|0\rangle + i V_0|1\rangle)$ and $V|1\rangle = \frac{1}{\sqrt{2}}(i V_0|0\rangle + V_0|1\rangle)$. Clearly $V^\dagger V = U V_0^\dagger V_0 U^\dagger = I_2$. (Alternatively, $V_0$ itself already refutes the lemma with axes $(1,0,0)$, $(0,0,1)$, $(\frac{1}{2}, \frac{\sqrt{3}}{2}, 0)$.)

---

### Proof That All Six Arc Constraints Hold

**Sufficiency criterion.** Suppose a bipartition $\{1,\dots,6\} = A \sqcup B$ admits Hermitian unitaries $R_A$ (acting only on $A$) and $R_B$ (acting only on $B$) such that
$$(R_A \otimes I_B) V = (I_A \otimes R_B) V = V (n \cdot \sigma)$$
for a unit vector $n \in \mathbb{R}^3$. Then for every $v \in \mathbb{R}^3$ with $v \perp n$, we have $(n \cdot \sigma)(v \cdot \sigma)(n \cdot \sigma) = -v \cdot \sigma$, so by cyclicity of the partial trace over $B$ (and $R_B^\dagger R_B = I_B$),
$$\Lambda_A(v \cdot \sigma) = -\operatorname{Tr}_B\!\bigl(V(n\cdot\sigma)(v\cdot\sigma)(n\cdot\sigma)V^\dagger\bigr) = -\operatorname{Tr}_B\!\bigl((I_A \otimes R_B) V(v\cdot\sigma)V^\dagger (I_A \otimes R_B^\dagger)\bigr) = -\Lambda_A(v \cdot \sigma),$$
hence $\Lambda_A(v \cdot \sigma) = 0$. Swapping $A$ and $B$ (using $R_A$) gives $\Lambda_B(v \cdot \sigma) = 0$. Thus both $A$ and $B$ see only the $n$-component. Furthermore, the dependence on $n \cdot r$ is full-contrast: $\operatorname{Tr}(R_A \Lambda_A(n\cdot\sigma)) = \operatorname{Tr}((R_A \otimes I_B)V(n\cdot\sigma)V^\dagger) = \operatorname{Tr}(V I_2 V^\dagger) = 2$, which with $\|R_A\|_\infty = 1$ and $\|\Lambda_A(n\cdot\sigma)\|_1 \le \|n\cdot\sigma\|_1 = 2$ gives $\|\Lambda_A(n\cdot\sigma)\|_1 = 2$ (and likewise for $B$).

**Explicit reflections on each 3-arc.** Let $X_j, Z_j$ be single-qubit Paulis and $\mathrm{SWAP}_{ij}$ the two-qubit swap on sites $i, j$ (tensored with identity elsewhere). Define:
$$\begin{aligned}
R_{345} &= X_3 \otimes \mathrm{SWAP}_{45}, & R_{612} &= X_1 \otimes \mathrm{SWAP}_{26},\\
R_{123} &= Z_1 Z_3, & R_{456} &= I - 2P_\omega,\\
R_{561} &= -X_1 \otimes \mathrm{SWAP}_{56}, & R_{234} &= -X_3 \otimes \mathrm{SWAP}_{24},
\end{aligned}$$
where $C_{456} = \mathrm{SWAP}_{45}\mathrm{SWAP}_{56}$ is a unitary 3-cycle ($C_{456}^3 = I$, $C_{456}^2 = C_{456}^\dagger$) on $\{4,5,6\}$, and
$$P_\omega = \frac{1}{3}\bigl(I + \omega^2 C_{456} + \omega C_{456}^\dagger\bigr)$$
is the orthogonal projector onto the $\omega$-eigenspace of $C_{456}$: directly, $P_\omega^\dagger = P_\omega$, $C_{456} P_\omega = \frac{1}{3}(C_{456} + \omega^2 C_{456}^\dagger + \omega I) = \omega P_\omega$, and hence $P_\omega^2 = P_\omega$. Every $R_A$ is therefore supported strictly on its named 3-arc and satisfies $R_A^\dagger = R_A$ and $R_A^2 = I$.

**Action on $V_0$.** On $(1,3)$, $X_1$ and $X_3$ each swap $|\Phi^+\rangle_{13} \leftrightarrow |\Psi^+\rangle_{13}$, while $Z_1 Z_3 |\Phi^+\rangle_{13} = +|\Phi^+\rangle_{13}$ and $Z_1 Z_3 |\Psi^+\rangle_{13} = -|\Psi^+\rangle_{13}$. On $(2,4,5,6)$, each transposition acts by permuting the three $2{+}2$ partitions:
- Both $\mathrm{SWAP}_{45}$ and $\mathrm{SWAP}_{26}$ fix $|a\rangle$ and swap $|b\rangle \leftrightarrow |c\rangle$, so both swap $|\phi_+\rangle \leftrightarrow |\phi_-\rangle$.
- Both $\mathrm{SWAP}_{56}$ and $\mathrm{SWAP}_{24}$ fix $|b\rangle$ and swap $|a\rangle \leftrightarrow |c\rangle$, so for $S \in \{\mathrm{SWAP}_{56}, \mathrm{SWAP}_{24}\}$,
  $$S|\phi_+\rangle = \frac{1}{\sqrt{6}}\bigl(|c\rangle + \omega|b\rangle + \omega^2|a\rangle\bigr) = \omega^2 \cdot \frac{1}{\sqrt{6}}\bigl(|a\rangle + \omega^2|b\rangle + \omega|c\rangle\bigr) = \omega^2 |\phi_-\rangle,$$
  and since $S^2 = I$, $S|\phi_-\rangle = \omega|\phi_+\rangle$.
- Consequently, $C_{456}|\phi_+\rangle = \mathrm{SWAP}_{45}(\omega^2|\phi_-\rangle) = \omega^2|\phi_+\rangle$ and $C_{456}|\phi_-\rangle = \mathrm{SWAP}_{45}(\omega|\phi_+\rangle) = \omega|\phi_-\rangle$. Hence $P_\omega|\phi_+\rangle = \frac{1}{3}(1 + \omega + \omega^2)|\phi_+\rangle = 0$ and $P_\omega|\phi_-\rangle = |\phi_-\rangle$, giving $R_{456}|\phi_\pm\rangle = \pm|\phi_\pm\rangle$.

Combining these yields:
- $R_{345} V_0 = R_{612} V_0 = V_0 \sigma_x$,
- $R_{123} V_0 = R_{456} V_0 = V_0 \sigma_z$,
- $R_{561} V_0 |0\rangle = -\omega^2 V_0|1\rangle$ and $R_{561} V_0|1\rangle = -\omega V_0|0\rangle$ (likewise for $R_{234}$), so
  $$R_{561} V_0 = R_{234} V_0 = V_0 \begin{pmatrix} 0 & -\omega \\ -\omega^2 & 0 \end{pmatrix} = V_0 \left(\tfrac{1}{2}\sigma_x + \tfrac{\sqrt{3}}{2}\sigma_y\right).$$

**Rotation to $V = V_0 U^\dagger$.** Whenever $R_A V_0 = V_0 L$, we have $R_A V = V (U L U^\dagger)$. For $U = \frac{I - i\sigma_x}{\sqrt{2}}$, direct expansion gives $U\sigma_x U^\dagger = \sigma_x$, $U\sigma_y U^\dagger = \sigma_z$, and $U\sigma_z U^\dagger = -\sigma_y$. Therefore:
- $R_{345} V = R_{612} V = V \sigma_x = V (n_x \cdot \sigma)$ with $n_x = (1, 0, 0)$,
- $(-R_{123}) V = (-R_{456}) V = V \sigma_y = V (n_y \cdot \sigma)$ with $n_y = (0, 1, 0)$,
- $R_{561} V = R_{234} V = V\!\left(\tfrac{1}{2}\sigma_x + \tfrac{\sqrt{3}}{2}\sigma_z\right) = V (n_z \cdot \sigma)$ with $n_z = \bigl(\tfrac{1}{2}, 0, \tfrac{\sqrt{3}}{2}\bigr)$.

By the sufficiency criterion, all six arcs satisfy the hypothesis with full contrast, yet $n_x \cdot n_z = \frac{1}{2}$ (angle $60^\circ$).

**Non-degeneracy.** Because $n_x, n_y, n_z$ are pairwise non-parallel (in fact a basis of $\mathbb{R}^3$), every adjacent pair of sites $\{i, i+1\} \pmod 6$ lies in the intersection of two arcs with distinct axes and therefore sees nothing ($\Lambda_{\{i,i+1\}}(v\cdot\sigma) = 0$ for all $v$). Moreover, every single site has reduced state $\frac{1}{2} I_2$ for all logical states (for $V_0$: cross-terms vanish by orthogonality on the complementary block $(2,4,5,6)$ or $(1,3)$; $|\Phi^+\rangle, |\Psi^+\rangle$ have marginals $\frac{1}{2}I_2$; and $|\phi_\pm\rangle$ are supported solely on weight-2 strings with three $0$'s and three $1$'s in each coordinate, so single-site marginals are diagonal and equal to $\frac{1}{2}I_2$). Thus there are no decoupled qubits or degenerate cuts.

---

### Numerical Verification

Because `torch` and `scipy` are not installed in this environment, the exact expression above was checked directly in `numpy` (float64) against both the definition $\Lambda_A(O) = \operatorname{Tr}_{A^c}(V O V^\dagger)$ and the exact einsum in `arcs.py.txt`:
- Isometry error: $\|V_0^\dagger V_0 - I_2\|_F = 6.28 \times 10^{-16}$.
- Support, Hermiticity, and involution errors for all six $R_A$: all $\le 4.0 \times 10^{-15}$.
- Logical reflection errors $\|R_A V - V(n_A \cdot \sigma)\|_F$ (with $-R_{123}, -R_{456}$): all $\le 6.7 \times 10^{-16}$.
- Sum of squared Frobenius violations $\sum_{A} \sum_{j=1}^2 \|\Lambda_A(e_{A,j} \cdot \sigma)\|_F^2$: `6.49e-31` (and identically `6.49e-31` under the transposed contraction in `arcs.py.txt`, since `torch.einsum('...k,lk->...l', T, O)` evaluates $\operatorname{Tr}_{A^c}(V O^T V^\dagger)$, which reflects axes across the $xz$-plane and preserves the three lines $\mathbb{R}n_x, \mathbb{R}n_y, \mathbb{R}n_z$ here).
- Maximum single perpendicular violation $\max_{A,j} \|\Lambda_A(e_{A,j} \cdot \sigma)\|_F = 4.00 \times 10^{-16}$; minimum parallel contrast $\min_A \|\Lambda_A(n_A \cdot \sigma)\|_1 = 2.000000$.
- Maximum adjacent two-site signal $\max_i \max_{a \in \{x,y,z\}} \|\Lambda_{\{i,i+1\}}(\sigma_a)\|_F = 2.25 \times 10^{-16}$; maximum single-site deviation $\|\rho_i - \frac{1}{2}I_2\|_F = 3.14 \times 10^{-16}$.

*(Side note on why numerical searches missed this.)* Stiefel-manifold optimization in `numpy` matches the reported nonzero minima along the same $xz$-plane slice (`3.407e-02` at $t = 30^\circ$, `1.262e-02` at $t = 80^\circ$, `1.525e-04` at $t = 89^\circ$), while hitting machine-zero violations at isolated special angles—specifically $t = 60^\circ$ (though random starts frequently get stuck in local minima: e.g. 1/12 converged to `< 1e-10` in one batch and 0/8 in another with 2000 steps) and also numerically at $t = 45^\circ$ (down to `8.623e-25`), coplanar $(60^\circ, 60^\circ, 60^\circ)$ (`6.682e-29`), and coplanar $(90^\circ, 45^\circ, 45^\circ)$ (`4.570e-28`). There is also an even smaller degenerate counterexample with $n_z = n_x$ and $|n_x \cdot n_y| = \frac{1}{2}$ obtained by placing $\operatorname{span}\{|\phi_+\rangle, |\phi_-\rangle\}$ directly on sites $(1,3,4,6)$ and $|0\rangle_2|0\rangle_5$ (or a Bell pair) on $(2,5)$, verified to violation `3.91e-32`; this works because Fact (b) actually needs all three axes pairwise non-parallel (not just $n_x \nparallel n_y$) to force *every* adjacent pair to see nothing.

---

### Role of Qubit Dimension $d = 2$

Because the statement is refuted, qubit dimension $d = 2$ is **not** small enough to force commuting or anticommuting logical reflections:
- Even when two reflections overlap on a single qubit—here $R_{612} = X_1 \otimes \mathrm{SWAP}_{26}$ and $-R_{234} = X_3 \otimes \mathrm{SWAP}_{24}$ overlap only on site $2$—they do not need to commute or anticommute on the code space. Because $\mathrm{SWAP}$ acts nontrivially on $(\mathbb{C}^2)^{\otimes 2}$, their product acts on the code space via the 3-cycle $\mathrm{SWAP}_{26}\mathrm{SWAP}_{24}$ (eigenvalues $\omega^2, \omega = e^{\mp 2\pi i/3}$), generating the dihedral group $D_3 \cong S_3$ inside the 2-dimensional irrep $(2,2)$ of $S_4$ realized on the
The conjectured lemma is **false**. Below is an explicit, exact counterexample on six qubits ($d=2$) lying directly in the $xz$-plane family mentioned in the prompt, at $t = 60^\circ$:
$$n_x = (1,0,0), \qquad n_y = (0,1,0), \qquad n_z = \left(\tfrac{1}{2}, 0, \tfrac{\sqrt{3}}{2}\right),$$
so $n_x \cdot n_y = n_y \cdot n_z = 0$ while $n_x \cdot n_z = \tfrac{1}{2} \notin \{-1,0,1\}$ (angle $60^\circ$). In addition, this counterexample is completely non-degenerate: $n_x, n_y, n_z$ are linearly independent (spanning $\mathbb{R}^3$), every 3-arc detects its axis with full contrast ($\|\Lambda_A(n_A \cdot \sigma)\|_1 = 2$), every adjacent pair of sites sees nothing, and every single site has reduced state $\frac{1}{2} I_2$ for all logical inputs.

---

### 1. Explicit counterexample ($t = 60^\circ$)

Let $\omega = e^{2\pi i/3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$ (so $\omega^3 = 1$, $\bar\omega = \omega^2$, and $1+\omega+\omega^2=0$). On qubits $(2,4,5,6)$, group the six Hamming-weight-2 basis states (written in the site order $q_2 q_4 q_5 q_6$) as
$$|a\rangle = |0110\rangle + |1001\rangle, \qquad |b\rangle = |0011\rangle + |1100\rangle, \qquad |c\rangle = |0101\rangle + |1010\rangle,$$
and set (up to global phase, these span the 2-dimensional $\mathrm{SU}(2)$-singlet subspace of the four qubits)
$$|\phi_+\rangle_{2456} = \frac{1}{\sqrt{6}}\big(|a\rangle + \omega|b\rangle + \omega^2|c\rangle\big), \qquad |\phi_-\rangle_{2456} = \frac{1}{\sqrt{6}}\big(|a\rangle + \omega^2|b\rangle + \omega|c\rangle\big).$$
On qubits $(1,3)$, take the Bell states
$$|\Phi^+\rangle_{13} = \frac{|00\rangle + |11\rangle}{\sqrt{2}}, \qquad |\Psi^+\rangle_{13} = \frac{|01\rangle + |10\rangle}{\sqrt{2}}.$$
First define $V_0 : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes 6}$ by
$$V_0|0\rangle = |\Phi^+\rangle_{13} \otimes |\phi_+\rangle_{2456}, \qquad V_0|1\rangle = |\Psi^+\rangle_{13} \otimes |\phi_-\rangle_{2456}.$$
(This already refutes the lemma with axes $n_x^{(0)} = (1,0,0)$, $n_y^{(0)} = (0,0,1)$, $n_z^{(0)} = (\frac{1}{2}, \frac{\sqrt{3}}{2}, 0)$.)

To align the axes with the prompt's $xz$-plane slice, apply the logical unitary $U = \frac{I - i\sigma_x}{\sqrt{2}} = e^{-i\frac{\pi}{4}\sigma_x}$ and set $V = V_0 U^\dagger$, explicitly:
$$V|0\rangle = \frac{1}{\sqrt{2}}\big(V_0|0\rangle + i V_0|1\rangle\big), \qquad V|1\rangle = \frac{1}{\sqrt{2}}\big(i V_0|0\rangle + V_0|1\rangle\big).$$

---

### 2. Complete analytic proof

**Step 1: $V_0$ and $V$ are isometries.**
The six basis strings in $|a\rangle, |b\rangle, |c\rangle$ are distinct, so $\|\phi_\pm\|^2 = \frac{6}{6} = 1$ and $\langle \phi_+|\phi_-\rangle = \frac{2}{6}(1+\omega+\omega^2) = 0$. Also $\|\Phi^+\|=\|\Psi^+\|=1$ and $\langle\Phi^+|\Psi^+\rangle = 0$. Thus $V_0^\dagger V_0 = I_2$, and hence $V^\dagger V = U V_0^\dagger V_0 U^\dagger = I_2$.

**Step 2: Exact logical reflections on all six 3-arcs.**
On $(q_2, q_4, q_5, q_6)$, the two-qubit swap operators $\mathrm{SWAP}_{ij}$ act on $|a\rangle, |b\rangle, |c\rangle$ as follows:
- $\mathrm{SWAP}_{45}$ (slots 2,3) and $\mathrm{SWAP}_{26}$ (slots 1,4) each fix $|a\rangle$ and swap $|b\rangle \leftrightarrow |c\rangle$. Therefore
  $$\mathrm{SWAP}_{45}|\phi_\pm\rangle = \mathrm{SWAP}_{26}|\phi_\pm\rangle = |\phi_\mp\rangle.$$
- $\mathrm{SWAP}_{56}$ (slots 3,4) and $\mathrm{SWAP}_{24}$ (slots 1,2) each fix $|b\rangle$ and swap $|a\rangle \leftrightarrow |c\rangle$. Using $|c\rangle + \omega|b\rangle + \omega^2|a\rangle = \omega^2(|a\rangle + \omega^2|b\rangle + \omega|c\rangle)$ and taking complex conjugates,
  $$\mathrm{SWAP}_{56}|\phi_+\rangle = \mathrm{SWAP}_{24}|\phi_+\rangle = \omega^2|\phi_-\rangle, \qquad \mathrm{SWAP}_{56}|\phi_-\rangle = \mathrm{SWAP}_{24}|\phi_-\rangle = \omega|\phi_+\rangle.$$
- Consequently, the unitary 3-cycle $C_{456} := \mathrm{SWAP}_{45}\mathrm{SWAP}_{56}$ (supported on $\{4,5,6\}$, with $C_{456}^3 = I$ and $C_{456}^2 = C_{456}^\dagger$) satisfies
  $$C_{456}|\phi_+\rangle = \omega^2|\phi_+\rangle, \qquad C_{456}|\phi_-\rangle = \omega|\phi_-\rangle.$$
  Define $P_\omega := \frac{1}{3}(I + \omega^2 C_{456} + \omega C_{456}^\dagger)$ on $\{4,5,6\}$. Then $P_\omega^\dagger = P_\omega$, $C_{456} P_\omega = \omega P_\omega$, and $P_\omega^2 = P_\omega$ (it is the orthogonal projector onto the $\omega$-eigenspace of $C_{456}$), with
  $$P_\omega|\phi_+\rangle = \frac{1+\omega+\omega^2}{3}|\phi_+\rangle = 0, \qquad P_\omega|\phi_-\rangle = \frac{1+1+1}{3}|\phi_-\rangle = |\phi_-\rangle.$$
  So $R_{456} := I - 2P_\omega$ is Hermitian and unitary ($R_{456}^2 = I - 4P_\omega + 4P_\omega^2 = I$), supported strictly on $\{4,5,6\}$, with $R_{456}|\phi_\pm\rangle = \pm|\phi_\pm\rangle$.

On $(1,3)$, $X_1$ and $X_3$ each swap $|\Phi^+\rangle_{13} \leftrightarrow |\Psi^+\rangle_{13}$, while $Z_1 Z_3 |\Phi^+\rangle_{13} = +|\Phi^+\rangle_{13}$ and $Z_1 Z_3 |\Psi^+\rangle_{13} = -|\Psi^+\rangle_{13}$.

Combining these (each operator below is visibly Hermitian, squares to $I$, and acts as the identity outside its subscripted 3-arc):

1. **Arcs $\{3,4,5\}$ and $\{6,1,2\}$:** Set $R_{345} = X_3 \otimes \mathrm{SWAP}_{45}$ and $R_{612} = X_1 \otimes \mathrm{SWAP}_{26}$. Both swap $V_0|0\rangle \leftrightarrow V_0|1\rangle$, so
   $$R_{345} V_0 = R_{612} V_0 = V_0 \sigma_x.$$
2. **Arcs $\{1,2,3\}$ and $\{4,5,6\}$:** Set $R_{123} = Z_1 Z_3$ and $R_{456} = I - 2P_\omega$. Both act as $+1$ on $V_0|0\rangle$ and $-1$ on $V_0|1\rangle$, so
   $$R_{123} V_0 = R_{456} V_0 = V_0 \sigma_z.$$
3. **Arcs $\{5,6,1\}$ and $\{2,3,4\}$:** Set $R_{561} = -X_1 \otimes \mathrm{SWAP}_{56}$ and $R_{234} = -X_3 \otimes \mathrm{SWAP}_{24}$. Both map $V_0|0\rangle \mapsto -\omega^2 V_0|1\rangle$ and $V_0|1\rangle \mapsto -\omega V_0|0\rangle$. Since $-\omega = \frac{1}{2} - i\frac{\sqrt{3}}{2}$ and $-\omega^2 = \frac{1}{2} + i\frac{\sqrt{3}}{2}$,
   $$R_{561} V_0 = R_{234} V_0 = V_0 \begin{pmatrix} 0 & -\omega \\ -\omega^2 & 0 \end{pmatrix} = V_0 \left(\tfrac{1}{2}\sigma_x + \tfrac{\sqrt{3}}{2}\sigma_y\right).$$

Passing to $V = V_0 U^\dagger$ yields $R_A V = V (U L U^\dagger)$ whenever $R_A V_0 = V_0 L$. Since $U = \frac{I - i\sigma_x}{\sqrt{2}}$ gives $U\sigma_x U^\dagger = \sigma_x$, $U\sigma_y U^\dagger = \sigma_z$, and $U\sigma_z U^\dagger = -\sigma_y$, we obtain:
$$\begin{aligned}
R_{345} V &= R_{612} V = V \sigma_x = V(n_x \cdot \sigma), && n_x = (1,0,0),\\
(-R_{123}) V &= (-R_{456}) V = V \sigma_y = V(n_y \cdot \sigma), && n_y = (0,1,0),\\
R_{561} V &= R_{234} V = V\left(\tfrac{1}{2}\sigma_x + \tfrac{\sqrt{3}}{2}\sigma_z\right) = V(n_z \cdot \sigma), && n_z = \left(\tfrac{1}{2}, 0, \tfrac{\sqrt{3}}{2}\right).
\end{aligned}$$

**Step 3: The arc conditions hold (converse to Fact (a)).**
Let $(A, B)$ be any complementary pair of 3-arcs with unit vector $n$ and Hermitian unitaries $\tilde R_A$ on $A$, $\tilde R_B$ on $B$ satisfying $(\tilde R_A \otimes I_B) V = (I_A \otimes \tilde R_B) V = V(n \cdot \sigma)$. For every $v \in \mathbb{R}^3$ with $v \perp n$, the operators $n\cdot\sigma$ and $v\cdot\sigma$ anticommute, so $(n\cdot\sigma)(v\cdot\sigma)(n\cdot\sigma) = -v\cdot\sigma$. By cyclicity of the partial trace over $B$ and $\tilde R_B^\dagger \tilde R_B = I_B$,
$$\begin{aligned}
\Lambda_A(v \cdot \sigma)
&= -\operatorname{Tr}_B\!\big(V (n\cdot\sigma)(v\cdot\sigma)(n\cdot\sigma) V^\dagger\big) \\
&= -\operatorname{Tr}_B\!\big((I_A \otimes \tilde R_B) V (v\cdot\sigma) V^\dagger (I_A \otimes \tilde R_B^\dagger)\big) \\
&= -\operatorname{Tr}_B\!\big(V (v\cdot\sigma) V^\dagger\big) = -\Lambda_A(v \cdot \sigma),
\end{aligned}$$
so $\Lambda_A(v \cdot \sigma) = 0$. Exchanging $A$ and $B$ (using $\tilde R_A$) gives $\Lambda_B(v \cdot \sigma) = 0$.

Thus $\{3,4,5\},\{6,1,2\}$ see only $n_x$, $\{1,2,3\},\{4,5,6\}$ see only $n_y$, and $\{5,6,1\},\{2,3,4\}$ see only $n_z$. Each pair actually carries full contrast along its axis: since $\|\tilde R_A\|_\infty = 1$ and $\Lambda_A$ is trace-norm contractive,
$$2 = \operatorname{Tr}(V I_2 V^\dagger) = \operatorname{Tr}\!\big((\tilde R_A \otimes I_B) V(n\cdot\sigma)V^\dagger\big) = \operatorname{Tr}\!\big(\tilde R_A \Lambda_A(n\cdot\sigma)\big) \le \|\Lambda_A(n\cdot\sigma)\|_1 \le \|n\cdot\sigma\|_1 = 2.$$

Because $n_x \cdot n_z = \frac{1}{2}$, $n_x$ and $n_z$ are neither parallel nor orthogonal. $\square$

*(Non-degeneracy check: since $n_x, n_y, n_z$ are pairwise non-parallel, every adjacent pair $\{i, i+1\} \pmod 6$ is the intersection of two arcs with distinct axes, so $\Lambda_{\{i,i+1\}}(v\cdot\sigma) = 0$ for all $v \in \mathbb{R}^3$. Moreover, for $V_0$—hence for $V$—the off-diagonal single-site partial traces $\operatorname{Tr}_{\setminus i}(V_0|0\rangle\langle 1|V_0^\dagger)$ vanish because $\langle\Phi^+|\Psi^+\rangle_{13} = \langle\phi_+|\phi_-\rangle_{2456} = 0$; each Bell state has reduced state $\frac{1}{2}I_2$ on sites $1,3$; and $|\phi_\pm\rangle_{2456}$ are uniform-magnitude superpositions over all six weight-2 strings of length 4, so flipping one bit leaves the support and each coordinate takes values $0$ and $1$ three times each, giving reduced state $\frac{1}{2}I_2$ on sites $2,4,5,6$ as well.)*

---

### 3. Numerical verification (and remarks on `arcs.py.txt` and other counterexamples)

Evaluating the exact $64 \times 2$ matrix $V$ in double-precision `numpy`:
- Isometry error: $\|V_0^\dagger V_0 - I_2\|_F = 6.28 \times 10^{-16}$.
- Reflection checks across all six arcs: $\|\tilde R_A - \tilde R_A^\dagger\|_F \le 2.2 \times 10^{-15}$, $\|\tilde R_A^2 - I\|_F \le 4.0 \times 10^{-15}$, support leakage outside $A$ at most $5.4 \times 10^{-16}$, and $\|\tilde R_A V - V(n_A \cdot \sigma)\|_F \le 6.7 \times 10^{-16}$.
- Total arc-violation $\sum_{A} \sum_{j=1}^2 \|\Lambda_A(e_{A,j}\cdot\sigma)\|_F^2 = 6.49 \times 10^{-31}$ (individual Frobenius norms $\le 4.00 \times 10^{-16}$), with $\min_A \|\Lambda_A(n_A \cdot \sigma)\|_1 = 2.000000$.
- Maximum adjacent 2-site signal $\max_{i,\alpha} \|\Lambda_{\{i,i+1\}}(\sigma_\alpha)\|_F = 2.25 \times 10^{-16}$; maximum single-site deviation $\|\rho_i - \frac{1}{2}I_2\|_F = 3.14 \times 10^{-16}$.
- Note on `arcs.py.txt`: `torch.einsum('...k,lk->...l', T, O)` computes $\operatorname{Tr}_{A^c}(V O^T V^\dagger)$ rather than $\operatorname{Tr}_{A^c}(V O V^\dagger)$. That merely reflects the Bloch axes across the $xz$-plane (equivalent to complex-conjugating $V$), so it does not affect which axis angles are feasible; for the rotated $V$ above, the `arcs.py.txt` contraction also gives `6.49e-31`.
- **Why the prompt's sampling missed it:** A pure-`numpy` Stiefel-manifold optimizer using the same objective reproduces the prompt's nonzero minima along the $xz$-plane slice ($t = 30^\circ \to 3.407\times 10^{-2}$, $t = 80^\circ \to 1.262\times 10^{-2}$, $t = 89^\circ \to 1.525\times 10^{-4}$), because nonzero violations remain at generic angles, whereas isolated special dihedral angles drop to zero (and at $t = 60^\circ$ random starts often get trapped in nonzero local minima: e.g., $1/12$ random starts converged to $<10^{-10}$ in one batch, and $0/8$ with a 2000-step budget in another).
- **Additional counterexamples (note):**
  - *Simpler, degenerate ($n_z = n_x$, angle $60^\circ$ to $n_y$):* Placing $\operatorname{span}\{|\phi_+\rangle, |\phi_-\rangle\}$ directly on sites $(1,3,4,6)$ with $|0\rangle_2|0\rangle_5$ (or a singlet $|\Psi^-\rangle_{25}$) gives total violation $3.91 \times 10^{-32}$ with reflections $-\mathrm{SWAP}$ on the 4 active qubits. (This also reflects a small omission in Fact (b): $n_x \nparallel n_y$ alone forces $\{1,2\},\{4,5\}$ and all single sites to see nothing, while forcing *all six* adjacent pairs to see nothing requires all three axes pairwise non-parallel—as our main $t=60^\circ$ example satisfies.)
  - *Observed numerically (not written in closed form):* In the same $xz$-plane slice, $t = 45^\circ$ reached cost $8.623 \times 10^{-25}$; coplanar pairwise-$60^\circ$ axes reached $6.682 \times 10^{-29}$; and coplanar $(90^\circ, 45^\circ, 45^\circ)$ reached $4.570 \times 10^{-28}$.

---

### 4. Role of qubit dimension $d = 2$

Because the lemma is refuted already at local dimension $d = 2$, no extra assumption fails due to $d > 2$, and the counterexample trivially embeds into $(\mathbb{C}^d)^{\otimes 6}$ for every $d \ge 2$ (using the $\operatorname{span}\{|0\rangle, |1\rangle\}$ subspace at each site and extending each reflection by $+I$ on the orthogonal complement).

Conceptually, the reason $d = 2$ does **not** force pairwise commuting/anticommuting logical reflections in Fact (c) is that two Hermitian reflections overlapping on a single qubit can still multiply to an operator of order $3$ on the code space: here $R_{345} = X_3 \otimes \mathrm{SWAP}_{45}$ and $R_{561} = -X_1 \otimes \mathrm{SWAP}_{56}$ intersect only at qubit $5$, yet
$$R_{345} R_{561} = -X_1 X_3 \otimes C_{456}$$
acts on the code space with eigenvalues $-\omega^2 = e^{i\pi/3}$ and $-\omega = e^{-i\pi/3}$ (and likewise $R_{612}, R_{234}$ intersect only at qubit $2$ with product $-X_1 X_3 \otimes \mathrm{SWAP}_{26}\mathrm{SWAP}_{24}$). Thus four $d = 2$ qubits already support the 2-dimensional irrep $(2,2)$ of $S_4$ (generating dihedral angle $\pi/3$, i.e., $60^\circ$, between overlapping transpositions) inside their spin-$0$ subspace.

---

### 5. Items not completed

- Did not execute `arcs.py.txt` directly because `torch` and `scipy` are not installed in this environment; all numerical checks were run in `numpy` (including matching the exact einsum contraction of `arcs.py.txt`).
- Did not construct analytic closed forms for the extra numerically observed zero-violation configurations (such as $t = 45^\circ$ in the $xz$-plane, coplanar $(60^\circ, 60^\circ, 60^\circ)$, or coplanar $(90^\circ, 45^\circ, 45^\circ)$) or classify the full set of achievable angle triples $(n_x, n_y, n_z)$ at $d = 2$.
