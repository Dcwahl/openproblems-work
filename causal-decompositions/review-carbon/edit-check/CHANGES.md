# CHANGES: editorial pass on lifting.md, crown.md and README.md

Word counts (`wc -w`), before → after: lifting.md 3871 → 4484 (+613), crown.md 3637 → 4220 (+583), README.md
1267 → 1288 (+21). The two math files grew by 1196 words in total, about 200 over the target of about 1,000. The two
abstracts and introductions add about 1,270 words. Tightening the bodies recovered little, because they are mostly
statements, proofs and tables, which were left alone.

Every number, label, heading number and table row of the originals is still present. A script compared multisets of
numbers and headings and the table lines. The only numbers that disappear are "8" in "The crown is case #8" (still in
table row #8) and "6" in README's "§§6–7" (now "§7").

## 1. Structure

**lifting.md (Part I)**
* Removed the header line. "Not checked by a person" moved to Scope; the scripts sentence moved to §0.
* Added an **Abstract** and an unnumbered **Introduction**, with paragraphs Background, Results (Corollary B first,
  then Lemma 3 and Theorem A as the means, then §§3–4), Relation to earlier work, Open and Scope.
* Scope collects the hedges: AI-written, refereed by Gemini 4 Carbon, not checked by a person; general gates, not
  the routed/extended form; numerics on one test unitary each, floating point, not certified.
* §0:
  * New bullet "Spacetime situations (Defs. 4.7–4.11)": M, G_M, IC_M and Real_M were used but not defined.
  * "Our decompositions are into general gates." became "**Gates.**"; its routed comparison moved to Scope.
  * "Notation." is now bold. *Tensor subfactor* is given as a definition, and the notation "b ← S" is defined here
    because §2 uses it before §4.
* §2: "zigzag" attached to G_z at its definition, "→" defined, "parental set" glossed.
* §3:
  * "Irreducible" defined as scripts/enum44.py implements it.
  * The table preface says that the figures show G♯.
  * The "Remarks." block was removed. The first bullet (Cor. 4.25 omissions, novelty of the zigzag) moved to the
    Introduction; the second ("The crown is case #8 …") repeated table row #8.
* §4:
  * Opening sentences merged; "other" output became "further" output (Lemma 3's word).
  * Figs. 38 and 39 restated with input names (b1 ← {a3, a4}, …); Fig. 38 step 3 written in words.
  * The Status paragraph is merged. Its "not certified" sentence moved to Scope.
  * The "Literature status" block was removed: routed vs general gates went to Scope; thesis §3.4 and the arXiv search
    went to the Introduction.
* §1 (Lemmas 1–4) and the statement and proof of Corollary B are unchanged apart from joining two sentences in Lemma
  3 (i) and rewrapping lines.

**crown.md (Part II)**
* The header line and the old opening were replaced by an **Abstract** and an unnumbered **Introduction**. The old
  opening comprised the crown definition, "What is proved here (§§1–5)" with four bullets, "What is only numerical
  (§§6–7)" and "We do not settle the crown case".
* The Introduction has paragraphs The problem, Results, Open and Scope.
  * The problem gives Fig. 34 in words.
  * Results turns the four old bullets into one each for §1, §§2–3, §4 and §§6–7, each naming its section and label.
  * Open keeps "We do not settle the crown case" with the arXiv-search basis from README.
  * Scope collects the hedges: AI-written, not checked; general gates, not routed; §§1–5 proved, ring necessity a
    sketch, §§6–7 numerical and not certified.
* There is no separate "Relation to earlier work" paragraph. The prior-work points (Cor. 4.23, Fig. 34 open, Thm. 4.32
  for Clifford unitaries, the arXiv search) sit in the Problem, Results and Open paragraphs.
* §2: the necessity paragraph has the heading "**Ring circuits as a sufficient condition.**" and an explicit
  "(sketch)" label.
* §4: Prop. 5's undefined "ring-local g" is replaced by "choice g of bond unitaries" (§3's term).
* §5: "**Cuts.**" heading added; the paragraph is split in two.
* §6:
  * Lead sentences merged.
  * "Every qubit instance in the table is 0-, 1- or 2-cut" moved before the bullets.
  * The monomial bullet now opens with the definition. The two conjecture narratives ("At one point we conjectured …";
    "as we had also conjectured") were moved out.
* §7:
  * "An earlier claim in our working notes …" moved out; "A different probe:" became the heading "**A special
    family.**".
  * New unnumbered subsection **"### Remarks: refuted working conjectures"** at the end of §7 records the three
    refuted conjectures, each with how it was refuted: monomial (numerical), triple commutators (proved), floors
    identical for d = 2…6 (too few restarts; false for pt0).
* The instance was called both `icosa_11` and `fg_icosa_11`. It is now `fg_icosa_11` everywhere (§§5, 7, 8), matching
  §4, the §7 table, data/ and README's Reproducing table.
* §§1, 3, 8 and the Appendix are otherwise unchanged.

**README.md (light edits)**
* "What we add", item 1:
  * Retitled and reordered to match the Part I Introduction: the result first, the 1+1 consequence second, the means
    (Lemma 3, zigzag, reductions) last.
  * The zigzag is given in words.
* Item 3: "A lemma" became "An arc lemma", as in crown.md §5.
* Item 5 points to crown.md §7 (Remarks).
* `icosa_11` became `fg_icosa_11`.
* The status line, plain-language section, Reproducing table and Prior work are unchanged.

**Not done**
* **Figs. 36 and 37** are not described in words. Neither the files nor the reference texts I had give their
  relations; the Lorenz–Barrett text extraction has no figure contents. They are called "the other two open
  relations". Figs. 38 and 39 are not spelled out in README, which stays plain-language; lifting.md §4 has them.
* **Length.** The overrun is about +200 words over the target; see the counts at the top.

## 2. Claim-wording table

Rows are in file order. "—" in the Old column means new text, and the Why column names its source in the original
files. Changes that only rewrap lines are not listed.

| File and section | Old text | New text | Why it means the same |
|---|---|---|---|
| lifting.md, header → Introduction (Scope) | Written by Claude (an AI model). Not checked by a person. | Written by Claude, an AI model, and refereed by another (Gemini 4 Carbon; review-carbon/NOTE.md); not checked by a person. | Same hedge. The referee fact is taken from README ("Refereed by Gemini 4 Carbon …"). |
| lifting.md, Abstract (new) | — | Van der Lugt's Conjecture 4.13 states that every quantum channel that is influence-consistent with a spacetime situation M is approximately realisable in M. | Paraphrases IC_M ⊆ closure(Real_M) (§0, Cor. 4.23 bullet). "Approximately" means "in the closure". |
| lifting.md, Abstract (new) | — | We prove it whenever M has at most three inputs and at most three outputs, unless G_M is, up to relabelling, the *crown*, in which each output b_j can be influenced by every input except a_j. If, in addition, the causal order of M is a lattice (for example in 1+1-dimensional Minkowski space, where the crown cannot occur), the realisation is exact. | Restates Corollary B. The crown {(a_i, b_j) : i ≠ j} is given in words. "If, in addition" keeps the lattice clause inside the "unless crown" scope, as in Corollary B (referee fix, NOTE.md). |
| lifting.md, Abstract (new) | — | The proof rests on a lifting lemma for shared inputs, which also gives decompositions into general gates for three of the six 4 × 4 relations that Lorenz and Barrett left open. | The three are Figs. 35 (Theorem A), 38 and 39 (§4), all via Lemma 3. "Six … left open" = Figs. 34–39 (original §0). "General gates" as in §0. |
| lifting.md, Introduction, Background (new) | — | By the thesis's Cor. 4.23 it holds for M if G♯_M, which adds to G_M an input e related to every output and an output f related to every input, implies approximate causal decompositions. | The §0 bullets on Cor. 4.23 and G♯, combined into one sentence. G♯'s f is also related to e; the definition in §0 is unchanged. |
| lifting.md, Introduction, Background (new) | — | Lorenz and Barrett's theorem for at most three inputs or outputs (thesis Thm. 3.18) therefore gives the conjecture when \|A\| ≤ 2 or \|B\| ≤ 2 (thesis Cor. 4.25). | This is the first sentence of the proof of Corollary B, which cites Cor. 4.25(a), (b). |
| lifting.md, Introduction, Background (new) | — | For \|A\| = \|B\| = 3, G♯_M is 4 × 4, and Lorenz and Barrett left six such relations open (their Figs. 34–39). | Taken from the proof of Corollary B and the original §0 ("left open for their Figs. 34–39"). |
| lifting.md, Introduction, Results (new) | — | Our main result is Corollary B (§3): if \|A\|, \|B\| ≤ 3 and G_M is not, up to relabelling, the crown {(a_i, b_j) : i ≠ j}, then IC_M ⊆ closure(Real_M), and IC_M ⊆ Real_M if in addition the causal order of M is a lattice. The crown does not occur in 1+1-dimensional Minkowski space, so there Conjecture 4.13 holds, exactly, whenever \|A\|, \|B\| ≤ 3. | Corollary B with the same hypotheses and conclusions; the statement in §3 is unchanged. "Main result" orders the results as the brief asked and makes no significance claim. |
| lifting.md, Introduction, Results (new) | — | The *lifting lemma* (Lemma 3, §1) re-encodes a shared input D so that two groups of outputs, which depend only on D and on disjoint sets of other inputs, see the encoding through separate registers; besides these and the unconstrained output, at most one output may depend on D. | An informal gloss on Lemma 3. The two groups are O_X and O_Y, and the registers are K1 and K3. O_0 does not depend on D, F is unconstrained, and there is at most one b\*. The formal statement is unchanged. |
| lifting.md, Introduction, Results (new) | — | *Theorem A* (§2) uses it to prove exact causal decompositions for G_z♯, the G♯ of the *zigzag* G_z (a1 can influence only b3, a2 only b2 and b3, a3 only b1 and b2); G_z♯ is Lorenz–Barrett's Fig. 35. | Theorem A ("implies causal decompositions, exactly") and the definition of G_z in §2 (a1 → b3; a2 → b2, b3; a3 → b1, b2), stated in words. |
| lifting.md, Introduction, Results (new) | — | Lorenz–Barrett's reduction moves and results, with an enumeration of 4 × 4 relations, then leave only the crown (§3), and further chains of lifts give decompositions for their Figs. 38 and 39 (§4). | Summarises the proof of Corollary B (moves, enum44.py, #1 and #3 solved by Lorenz–Barrett, #6 = Theorem A) and §4 ("Chaining lifts and peels gives decompositions for two further relations"). |
| lifting.md, §3 Remarks → Introduction, Relation to earlier work | The thesis's Cor. 4.25 does not list #1, #3 or the zigzag. For #1 and #3, Conjecture 4.13 already followed from Lorenz–Barrett's 4 × 4 results together with Cor. 4.23. | For cases #1 and #3 of §3 (Lorenz–Barrett's Figs. 28 and 25), Conjecture 4.13 already followed from Lorenz–Barrett's 4 × 4 results together with Cor. 4.23, although the thesis's Cor. 4.25 does not list them, nor the zigzag. | The same two facts, moved. The figure numbers come from the §3 table. |
| lifting.md, §3 Remarks + §4 Literature status → Introduction, Relation | The zigzag (Fig. 35) is new as far as we know. / We found no paper (arXiv search, 2026-12-02) that treats Figs. 35, 38 or 39 in either sense. | The zigzag (Fig. 35) is new as far as we know: an arXiv search on 2026-12-02 found no paper treating Figs. 35, 38 or 39 in either sense. | The novelty claim is unchanged and now sits next to its stated basis, the arXiv search of 2026-12-02. The search covers Figs. 35, 38 and 39, as before. |
| lifting.md, §4 Literature status → Introduction, Relation | The thesis (§3.4) says future work will show that some 4 × 4 unitaries have decompositions into general gates but no routed unitary ones. … The authors may well know these decompositions. | The thesis (§3.4) announces work showing that some 4 × 4 unitaries have decompositions into general gates but no routed unitary ones; it may overlap with this part, and the authors of these works may well know these decompositions. | "Says future work will show" became "announces work showing": still forthcoming work, still attributed to the thesis. "May overlap" comes from README ("it may overlap with Part I"). The original "The authors" was ambiguous; see QUERY 15. |
| lifting.md, Introduction, Open (new) | §4: Figs. 36 and 37 are not done. §3 table: #8, the crown, Fig. 34, open there. | The crown (Lorenz–Barrett's Fig. 34; Part II, crown.md) and Figs. 36 and 37 (§4) remain open. | "Remain open" means not done here and left open by Lorenz–Barrett. README's arXiv search (2026-12-02, Figs. 34–39) found no settlement. Part II does not settle the crown ("We do not settle the crown case"). |
| lifting.md, §0 → Introduction, Scope | It is weaker than the "extended" or "routed" unitary circuit diagrams whose existence Lorenz and Barrett left open for their Figs. 34–39. So we do **not** answer their question in its original (routed) form. / Lorenz–Barrett's question was about routed/extended unitary diagrams; ours is about general gates. | Our decompositions are into general gates (§0), a weaker notion than the routed/extended unitary circuit diagrams that Lorenz and Barrett asked for, so we do not answer their question in its original form. | Moved and merged; the claim is the same. The bold on "not" was dropped. |
| lifting.md, §4 Status → Introduction, Scope | The scripts are numerical (floating point), not certified. | The numerical checks (§§2, 4) use one test unitary each, run in floating point, and are not certified. | Same hedge. Its scope is now stated as both numerical sections; §2's check is also one floating-point run on one test unitary ("for one test unitary"). |
| lifting.md, header → §0 | Scripts are in scripts/; run them from that folder. | Scripts are in [`scripts/`](scripts/); run them from that folder. | Moved only. |
| lifting.md, §0, Systems and constraints | We only use this description. | We use only this description. | Word order. "Only" attaches to "this description", which is the evident intended reading. |
| lifting.md, §0, new bullet | — | **Spacetime situations** (Defs. 4.7–4.11). A spacetime situation M places each input a at a point p_a and each output b at a point q_b of a spacetime, and (a, b) ∈ G_M iff p_a ⪯ q_b in its causal order. IC_M is the class of channels with a unitary dilation U such that G_U ∩ (A × B) ⊆ G_M, and Real_M the class of channels of circuits implementable in M. Closures are in the diamond norm. | Corollary B and the Cor. 4.23 bullet used M, G_M, IC_M and Real_M without defining them. The text paraphrases the thesis's definitions (refs/thesis.txt) and adds no claim. Please check it against Defs. 4.7–4.11 (QUERY 18). |
| lifting.md, §0, gates paragraph | **Our decompositions are into general gates.** … That is the notion in Def. 3.15, Def. 4.21 and Conjectures 3.19 and 4.26. | **Gates.** … This is the notion of Def. 3.15, Def. 4.21 and Conjectures 3.19 and 4.26. | Heading shortened. The first three sentences are verbatim, and the claim about which notion is used is unchanged. The routed comparison moved to Scope (row above). |
| lifting.md, §0, Notation | "Tensor subfactor" means a sub-tensor-product of the given factors. | A *tensor subfactor* is a sub-tensor-product of the given factors. | Same definition. |
| lifting.md, §0, Notation (new sentence) | — | We write b ← S when output b can be influenced only by the inputs or wires in S. | The original used ← without defining it (§2: "B3 ← A1 K_L"; §4 headers). The definition matches every use, namely C_b ⊆ L(⊗S). |
| lifting.md, Lemma 3 (i) | … as U with D prepared as ψ. Recovering F from F̃ is a channel, so U itself is also reproduced. | … as U with D prepared as ψ; since F is recovered from F̃ by a channel, U itself is also reproduced. | The same inference, written as one sentence. |
| lifting.md, §2 | Let G_z on A = {a1, a2, a3}, B = {b1, b2, b3} be a1 → b3; a2 → b2, b3; a3 → b1, b2. | Let G_z … be the *zigzag* a1 → b3; a2 → b2, b3; a3 → b1, b2, where a → b means that a may influence b. | The name "zigzag" was used (§2 heading, §3 table) but never attached to G_z. The reading of → as "may influence", i.e. (a, b) ∈ G, is the one used throughout. |
| lifting.md, §2 | G_z♯ is Lorenz–Barrett's Fig. 35: parental sets {1,2,3,4}, {1,3,4}, {1,2,3}, {3,4} as we read the figure. | G_z♯ is Lorenz–Barrett's Fig. 35. As we read the figure, its outputs have parental sets (the sets of inputs that may influence them) {1,2,3,4}, {1,3,4}, {1,2,3} and {3,4}. | Same sets and the same hedge ("as we read the figure"); "parental set" is glossed. |
| lifting.md, §3 | The moves only use inclusions and exact identities | The moves use only inclusions and exact identities | Word order. |
| lifting.md, §3 | It finds 15 irreducible classes, matching Lorenz–Barrett's Figs. 25–39. | It finds 15 irreducible classes (no move applies, and no input or output is isolated), matching Lorenz–Barrett's Figs. 25–39. | Defines "irreducible" exactly as scripts/enum44.py implements it: R1–R4 do not apply and no row or column is empty. Number and match are unchanged. See QUERY 11. |
| lifting.md, §3 | With e = the input common to all non-full parental sets, and f = the full output, they are the G♯ of: | … they are the G♯ of the relations G_M below; each figure cited shows the G♯ of the G_M in its row. | Makes explicit that the Status column's figures show G♯, as §2 says for Fig. 35. The table is unchanged. |
| lifting.md, §3 Remarks (removed) | The crown is case #8. Part II ([crown.md](crown.md)) is about it. | (removed) | Already stated by table row #8 ("the crown"). The Introduction's Open paragraph links Part II. |
| lifting.md, §4 opening | Lemma 3 allows one constrained "other" output per lift. Its D can be any input, … | Lemma 3 allows one constrained further output per lift, and its D can be any input, … | "Other" output = b\*, which Lemma 3's statement calls "at most one further output". |
| lifting.md, §4 opening | Parental sets below are as we read their figures | The parental sets below are as we read their figures | The same hedge. |
| lifting.md, §4, Fig. 38 | **Fig. 38** (b1 ← {3,4}, b2 ← {2,3,4}, b3 ← {1,2}, b4 ← {1,2,4}; `run4.py`, `ex4.py`): | **Fig. 38**: b1 ← {a3, a4}, b2 ← {a2, a3, a4}, b3 ← {a1, a2}, b4 ← {a1, a2, a4} (`run4.py`, `ex4.py`). | The same sets, with index i written a_i as in the steps below ("A4", "fed only by a4 and a2"). ← is now defined in §0. |
| lifting.md, §4, Fig. 39 | **Fig. 39** (b1 ← {3,4}, b2 ← {2,4}, b3 ← {1,3,4}, b4 ← {1,2,3}; `run2.py`, `ex2.py`): | **Fig. 39**: b1 ← {a3, a4}, b2 ← {a2, a4}, b3 ← {a1, a3, a4}, b4 ← {a1, a2, a3} (`run2.py`, `ex2.py`). | As for Fig. 38. |
| lifting.md, §4, Fig. 38 step 3 | What remains has b4 ← R3L0 \| K4L2 and b2 ← R1K0 \| K4L2. | In what remains, b4 depends only on R3L0 and K4L2, and b2 only on R1K0 and K4L2. | The same dependency sets. The original's "\|" separated the X- or Y-part from the shared part K4L2. That split is restated by the next sentence ("Lift D = K4L2 … with O_X = {b4} and O_Y = {b2}"). The step is not merged or dropped. |
| lifting.md, §4, Fig. 39 test | … already lies inside the relation. So this checks that … The pure-channel residual … is 5.9e-14. Here T and T0 are … | … already lies inside the relation, so this checks that … The pure-channel residual … is 5.9e-14, where T and T0 are … | Sentences joined; the numbers are the same. |
| lifting.md, §4 Status | For Figs. 38 and 39 the lift sequences are the proofs. Each step uses only Lemmas 3 and 4, … numerically. Neither test unitary is generic (see above). | For Figs. 38 and 39 the lift sequences are the proofs: each step uses only Lemmas 3 and 4, … numerically; neither test unitary is generic. | Sentences joined. "(see above)" was dropped because both test unitaries are described directly above. The not-certified sentence moved to Scope. |
| lifting.md, §4 Status | Figs. 36 and 37 are not done. | Figs. 36 and 37, the other two open relations, are not done. | Of Lorenz–Barrett's six open relations (34–39), 34 is Part II and 35, 38 and 39 are done here, so 36 and 37 are the other two. |
| lifting.md, §4 Literature status (removed) | Three bullets: routed vs general gates; thesis §3.4; arXiv search 2026-12-02 and "The authors may well know these decompositions." | (moved to the Introduction) | See the Relation-to-earlier-work and Scope rows above. Each bullet survives with its basis. |
| crown.md, header → Introduction (Scope) | Written by Claude (an AI model). Not checked by a person. Scripts are in scripts/; data is in data/. Notation follows lifting.md §0. | Written by Claude, an AI model, and refereed by another (Gemini 4 Carbon; review-carbon/NOTE.md); not checked by a person. … Notation follows Part I, §0; scripts are in scripts/, data in data/. | The same statements. The referee fact comes from README. |
| crown.md, Abstract (new) | — | Part I proves van der Lugt's Conjecture 4.13 for at most three inputs and three outputs except in the *crown* case, where each output b_j can be influenced by every input except a_j. | Corollary B of Part I. The crown {(a_i, b_j) : i ≠ j} is given in words. |
| crown.md, Abstract (new) | — | To each unitary representation σ of a three-generator group Γ we attach a unitary U_σ with the crown's no-influence constraints; Conjecture 4.13 implies that every U_σ has approximate crown decompositions, so one σ without them would refute it. | §1 and Prop. 1 (a1 ↛ B1, a2 ↛ B2, a3 ↛ B3). "Why this family matters": every U_σ is a limit of circuits with connectivity in the crown's G♯, and one σ without such approximations refutes 4.13. |
| crown.md, Abstract (new) | — | For "ring" circuits, U_σ has an exact decomposition iff σ is a subrepresentation of a "staircase" representation; the σ solvable in this way, exactly or approximately, form a tensor category, the representations of a fixed quotient of the Bohr compactification of Γ. | Prop. 2 and the boxed statement of §3 ("(isometric to) a subrepresentation"); Prop. 3 and Cor. 4 for R_ex and R_ap separately. "Tensor category" is the original README wording for Prop. 3 and Cor. 4. |
| crown.md, Abstract (new) | — | We find numerical solutions (not certified) well beyond the Clifford case; for "three-cut" instances the optimiser does not reach zero, which does not show that they are unsolvable. | §6, and README item 4 ("well beyond the Clifford case the thesis covers"); §7 ("never reached zero"; "These numbers do not show that three-cut instances are unsolvable"). |
| crown.md, opening → Introduction, The problem | The **crown** is G_M = {(a_i, b_j) : i ≠ j} on three inputs and three outputs. It is the only relation with \|A\|, \|B\| ≤ 3 that Corollary B of Part I leaves open. | Corollary B of Part I leaves one case of Conjecture 4.13 with \|A\|, \|B\| ≤ 3 open: the crown, G_M = {(a_i, b_j) : i ≠ j}. | The same statement. |
| crown.md, opening → Introduction, The problem | Its G♯ is Lorenz–Barrett's Fig. 34. | By Cor. 4.23 this case would follow if the crown's G♯ implied approximate causal decompositions. This G♯ is Lorenz–Barrett's Fig. 34, one of their six open 4 × 4 relations: e may influence every output, every input may influence f, and each b_j may be influenced by the two inputs other than a_j. | Cor. 4.23 as in Part I §0. Fig. 34 is open per the Part I §3 table. The words apply Part I's definition of G♯ to the crown; f's relation to e is covered by "every input". |
| crown.md, opening → Introduction, Results | What is proved here (§§1–5): the family and why it matters for Conjecture 4.13; | *The family* (§1). For each unitary representation σ of a group Γ with generators x, y, z and two relations, U_σ copies three input bits to the outputs and applies to an environment a word in x, y, z selected by the bits; its causal structure lies in the crown's G♯ (Prop. 1). Conjecture 4.13 implies that every U_σ is a diamond-norm limit of circuits with connectivity in the crown's G♯, so **one σ without such approximations would refute Conjecture 4.13.** | §1: the two relations are the two equalities y x y⁻¹ z y = x z x⁻¹ y x = z y z⁻¹ x z; U_σ copies the bits and applies R_a to E ("environment"). Prop. 1. "Why this family matters": the bold sentence is kept, with "instance σ for which U_σ has no such approximation" shortened. |
| crown.md, opening → Introduction, Results | an exact reformulation of a natural class of circuits as a problem about group representations; | *Ring circuits* (§§2–3). For circuits of a ring shape, U_σ is implemented exactly iff three *staircase conditions* hold, and to within 10ε in diamond norm if they hold to within ε (Prop. 2); exact solvability means that σ is a subrepresentation of a *staircase representation* ρ_g of Γ. | Prop. 2 (both parts, operator norm as in §2) and the boxed statement of §3, where "subrepresentation" means up to isometry, as written there. |
| crown.md, opening → Introduction, Results | structural facts about that problem; | *Structure* (§4). The classes R_ex and R_ap … contain every 1-dimensional representation and are closed under direct sums, tensor products, subrepresentations and complex conjugation (Prop. 3). Hence each consists of the representations that factor continuously through a fixed quotient of the Bohr compactification of Γ (Cor. 4), and σ ∈ R_ex iff σ factors continuously through the closure of some ρ_g(Γ) (Prop. 5). | Prop. 3, without "unitary equivalence", which is implicit for a class of representations; Prop. 3 itself is unchanged. Cor. 4: bΓ/N and bΓ/N′, "continuously" kept. Prop. 5: σ = π ∘ ρ_g with π continuous on K_g = closure of ρ_g(Γ). |
| crown.md, opening → Introduction, Results | a no-go-type lemma. | §5 adds an arc lemma (Lemma 6). | Named as in the §5 heading ("arc lemma"). The descriptor "no-go-type" was dropped; Lemma 6 is unchanged. |
| crown.md, opening → Introduction, Results | What is only numerical (§§6–7): which members of the family are solvable. | *Numerics* (§§6–7). The instances of §6, including non-Clifford and non-monomial ones, have ring data to floating-point accuracy. (Clifford unitaries are covered by the thesis's Thm. 4.32, and exact non-Clifford decompositions also follow from Prop. 3.) For three-cut qubit instances the optimiser never reached zero, but a solvable control instance also gets stuck, so this does not show unsolvability. | §6 table and bullets ("Beyond Clifford" proved via Prop. 3; "Not only monomial" numerical). §1 (Pauli point, Thm. 4.32). §7 opening and "Control" bullet. The control's solvability is as stated in §7; see QUERY 2. |
| crown.md, opening → Introduction, Open | **We do not settle the crown case.** | **We do not settle the crown case**; an arXiv search on 2026-12-02 found no paper that settles Conjecture 4.13 or Lorenz–Barrett's Fig. 34. | The sentence is kept. The search is README's ("no paper (arXiv search, 2026-12-02) that settles Conjecture 4.13 or Lorenz–Barrett's Figs. 34–39"), restricted to Fig. 34. |
| crown.md, Introduction, Open (new) | — | The question (§8) is whether three-cut qubit instances such as `fg_icosa_11` (image 2I) or `pt0` (dense image) lie in R_ap. A negative answer would refute Conjecture 4.13 only together with a proof that the ring form is necessary in approximate form; approximations for every σ would settle this family only, not the crown case in general. | §8's question and its two bullets; §1 ("approximations for every σ would settle this family only, not the crown case in general"). |
| crown.md, Introduction, Scope (new) | — | As in Part I, our circuits use general gates, not Lorenz–Barrett's routed/extended form. | The brief required the routed/extended hedge. README already states that the routed form is not provided. The ring circuit's gates (isometry V, controlled unitaries, a channel at f) are general gates. |
| crown.md, Introduction, Scope (new) | What is proved here (§§1–5) … What is only numerical (§§6–7) … | The propositions, corollary and lemma of §§1–5 are proved; the necessity of the ring form is a sketch (§2). §§6–7 are numerical (floating point, not certified; §6 gives the residual bound) except where marked "(proved)". | Same split. "(proved)" items in §6 ("Beyond Clifford. Proved"; "Not killed by triple commutators (proved)") are excepted, as before. The sketch label is from §2 ("We have only a sketch"). Numerical remarks inside §§1–5 are now labelled only where they were before (see QUERY 5). |
| crown.md, §1 | `tangent8.py` checks that at every point we sampled, … | `tangent8.py` checks numerically that at every point we sampled, … | It is a script; the label is made explicit. |
| crown.md, §2 | The conditions are also *necessary for every circuit of this shape*. We have only a sketch that every crown circuit for U_σ can be brought to this shape at some larger d: … So we treat the ring form as a sufficient condition. In particular, all positive results below give genuine exact crown decompositions. A negative result about ring data would need that sketch made rigorous before it said anything about Conjecture 4.13. | **Ring circuits as a sufficient condition.** The staircase conditions are also necessary for every circuit of this shape. That every crown circuit for U_σ can be brought to this shape at some larger d we have only in outline (sketch): … We therefore treat the ring form as a sufficient condition: all positive results below give genuine exact crown decompositions, while a negative result about ring data would say nothing about Conjecture 4.13 until that sketch is made rigorous. | The same three claims, with the (sketch) label made explicit. "Need that sketch made rigorous before it said anything" became "would say nothing … until that sketch is made rigorous". |
| crown.md, §4, Prop. 5 | σ ∈ R_ex iff for some ring-local g, σ = π ∘ ρ_g … | σ ∈ R_ex iff for some choice g of bond unitaries, σ = π ∘ ρ_g … | "Ring-local" was never defined. §3 defines ρ_g for "every choice g of bond unitaries", and that is the quantifier the proof uses (via V and Prop. 3). |
| crown.md, §5 | The Z_5 configuration is exactly that of `icosa_11`. So the arc constraints alone do not rule out `icosa_11`. The obstruction, if there is one, is in the staircase factorisation. | The Z_5 configuration is exactly that of `fg_icosa_11`. So the arc constraints alone do not rule out `fg_icosa_11`; the obstruction, if there is one, is in the staircase factorisation. | One instance, two names: §4, the §7 table and data/ use `fg_icosa_11`. The claims are the same. A "**Cuts.**" heading was added and the paragraph split. |
| crown.md, §6 lead | … recomputed by `check_ring.py`. The solutions are in `data/solutions/`. A cost of ~1e-15 here means the optimiser converged to an exact solution, to floating-point accuracy. These are numerical solutions, not certified ones. | … recomputed by `check_ring.py`; the solutions are in `data/solutions/`. A cost of ~1e-15 here means that the optimiser converged to an exact solution, to floating-point accuracy; the solutions are not certified (end of this section). | The same statements, with a pointer to the certification paragraph, which is unchanged. The 5e-14 threshold is unchanged; see QUERY 1. |
| crown.md, §6 | Every qubit instance in the table is 0-, 1- or 2-cut. (after the bullets) | Every qubit instance in the table is 0-, 1- or 2-cut. What the table shows: | Moved before the bullets; the text is the same. |
| crown.md, §6, monomial bullet | **Not only monomial (numerical).** At one point we conjectured that only "monomial" instances are solvable (those preserving a pair of lines). The table's solutions contradict this. The four finite two-cut instances … | **Not only monomial instances (numerical).** Call an instance *monomial* if it preserves a pair of lines. The four finite two-cut instances … | The definition is kept and the label "(numerical)" kept. The conjecture and the fact that the table contradicts it moved to §7 Remarks, item 1. |
| crown.md, §6, triple-commutator bullet | So R_ex is not the class of representations that kill triple commutators, as we had also conjectured. | (moved to §7 Remarks, item 2) | The bullet keeps its label "(proved)" and its evidence (ρ_g ∈ R_ex, ≈ 8). |
| crown.md, §7 Remarks, item 1 (new location) | At one point we conjectured that only "monomial" instances are solvable … The table's solutions contradict this. | *Only monomial instances are exactly solvable.* Contradicted numerically by the non-monomial 2T instances of §6. | The same conjecture and refutation, labelled numerical as in §6. "Solvable" became "exactly solvable" because the §6 table concerns exact (numerical) solutions; README calls it "exact iff monomial". |
| crown.md, §7 Remarks, item 2 (new location) | So R_ex is not the class of representations that kill triple commutators, as we had also conjectured. | *R_ex is the class of representations that kill triple commutators.* Refuted (proved) in §6: ρ_g ∈ R_ex for every g, and a random ρ_g has ‖[[ξ1, ξ2], ξ3] − 1‖ ≈ 8. | The same conjecture, refutation and label. The evidence is copied from the §6 bullet, where the value is in the Frobenius norm. |
| crown.md, §7 → Remarks, item 3 | An earlier claim in our working notes, that the floors were "identical for d = 2…6", rested on too few restarts and is false for pt0. | *The optimiser's floors are identical for d = 2…6* (our working notes). This rested on too few restarts and is false for pt0 (above). | The same claim, source and refutation. |
| crown.md, §7 | A different probe: `su2circ.py` … That is weak evidence only; it is a very special family. | **A special family.** `su2circ.py` … This is weak evidence only, since the family is very special. | Heading added; the hedge is the same. |
| crown.md, §7 and §8 | **The arc constraints do not exclude icosa_11.** / (2I for `icosa_11`) | **The arc constraints do not exclude `fg_icosa_11`.** / (2I for `fg_icosa_11`) | Name unified, as in §5. |
| README, What we add, item 1 | **A lifting lemma, and the conjecture for up to three inputs and outputs, except one pattern.** | **The conjecture for up to three inputs and outputs, except one pattern.** | The lemma moved into the last bullet ("The means"), matching the order of the Part I Introduction. |
| README, What we add, item 1 | It gives exact decompositions for the G♯ of the "zigzag" pattern (the zigzag with e and f added), which is Lorenz–Barrett's open Fig. 35. / With Lorenz–Barrett's reductions, Conjecture 4.13 follows for every spacetime situation … | Conjecture 4.13 holds for every spacetime situation … (first bullet) / It gives exact decompositions for the G♯ of the "zigzag" pattern (a1 can influence only b3, a2 only b2 and b3, a3 only b1 and b2), that is, the zigzag with e and f added, which is Lorenz–Barrett's open Fig. 35. Lorenz–Barrett's reductions do the rest. | The same statements, reordered. The zigzag is given in words as in lifting.md §2. "With Lorenz–Barrett's reductions … follows" became "Lorenz–Barrett's reductions do the rest". |
| README, What we add, item 3 | A lemma limits what each half of the ring can know. | An arc lemma limits what part of the ring can know about the encoded qubit. | Named as in crown.md §5. Lemma 6 is stated for any set of sites S (in the applications S is three consecutive sites, so the complement is a half), and it bounds what the complement sees of the qubit's (K = 2) Bloch vector. |
| README, What we add, item 5 | They are recorded in crown.md §§6–7 so that nobody repeats them. | They are recorded in crown.md §7 (Remarks) so that nobody repeats them. | New location. |
| README, What remains open | `icosa_11` | `fg_icosa_11` | Name unified. |

## 3. QUERIES

I did not fix any of these. Locations refer to the edited files.

1. **crown.md §6, cost threshold.**
   * The lead says that every instance has cost at most 5e-14, and the heading says squared residual ≤ 1e-13. But the
     table row `twocut_k3_s1 ⊗ twocut_k1_s4` has cost 9.8e-14.
   * The certification paragraph's "about 1.1e-6" and "about 1.1e-5" are √(24 · 5e-14) and ten times that. For c =
     9.8e-14 they would be about 1.5e-6 and 1.5e-5.
   * README's "Exact ring solutions … cost ≤ 5e-14" is consistent only if that row is excluded.
   * Also, "A cost of ~1e-15 here" sits next to entries up to 4.7e-14.
2. **crown.md §7, Control.**
   * "Exactly solvable at d = 4 by construction": the construction (Prop. 3, tensor product) uses the two d = 2
     solutions of §6, which are numerical and not certified.
   * "Also at d = 2: the optimiser found 4.9e-13 there once": 4.9e-13 is above the 5e-14 used for "exact" in §6.
   * The Introduction, the abstract's hedge and README ("a solvable control instance also gets stuck") rest on this
     control.
3. **crown.md §7, "pt0 still improves. Its best value decreases with d and with the number of restarts."** The table
   gives 0.03990 (d = 2), 0.03678 (d = 3) and 0.04120 (d = 4, 12 restarts, iteration-capped). The value does not
   decrease from d = 3 to d = 4.
4. **crown.md §8, "(equivalently, by §4, are all)".**
   * §4's finite-image consequence shows that σ ∈ R_ap iff every representation of G pulled back *through σ* is in
     R_ap.
   * Two three-cut instances σ, σ′ with the same image G are covered only if σ′ factors through σ (ker σ ⊆ ker σ′),
     or if they are related as `fg_icosa_5` and `fg_icosa_11` are (Galois conjugate up to 1-dimensional twists).
   * Two surjections Γ → G need not have the same kernel.
5. **crown.md §§1, 4: numerical facts inside the "proved" sections.**
   * The new Scope says, like the old header, that §§1–5 are proved.
   * But §4's "So they are in R_ex together or not at all" rests on a numerical check (traces of 320 random words)
     that `fg_icosa_5` is the Galois conjugate of `fg_icosa_11` up to signs. The image 2I is also checked only by
     script (NOTE.md: "image order 120 checked").
   * §1's `tangent8.py` statement is numerical (now labelled so).
   * Consider marking the §4 sentence "(numerical)", or certifying it; for a finite group this is a finite check.
6. **crown.md §4, Dense image.**
   * "A qubit σ with dense image needs a K_g with a quotient isomorphic to SU(2) or SO(3)." By Prop. 5 one would
     expect a quotient isomorphic to the closure of σ(Γ): SU(2), or U(2) if determinants vary.
   * The role of SO(3) is unclear.
   * The bullet does not say that it concerns R_ex (Prop. 5) rather than R_ap.
7. **crown.md §1 "Why this family matters", §8 and README "What remains open".**
   * "Realised in 3+1-dimensional Minkowski space" and "a situation with four inputs and four outputs": there is no
     proof or reference that the crown's G♯ (or the crown) occurs as G_M in 3+1-dimensional Minkowski space.
   * The step from Thm. 4.28 and Lemma 4.27 to a situation with *four* inputs and outputs is not spelled out; the
     crown situation of Corollary B has three of each.
8. **crown.md §5, "Two such cuts can be satisfied for a dense set of axis angles (a Z_n group-code construction in our
   working notes; not bundled)."** This is unsupported in the bundle.
9. **crown.md §2, "The staircase conditions are also necessary for every circuit of this shape."**
   * It is unclear whether "this shape" means Prop. 2's circuit (controlled τ_i, φ_j†), where necessity is the "only
     if" of Prop. 2, or any circuit with the ring wiring and arbitrary gates.
   * For the second reading no argument is given. I removed an attribution "By Prop. 2" that I had added for this
     reason.
10. **crown.md §2, proof of Prop. 2.**
    * The step from ‖O_aT_aV − VR_a‖ ≤ 5ε to "within 10ε in diamond norm" is asserted, not shown. It is standard
      that ‖V1 · V1† − V2 · V2†‖⋄ ≤ 2‖V1 − V2‖ for isometries.
    * In the approximate case, the f-gate's action on states outside the range of V ("a channel that inverts V on its
      range") is not specified.
11. **lifting.md §3, "irreducible".**
    * I defined it as scripts/enum44.py implements it: no R1–R4 move applies, and no input or output is isolated.
    * Please confirm that this is Lorenz–Barrett's notion and that their count of 15 (Figs. 25–39) is up to row and
      column permutations, not also up to duality. The script prints both counts; the asserted 15 is up to
      permutations.
12. **lifting.md §2, Theorem A, "Paths."**
    * The list omits paths to f; every input reaches f, which G♯ allows.
    * "A1 reaches only B3" means among b1–b3.
    * "No other input–output path exists" should perhaps say "among a1–a3 and b1–b3".
13. **lifting.md §4, Figs. 36 and 37.**
    * Their relations are not given anywhere in the bundle, so they cannot be checked or described.
    * "For Fig. 37, two lifts and a peel leave a triangle core of the same kind as the crown" is unsupported.
    * Fig. 38 step 3 also leaves X = R3L0 and Y = R1K0 implicit.
14. **Notation clashes across the two parts.** Part II says "Notation follows Part I, §0", but:
    * σ is a permutation in Part I §3 (#1) and a representation in Part II;
    * Γ is an isometry in Lemma 3 and the group in Part II;
    * V is a tensor factor in Lemma 3 and the isometry in Part II §2;
    * K is a Hilbert space in Lemma 3 and a dimension in Part II.

    I left these alone, because renaming symbols would touch formulas.
15. **lifting.md, Introduction, Relation to earlier work, "the authors of these works may well know these
    decompositions".**
    * The original "The authors may well know these decompositions" did not say which authors: Lorenz–Barrett, or
      the authors of the thesis and of the work it announces.
    * I chose the latter. Please confirm.
16. **crown.md §6, "Not killed by triple commutators (proved)".**
    * The label is "proved", but the witness "‖[[ξ1, ξ2], ξ3] − 1‖ ≈ 8 for a random ρ_g" is a floating-point
      evaluation (`circrep.py`).
    * The value is far from 0, so the conclusion is robust, but an explicit ρ_g, or a one-line argument, would make
      the label literal.
17. **crown.md §6, monomial definition.**
    * "Preserves a pair of lines" is taken to mean that the image maps the set of two lines to itself.
    * The argument "2T has no subgroup of index 2, so they are not monomial" also needs the image to be irreducible
      (index 1). 2T ⊂ SU(2) is irreducible, but the text does not say so.
18. **lifting.md §0, new "Spacetime situations" bullet.**
    * I wrote it from the thesis's Defs. 4.7–4.11. Please check it, in particular the dilation condition
      "G_U ∩ (A × B) ⊆ G_M" and "Closures are in the diamond norm".
    * In finite dimensions all norms give the same closure, so the second point is harmless.

## 4. Resolutions (by Claude, after the editor's pass)

These changes were made to `edit/` after the editor finished, in answer to the QUERIES above.

1. §6: the threshold is now "at most 1e-13 (at most 5e-14 except for the K = 4 tensor instance)". The "~1e-15" sentence
   is replaced. The certification bounds now also give 1.6e-6 / 1.6e-5 for the K = 4 row. README: "about 1e-15" is now
   "at most 5e-14" (the qubit instances).
2. §7 Control: "exactly solvable by construction" is now "ring data with cost 9.8e-14 exist at d = 4 (§6, built by
   Prop. 3)", and the conclusion is "the optimiser can stall far above the lowest attainable cost". That conclusion
   needs no certification. README adjusted to match.
3. §7 pt0: replaced by the actual values (d = 2 → d = 3 drop; d = 4 runs did not get below 0.04120).
4. §8: the parenthetical is now "(By §4 the answer depends only on ker σ.)". §4's finite-image bullet now states
   this: a representation with the same kernel is a faithful representation of the same finite quotient.
5. §4 example: marked "(numerical)", with "given these checks"; the order-120 computation is mentioned. The Scope
   paragraph says instance facts in §§1 and 4 are numerical.
6. §4 Dense image: now "a qubit σ whose image is dense in SU(2) (such as pt0, which lies in SU(2)³) is in R_ex only if
   some K_g has a quotient isomorphic to SU(2)", with the one-line reason. SO(3) is removed.
7. §1 "Why this family matters": spelled out. The proof of Thm. 4.28 applies Lemma 4.27 (thesis: d = min(m − 1, n − 1),
   here 3) to G_{U_σ}, a 4 × 4 relation, giving M in 3+1-dimensional Minkowski space with G_M = G_{U_σ}.
8. §5: the unsupported two-cut sentence is deleted.
9. §2: "For circuits of exactly the form above, the staircase conditions are also necessary (Prop. 2)".
10. Prop. 2: the f-gate is specified (ρ ↦ V†ρV + Tr[(1 − VV†)ρ]ω), and the proof now gives the diamond-norm step
    (2‖W1 − W2‖ for isometries, and contractivity under f).
11. No change. Lorenz–Barrett §6.5: "15 inequivalent causal structures that do not reduce via (R1)–(R4)", Figs. 25–39.
    `enum44.py` asserts 15 up to row and column permutations.
12. Theorem A Paths: reworded as suggested.
13. Fig. 38 step 3: X = R3L0, Y = R1K0 made explicit. Fig. 37 sentence: now "Our attempts on Fig. 37 ended at a
    triangle-shaped core resembling the crown; we have not written this up and make no claim about it."
14. Part II Scope now notes that σ and Γ have different meanings in Part I.
15. "That work may overlap with this part, and its authors may well know these decompositions."
16. Added "far above rounding error".
17. Monomial: the irreducibility step is added.
18. Checked against thesis Defs. 4.7, 4.10 and 4.11: correct as written.

## 5. After the meaning check (Gemini 4 Carbon, `review.md`)

Carbon found no change in the meaning of any statement or proof, judged all eighteen resolutions above right, and
flagged six slips in the new abstracts and introductions. All are fixed:
1. crown.md Introduction: "a solvable control instance" is now "a control instance for which ring data of cost 9.8e-14
   are known".
2. crown.md Introduction: "circuits of a ring shape" is now "the ring circuits of §2", and "in operator norm" is added.
3. crown.md Abstract: now "The σ solvable in this way exactly, and those solvable approximately, each form a tensor
   category: the continuous representations of a fixed quotient …".
4. crown.md Introduction, Fig. 34 in words: "every input (including e) may influence f, and each b_j may be influenced
   only by e and the two inputs a_i with i ≠ j".
5. The crown is now said to be 3 × 3 wherever it is defined inline under |A|, |B| ≤ 3 (both abstracts, both
   introductions).
6. lifting.md Introduction: "in either sense" is now "either for general gates or for routed unitary circuits".

Carbon's notes were also applied: "(including e)" in the G♯ gloss; "six 4 × 4 relations …, two of which (Figs. 34 and
35) have this form"; "numerically, `pt0` is one"; and §5 added to the Scope list of numerical instance facts.
