# T1: exactness of a higher Frobenius functor without projectives (Claude attempt)

## 1. Verdict

**PARTIAL.**

I do not prove T1. I prove the following, in decreasing order of rigour.

- **Theorem A (rigorous from `refs/`, plus one standard SL2 lemma, Lemma S).** This is an exactness criterion for Φ_λ that uses no projectives. The injective hull I = I(1) of 1 in Ind C takes over the role of Q. Φ_λ is exact ⇔ IndΦ_λ(I) ≠ 0. That in turn holds ⇔ a countable list of explicit split-monomorphism conditions on finite-dimensional E_r-modules holds ⇔ IndΘ_λ(ω_0(I^{⊗p^r})) ≠ 0. Moreover:
  - (proved) Φ_λ exact ⇒ St_λ ⊗ ω_0(I^{⊗p^r}) is a non-projective kE_r-module;
  - (the converse needs Lenzing's theorem, flagged) St_λ ⊗ ω_0(I^{⊗p^r}) non-projective ⇒ Φ_λ exact.
- **Theorem B (rigorous, k uncountable).** Fix r. If the family {Φ_λ}, λ ∈ P^{r−1}_f(k), is jointly faithful (∩_λ ker Φ_λ = 0), then a single Φ_λ is faithful. This is the "∩ J_λ = 0" angle of the brief. It also removes the "generic versus closed points" problem when k is uncountable.
- **Theorem C (conditional reduction; uses four standard facts I flag [UNSURE]).** Over uncountable k, T1 for C is *equivalent* to statement (b): ω_0(I^{⊗n}) is a non-projective kS_n-module for some n. Over arbitrary k, (b) gives T1 after scalar extension to an uncountable algebraically closed field.

**Where it breaks.** The missing statement is (b).
- 2610.04096 Lemma 4.8 obtains (b) for Q from moderate growth via [CEO23, Cor 4.11]. That argument does not transfer, because I is an ind-object: even in Rep G_a, kS_n acts faithfully on I^{⊗n} for every n (§6.2).
- For countable k (e.g. k = F̄_p) there is a second, smaller gap: descending a good parameter from K-points to k-points (§6.1, (F2)).
- T1 is as hard as the BEO conjecture for categories with finitely many simples (§6.3). So a partial outcome is what one should expect.

---

## 2. Setup and notation

Throughout, k is algebraically closed of characteristic p > 2. C is a tensor category with finitely many simples L (up to isomorphism). For Theorems B and C it is also finitely generated.

- n := p^r. E := E_r < S_n is the regular copy of C_p^r (2610.04096 §2.1.2). λ ∈ P^{r−1}_f, and ι_λ : C_p^r → (k,+) → SL2, g_i ↦ (1 0; λ_i 1) (2610.04096 §2.1.1). ι_λ is injective exactly for λ ∈ P^{r−1}_f (Lemma 2.1).
- St_λ is the E-module St_{r−1} = L(p^{r−1}−1) restricted along ι_λ (2610.04096 §3.3, Thm 3.21).
- Θ_λ : Rep E → Ver_{p^r} is the V-functor of 2610.04096 Prop 4.5.
  - Its restriction to D_λ (the essential image of restriction Tilt SL2 → Rep E) is D_λ → D_λ/K_λ ≅ Tilt SL2/I_r → Ver_{p^r}.
  - The equivalence is CF26 Thm 5.3.5, as quoted in 2610.04096 §4.2.
  - The last functor is the faithful Σ_r of CF26 §2.3.2, eq. (2.1).
- Φ_λ = Φ_{λ,C} : C → C ⊠ Ver_{p^r} is the O-functor of CF26 Thm 5.2.1 for (E, Θ_λ). It is Frob^r-semilinear and symmetric monoidal. As in 2610.04096 Remark 2.5, I ignore the twist; CF26 Thm 2.2.1 (exact ⇔ faithful) applies.
- I = I(1) is the injective hull of 1 in Ind C, and I(L) the injective hull of the simple L. Ind C ≅ Comod(A) for the coalgebra A of an exact faithful functor (Takeuchi; CF26 §3.2.2; CEO23 §2.5).
- ω_L(X) := Hom_{Ind C}(X, I(L))^*, and ω_0 := ⊕_L ω_L.
  - On C, ω_0 is exact and faithful, dim ω_0(X) = length(X), and ω_0(1) = k.
  - ω_L and ω_0 are extended to Ind C by filtered colimits.
- For a finite subobject 1 ⊂ Z ⊂ I, write u_Z : 1 ↪ Z for the inclusion. Set N_Z := ω_0(Z^{⊗n}) ∈ Rep S_n, and g_Z := ω_0(u_Z^{⊗n}) : k → N_Z, an S_n-invariant vector.
- M_n := ω_0(I^{⊗n}) = ∪_Z N_Z. This is a locally finite kS_n-module, typically infinite-dimensional.

---

## 3. Theorem A (detection without projectives)

**Theorem A.** Let r ≥ 1 and λ ∈ P^{r−1}_f. The following are equivalent:

- (A1) Φ_λ is exact (equivalently, faithful).
- (A2) IndΦ_λ(I) ≠ 0.
- (A3) Φ_λ(u_Z) ≠ 0 for every finite 1 ⊂ Z ⊂ I. Equivalently, this holds for every member of one cofinal family of such Z.
- (A4) For every finite 1 ⊂ Z ⊂ I, the E-module map St_λ ⊗ g_Z : St_λ → St_λ ⊗ N_Z is a split monomorphism.
- (A5) IndΘ_λ(Res^{S_n}_E M_n) ≠ 0.

Moreover:
- (A5) ⇒ (A6): St_λ ⊗ Res_E M_n is not a projective kE-module.
- (A6) ⇒ (A5) holds given Lenzing's theorem (step A.8, [UNSURE] about the reference only).

Only finite subobjects of I are used. No projective object of C is needed. Finite generation is not used in Theorem A.

### Proof

**A.1 (reduction to monomorphisms out of 1).**
- ker Φ_λ is a tensor ideal, because Φ_λ is monoidal.
- Let f : X → Y be non-zero with Φ_λ(f) = 0. Its mate f♭ = (f ⊗ X^*)∘coev_X : 1 → Y ⊗ X^* is non-zero. Moreover Φ_λ(f♭) = (Φ_λ(f) ⊗ id)∘Φ_λ(coev_X) = 0.
- f♭ is a monomorphism, because 1 is simple.
- Hence Φ_λ is faithful ⇔ Φ_λ(u) ≠ 0 for every mono u : 1 ↪ Z in C.
- With CF26 Thm 2.2.1, this is (A1).
- Uses: rigidity (EGNO), CF26 Thm 2.2.1.

**A.2 ((A1) ⇔ (A3)).**
- Let u : 1 ↪ Z be a mono, and ι : 1 ↪ I the inclusion. Since I is injective, there is v : Z → I with v∘u = ι.
- Z' := im v is a finite subobject of I containing 1, and u_{Z'} = v'∘u, where v' is v corestricted to Z'. So Φ_λ(u_{Z'}) ≠ 0 forces Φ_λ(u) ≠ 0.
- If Z ⊂ Z', then u_{Z'} = j∘u_Z, so it suffices to check a cofinal family.

**A.3 ((A2) ⇔ (A3)).** This step replaces "exactness is detected on projectives" (CF26 Lemma 2.2.2, Prop 5.2.4).
- For Z ∈ C, the ind-object I ⊗ Z is injective in Ind C: Hom(−, I ⊗ Z) ≅ Hom(− ⊗ Z^*, I) is exact.
- Hence I ⊗ u_Z : I → I ⊗ Z is a mono out of an injective (⊗ is exact on Ind C), so it is split.
- IndΦ_λ(I ⊗ Z) ≅ IndΦ_λ(I) ⊗ Φ_λ(Z), with IndΦ_λ(I ⊗ u_Z) = id ⊗ Φ_λ(u_Z). (Compute as a colimit over finite subobjects of I.)
- So if Φ_λ(u_Z) = 0, a split mono out of IndΦ_λ(I) is zero, and IndΦ_λ(I) = 0. This proves (A2) ⇒ (A3).
- Conversely, assume (A3). The unit 1 is compact, so Hom(1, IndΦ_λ(I)) = colim_Z Hom(1, Φ_λ(Z)).
- In this colimit the class of the compatible family (Φ_λ(u_Z))_Z is non-zero, since no Φ_λ(u_Z) vanishes. So IndΦ_λ(ι) ≠ 0 and IndΦ_λ(I) ≠ 0.

**A.4 (passing to E-modules).**
- The proof of CF26 Prop 5.2.3 gives, for any faithful exact ω : C → Vec, a commutative diagram (ω ⊠ Ver_{p^r})∘Φ_λ ≅ Θ_λ∘Res^{S_n}_E∘ω((−)^{⊗n}).
- ω ⊠ Ver_{p^r} is faithful and exact. Hence Φ_λ(f) = 0 ⇔ Θ_λ(Res ω(f^{⊗n})) = 0.
- Take ω = ω_0 and f = u_Z. Then Φ_λ(u_Z) ≠ 0 ⇔ Θ_λ(g_Z) ≠ 0.
- Pass to Ind, which commutes with filtered colimits. Ind(ω_0 ⊠ Ver) is exact and kills no non-zero ind-object, because every ind-object of a finite-length category with finite-dimensional Homs is the union of its compact subobjects. This gives IndΦ_λ(I) ≠ 0 ⇔ IndΘ_λ(Res M_n) ≠ 0, i.e. (A2) ⇔ (A5).

**A.5 Lemma (split-mono criterion).** Let K be algebraically closed of characteristic p, λ ∈ P^{r−1}_f(K), N a finite-dimensional KE-module and g : K → N an E-map. Then Θ_λ(g) ≠ 0 ⇔ St_λ ⊗ g : St_λ → St_λ ⊗ N is a split monomorphism.

*Proof.*
- (a) Θ_λ(St_λ) ≠ 0: this is 2610.04096 Lemma 4.6, (2) ⇒ (3), since supp St_{r−1} = {λ} (CF25 Cor 4.2.7, as quoted in the proof of Lemma 4.6).
  - In a tensor category, A ⊗ − is faithful for A ≠ 0, because coev_A is a mono.
  - Θ_λ is monoidal, so Θ_λ(g) ≠ 0 ⇔ Θ_λ(St_λ ⊗ g) ≠ 0.
- (b) "⇐": if St_λ ⊗ g is a split mono, so is Θ_λ(St_λ ⊗ g). Its source is non-zero, so it is non-zero.
- (c) "⇒", reduction to tilting modules.
  - By 2610.04096 Thm 3.21, St_λ ⊗ N ≅ Res(T') for some tilting module T'; fix such an isomorphism φ.
  - On D_λ, Θ_λ is D_λ → D_λ/K_λ ≅ Tilt/I_r → Ver_{p^r}, with the last functor faithful. Hence for f in D_λ, Θ_λ(f) = 0 ⇔ f ∈ K_λ. Also, Tilt → D_λ/K_λ is full.
  - So for f := St_λ ⊗ g there is h ∈ Hom_{SL2}(St_{r−1}, T') with φf − Res(h) ∈ K_λ, and Θ_λ(f) ≠ 0 ⇔ h ∉ I_r.
- (d) Write T' = T'_< ⊕ T'_≥, where T'_≥ collects the indecomposable summands T_j with j ≥ p^r − 1.
  - Their identities lie in I_r: CF26 §2.3.1 says I_r consists of the morphisms factoring through sums of T_j with j ≥ p^r − 1.
  - By CF26 §2.3.1, I_r(T_i, T_j) = 0 unless i + j > 2p^r − 2. For i = p^{r−1} − 1 and j ≤ p^r − 2 this never happens.
  - Hence h ∉ I_r ⇔ the component h_< : St_{r−1} → T'_< is non-zero.
- (e) By Lemma S below, Hom_{SL2}(St_{r−1}, T_j) = 0 for 0 ≤ j ≤ p^r − 2 with j ≠ p^{r−1} − 1.
  - So h_< lands in the St_{r−1}-isotypic summand St_{r−1}^{⊕c} of T'_<.
  - End_{SL2}(St_{r−1}) = k, since St_{r−1} is simple. Hence there is an SL2-map σ : T' → St_{r−1} with σ∘h = id.
- (f) Put s := Res(σ)∘φ : St_λ ⊗ N → St_λ. Then s∘f − id = Res(σ)∘(φf − Res h) ∈ K_λ(St_λ, St_λ).
  - This is a proper ideal of End_E(St_λ), since Θ_λ(id) ≠ 0 by (a).
- (g) End_E(St_λ) is local.
  - 2610.04096 Lemma 3.19(b),(c) holds for any embedding ι : C_p^r ↪ (k,+), in particular ι_λ. It gives End_E(St_λ) ≅ End_{A_r}(J(p^{r−1}−1)).
  - J(p^{r−1}−1) = J_p ⊠ … ⊠ J_p ⊠ J_1 ≅ A_r/(z_{r−1}) (cf. the proof of Thm 3.18: "A_{r−1} ≅ J(p^{r−1}−1)").
  - Its endomorphism ring is A_{r−1} = k[z_0,…,z_{r−2}]/(z_i^p), which is local.
  - Hence s∘f ∈ id + rad End_E(St_λ) is invertible, and f is a split mono. □

**Lemma S.** For r ≥ 1 and 0 ≤ j ≤ p^r − 2 with j ≠ p^{r−1} − 1, Hom_{SL2}(St_{r−1}, T_j) = 0.

*Proof.*
- **Case j < p^{r−1} − 1.** St_{r−1} is simple, so a non-zero map St_{r−1} → T_j is injective. But p^{r−1} − 1 is not a weight of T_j, whose weights are ≤ j.
- **Case j > p^{r−1} − 1: T_j is projective over G_{r−1}.** T_j is a summand of St_{r−1} ⊗ T_{j−p^{r−1}+1}, a tilting module of highest weight j. Hence T_j is projective over the Frobenius kernel G_{r−1}.
- **The St-block splits off.** St_{r−1} is a simple projective (and injective) G_{r−1}-module, so it forms a block of Dist(G_{r−1}) on its own. The block idempotent e is fixed by the conjugation action of the connected group SL2, so eT_j is an SL2-direct summand of T_j.
  - If eT_j = 0, then Hom_{G_{r−1}}(St, T_j) = 0 and we are done.
  - Otherwise T_j = eT_j ≅ St_{r−1} ⊗ N^{[r−1]} for an SL2-module N (namely N^{[r−1]} = Hom_{G_{r−1}}(St_{r−1}, T_j)).
- **Weight count.** Comparing highest weights, j = p^{r−1} − 1 + p^{r−1}m with m the highest weight of N. Then j ≤ p^r − 2 forces 1 ≤ m ≤ p − 2.
- **N is simple.** All weights of N lie in [−m, m], so N is semisimple: by the linkage principle for SL2, L(a) and L(b) with 0 ≤ a ≠ b ≤ p − 2 are not linked, and Ext^1(L(a), L(a)) = 0. N is also indecomposable, because T_j is. So N ≅ L(m).
- **Conclusion.** Hom_{SL2}(St_{r−1}, St_{r−1} ⊗ L(m)^{[r−1]}) = (L(m)^{[r−1]})^{SL2} = 0. □

This uses standard facts from Jantzen, *Representations of Algebraic Groups*, Part II: the Steinberg modules (Ch. 10), linkage (Ch. 6) and tilting modules (Ch. E). **[UNSURE]** I am confident of the facts but have not checked the exact numbered statements. For r = 1 the argument degenerates correctly (G_0 trivial, St_0 = k, T_j = L(j)).

**A.6 ((A3) ⇔ (A4)).** Combine A.4 with Lemma A.5 for K = k.

**A.7 ((A5) ⇒ (A6), rigorous).** Let M be an arbitrary E-module that is the directed union of finite-dimensional submodules M_α. Suppose St_λ ⊗ M is projective, hence free.
- St_λ ⊗ M_α lies in a finitely generated free summand F of St_λ ⊗ M.
- F lies in some St_λ ⊗ M_β. So St_λ ⊗ (M_α ↪ M_β) factors through F.
- Θ_λ(kE) = 0 by Lemma 4.6, since St ⊗ kE is projective. Hence Θ_λ(St_λ ⊗ (M_α → M_β)) = 0.
- By A.5(a), Θ_λ(M_α → M_β) = 0. So colim Θ_λ(M_α) = 0, i.e. IndΘ_λ(M) = 0.

**A.8 ((A6) ⇒ (A5), modulo Lenzing).** Let M = ∪ M_α as in A.7.
- By Thm 3.21, St_λ ⊗ M_α ∈ add(T) with T := ⊕_{0≤a<p^r} St_λ ⊗ L(a).
- Lenzing's theorem: for a finite-dimensional module T over a finite-dimensional algebra, every direct limit of objects of add T lies in Add T (the relevant condition is that End(T) is perfect). **[UNSURE: reference only]** I recall it as H. Lenzing, *Homological transfer from finitely presented to infinite modules* (LNM 1006, 1983); I have not checked the numbering.
- Hence St_λ ⊗ M ≅ ⊕_i Y_i with each Y_i an indecomposable summand of T.
- If St_λ ⊗ M is not projective, some Y_i is non-projective. Then supp(Y_i) ⊂ supp(St_λ) ∩ supp(L(a)) ⊂ {λ}, by 2610.04096 eq. (2.1) and CF25 Cor 4.2.7. Being non-empty, supp(Y_i) contains λ.
- So Θ_λ(Y_i) ≠ 0 by Lemma 4.6.
- IndΘ_λ commutes with direct sums, so IndΘ_λ(St_λ ⊗ M) ≠ 0. Since IndΘ_λ(St_λ ⊗ M) ≅ Θ_λ(St_λ) ⊗ IndΘ_λ(M), we get IndΘ_λ(M) ≠ 0. □

**Corollary A′ (r = 1).** Here P^0_f is a point, St_0 = 1 and Φ = Fr (2610.04096 after Prop 4.5; CF26 Example 5.2.2). Theorem A gives the following.
- C is Frobenius exact ⇔ for every finite 1 ⊂ Z ⊂ I, the invariant vector ω_0(u_Z)^{⊗p} spans a direct summand of the kC_p-module ω_0(Z^{⊗p}).
- Equivalently, Res_{C_p} M_p is not projective.
- In this case A.8 needs no Lenzing: k[t]/t^p-modules are direct sums of cyclic modules (Prüfer–Baer).
- This is consistent with CEO23 Prop 3.4(4): Fr_+(u) ≠ 0 for all non-zero u : 1 → X.

---

## 4. Theorem B (∩ ker Φ_λ = 0 forces one faithful Φ_λ; k uncountable)

**Theorem B.** Let C be finitely generated, r ≥ 1, and k uncountable. The following are equivalent:

- (B1) C is Φ_λ-exact for some λ ∈ P^{r−1}_f(k).
- (B2) ∩_{λ ∈ P^{r−1}_f(k)} ker Φ_λ = 0, i.e. the family {Φ_λ} is jointly faithful.
- (B3) For every finite 1 ⊂ Z ⊂ I there is λ ∈ P^{r−1}_f(k) with St_λ ⊗ g_Z a split mono.

The set of good λ is a countable decreasing intersection of constructible sets.

### Proof

**B.1 (countable exhaustion).** I = ∪_m Z_m for a chain Z_1 ⊂ Z_2 ⊂ … of finite subobjects containing 1.
- C = Comod_fin(A), with A the coalgebra of ω_0.
- C is generated by one object X. So every object is a subquotient of a finite sum of the (X ⊕ X^*)^{⊗j}.
- Hence A is the union of the countably many finite-dimensional coefficient coalgebras of these objects, and dim A is countable.
- I is a direct summand of A as a comodule: ω_0(L) = k for every simple L, so A ≅ ⊕_L I(L). So I has countable dimension too.
- A subcomodule generated by a finite set is finite-dimensional. Any finite Z ⊂ I lies in some Z_m.

**B.2 (constructibility).** Let U ⊂ A^r be the open set where the Moore determinant is non-zero (2610.04096 Lemma 2.1, (3)). Set S_m := {λ ∈ U : St_λ ⊗ g_{Z_m} is a split mono}.
- St_λ is a fixed vector space V = St_{r−1}. The generator e_i acts by the matrix of (1 0; λ_i 1), which is polynomial in λ_i.
- "Split mono" means solvability of a linear system in s ∈ Hom_k(V ⊗ N, V):
  - s∘(ρ_λ(e_i) ⊗ σ_N(e_i)) = ρ_λ(e_i)∘s for all i;
  - s∘(id_V ⊗ g) = id_V.
- The coefficients are polynomial in λ. Solvability is a rank condition, so S_m is a finite Boolean combination of determinantal loci, hence constructible. The same polynomial data define S_m(K) for any field K ⊇ k.

**B.3 (monotone chain).**
- S_1 ⊇ S_2 ⊇ …, because u_{Z_{m+1}} = j∘u_{Z_m}.
- By Theorem A (A3) ⇔ (A4) applied to the cofinal chain, Φ_λ is exact ⇔ λ ∈ ∩_m S_m.

**B.4.** (B2) ⇔ (B3) ⇔ every S_m is non-empty. Indeed, S_m = ∅ means Φ_λ(u_{Z_m}) = 0 for all λ, using A.1.

**B.5 Lemma.** Let k be uncountable and algebraically closed, and let S_1 ⊇ S_2 ⊇ … be non-empty constructible subsets of A^r(k). Then ∩_m S_m ≠ ∅.

*Proof.*
- The closures of the S_m form a decreasing chain of closed sets. By noetherianity it stabilises at some Y ≠ ∅ for m ≥ m_0.
- Let Y_1 be an irreducible component of Y. For m ≥ m_0, S_m is dense in Y, and Y = ∪_j closure(S_m ∩ Y_j). Irreducibility then forces S_m ∩ Y_1 to be dense in Y_1.
- A dense constructible subset of an irreducible variety contains a dense open U_m. Then ∩_m S_m ⊇ Y_1 ∖ ∪_m (Y_1 ∖ U_m).
- This set is non-empty: an irreducible variety over an uncountable algebraically closed field is not a countable union of proper closed subsets. If dim Y_1 = 0, every U_m equals the point Y_1. □

**B.6.** (B1) ⇒ (B2) is trivial. (B2) ⇒ (B1) follows from B.4, B.5 and B.3. □

**Remarks on Theorem B.**
- Finiteness of simples is not used, except to define ω_0. Any exact faithful ω with ω(1) = k would do.
- The theorem converts "∩ J_λ = 0" into "one J_λ = 0", which is the brief's suggested angle. However, I could not prove (B2) itself. It is not easier than (b) below.
- **Countable k.** The argument still gives: (B2) ⇒ every S_m(k) ≠ ∅ ⇒ every S_m(K) ≠ ∅ for an uncountable algebraically closed K ⊇ k ⇒ ∩_m S_m(K) ≠ ∅.
  - Granting (BB4) below, this means C_K is Φ_μ-exact for some μ ∈ P^{r−1}_f(K).
  - Getting back to a k-point is the gap (F2) in §6.
  - If the chain S_m stabilises, there is no gap. This is the case for finite C, where I = Q is finite.

---

## 5. Theorem C (conditional reduction of T1 to a single non-projectivity statement)

**Standard facts used, all flagged [UNSURE].**

- **(BB1)** Chouinard's theorem for arbitrary modules: a kG-module (G a finite group) is projective iff its restrictions to all elementary abelian p-subgroups are projective. The introduction of Benson–Iyengar–Krause–Pevtsova (arXiv:1510.06773, downloaded) states it for arbitrary G-modules. I have not read Chouinard's original paper.
- **(BB2)** Detection for infinite-dimensional kE-modules: if M|_F is projective for every proper F < E, and St_μ ⊗ (K ⊗ M) is projective over KE for every algebraically closed K ⊇ k and every μ ∈ P^{r−1}_f(K), then M is projective.
  - Basis: the Benson–Carlson–Rickard extension of Dade's lemma to infinite-dimensional modules, which needs field extensions. Its general form is BIKP Theorem 5.3, "Any G-module M with π-supp_G(M) = ∅ is projective", with π-supp defined in their Def. 1.8 through α_p^*(K ⊗_k M). I verified this wording in the downloaded text.
  - Further ingredients:
    - the tensor-product property of π-supports for arbitrary modules (Friedlander–Pevtsova), applied to St_μ ⊗ M_K;
    - supp St_μ = {μ} over K (CF25 Cor 4.2.7);
    - π-points lying in an F_p-rational hyperplane factor through proper subgroups (cf. [Ben17, Lemma 1.9.8] as used in 2610.04096 Lemma 2.4).
  - I believe each ingredient but have verified only the BIKP statement.
- **(BB3)** Lenzing's theorem, as in A.8.
- **(BB4)** Scalar extension. For an algebraically closed K ⊇ k:
  - C_K := Comod_fin(K ⊗ A) is a tensor category over K;
  - its simples are the base changes of those of C;
  - K ⊗ I is injective in Ind C_K and contains 1;
  - the constructions of `refs/` (Θ_μ, Φ_μ, Thm 3.21, Lemma 4.6, CF26 Thm 5.3.5) hold over K.

  This is standard for perfect k (CF26 §3.3.1, citing [CEOP §6] for rigidity over perfect fields), but I have not verified it.

**Theorem C.** Let C be as in T1 and assume (BB1)–(BB4). Consider the statement

> **(b)** there is n ≥ 2 such that M_n = ω_0(I^{⊗n}) is not a projective kS_n-module.

Then:
1. T1 ⇒ (b), over any k. This direction uses only A.7 and is rigorous.
2. (b) ⇒ there are r, an uncountable algebraically closed K ⊇ k and μ ∈ P^{r−1}_f(K) such that C_K is Φ_μ-exact.
3. If k is uncountable, (b) ⇒ T1. Hence T1 ⇔ (b).

### Proof

**C.1 (T1 ⇒ (b)).** If Φ_λ is exact, (A6) says St_λ ⊗ Res_E M_{p^r} is not projective. So Res_E M_{p^r} is not projective, and M_{p^r} is not projective over S_{p^r}.

**C.2 (Young decomposition).** For X, Y ∈ Ind C, naturally in both variables,

  ω_0(X ⊗ Y) ≅ ⊕_{L,L'} m_{L,L'} · ω_L(X) ⊗ ω_{L'}(Y), with finite multiplicities m_{L,L'}.

- (X, Y) ↦ ω_0(X ⊗ Y) is exact in each variable. So it is an exact functor on C ⊠ C (CF26 Lemma 3.2.9).
- An exact functor to Vec on a finite-length category with finite-dimensional Homs has the form Hom(−, J)^* for an injective ind-object J.
- In Ind(C ⊠ C) = Comod(A ⊗ A), the injectives are sums of the I(L) ⊠ I(L'). These are the injective hulls of L ⊠ L', since k is algebraically closed.
- Hence, for a + b = n, Res^{S_n}_{S_a×S_b} M_n ≅ ⊕ m_{L,L'} ω_L(I^{⊗a}) ⊠ ω_{L'}(I^{⊗b}).

This is the analogue of [Cou26b, Lemma 3.2.4] as used in 2610.04096 Lemma 4.8.

**C.3 (reduction to E_r).** Let n_0 be minimal such that some ω_L(I^{⊗n_0}) is non-projective. Since M_{n_0} = ⊕_L ω_L(I^{⊗n_0}), this is the minimal n for (b). Also n_0 ≥ 2, since S_1 is trivial.
- By C.2 and minimality, the restriction of M_{n_0} to every proper Young subgroup is projective: an exterior tensor product of projectives is projective.
- By (BB1), some elementary abelian p-subgroup has non-projective restriction. It cannot lie in a conjugate of a proper Young subgroup, so it is transitive.
- By 2610.04096 Lemma 2.3, n_0 = p^r and this subgroup is conjugate to E_r. The proper subgroups of E_r are intransitive.
- So M := Res_{E_r} M_{p^r} is non-projective, but projective over every proper subgroup. This is exactly the conclusion of Lemma 4.8, but for an infinite-dimensional module.

**C.4 (a generic good parameter).**
- By (BB2) there are K ⊇ k, which can be taken uncountable and algebraically closed, and μ ∈ P^{r−1}_f(K) with St_μ ⊗ M_K not projective.
- By Theorem A over K (via (BB3), (BB4)), (A6) ⇒ (A1) holds for C_K, with I_K = K ⊗ I, the base-changed ω_0, and M_K = K ⊗ M.
- So C_K is Φ_μ-exact. Then μ ∈ S_m(K) for every m (B.2, B.3), using the chain K ⊗ Z_m, which is cofinal in K ⊗ I. This proves item 2.

**C.5 (descent to k-points).**
- Each S_m is constructible and defined over the algebraically closed field k, and S_m(K) ≠ ∅. By the Nullstellensatz, S_m(k) ≠ ∅.
- If k is uncountable, Lemma B.5 gives λ ∈ ∩_m S_m(k), i.e. C is Φ_λ-exact. This proves item 3. □

**What C.5 achieves.**
- In the finite case, supp Hom(P, Q^{⊗p^r}) is a closed subvariety, and Lemma 2.4 yields a k-point of P_f in it.
- For the infinite-dimensional M of C.3, the BCR/π-support may consist of non-closed points only. Then St_λ ⊗ M is projective for every closed λ, and one cannot pick λ ∈ supp M ∩ P_f(k) directly.
- Theorem B bypasses supports of M altogether: it works with the finite-level sets S_m. That is why uncountability of k enters.

---

## 6. What is proved, and what would finish the job

### 6.1 Precise statements

**Proved.**
- Theorem A, (A1)–(A5) and (A5) ⇒ (A6). This is rigorous from `refs/` plus Lemma S, which uses only standard SL2/Frobenius-kernel facts.
- Theorem B, rigorous.
- (A6) ⇒ (A5) and Theorem C, conditional on (BB1)–(BB4).

**Statements that would finish T1.**
- **(F1, main gap).** For C as in T1, there is n with ω_0(I(1)^{⊗n}) non-projective over kS_n.
  - Without loss of generality C is not Frobenius exact. Otherwise T1 holds for every r and λ, by the Verp-Theorem (CF26 Thm 2.3.4) and CF26 Remark 4.2.2(3). By Corollary A′, M_p is then projective, so (F1) concerns n > p.
  - By Theorem C, (F1) implies T1 over uncountable k. By C.1, (F1) is also necessary.
  - Equivalent form (by C.3): for some r, Res_{E_r} ω_0(I^{⊗p^r}) is not projective.
- **(F2, countable k only).** If C_K is Φ_μ-exact for some μ ∈ P^{r−1}_f(K), K ⊇ k, then C is Φ_λ-exact for some λ ∈ P^{r−1}_f(k).
  - It suffices that the chain S_1 ⊇ S_2 ⊇ … of B.2 stabilises for that r.
  - The BEO conjecture predicts good λ defined over F_{p^r} (2610.04096 Remark 4.10, stated there without proof). Nothing I proved gives this.
- **(F1′, finishes everything over any k).** There exist r and λ ∈ P^{r−1}_f(k) with St_λ ⊗ ω_0(I^{⊗p^r}) non-projective over kE_r. By Theorem A this is equivalent to T1, using Lenzing only for the "⇐" direction.

### 6.2 Exactly where the finite-case argument breaks

The proof of 2610.04096 Lemma 4.8 runs as follows.
- If all M_n are projective, the invariant vector forces the projective cover P_0(n) of the trivial module to be a summand of M_n.
- [CEO23, Prop A.1] makes kS_n act faithfully on P_0(n') for some n' ≥ n. Hence kS_n ↪ End_C(Q^{⊗n}).
- This contradicts sd(Q) < ∞ (CEO23 Cor 4.11; moderate growth).

With I in place of Q:
- **The first two steps survive.**
  - An infinite-dimensional projective kS_{n'}-module is injective (kS_{n'} is quasi-Frobenius). So the invariant vector g_I(1) still generates a summand P_0(n') ⊂ M_{n'}.
  - P_0(n') is finite-dimensional, so it lies in ω_0(Z^{⊗n'}) for a finite Z = Z(n) ⊂ I.
  - Hence, if (F1) fails, then for every n there is a finite Z(n) ⊂ I with kS_n ↪ End_C(Z(n)^{⊗n}).
- **The contradiction is lost, because Z(n) depends on n.**
  - With finitely many simples, dim End_C(Y) ≤ dim Hom(1, Y ⊗ Y^*) ≤ length(Y ⊗ Y^*) ≤ FPdim(Y)^2, since simples have FPdim ≥ 1.
  - So one only gets FPdim Z(n) ≥ (n!)^{1/(2n)} ≈ (n/e)^{1/2}, which is not a contradiction.
  - A contradiction would follow from FPdim Z(n) = o(√n) along a subsequence. That would require controlling how deep inside I the injective hull of the trivial S_{n'}-module sits. I see no way to do this.
- **I alone cannot give the contradiction.** In Rep G_a, kS_n acts faithfully on ω_0(I^{⊗n}) = k[x_1,…,x_n] for every n (§7.1), yet (b) holds there for a different reason.

### 6.3 Remarks on the suggested angles

- **Ind-injective hull.** This works, and gives Theorem A. It is the exact substitute for CF26 Lemma 2.2.2 and Prop 5.2.4.
- **∩ J_λ = 0.** Theorem B, for uncountable k. Proving ∩ J_λ = 0 itself remains open.
- **Tensor functor to a finite tensor category.** If F : C → D is a tensor functor with D finite, then D is Φ_λ-exact for some (r, λ) by 2610.04096 Cor 4.9, and so is C by CF26 Lemma 4.1.3(1). Existence of such an F is 2610.04096 Prop 4.16(2), which is open.
- **Difficulty.** T1 is as hard as the BEO conjecture for these categories.
  - T1 ⇒ BEO for finitely generated C with finitely many simples (p > 2), via Remark 4.4 and the product functor Ver_p ⊠ Ver_{p^r} → Ver_{p^n} (as in the proof of Thm 4.7).
  - Conversely, BEO ⇒ T1, via Cor 4.9 for the finite Ver_{p^n} and CF26 Lemma 4.1.3(1).
- **Unipotent case.** If 1 is the only simple, then ω_0 = Hom(−, I)^* and I ≅ A. I found no simplification of (F1) in this case.

---

## 7. Sanity checks

### 7.1 Rep G_a (p > 2)

Known answer: Rep G_a is tannakian, hence Frobenius exact. It has moderate growth, so it is Φ_λ-exact for every r and λ (CF26 Thm 2.3.4 and Remark 4.2.2(3)).

**The objects involved.**
- The category is finitely generated: G_a ⊂ GL_2 is closed, so the 2-dimensional representation generates.
- It has one simple object and no non-zero projectives.
- I = O(G_a) = k[x], the regular comodule; this is the injective hull of k, since G_a is unipotent.
- Ext^1(k, k) is infinite-dimensional (the x^{p^i} are primitive). So the second socle layer of I is already infinite, and C is far from finite.
- ω_0 is the forgetful functor, and M_n = k[x_1,…,x_n] with S_n permuting the variables.
- As cofinal chain take Z_d = polynomials of degree < d, a subcomodule. Then u : 1 ↦ 1.

**(A4).**
- N_{Z_d} is the permutation module on monomials with all exponents < d.
- The constant monomial 1 is a one-point orbit, so k·1 is a direct summand. Hence g_{Z_d} is a split mono, and so is St_λ ⊗ g_{Z_d}.
- So the criterion holds for every r and λ, matching the known answer.

**(A5) and (A6).**
- M_n = ⊕_{S_n-orbits of monomials} Ind^{S_n}_{Stab(a)} k.
- Stab(a) is a proper Young subgroup unless the exponent vector a is constant. Θ_λ∘Res kills these summands (the Mackey argument in the proof of CF26 Thm 5.2.1).
- The summands for constant exponent vectors are trivial, so St_λ ⊗ Res_E M_n ⊇ St_λ is non-projective, and IndΘ_λ(Res M_n) ≠ 0.

**Theorems B and C.**
- S_m = U for every m, so there are no closed-point issues.
- (b) holds for every n ≥ 2, consistent with Theorem C.

**The obstruction is visible.**
- kS_n acts faithfully on I^{⊗n} = k[x_1,…,x_n] for all n. So the moderate-growth contradiction of Lemma 4.8 cannot be run with I in place of Q.
- Separately, the restriction Rep G_a → Rep α_p to the Frobenius kernel is a tensor functor to a finite tensor category. Through §6.3, it confirms T1 here.

### 7.2 Rep G for a finite group scheme G

Here C is finite, and the answer is 2610.04096 Cor 4.9.

**Theorem A collapses to Coulembier–Flake's detection criterion.**
- I = Q is finite and projective, so the chain Z_m stabilises at Q.
- ω_0 is exact on a finite category, so ω_0 ≅ Hom(P′, −) for a projective P′.
- (A5) reads Θ_λ(Hom(P′, Q^{⊗p^r})) ≠ 0. This is CF26 Prop 5.2.4(2), with (P, Q) there equal to (Q, P′) here.
- (A6) ⇔ (A5) is Lemma 4.6 itself; the modules are finite-dimensional, so Lenzing is not needed.

**Theorems B and C need no extra input.**
- Theorem B is unnecessary: the good set is the single constructible set S_{m_0}, for any k.
- (b) is 2610.04096 Lemma 4.8, where moderate growth is applied to Q ∈ C. C.3 is literally the argument of Lemma 4.8.
- The support of the finite-dimensional M is closed, so Lemma 2.4 gives λ ∈ P_f(k) directly, and (BB1)–(BB4) are not needed.
- So for finite C the route above is exactly the Coulembier–Flake proof.

**Small examples.**
- G = α_p or C_p: C is tannakian, so r = 1 works. Corollary A′ is consistent with CEO23 Prop 3.4(4).
- Ver_{p^2}: finite and not Frobenius exact. It has no tensor functor to Ver_p, so the Verp-Theorem shows Frobenius exactness fails. Theorem A with r = 1 then says M_p is projective over C_p, and r ≥ 2 is needed, as Cor 4.9 provides.

### 7.3 A mixed check (no new information)

Take C = Ver_{p^2} ⊠ Rep G_a. It is finitely generated, has finitely many simples, is not finite, and is not Frobenius exact (it contains Ver_{p^2}).
- C ⊠ (restriction to α_p) : C → Ver_{p^2} ⊠ Rep α_p is a tensor functor to a finite tensor category (CF26 eq. (3.2)).
- So T1 holds for C by §6.3. By Theorem A, (b) then holds for C at n = p^r for that r.
- This is consistent with Theorem C, but it is not an independent test of (F1).

---

## 8. Citations and materials

**From `refs/`.**
- **2610.04096:** Lemma 2.1, Lemma 2.3, Lemma 2.4 and eq. (2.1); Remark 2.5; Lemma 3.19; Thm 3.18 (proof); Thm 3.21; Remark 4.4; Prop 4.5; Lemma 4.6; Lemma 4.8; Cor 4.9; Remark 4.10; Prop 4.16. Also CF25 Cor 4.2.7 and CF26 Thm 5.3.5, as quoted there.
- **2405.19506 (CF26):** Thm 2.2.1, Lemma 2.2.2, §2.3.1–2.3.2 (ideals I_n, eq. (2.1), Tilt^{[n]}), Thm 2.3.4, §3.2.2, Lemma 3.2.9, eq. (3.2), §3.3.1, Lemma 4.1.3(1), Remark 4.2.2(3), Thm 5.2.1 (and its proof), Example 5.2.2, Prop 5.2.3 (proof), Prop 5.2.4.
- **2107.02372 (CEO23):** §2.5, Prop 3.4, Prop 4.7(3), Cor 4.11, Prop A.1 (as used in 2610.04096 Lemma 4.8).
- **2306.09745 (CEO24):** used only in context (Thm 5.2.1, through 2610.04096 Prop 4.16). Nothing in my argument depends on it.

**Outside `refs/` (all flagged above).**
- Jantzen, *Representations of Algebraic Groups* (Lemma S).
- Lenzing 1983 (A.8, BB3).
- Chouinard's theorem for arbitrary modules (BB1).
- Benson–Carlson–Rickard, Friedlander–Pevtsova, and Benson–Iyengar–Krause–Pevtsova, arXiv:1510.06773, Thm 5.3 and Def. 1.8 (BB2).
- Scalar extension of tensor categories (BB4).
- Standard facts: the Prüfer–Baer theorem, the Nullstellensatz/Chevalley constructibility, and the fact that varieties over uncountable fields are not countable unions of proper closed subsets.

**Downloads.** BIKP (arXiv:1510.06773), in `downloads/bikp/ (not committed)` (abs.html, paper.pdf). I used it only to confirm the wording of their Theorem 5.3, their Definition 1.8, and their introduction's statements about Chouinard and BCR.
