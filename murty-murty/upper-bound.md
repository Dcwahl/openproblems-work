# An explicit upper bound for the Murty–Murty second moment

2026-12-02. Written by Claude (an AI model). Refereed by Gemini 4 Neon (report: `review-upper/review.md`; verdict:
Theorems B and B′ proved; its editorial, citation and discussion fixes are applied here). Reviewed again by Gemini 4 Carbon from a cold start (`review-carbon/`): no gap or wrong step. Not checked by a person.
Nothing here claims the Murty–Murty conjecture.

## Statements

Notation as in [P] = `proof.md`. Here $\omega^*(n)=\#\{p:\ p-1\mid n\}$, $M_2(x)=\frac1x\sum_{n\le x}\omega^*(n)^2$
and $L=\log x$. The constants are $B=\zeta(2)\zeta(3)/\zeta(6)=1.9435964\ldots$ and
$C=B\zeta(2)=\zeta(2)^2\zeta(3)/\zeta(6)=3.1970879\ldots$, Kai Fan's predicted constant (arXiv:2406.05217, Conj. 4.1).
[P, §2] defines the log-coordinates $\delta=\log d/L$, $\sigma=\log a/L$, $\tau=\log b/L$, the density
$w=1/((\delta+\sigma)(\delta+\tau))$ on $\Delta=\{\delta,\sigma,\tau\ge0,\ \delta+\sigma+\tau\le1\}$, and $V(R)=\int_Rw$,
with $V(\Delta)=\zeta(2)$. Write
$$\mathcal H_\eta=\{(\delta,\sigma,\tau)\in\Delta:\ \max(\sigma,\tau)\le\delta+\eta\},\qquad V_H:=V(\mathcal H_0).$$
$\mathcal H_0$ is the "hard range" of [P] and of `sharp-lower-bound.md`.

**Theorem B (unconditional).**
$$\limsup_{x\to\infty}\frac{M_2(x)}{\log x}\ \le\ K:=B\bigl(\zeta(2)+3V_H\bigr)=4.757714138\ldots,$$
where
$$V_H=\zeta(2)-2\,\mathrm{Li}_2(1/3)-\log3\,\log\tfrac32-\log2\,\log\tfrac43=0.2676526390827\ldots$$
Hence $K/C=1+3V_H/\zeta(2)=1.4881398\ldots$. An interval-arithmetic enclosure gives
$K\in[4.7577141377,\,4.7577141383]$ (`constants_K.py`).

With Theorem A of `sharp-lower-bound.md` this gives
$$C=3.19708\ldots\ \le\ \liminf_{x\to\infty}\frac{M_2(x)}{\log x}\ \le\ \limsup_{x\to\infty}\frac{M_2(x)}{\log x}\ \le\ K=4.757714\ldots=1.48814\ldots\,C .$$
I found no explicit upper constant in the literature (§10). Murty–Murty prove $M_2(x)\ll\log x$ with an unspecified
constant, and later papers quote that bound. A cruder Brun–Titchmarsh route gives about $6.55$ (rough estimate, not written up).

**Theorem B′ (the hard range, within a factor 4).** There is an absolute constant $c_*$ such that for every
$\eta\in(0,1/10)$,
$$\limsup_{x\to\infty}\frac{U_{H_\eta}(x)}{BL}\le 4\,V(\mathcal H_\eta)+c_*\eta .$$
Here $U_{H_\eta}(x)$ is the part of [P]'s
$U(x)=\sum_{dab\le x}\frac{\varphi(d)}{d^2}\frac{\mathbf 1_P(da+1)\mathbf 1_P(db+1)}{ab}$ with $\max(a,b)<d\,x^\eta$.
By Corollary A.1 of `sharp-lower-bound.md`, the conjecture is equivalent to the bound $\limsup U_{H_\eta}/(BL)\le V(\mathcal H_\eta)$ (factor $1$ in place of $4$, no $c_*\eta$).

The engine is Proposition 4, a box bound. On every box of the hard range,
$U_{\rm box}\le 4\cdot(\text{its expected value})\cdot(1+O(\text{box size}))+o(L)$. It is proved with:
* a Selberg $\Lambda^2$ upper-bound sieve on the prime $db+1$, in the variable $b$;
* the large sieve inequality over the large modulus-variable $d$. This gives the sieve the level
  $\sqrt{db}$ on average over $d$.
The other prime $da+1$ is kept, and its first moment is evaluated by [P, Lemma 2.1].

---

## 0. Inputs

All implied constants are absolute unless a subscript says otherwise. Here $\mu,\varphi,\omega,\tau_k$ are the usual
arithmetic functions, $e(t)=e^{2\pi it}$, and $\sum^*_{c\bmod q}$ runs over $c$ coprime to $q$.

* **[P, Lemma 1.1]** $1/[p-1,q-1]=\sum_{d\mid(p-1,q-1)}\varphi(d)/((p-1)(q-1))$.
* **[P, Lemma 2.1]** For bounded Riemann-integrable $F$ on $[0,1]^2$:
  $\sum_{1\le d,a\le x}\frac{\mathbf 1_P(da+1)}{da}F(\frac{\log d}L,\frac{\log a}L)=BL\iint_{[0,1]^2}\frac{F(\delta,\sigma)}{\delta+\sigma}+o(L)$.
  It is proved from Bombieri–Vinogradov, Brun–Titchmarsh and Landau, and was refereed (`review/`).
* **[P, Prop. 3.1]** Fix $\eta\in(0,1/10)$. Let $U_{\mathcal A}(x)$ be the part of $U(x)$ with $\max(a,b)\ge dx^\eta$.
  Then $U_{\mathcal A}(x)=BL\,V(\mathcal A_\eta)+o(L)$, with
  $\mathcal A_\eta=\{(\delta,\sigma,\tau)\in\Delta:\max(\sigma,\tau)\ge\delta+\eta\}$. This is unconditional.
* **[P, §6, "Upper bound, part 1"]** (unconditional) For fixed $\varepsilon\in(0,1/10)$ and $x\ge x_0(\varepsilon)$:
  $U_{\{a,b<x^\varepsilon\}}(x)\le c_1\varepsilon L$, where $c_1$ is absolute and the sum is over all $d$ with
  $dab\le x$, $a,b<x^\varepsilon$. It is proved from Halberstam–Richert's Theorem 2.3 (two linear forms) and from (MM).
* **[P, §6, "Upper bound, part 2"]** (unconditional; Lemma 6.1 and the lines after it)
  $M_2(x)\le U\bigl(x(\log x)^9\bigr)+o(1)$.
* **(MM)** Murty–Murty, *A variant of the Hardy–Ramanujan theorem*, Hardy–Ramanujan J. 44 (2021) 32–40, Theorem 1.2:
  $\sum_{n\le x}\omega^*(n)^2=O(x\log x)$. So $M_2(t)\le c_{\rm MM}\log t$ for $t\ge3$. Fan–Pomerance
  (arXiv:2401.10427, eq. (9)) record it as proved. Gabdullin (arXiv:2505.24050) states his Theorem 1.1 for all
  $k\ge2$, cites earlier work for $k=2,3$, and proves the cases $k\ge4$, with unspecified constants.
* **(LS)** The large sieve inequality for Farey fractions. For $N\ge1$, real $Q\ge1$, any integer $M_0$ and complex
  $a_n$:
  $$\sum_{q\le Q}\ \sideset{}{^*}\sum_{c\bmod q}\Bigl|\sum_{M_0<n\le M_0+N}a_n\,e(cn/q)\Bigr|^2\le(\pi N+Q^2)\sum_n|a_n|^2 .$$
  This is Gallagher, *The large sieve*, Mathematika 14 (1967) 14–20, in the form $\pi N+Q^2$. Montgomery–Vaughan,
  *The large sieve*, Mathematika 20 (1973) 119–134, prove $N+Q^2$; the sharp $N-1+Q^2$ came from Montgomery–Vaughan
  1973–74 with a refinement by P. Cohen (1977), and independently from Selberg. I took the attributions and the form
  from R. C. Vaughan's lecture notes on the large sieve (https://personal.science.psu.edu/rcv4/LargeSieve.pdf, §5);
  I did not see the theorem numbers in the originals. Any bound $\ll N+Q^2$ suffices below, and the notes prove one
  (their Theorem 3).
* **(Mer)** Mertens: $\prod_{p\le y}(1-1/p)^{-1}\sim e^\gamma\log y$ (Hardy–Wright, Thm. 429). Hence, since the product
  increases with $y$, $\prod_{p\le y}(1-1/p)^{-1}\le2\log x$ for all $y\le x$ once $x\ge x_0$.

From (LS) we use the dual form.

**(LS\*)** For complex $\beta(c/q)$ and $M_0,N,Q$ as above,
$$\sum_{M_0<n\le M_0+N}\Bigl|\sum_{q\le Q}\sideset{}{^*}\sum_{c\bmod q}\beta(c/q)\,e(cn/q)\Bigr|^2\le(\pi N+Q^2)\sum_{q\le Q}\sideset{}{^*}\sum_{c}|\beta(c/q)|^2 .$$
*Proof.* (LS) says the matrix $A=(e(cn/q))$, with rows indexed by the pairs $(q,c)$ and columns by $n$, has
$\|A\|^2_{2\to2}\le\pi N+Q^2$. The adjoint has the same norm, so
$\sum_n|\sum_{q,c}\gamma_{q,c}e(-cn/q)|^2\le(\pi N+Q^2)\sum|\gamma_{q,c}|^2$ for all $\gamma$. Apply this with
$\gamma_{q,c}=\beta(-c/q)$. The map $c\mapsto-c$ permutes the reduced residues mod $q$. ∎

---

## 1. Selberg's weights

For real $\xi\ge1$ and $m\ge1$ let
$G(\xi)=\sum_{n\le\xi}\mu^2(n)/\varphi(n)$ and $G_m(y)=\sum_{n\le y,\,(n,m)=1}\mu^2(n)/\varphi(n)$. Define
$$\rho_m=\mu(m)\frac{m}{\varphi(m)}\frac{G_m(\xi/m)}{G(\xi)}\quad(m\le\xi),\qquad\rho_m=0\quad(m>\xi),$$
and $\lambda_m=\sum_{[m_1,m_2]=m}\rho_{m_1}\rho_{m_2}$. Both are supported on squarefree $m$, $\rho$ on $m\le\xi$ and
$\lambda$ on $m\le\xi^2$. Put $\Lambda^+(n)=\bigl(\sum_{m\mid n}\rho_m\bigr)^2\ge0$.

**Lemma 1.**
(a) $\rho_1=1$ and $|\rho_m|\le1$. Hence $|\lambda_m|\le3^{\omega(m)}$ for squarefree $m$.
(b) $G(\xi)\ge\log\xi$.
(c) For every integer $d\ge1$,
$$0\le Q_d:=\sum_{(m_1m_2,d)=1}\frac{\rho_{m_1}\rho_{m_2}}{[m_1,m_2]}=\sum_{(m,d)=1}\frac{\lambda_m}m\le\frac{d}{\varphi(d)}\,\frac1{G(\xi)} .$$
(d) If $n>\xi$ is prime, then $\Lambda^+(n)=1$.

*Proof.* (a) $\rho_1=G_1(\xi)/G(\xi)=1$. Let $m\le\xi$ be squarefree. Every squarefree $n$ factors uniquely as $n=kn'$
with $k=(n,m)$ and $(n',m)=1$. Indeed, a prime dividing $n'$ and $m$ would divide $(n,m)=k$, and then its square would
divide $n$. Also $\varphi(n)=\varphi(k)\varphi(n')$. Hence
$G(\xi)=\sum_{k\mid m}\frac{1}{\varphi(k)}G_m(\xi/k)\ge G_m(\xi/m)\sum_{k\mid m}\frac1{\varphi(k)}=G_m(\xi/m)\frac m{\varphi(m)}$,
so $|\rho_m|\le1$. The number of pairs $(m_1,m_2)$ with $[m_1,m_2]=m$ is $3^{\omega(m)}$, since each prime of $m$
divides $m_1$ only, $m_2$ only, or both.

(b) For squarefree $n$, $\frac{1}{\varphi(n)}=\frac1n\prod_{p\mid n}(1-\frac1p)^{-1}=\frac1n\sum_{k:\ p\mid k\Rightarrow p\mid n}\frac1k$.
Every integer $j\le\xi$ arises as $j=nk$ with $n=\mathrm{rad}(j)\le\xi$ and $k=j/\mathrm{rad}(j)$. So
$G(\xi)\ge\sum_{j\le\xi}1/j\ge\int_1^{\lfloor\xi\rfloor+1}dt/t\ge\log\xi$.

(c) The two expressions for $Q_d$ agree because $(m_1m_2,d)=1\iff([m_1,m_2],d)=1$.

*Diagonalisation.* For squarefree $m_1,m_2$,
$\frac{1}{[m_1,m_2]}=\frac{(m_1,m_2)}{m_1m_2}=\frac1{m_1m_2}\sum_{k\mid(m_1,m_2)}\varphi(k)$. So
$$Q_d=\sum_{k:\,(k,d)=1}\varphi(k)\,\bigl(y^{(d)}_k\bigr)^2,\qquad y^{(d)}_k:=\sum_{m:\ k\mid m,\ (m,d)=1}\frac{\rho_m}{m}.$$
This shows $Q_d\ge0$.

*Computing $y^{(d)}_k$.* Let $y_j=\mu(j)/(\varphi(j)G(\xi))$ for squarefree $j\le\xi$, and $y_j=0$ otherwise. For
every $m$,
$$\frac{\rho_m}m=\sum_{j:\ m\mid j}\mu(j/m)\,y_j. \tag{1.1}$$
Indeed, if $m$ is not squarefree or $m>\xi$, both sides vanish. If $m\le\xi$ is squarefree, put $j=mn$; then
$y_j\ne0$ forces $n$ squarefree with $(n,m)=1$ and $n\le\xi/m$. Also $\mu(n)\mu(mn)=\mu(m)\mu(n)^2$. So the right
side is $\frac{\mu(m)}{\varphi(m)G(\xi)}\sum_{n\le\xi/m,(n,m)=1}\frac{\mu^2(n)}{\varphi(n)}=\frac{\mu(m)G_m(\xi/m)}{\varphi(m)G(\xi)}=\frac{\rho_m}m$.

Insert (1.1) into $y^{(d)}_k$, with $k$ squarefree, $(k,d)=1$. Write $j=ku$ with $u$ squarefree, $(u,k)=1$, and
$m=kv$ with $v\mid u$. Then $(m,d)=1\iff(v,d)=1$, and
$$y^{(d)}_k=\sum_{u}y_{ku}\sum_{v\mid u,\ (v,d)=1}\mu(u/v).$$
Write $u=u_1u_2$ with $u_1=(u,d)$ and $(u_2,d)=1$. The $v$ in the inner sum are the divisors of $u_2$, so the inner
sum is $\mu(u_1)\sum_{v\mid u_2}\mu(u_2/v)=\mu(u_1)\mathbf 1[u_2=1]=\mu(u)\mathbf 1[u\mid d]$. A divisor $u$ of $d$ is
automatically coprime to $k$. Hence
$$y^{(d)}_k=\sum_{\substack{u\mid d,\ ku\le\xi}}\mu(u)\,y_{ku}=\frac{\mu(k)}{\varphi(k)G(\xi)}\,S_k,\qquad S_k:=\sum_{\substack{u\mid d,\ u\le\xi/k}}\frac{\mu^2(u)}{\varphi(u)} ,$$
since for squarefree $u\mid d$ we have $\mu(u)y_{ku}=\mu(u)\frac{\mu(k)\mu(u)}{\varphi(k)\varphi(u)G(\xi)}=\frac{\mu(k)}{\varphi(k)\varphi(u)G(\xi)}$, and $y_{ku}=0$ for non-squarefree $u$.

*The bound.* $0\le S_k\le\sum_{u\mid d}\mu^2(u)/\varphi(u)=\prod_{p\mid d}\frac{p}{p-1}=\frac d{\varphi(d)}$. Therefore
$$Q_d=\frac1{G(\xi)^2}\sum_{\substack{k\le\xi,\ (k,d)=1}}\frac{\mu^2(k)S_k^2}{\varphi(k)}\le\frac{d/\varphi(d)}{G(\xi)^2}\sum_{\substack{k\le\xi,\ (k,d)=1}}\frac{\mu^2(k)S_k}{\varphi(k)}=\frac{d/\varphi(d)}{G(\xi)} .$$
The last equality uses $\sum_{k}\frac{\mu^2(k)}{\varphi(k)}S_k=\sum_{(k,u)}\frac{\mu^2(k)\mu^2(u)}{\varphi(k)\varphi(u)}$, a sum over
pairs with $k$ squarefree coprime to $d$, $u\mid d$ squarefree, and $ku\le\xi$. The map $(k,u)\mapsto n=ku$ is a
bijection onto the squarefree $n\le\xi$, with inverse $u=(n,d)$, $k=n/u$; the argument of (a) shows $(k,d)=1$. Also
$\varphi(n)=\varphi(k)\varphi(u)$. So the sum is $G(\xi)$.

(d) The only divisor $m\le\xi$ of a prime $n>\xi$ is $m=1$, and $\rho_1=1$. ∎

`numerics/check_lemmas.py` checks $\rho_1=1$, $|\rho_m|\le1$, $Q_d\ge0$, the bound (c) and the formula for $y_k^{(d)}$ in exact
rational arithmetic, and (b) in floating point, for $\xi\in\{2,3,5,7.5,10,20,31\}$ and $d\le120$.

## 2. Harmonic sums in progressions

**Lemma 2.** For real $0<X_1<X_2$, integers $q\ge1$ and $t$:
$$\Bigl|\sum_{\substack{X_1\le c<X_2\\ c\equiv t\ (q)}}\frac1c-\frac1q\log\frac{X_2}{X_1}\Bigr|\le\frac1{X_1}.$$

*Proof.* Let $c_0$ be the least $c\ge X_1$ with $c\equiv t$, so $c_0<X_1+q$, and let $c_j=c_0+jq$. The terms of the
sum are $c_0,\dots,c_{J-1}$, where $J\ge0$ is least with $c_J\ge X_2$.

*Upper bound.* If $J=0$ the sum is empty and the bound is trivial. Otherwise, for $j\ge1$,
$q/c_j\le\int_{c_{j-1}}^{c_j}dt/t$. So $\sum_{j<J}q/c_j\le q/c_0+\log(c_{J-1}/c_0)\le q/X_1+\log(X_2/X_1)$.

*Lower bound.* $q/c_j\ge\int_{c_j}^{c_{j+1}}dt/t$. So
$\sum_{j<J}q/c_j\ge\log(c_J/c_0)\ge\log(X_2/X_1)-\log(c_0/X_1)>\log(X_2/X_1)-q/X_1$, using
$\log(c_0/X_1)<\log(1+q/X_1)\le q/X_1$. For $J=0$ we have $c_0\ge X_2$ and the same inequality says $0\ge\ldots$.

Divide by $q$. ∎

## 3. The sieve remainder in mean square over $d$

Fix real $1\le B_1<B_2\le x$. Let $I=[B_1,B_2)\cap\mathbb Z$ and $\ell_I=\log(B_2/B_1)$. Let $\xi\ge1$ with
$\xi^2\le x$, and let $\rho,\lambda$ be as in §1. For integers $d$ and $m\ge1$ define
$$f_m(d)=\sum_{b\in I,\ m\mid db+1}\frac1b,\qquad \ell_m=\sum_{b\in I,\ (b,m)=1}\frac1b,\qquad r_m(d)=f_m(d)-\mathbf 1[(d,m)=1]\frac{\ell_m}{\varphi(m)},$$
and $R(d)=\sum_m\lambda_m r_m(d)$, a finite sum over squarefree $m\le\xi^2$.

**Lemma 3.** Let $x\ge x_0$ (absolute). For every integer $M_0$ and every $N\ge1$,
$$\sum_{M_0<d\le M_0+N}|R(d)|^2\le(\pi N+\xi^4)\,\frac{\Xi}{B_1},\qquad \Xi:=4(\ell_I+1)^2(2L)^{51}.$$

*Proof.*

*(i) Periodicity and mean zero.* $f_m(d)$ and $\mathbf 1[(d,m)=1]$ depend only on $d\bmod m$. For $b\in I$, the
congruence $db\equiv-1\ (m)$ has exactly one solution $d\bmod m$ if $(b,m)=1$, and none otherwise. So
$\sum_{d\bmod m}f_m(d)=\ell_m=\sum_{d\bmod m}\mathbf 1[(d,m)=1]\ell_m/\varphi(m)$, that is,
$\sum_{d\bmod m}r_m(d)=0$.

*(ii) Fourier expansion.* A function $g$ of period $m$ satisfies $g(d)=\sum_{h\bmod m}\hat g(h)e(hd/m)$ with
$\hat g(h)=\frac1m\sum_{d\bmod m}g(d)e(-hd/m)$. Each $h\bmod m$ corresponds to exactly one pair $(q,c)$ with $q\mid m$,
$c\bmod q$, $(c,q)=1$ and $h/m\equiv c/q\pmod 1$. By (i), $\hat r_m(0)=0$, so the case $q=1$ drops out. Hence, for every
integer $d$,
$$R(d)=\sum_{1<q\le\xi^2}\ \sideset{}{^*}\sum_{c\bmod q}\beta(c/q)\,e(cd/q),\qquad \beta(c/q)=\sum_{m:\ q\mid m}\lambda_m\,\hat r_m(cm/q).$$

*(iii) The coefficients.* Let $q\mid m$ with $m$ squarefree, $q>1$, and $(c,q)=1$. For $(d,m)=1$,
$r_m(d)=F_m(-\bar d)-\ell_m/\varphi(m)$, where $\bar d$ is the inverse of $d$ mod $m$ and
$F_m(s)=\sum_{b\in I,\,b\equiv s\,(m)}1/b$. For $(d,m)>1$, $r_m(d)=0$. Substitute $s=-\bar d$, which permutes
$(\mathbb Z/m)^*$, with $d=-\bar s$. Then $e(-cd/q)=e(c\bar s/q)$, and $\bar s\bmod q$ is the inverse of $s$ mod $q$.
So
$$\hat r_m(cm/q)=\frac1m\sideset{}{^*}\sum_{s\bmod m}\Bigl(F_m(s)-\frac{\ell_m}{\varphi(m)}\Bigr)e(c\bar s/q).$$
Group $s$ by $t\equiv s\bmod q$. Since $m=qm'$ with $(q,m')=1$, each reduced $t$ mod $q$ has exactly
$\varphi(m')=\varphi(m)/\varphi(q)$ reduced lifts $s$ mod $m$. Moreover,
$\sum_{s\equiv t\,(q)}F_m(s)=F(t):=\sum_{b\in I,\,(b,m)=1,\,b\equiv t\,(q)}1/b$. Hence
$$\hat r_m(cm/q)=\frac1m\sideset{}{^*}\sum_{t\bmod q}\bigl(F(t)-\bar F\bigr)\,e(c\bar t/q),\qquad \bar F=\frac{\ell_m}{\varphi(q)}=\frac1{\varphi(q)}\sideset{}{^*}\sum_tF(t).$$
Parseval in $c$, after extending the sum to all $c\bmod q$ and putting $u=\bar t$:
$$\sideset{}{^*}\sum_{c\bmod q}|\hat r_m(cm/q)|^2\le\frac{q}{m^2}\,V_{m,q},\qquad V_{m,q}:=\sideset{}{^*}\sum_{t\bmod q}|F(t)-\bar F|^2 .$$

*(iv) $V_{m,q}\le4\cdot4^{\omega(m)}(\ell_I+1)^2/B_1$.*

*Case $q\ge B_1$.* $V_{m,q}\le\sum^*_tF(t)^2\le\max_tF(t)\cdot\ell_m$. By Lemma 2,
$F(t)\le\sum_{b\in I,\,b\equiv t\,(q)}1/b\le\ell_I/q+1/B_1\le(\ell_I+1)/B_1$. Also
$\ell_m\le\sum_{b\in I}1/b\le\ell_I+1$. So $V_{m,q}\le(\ell_I+1)^2/B_1$.

*Case $q<B_1$.* For reduced $t$ and $b\equiv t\ (q)$ we have $(b,q)=1$, so $(b,m)=1\iff(b,m')=1$. By
inclusion–exclusion,
$F(t)=\sum_{e\mid m'}\mu(e)\sum_{b\in I,\,b\equiv t\,(q),\,e\mid b}\frac1b$. For $e\mid m'$, $(e,q)=1$; write $b=ec$
with $c\equiv t\bar e\ (q)$ and $c\in[B_1/e,B_2/e)$. Lemma 2, with $X_1=B_1/e$, gives inner sum
$=\frac1e\bigl(\frac{\ell_I}{q}+\theta\frac{e}{B_1}\bigr)$ with $|\theta|\le1$. So, with
$V_0=\frac{\ell_I}{q}\frac{\varphi(m')}{m'}$ independent of $t$,
$$|F(t)-V_0|\le2^{\omega(m')}/B_1\quad\text{for all reduced }t.$$
$\bar F$ is an average of the $F(t)$, so also $|\bar F-V_0|\le2^{\omega(m)}/B_1$. Hence
$|F(t)-\bar F|\le2\cdot2^{\omega(m)}/B_1$ and $V_{m,q}\le\varphi(q)\cdot4\cdot4^{\omega(m)}/B_1^2\le4\cdot4^{\omega(m)}/B_1$.

*(v) Summing the coefficients.* By Cauchy–Schwarz with weights $1/m$,
$|\beta(c/q)|^2\le\bigl(\sum_{q\mid m}\frac{|\lambda_m|}m\bigr)\bigl(\sum_{q\mid m}m|\lambda_m||\hat r_m(cm/q)|^2\bigr)$. With
(iii), (iv) and Lemma 1(a):
$$\sideset{}{^*}\sum_c|\beta(c/q)|^2\le\frac{4q(\ell_I+1)^2}{B_1}\Bigl(\sum_{\substack{q\mid m\le\xi^2}}\frac{\mu^2(m)3^{\omega(m)}}m\Bigr)\Bigl(\sum_{\substack{q\mid m\le\xi^2}}\frac{\mu^2(m)12^{\omega(m)}}m\Bigr)\le\frac{4(\ell_I+1)^2}{B_1}\frac{\mu^2(q)36^{\omega(q)}}{q}P_3P_{12}.$$
The last step writes $m=qn$, with $n$ squarefree and $\omega(m)=\omega(q)+\omega(n)$, and uses
$P_k:=\sum_{n\le\xi^2}\mu^2(n)k^{\omega(n)}/n$. The coefficient $\beta(c/q)$ vanishes unless $q$ is squarefree. Summing
over $q\le\xi^2$:
$\sum_{q,c}|\beta|^2\le4(\ell_I+1)^2P_3P_{12}P_{36}/B_1$. Next,
$P_k\le\prod_{p\le\xi^2}(1+k/p)\le\prod_{p\le\xi^2}(1-1/p)^{-k}\le(2L)^k$ by (Mer). Since $3+12+36=51$,
$\sum_{q,c}|\beta|^2\le\Xi/B_1$.

*(vi)* Apply (LS\*) with $Q=\xi^2$ (set $\beta(c/1)=0$). ∎

`numerics/check_lemmas.py` checks the expansion (ii), with the coefficients of (iii), numerically: it asserts agreement
to $10^{-12}$ and observes about $3\cdot10^{-15}$. It also checks (iv), (v) in its pre-Mertens form
$\sum|\beta|^2\le4(\ell_I+1)^2P_3P_{12}P_{36}/B_1$, and the final inequality, for small parameters.

## 4. The box bound

**Proposition 4.** Fix $0\le\delta_1<\delta_2\le1$, $0\le\sigma_1<\sigma_2\le1$ and $0<\tau_1<\tau_2\le1$. Put
$D_i=x^{\delta_i}$, $A_i=x^{\sigma_i}$, $B_i=x^{\tau_i}$, and
$$U_{\mathfrak B}(x)=\sum_{D_1\le d<D_2}\ \sum_{A_1\le a<A_2}\ \sum_{B_1\le b<B_2}\frac{\varphi(d)}{d^2}\frac{\mathbf 1_P(da+1)\mathbf 1_P(db+1)}{ab}$$
(no condition $dab\le x$). Then
$$\limsup_{x\to\infty}\frac{U_{\mathfrak B}(x)}{BL}\le\frac{4(\tau_2-\tau_1)}{\delta_1+\tau_1}\iint_{[\delta_1,\delta_2]\times[\sigma_1,\sigma_2]}\frac{d\delta\,d\sigma}{\delta+\sigma}.$$

*Proof.* Fix $\varepsilon\in(0,(\delta_1+\tau_1)/4)$ and let $x\to\infty$. Put
$$\xi^2=(D_1B_1)^{1/2}x^{-\varepsilon}=x^{(\delta_1+\tau_1)/2-\varepsilon},$$
so $1\le\xi^2\le x$ and $\log\xi=\bigl(\frac{\delta_1+\tau_1}4-\frac\varepsilon2\bigr)L>0$. Write
$U_{\mathfrak B}=\sum_{D_1\le d<D_2}\frac{\varphi(d)}{d^2}X_dY_d$, where
$X_d=\sum_{A_1\le a<A_2}\mathbf 1_P(da+1)/a$ and $Y_d=\sum_{b\in I}\mathbf 1_P(db+1)/b$, with $I=[B_1,B_2)\cap\mathbb Z$.

*Sieve.* For $b\in I$, $db+1>D_1B_1=\xi^4x^{2\varepsilon}\ge\xi$. So Lemma 1(d) and $\Lambda^+\ge0$ give
$\mathbf 1_P(db+1)\le\Lambda^+(db+1)$. Expanding the square,
$$Y_d\le\sum_{b\in I}\frac{\Lambda^+(db+1)}b=\sum_m\lambda_mf_m(d)=\sum_{(m,d)=1}\lambda_m\frac{\ell_m}{\varphi(m)}+R(d),$$
with $f_m,\ell_m,R$ as in §3.

*Main term.* Inclusion–exclusion and Lemma 2 (with $q=1$, $X_1=B_1/e$) give
$\ell_m=\sum_{e\mid m}\mu(e)\frac1e\sum_{c\in[B_1/e,B_2/e)}\frac1c=\frac{\varphi(m)}m\ell_I+\theta\frac{2^{\omega(m)}}{B_1}$.
So, by Lemma 1(a),(c),
$$\sum_{(m,d)=1}\lambda_m\frac{\ell_m}{\varphi(m)}\le\ell_IQ_d+E_1\le\frac{d}{\varphi(d)}\frac{\ell_I}{G(\xi)}+E_1 .$$
Here $E_1=\frac1{B_1}\sum_{m\le\xi^2}\frac{\mu^2(m)6^{\omega(m)}}{\varphi(m)}\le\frac1{B_1}\prod_{p\le\xi^2}\bigl(1+\frac6{p-1}\bigr)\le\frac{(2L)^6}{B_1}$,
because $1+\frac6{p-1}\le(\frac p{p-1})^6$, and (Mer).

*Assembling.* Use $\varphi(d)/d^2\le1/d$ and the trivial bound $0\le X_d\le\sum_{a\le x}1/a\le L+1$:
$$U_{\mathfrak B}\le\underbrace{\frac{\ell_I}{G(\xi)}\sum_{D_1\le d<D_2}\ \sum_{A_1\le a<A_2}\frac{\mathbf 1_P(da+1)}{da}}_{T_1}+\underbrace{E_1(L+1)^2}_{T_2}+\underbrace{(L+1)\sum_{D_1\le d<D_2}\frac{|R(d)|}d}_{T_3}.$$

* $T_2\le(2L)^6(L+1)^2x^{-\tau_1}=o(1)$.
* $T_3$: split $[D_1,D_2)$ into the blocks $[Y,2Y)$ with $Y=2^jD_1$, $0\le j\le L/\log2$. Each block contains at most
  $Y+1\le2Y$ integers, which form an interval. By Cauchy–Schwarz and Lemma 3 (with $N\le2Y$):
  $$\sum_{Y\le d<2Y}\frac{|R(d)|}d\le\frac{(2Y)^{1/2}}{Y}\Bigl((2\pi Y+\xi^4)\frac{\Xi}{B_1}\Bigr)^{1/2}=\Bigl(2\Xi\bigl(\tfrac{2\pi}{B_1}+\tfrac{\xi^4}{YB_1}\bigr)\Bigr)^{1/2}\le(2\Xi)^{1/2}\bigl(3x^{-\tau_1/2}+x^{-\varepsilon}\bigr).$$
  This uses $\xi^4/(YB_1)\le\xi^4/(D_1B_1)=x^{-2\varepsilon}$. Since $\Xi\le4(L+1)^2(2L)^{51}$, summing over the
  $\ll L$ blocks gives $T_3\ll L^{29}(x^{-\tau_1/2}+x^{-\varepsilon})=o(1)$.
* $T_1$: $\ell_I=(\tau_2-\tau_1)L$, and Lemma 1(b) gives $G(\xi)\ge\log\xi=\frac{\delta_1+\tau_1-2\varepsilon}{4}L$. The
  double sum is [P, Lemma 2.1] with $F=\mathbf 1_{[\delta_1,\delta_2)\times[\sigma_1,\sigma_2)}$, because
  $d\in[D_1,D_2)\iff\log d/L\in[\delta_1,\delta_2)$, $D_2,A_2\le x$. It equals
  $BL\iint_{[\delta_1,\delta_2]\times[\sigma_1,\sigma_2]}\frac{d\delta\,d\sigma}{\delta+\sigma}+o(L)$.

Hence
$\limsup U_{\mathfrak B}/(BL)\le\frac{4(\tau_2-\tau_1)}{\delta_1+\tau_1-2\varepsilon}\iint\frac{d\delta\,d\sigma}{\delta+\sigma}$
for every admissible $\varepsilon$. Let $\varepsilon\to0$. ∎

**Remark (the factor 4).** For a box of side $h$, the truth is
$BL\int_{\rm box}w\ge BL\frac{\tau_2-\tau_1}{\delta_2+\tau_2}\iint\frac{1}{\delta+\sigma}$. So the ratio is
$\le4(\delta_2+\tau_2)/(\delta_1+\tau_1)=4(1+O(h/(\delta_1+\tau_1)))$. The 4 is $2/\vartheta$ for the level
$\vartheta=\frac12$: the sieve has level $\xi^2\approx(db)^{1/2}$ for the numbers $db+1$. The large sieve allows
$\xi^4\le D_1B_1$ and no more, and an upper-bound sieve of level $(db)^\vartheta$ gives $2/\vartheta$.

## 5. Covering the hard range

**Lemma 5 (closed regions).** Let $\kappa\in(0,1/10)$, and let $R\subset\Delta\cap\{\delta\ge\kappa,\ \tau\ge\kappa\}$ be
closed. Let $U_R(x)$ be the part of $U(x)$ over the triples $(d,a,b)$, $dab\le x$, with
$(\log d/L,\log a/L,\log b/L)\in R$. Then $\limsup_{x\to\infty}U_R(x)/(BL)\le4V(R)$.

*Proof.* Let $n\ge2/\kappa$ be an integer and $h=1/n\le\kappa/2$. Consider the cubes
$C_{ijk}=[ih,(i+1)h)\times[jh,(j+1)h)\times[kh,(k+1)h)$ with $0\le i,j,k\le n-1$; they partition $[0,1)^3$. Points of
$R$ have $\delta\ge\kappa$, $\tau\ge\kappa$ and $\delta+\sigma+\tau\le1$, so all their coordinates are $\le1-\kappa<1$.
So each lies in exactly one cube.

Let $\mathcal C$ be the set of cubes meeting $R$. For $C_{ijk}\in\mathcal C$ we have $(i+1)h>\kappa$ and $(k+1)h>\kappa$.
So $ih\ge\kappa-h\ge\kappa/2$, $kh\ge\kappa/2>0$, and $(i+k)h\ge\kappa$. All terms of $U$ are $\ge0$, so
$U_R\le\sum_{C\in\mathcal C}U_{\mathfrak B(C)}$, where $\mathfrak B(C)$ is the box of Proposition 4 with
$(\delta_1,\delta_2,\sigma_1,\sigma_2,\tau_1,\tau_2)=(ih,(i+1)h,jh,(j+1)h,kh,(k+1)h)$. Dropping $dab\le x$ only adds
non-negative terms.

Let $J_C=\iint_{[ih,(i+1)h]\times[jh,(j+1)h]}\frac{d\delta d\sigma}{\delta+\sigma}$. Then
$\int_Cw\ge J_C\cdot h/((i+k+2)h)$, because $\delta+\tau\le(i+k+2)h$ on $C$. By Proposition 4,
$$\limsup\frac{U_{\mathfrak B(C)}}{BL}\le\frac{4h}{(i+k)h}J_C\le4\,\frac{i+k+2}{i+k}\int_Cw\le4\Bigl(1+\frac{2h}{\kappa}\Bigr)\int_Cw .$$
Summing over the finitely many $C\in\mathcal C$:
$\limsup U_R/(BL)\le4(1+2h/\kappa)\int_{R_h}w$, where $R_h=\bigcup\mathcal C$. Here $w$ is extended by the same
formula to $[0,1]^3$, since cubes may leave $\Delta$. $R_h$ lies in
$\{y\in[0,1]^3:\ \mathrm{dist}_\infty(y,R)\le h,\ \delta\ge\kappa/2\}$, on which $w\le4/\kappa^2$. Since $R$ is
closed, $\mathbf 1_{R_{1/n}}\to\mathbf 1_R$ pointwise as $n\to\infty$ (the $R_{1/n}$ need not be nested). So dominated convergence gives $\int_{R_h}w\to V(R)$. Let
$n\to\infty$. ∎

**Proposition 6 (= Theorem B′).** There is an absolute $c_*$ such that for every $\eta\in(0,1/10)$,
$\limsup_{x\to\infty}U_{H_\eta}(x)/(BL)\le4V(\mathcal H_\eta)+c_*\eta$.

*Proof.* Fix $\kappa\in(0,1/10)$. Every triple of $U_{H_\eta}$ ($dab\le x$, $\max(a,b)<dx^\eta$) lies in one of:

* (S1) $\max(a,b)<x^\kappa$;
* (S2) $d<x^\kappa\le\max(a,b)$;
* (S3) $d\ge x^\kappa$, $b\ge x^\kappa$;
* (S4) $d\ge x^\kappa$, $a\ge x^\kappa>b$.

(S1): $\subset\{a,b<x^\kappa\}$. So by [P, §6 part 1] its sum is $\le c_1\kappa L$ for $x\ge x_0(\kappa)$.

(S2): here $a,b<dx^\eta<x^{\kappa+\eta}$, so $p=da+1$ and $q=db+1$ are $\le y:=x^{2\kappa+\eta}+1$. Each term
$\frac{\varphi(d)}{d^2ab}=\frac{\varphi(d)}{(p-1)(q-1)}$ is one summand of the decomposition [P, Lemma 1.1] of
$1/[p-1,q-1]$, and distinct triples give distinct $(p,q,d)$. So the (S2) sum is at most
$\sum_{p,q\le y}1/[p-1,q-1]$. All these lcm's are $<y^2=:z$. Since $xM_2(x)=\sum_{p,q}\lfloor x/[p-1,q-1]\rfloor$
and $\lfloor2z/\ell\rfloor\ge z/\ell$ for $\ell\le z$, the sum is $\le2M_2(2z)\le2c_{\rm MM}\log(2z)$ by (MM). This is
$\le c_2(2\kappa+\eta)L$ for $x\ge x_0(\kappa,\eta)$, with $c_2$ absolute (this is the argument of [P, §6 part 1],
first bullet).

(S3): the points $(\log d/L,\log a/L,\log b/L)$ lie in the closed set
$R=\mathcal H_\eta\cap\{\delta\ge\kappa,\tau\ge\kappa\}$, because $dab\le x$ and $\max(a,b)<dx^\eta$. Lemma 5 gives
$\limsup\le4V(R)\le4V(\mathcal H_\eta)$.

(S4): the summand and the conditions $dab\le x$, $\max(a,b)<dx^\eta$ are symmetric in $a,b$. So the (S4) sum equals
the sum over $\{d\ge x^\kappa,\ b\ge x^\kappa>a\}$, whose points lie in
$R'=\mathcal H_\eta\cap\{\delta\ge\kappa,\tau\ge\kappa,\sigma\le\kappa\}$ (closed). Lemma 5 gives $\limsup\le4V(R')$.
Using $\log(1+\kappa/\delta)\le\kappa/\delta$ and $(2\delta+\eta)/\delta\le3/\delta$ for $\delta\le1$:
$$V(R')\le\int_\kappa^1\!\!\int_0^\kappa\!\frac{d\sigma}{\delta+\sigma}\int_0^{\delta+\eta}\!\frac{d\tau}{\delta+\tau}\,d\delta\le\int_\kappa^1\frac\kappa\delta\log\frac3\delta\,d\delta=\kappa\bigl(\log3\log\tfrac1\kappa+\tfrac12\log^2\tfrac1\kappa\bigr)=:\nu(\kappa).$$

Adding (the limsup of a sum is at most the sum of the limsups):
$\limsup U_{H_\eta}/(BL)\le4V(\mathcal H_\eta)+4\nu(\kappa)+(c_1\kappa+c_2(2\kappa+\eta))/B$. Let $\kappa\to0$:
$\nu(\kappa)\to0$, and $c_*=c_2/B$. ∎

## 6. The constant

**Lemma 7.** $V_H=\zeta(2)-2\mathrm{Li}_2(1/3)-\log3\log\frac32-\log2\log\frac43=0.26765263908273\ldots$

*Proof.* $\mathcal H_0$ is a cone and $w$ is homogeneous of degree $-2$. Write $u=\delta+\sigma+\tau$ and use
$(u,\sigma,\tau)$ as coordinates (Jacobian 1). Then $V_H=\int_0^1du\,S$, where $S$ is the integral of $w$ over the
slice $u=1$, i.e. $V_H=S$. On that slice $\delta+\sigma=1-\tau=:t$ and $\delta+\tau=1-\sigma=:s$. The conditions
$\sigma,\tau\ge0$, $\delta\ge0$, $\sigma\le\delta$, $\tau\le\delta$ become $s,t\le1$, $s+t\ge1$, $2s+t\ge2$, $s+2t\ge2$.
(As a check, without the last two conditions the integral is $\int_0^1\frac{-\log(1-s)}{s}ds=\zeta(2)=V(\Delta)$.) So
$$V_H=\int_{1/2}^1\frac{-\log\max(2-2s,\,1-s/2)}{s}\,ds=\int_{1/2}^{2/3}\frac{-\log2-\log(1-s)}{s}ds+\int_{1/3}^{1/2}\frac{-\log(1-u)}{u}du .$$
This uses $2-2s\ge1-s/2\iff s\le2/3$, and $u=s/2$ in the second integral. It equals
$-\log2\log\frac43+\mathrm{Li}_2(\frac23)-\mathrm{Li}_2(\frac12)+\mathrm{Li}_2(\frac12)-\mathrm{Li}_2(\frac13)$. Euler's
reflection $\mathrm{Li}_2(z)+\mathrm{Li}_2(1-z)=\zeta(2)-\log z\log(1-z)$ at $z=\frac13$ finishes the proof. ∎

`constants_K.py` (mpmath 1.3.0, 40 digits) computes $V_H$ three ways: the closed form, the slice integral, and the 3-d
integral of `constants.py`. They agree to $10^{-20}$ or better. It also encloses $K$ in interval arithmetic,
with $\mathrm{Li}_2(1/3)$ and $\zeta(3)$ from truncated series with explicit tail bounds and $B=315\zeta(3)/(2\pi^4)$:
$K\in[4.75771413776,4.75771413826]$.

## 7. Proof of Theorem B

Fix $\eta\in(0,1/10)$. The triples of $U(x)$ split into $\max(a,b)\ge dx^\eta$ and $\max(a,b)<dx^\eta$, so
$U=U_{\mathcal A}+U_{H_\eta}$. By [P, Prop. 3.1] and Proposition 6,
$$\limsup_{x\to\infty}\frac{U(x)}{BL}\le V(\mathcal A_\eta)+4V(\mathcal H_\eta)+c_*\eta=\zeta(2)+3V(\mathcal H_\eta)+c_*\eta,$$
since $\mathcal A_\eta\cup\mathcal H_\eta=\Delta$ and $\mathcal A_\eta\cap\mathcal H_\eta$ is a null set. As $\eta\downarrow0$,
$\mathcal H_\eta\downarrow\{\max(\sigma,\tau)\le\delta\}=\mathcal H_0$, and $w$ is integrable on $\Delta$. So
$V(\mathcal H_\eta)\to V_H$, and $\limsup U(x)/\log x\le B(\zeta(2)+3V_H)=K$.

Finally, by [P, §6 part 2], $M_2(x)\le U(x')+o(1)$ with $x'=x(\log x)^9$. Here
$\log x'=\log x+9\log\log x\sim\log x$ and $x'\to\infty$. Hence
$\limsup M_2(x)/\log x\le\limsup_{y\to\infty}U(y)/\log y\le K$. ∎

## 8. Remarks on the method and on improving $K$

1. **Where the loss is.** The only loss is the factor 4 on the hard range, which is 16.27% of $V(\Delta)$. Off the
   hard range, [P, Prop. 3.1] is an asymptotic. A factor $\kappa_0$ on the hard range would give
   $K=B(\zeta(2)+(\kappa_0-1)V_H)$ (`constants_K.py` prints these values):
   * $\kappa_0=4$ (level $\frac12$, this proof): $K=4.7577=1.488\,C$;
   * $\kappa_0=3$ (level $\frac23$): $K=4.2375=1.325\,C$;
   * $\kappa_0=2$ (level 1, the parity limit of a classical one-dimensional upper-bound sieve): $K=3.7173=1.163\,C$.
   So no argument that applies a classical (Type I, e.g. Selberg) upper-bound sieve to one of the two primes and keeps
   the other can give less than $1.163\,C$. Sieves with bilinear (Type II) input, such as Harman's, are not bound by
   this floor: for the almost-all-moduli Brun–Titchmarsh problem they give constants below 2, tending to 1 as
   $\theta\to\frac12^+$ (Baker–Harman, Li; see remark 3). They still give constants $>1$ for fixed $\theta>\frac12$.

2. **Comparison with the earlier barrier analysis.** `sharp-lower-bound.md` §4.2 estimated that sieving $db+1$ with
   Bombieri–Vinogradov for the remainders gives at best the factor $4(\delta+\tau)/(\delta-\sigma)\ge4$. That factor
   blows up near the diagonal $\sigma=\delta$. Two changes give exactly 4 uniformly on the hard range:
   * use the large sieve over the modulus-variable $d$, with $b$ smooth;
   * remove the prime $da+1$ from the remainder with the trivial bound $0\le X_d\le L+1$, then apply Cauchy–Schwarz to
     $\sum_d|R(d)|/d$.

3. **Beating 4 needs Kloosterman-sum technology.** The level $\xi^4\le D_1B_1$ comes from the term $\xi^4$ in (LS\*).
   I tried a direct dispersion: expand $\sum_d|R(d)|^2$, apply Poisson in $d$, and factor the resulting sums over
   $b_1,b_2$ into two incomplete Kloosterman sums, bounded by Weil. The off-diagonal is then about $Q^3/B^2$ for
   moduli $\sim Q$, against $N$ needed. That beats the large sieve only when $B>N$, i.e. outside the hard range
   (heuristic, not written up). So an improvement would need averages of Kloosterman sums (Deshouillers–Iwaniec).
   The almost-all-moduli Brun–Titchmarsh literature has such results. R. Li, arXiv:2508.18285 (a secondary source;
   we did not check the originals) lists, among others:
   * Hooley: 4 for $q\in(x^{1/2},x^{3/4})$;
   * Deshouillers–Iwaniec: $4/(3(1-\theta))$, which beats 4 only for $\theta<2/3$;
   * Fouvry: $10/(9-10\theta)$ on $[4/7,3/5]$ and $8/(3-\theta)$ on $[3/5,5/7]$, with further bounds near $\frac12$;
   * Baker–Harman and Li (Harman's sieve): bounds tending to 1 as $\theta\to\frac12^+$.

   Sieve the prime with the larger cofactor, so $\theta=\delta/(\delta+\max(\sigma,\tau))\in[\frac12,1)$ on the hard range.
   *If* these bounds hold in the form needed, $\min(4,4/(3(1-\theta)))$ would give $K\approx4.5168$, and adding the two
   Fouvry bounds above $K\approx4.4565$ (`numerics/explore_improvements.py`; the Baker–Harman and Li bounds are not
   included). The form needed is: for all but $O(D/L^A)$ moduli $d\sim D$, an upper bound for $\pi(t;d,1)$ at $O(L^2)$
   geometric grid points $t\in[dB_1,dB_2]$, from which partial summation bounds $\sum_b\mathbf 1_P(db+1)/b$. These
   numbers are not claimed.

## 9. Goal 2 (the asymptotic): what I learned

* **Equivalent form on part of the range.** On $\mathcal H_\eta\cap\{x^{\eta'}\le d<x^{1/3-\eta}\}$ (the part $d<x^{\eta'}$ costs $O((\eta'+\eta)L)$ as in (S2), and
  the cutoff keeps $m_d$ bounded) the condition $dab\le x$ is
  automatic, because $ab<d^2x^{2\eta}\le x/d$. So that part of $U$ is exactly
  $\sum_d\frac{\varphi(d)}{d^2}X_d^2$, with $X_d=\sum_{a<dx^\eta}\mathbf 1_P(da+1)/a$. Write $X_d=m_d+(X_d-m_d)$, with
  $m_d$ the expected main term. The cross term is a first moment, evaluated by [P, Lemma 2.1]. So the asymptotic for
  this part is *equivalent* to
  $$\sum_d\frac{\varphi(d)}{d^2}(X_d-m_d)^2=o(L).$$
  This is the log-weighted variance hypothesis of `sharp-lower-bound.md` §4.1, for primes $\equiv1\bmod d$ at levels
  $\theta=\log d/\log(da)\in[\frac12,1)$. It is an "almost all moduli beyond $\sqrt x$" equidistribution statement for
  a fixed residue class, in mean square.
* **What is known falls short.** Bombieri–Friedlander–Iwaniec III, as quoted in Fiorilli arXiv:1108.0439, Thm 1.2,
  bound
  $\sum_{q\le Q}|\pi(x;q,a)-\pi(x)/\varphi(q)|$ by $K(\theta-\frac12)^2\frac{x}{\log x}\sum1/\varphi(q)$ plus lower order,
  for $Q=x^\theta\le x^{3/4}$. The constant $K$ is absolute but not explicit. This is $o(\text{main})$ only as
  $\theta\to\frac12$. So it gives the asymptotic only in a wedge of vanishing volume next to the diagonal
  $\sigma=\delta$. Almost-all Brun–Titchmarsh results give constants $>1$ (remark 8.3), i.e. better versions of
  Theorem B, never the asymptotic. Classical upper-bound sieves are capped at factor $2$ by parity, and Harman-type sieves still give
  constants $>1$ for fixed $\theta>\frac12$ (remark 8.1).
* **Approaches that go in circles:**
  * The circle method and Parseval in $n$ reproduce $M_2$ itself (`sharp-lower-bound.md` §4.3).
  * Expanding the variance over $d$ in terms of $n=p-1$ gives back sums of the shape of $U$.
  * BFI-type equidistribution needs a fixed residue class and well-factorable weights in the modulus. Our modulus
    $d$ carries weights coming from the other prime, and $b$ in $db+1\equiv0\ (m)$ ranges over $\sim x^{\tau}$
    values.

  My conclusion is that Goal 2 needs a new idea: a mean-square equidistribution theorem for primes $\equiv1\pmod d$
  for almost all $d$ beyond the square root. I believe this is beyond current methods, and I did not attempt it
  further.

## 10. Literature check (for "first explicit constant")

I found no explicit upper constant for $M_2(x)/\log x$ (web search and the papers cited in `README.md`):
* Murty–Murty (HRJ 2021), Theorem 1.2: $O(x\log x)$, no constant.
* Fan–Pomerance (arXiv:2401.10427): eq. (9) quotes Murty–Murty; their numerics suggest $C\approx3.1$–$3.2$.
* Kai Fan (arXiv:2406.05217): the conjectured value $C$.
* Ding (arXiv:2208.06704, Canad. Math. Bull. 2023): the lower bound order; the upper bound is quoted from
  Murty–Murty.
* Gabdullin (arXiv:2505.24050): the order of magnitude for every $k$, constants unspecified.

## 11. For the referee: where to look hardest

1. **Lemma 1(c)**, $Q_d\le(d/\varphi(d))/G(\xi)$: the identity (1.1), the computation
   $\sum_{v\mid u,(v,d)=1}\mu(u/v)=\mu(u)\mathbf 1[u\mid d]$, and the bijection $(k,u)\leftrightarrow n$. The bound is
   exact, with no $1+o(1)$. The main term of the box bound rests on it.
2. **Lemma 3(iii)**: the substitution $s=-\bar d$, the claim that $\bar s\bmod q$ is the inverse of $s\bmod q$ (it
   uses $q\mid m$), and the count $\varphi(m)/\varphi(q)$ of lifts (it uses $m$ squarefree).
3. **Lemma 3(iv), case $q<B_1$**: inclusion–exclusion over $e\mid m'$ with $X_1=B_1/e$, possibly $<1$. Lemma 2 is
   stated for all $X_1>0$ for this reason.
4. **Proposition 4, the parameters**: $\xi^4=D_1B_1x^{-2\varepsilon}$ is what makes $\xi^4/(YB_1)\le x^{-2\varepsilon}$
   in every block $Y\ge D_1$. The power savings need $\tau_1>0$ (for $E_1$, $T_3$) and $\varepsilon>0$.
5. **Lemma 5 / Proposition 6, the covering**:
   * every cube meeting $R$ has $\tau_1=kh\ge\kappa/2>0$;
   * the half-open cubes and the points of $R$ with all coordinates $<1$;
   * dropping $dab\le x$ and $\max(a,b)<dx^\eta$ inside cubes (positivity);
   * the symmetry used for (S4);
   * the order of limits: $x\to\infty$, then $n\to\infty$, then $\kappa\to0$, then $\eta\to0$.
6. **Imported inputs**: [P, §6 part 1] (Halberstam–Richert, uniform in $a\neq b$) and (MM) are used only for pieces of
   size $O(\kappa+\eta)L$. [P, Prop. 3.1] and [P, Lemma 2.1] were refereed with [P].
7. **The large sieve citation**: only $\ll N+Q^2$ is needed. I could not open Gallagher 1967 or Montgomery–Vaughan
   1973 themselves (the form is taken from Vaughan's notes). The same inequality is in Iwaniec–Kowalski,
   *Analytic Number Theory*, §7.4, from memory and not re-checked.

### Checks done

* `constants_K.py`: three evaluations of $V_H$ agree; interval enclosure of $K$; `ALL CHECKS PASSED`.
* `numerics/check_lemmas.py`: Lemma 1 in exact arithmetic for seven values of $\xi$; Lemma 2 on 3000 random cases;
  Lemma 3's Fourier expansion, bound (iv), bound (v) in pre-Mertens form, and the large sieve inequality; the pointwise inequality
  $Y_d\le\ell_IQ_d+E_1+R(d)$ for $d$ in test ranges. `ALL CHECKS PASSED`.

### Not done

* No numerical test of Theorem B itself. $M_2(x)/\log x$ at accessible $x$ is dominated by lower-order terms, as
  `README.md` notes.
* The almost-all-moduli improvements (§8.3) were not proved.
