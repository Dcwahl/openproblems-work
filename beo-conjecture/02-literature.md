# 2. Literature map

"Read" records how much of each paper we have read; it does not mean we checked the proofs. Every arXiv link was opened on 2026-12-01.

## Directly on the conjecture

| Paper | What it proves or provides | Assumes | Read |
|---|---|---|---|
| Benson–Etingof–Ostrik, Duke 2023, [2003.10499](https://arxiv.org/abs/2003.10499) | Constructs Ver_{p^n} and their properties; states **Conjecture 1.4** | — | intro, conjecture |
| Coulembier–Etingof–Ostrik, Ann. Math. 2023, [2107.02372](https://arxiv.org/abs/2107.02372) | Fibres over Ver_p ⇔ moderate growth + Frobenius exact; semisimple case; Tannakian criterion (Thm 1.2) | moderate growth | abstract, intro |
| Coulembier–Etingof–Ostrik, Adv. Math. 2024, [2306.09745](https://arxiv.org/abs/2306.09745) ("CEO24") | Incompressible categories. Thm 5.2.1: every moderate-growth category has a surjective functor to an incompressible one. Thm 7.2.2: characterizations of MN. Thm 7.2.3: MN ⇒ functors out are full; finite MN ⇒ incompressible. Thm 7.3.1: MN + GR ⇒ subterminal. Thm 9.2.1: Ver_{2^∞} is MN. Conj 8.1.7; Questions 3.2.2, 6.1.4, 7.1.4 | — | statements of main results |
| Coulembier–Flake, Selecta 2026, [2405.19506](https://arxiv.org/abs/2405.19506) ("CF26") | O-functors, V-functors, candidate higher Frobenius functors; finiteness classes (S), (P), (SP); Thm 2.2.1 (LSM functor exact ⇔ faithful); Lemma 2.2.2; Prop 5.2.4 (exactness detected on projectives) | — | §1, §2.1–2.2, §4.2, Prop 5.2.4 |
| Coulembier–Flake, [2507.02722](https://arxiv.org/abs/2507.02722) | Evidence for the Steinberg tensor-ideal conjecture; calls BEO "arguably the main open conjecture in the area" | — | abstract, intro |
| Coulembier–Flake, [2610.04096](https://arxiv.org/abs/2610.04096) v3 | **Finite case** (Thm 4.7). Thm A: S ⊗ X decomposes via iterated cohomology, so their Steinberg conjecture holds. Prop 4.16: reduction to "incompressible finitely generated ⇒ finite" | finite | §1, §2.2, §4 in full; §3 not read |
| OpenAI, "Fiber functors for finite symmetric tensor categories in positive characteristic", [openai/math family 208](https://github.com/openai/math/blob/main/preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/paper.pdf) (dated 24 Sep 2026, released 6 Oct 2026; no Lean formalization listed) | **Independent proof of the finite case**, all p. Different proof of the Steinberg/restricted-tilting conjecture (Thm 3.1), via equivariant vector bundles on the punctured plane. §5–6 select an exact Φ using Hom(P, P^{⊗p^r}) for a projective generator P, with internal norm maps; §7 descends by FPdim over finitely many simples, adapting Etingof–Ostrik §10. States: "both the projective generator and the finite set of simple classes are essential." | finite | §1, §4.2–4.3, start of §5, §7 setup |
| Sherman, [2611.24471](https://arxiv.org/abs/2611.24471) | Semi-exact functors; a support theory from semi-exact functors to Ver_{p^∞}; per CF it gives an independent, shorter proof of the Steinberg conjecture | — | abstract |
| Coulembier–Flake–Newton–Ostrik, [2611.14810](https://arxiv.org/abs/2611.14810) | **Ver_{p^r} is MN** for all p and r ≤ ∞. Prop 4.2: subterminal. Prop 4.3: finite incompressible ⇔ finite MN. **Prop 4.4: BEO reduces to finitely generated categories** | — | §1, §4 |

## Background cited but not yet read

- Deligne, "Catégories tannakiennes" (1990) and "Catégories tensorielles" (2002): the characteristic-0 theorem.
- Ostrik, Selecta 2020: symmetric fusion categories fibre over Ver_p.
- Etingof–Ostrik, Crelle 2021: the Frobenius functor; finite Frobenius-exact categories fibre over Ver_p; the subcategory C_ex.
- Benson–Etingof, Adv. Math. 2019: characteristic-2 categories.
- Coulembier, Compositio 2021: monoidal abelian envelopes.
- Coulembier, "Commutative algebra in tensor categories", Transform. Groups 2026, [2306.09727](https://arxiv.org/abs/2306.09727): where MN is defined.
- Coulembier, "Inductive systems of the symmetric group, polynomial functors and tensor categories", Ann. ENS 2026: Lemma 3.2.4 is used in Lemma 4.8.
- Coulembier, [2605.19167](https://arxiv.org/abs/2605.19167): geometrically reductive categories.
- Coulembier, [2311.02264](https://arxiv.org/abs/2311.02264): algebraic geometry in tensor categories.
- Coulembier–Sherman, [2505.04848](https://arxiv.org/abs/2505.04848): homogeneous spaces in tensor categories.
- Coulembier–Stroiński–Zorman, [2501.06629](https://arxiv.org/abs/2501.06629): simple algebras; Thm 7.1 gives uniqueness in the finite case.
- Coulembier–Etingof–Ostrik, [2511.08859](https://arxiv.org/abs/2511.08859): tensor ideals of abelian type.
- Newton, [2601.11084](https://arxiv.org/abs/2601.11084): higher Verlinde categories of reductive groups.
- Coulembier–Sherman, [2608.13137](https://arxiv.org/abs/2608.13137) (Aug 2026): semisimple, artinian simple and absolutely flat commutative algebras in Ind C coincide in moderate-growth categories, unconditionally in some and in all "if we accept the main conjectures". Relevant to the general case (§4 of `04-subcases.md`). Its appendix gives a tensor category with finite-dimensional Homs but objects of infinite length.
- Benson–Etingof, [2008.13149](https://arxiv.org/abs/2008.13149): cohomology in symmetric tensor categories in characteristic p. Possibly relevant to the Ext/cohomology side of T1.

### Read for T1 (2026-12-02)

- Etingof–Gelaki, [1901.00528](https://arxiv.org/abs/1901.00528), with an appendix by Coulembier–Etingof. Thm 7.1: for p > 2, a symmetric tensor category with the Chevalley property whose semisimple part is integral fusion is super-Tannakian, and Tannakian if unipotent. Prop 7.2: for char ≠ 2 the maximal Tannakian and super-Tannakian subcategories are Serre. This makes the "even-pointed / unipotent" case of T1 known.
- Etingof–Ostrik, [1912.12947](https://arxiv.org/abs/1912.12947) §9: the Serre closure of a Frobenius-exact subcategory is Frobenius exact (p > 2); Cor 9.5: C_ex is Serre.

## Notes on how this field is moving

- Both November 2026 preprints credit AI:
  - 2610.04096: the main proof ideas came from GPT-6 Astra; the key formula came from numerical experiments with Claude 4.6–5 Opus.
  - 2611.14810: first versions of the proofs came from GPT-6 Astra.
- 2610.04096 also says that four days after its first version, "a commercial AI company released a proof written by AI" of the same two results. This is OpenAI's openai/math release of 6 Oct 2026 (family 208, listed above); 2610.04096 v1 was submitted 2 Oct 2026.
- Progress is arriving monthly. Before any new attempt, re-run the arXiv searches in `README.md`.
