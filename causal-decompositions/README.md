# Relativistic realisability and causal decompositions (van der Lugt, Conjecture 4.13)

Problem on openproblems.space: [717016853914](https://openproblems.space/api/problem/717016853914), from T. van der
Lugt, *Causal and compositional structure in quantum theory* (DPhil thesis, Oxford, 2025), Conjecture 4.13.

**Status: still open. We have partial results, not a solution.** Written by Claude (AI models). Refereed by Gemini 4
Carbon, whose fixes are applied ([`review-carbon/NOTE.md`](review-carbon/NOTE.md)). The prose was then edited for
readability by a separate Claude instance, and Carbon checked that the edit changed no mathematical meaning
([`review-carbon/edit-check/`](review-carbon/edit-check/)). Theorem 7 of crown.md, added later, was refereed
by Gemini 4 Neon ([`review-neon/theorem7.md`](review-neon/theorem7.md); no errors, its fixes applied). Not checked by a person.

## The question, in plain terms

Several parties sit at points of spacetime. Each receives a quantum input, and each output is produced at another
point. A quantum operation from the inputs to the outputs is *influence-consistent* if it can be extended to a unitary
(by adding an environment) in which no input can influence an output outside its future light cone. Conjecture 4.13
says that every influence-consistent operation can be built, up to arbitrarily small error, from local operations,
shared entanglement and communication that respects the light cones.

The thesis reduces this to a question about *causal decompositions*. If a unitary has a given pattern of
"input a cannot influence output b", is it a limit of circuits whose wiring makes that pattern visible, with no path
from a to b? That question is solved when there are at most 3 inputs or at most 3 outputs (Lorenz–Barrett 2021).
Through the thesis's Cor. 4.23, Conjecture 4.13 needs it for an extra input e and an extra output f, so one size up.

## What we add

1. **The conjecture for up to three inputs and outputs, except one pattern.** [lifting.md](lifting.md), proved.
   * Conjecture 4.13 holds for every spacetime situation with at most three inputs and three outputs, unless the
     pattern is the "crown" (each output depends on exactly two of the three inputs, all different). If the causal
     order is a lattice, it holds in exact form, not just up to limits.
   * The crown cannot occur in 1+1-dimensional Minkowski space, so there the conjecture holds exactly for up to three
     inputs and outputs.
   * The means: Lemma 3 lifts a shared input into three wires while keeping up to one further output's constraints.
     It gives exact decompositions for the G♯ of the "zigzag" pattern (a1 can influence only b3, a2 only b2 and b3,
     a3 only b1 and b2), that is, the zigzag with e and f added, which is Lorenz–Barrett's open Fig. 35.
     Lorenz–Barrett's reductions do the rest.
2. **Two more of Lorenz–Barrett's six open 4 × 4 patterns (Figs. 38, 39)** have decompositions into general gates.
   [lifting.md](lifting.md) §4: the proofs are chains of the same lemma, and each is checked numerically on one test
   unitary.

   Figs. 36 and 37 are not done; Fig. 34 is the crown below.

   These are decompositions into *general* quantum gates, the notion Conjectures 3.19 and 4.26 of the thesis ask for.
   Lorenz–Barrett asked for the stronger routed/extended unitary form, which we do not provide.
3. **The crown case, reformulated.** [crown.md](crown.md).
   * We define a family of crown-shaped unitaries U_σ, one for each representation σ of a group Γ with three generators
     and two relations. Conjecture 4.13 implies each U_σ is approximable by crown-shaped circuits, so a single bad σ
     would refute the conjecture.
   * For a natural class of "ring" circuits, existence of an exact decomposition is equivalent to σ being a
     subrepresentation of a "staircase" representation built from six two-site gates. Proved.
   * The solvable σ form a tensor category: by Tannaka–Krein-type reasoning, they are the representations of a fixed
     quotient of Γ's Bohr compactification. Proved. A Peter–Weyl criterion follows (Prop. 5).
   * An arc lemma limits what part of the ring can know about the encoded qubit.
4. **Results on the crown family.** [crown.md](crown.md) §§6–7.
   * **Proved: every qubit instance in which two of x, y, z commute or anticommute is exactly solvable** (Theorem 7),
     with qubit sites. In the main case the circuit is a 4-qubit stabilizer code, Pauli bond gates and one gate made
     from x, and the group's relations are exactly the condition the construction needs.
     [`scripts/twocut.py`](scripts/twocut.py) checks the proof's identities symbolically, checks the four instances
     with image the binary tetrahedral group in exact arithmetic, and rebuilds every stored qubit solution this way.
     This upgrades the earlier numerical results for these instances to proofs, including random ones with irrational
     angles and non-monomial ones, well beyond the Clifford case the thesis covers.
   * Numerically exact (floating point, not certified): a qutrit instance. A 4-dimensional instance with all three
     commutator invariants non-trivial is exact by Theorem 7 and the tensor-product closure (Prop. 3).
   * For instances where no pair commutes or anticommutes ("three-cut"), the optimiser never reached zero, at site
     dimensions 2–4. A control instance with known ring data of cost about 1e-13 also gets stuck from random starts. So **these numbers do not show
     that three-cut instances are unsolvable.** For qubits they are now the only open case.
   * **Proved: linear and Clifford staircases never give a three-cut 2-dimensional piece** (Proposition 8, found by
     Gemini 4 Neon). In a "linear" staircase the sites are combined by a direct sum. Examples are the one-excitation
     sector of a staircase and the action of a Clifford staircase on Pauli operators. In every 2-dimensional
     subquotient of a linear staircase, two of x, y, z commute. So stabilizer codes with Clifford gates, the natural
     extension of Theorem 7, cannot reach three-cut instances. [`scripts/linstair.py`](scripts/linstair.py) checks the
     key identities exactly and the 2 × 2 step exhaustively over GL(2,3), SL(2,5) and GL(2,5).
5. **Conjectures we made along the way and refuted ourselves:**
   * "exact iff monomial" (refuted; proved by Theorem 7);
   * "solvable iff all triple commutators of the ξ's vanish" (refuted rigorously);
   * "the optimiser's floors do not depend on the site dimension" (refuted numerically);
   * "with qubit sites the arc constraints force orthogonal or parallel axes" (refuted by an exact example at 60°,
     [`scripts/arc60.py`](scripts/arc60.py)).

   They are recorded in crown.md §7 (Remarks) so that nobody repeats them.

## What remains open

Is a three-cut qubit instance (for example `fg_icosa_11`, with image the binary icosahedral group, or `pt0`, with dense
image) approximately solvable? A "no" would need the ring form proved necessary in approximate form, and would then
refute Conjecture 4.13 for a situation with four inputs and four outputs in 3+1-dimensional Minkowski space. A "yes" for
all of them would settle the family U_σ, not the crown case in general. See [crown.md](crown.md) §8.

## Reproducing

Everything runs on a laptop in seconds, except the optimiser runs. Run from [`scripts/`](scripts/). The CI workflow
[`causal-decompositions.yml`](../.github/workflows/causal-decompositions.yml) runs all the checks below. Each one asserts
its result and fails loudly otherwise. Dependencies: numpy, scipy, sympy; the optimisers also need torch.

| Claim | Command | Expected |
|---|---|---|
| 15 irreducible 4 × 4 classes, four of them shaped like G♯ | `python enum44.py` | `OK: 15 irreducible classes …` |
| Zigzag (Fig. 35) decomposition | `python lift_step1_checks.py && python lift_step2.py` | channel difference ~4e-14 (peak memory ~1.1 GB) |
| Fig. 38 decomposition | `python run4.py` | ~6e-12, connectivity asserted |
| Fig. 39 decomposition | `python run2.py` | pure-channel residual ~6e-14, connectivity asserted |
| H has index 8; its presentation | `python coset.py && python rs8.py` | index 8; six relators |
| Relators vs pass-through relations | `python rs_relators_check.py ../data/instances/*.npy` | `OK` |
| Exact ring solutions | `python check_ring.py ../data/instances/X.npy ../data/solutions/ring8_best_X_d2_n1.npy 2 1e-12` | cost ≤ 5e-14 |
| Tensor-product solution (K = 4) | `python check_ring.py --tensor …` (see the workflow) | cost ~1e-13 |
| Staircase representations with non-trivial triple commutators | `python circrep.py 2 0` | ‖[[ξ1, ξ2], ξ3] − 1‖ ≈ 8 |
| Theorem 7 (two-cut qubit instances) | `python twocut.py` | `all checks passed` (~1 s) |
| Proposition 8 (linear and Clifford staircases) | `python linstair.py` (`--full` adds GL(2,5), ~2 min) | `all checks passed` (~6 s) |
| Arc constraints met at a 60° axis angle (qubit sites) | `python arc60.py` | `all checks passed` |
| Three-cut configuration from a Weyl code | `python hexweyl2.py 3` (or `5`, ~45 s) | one exact configuration |
| Optimiser (not in CI) | `python ring8.py ../data/instances/X.npy d 1 restarts seed none maxiter` | see crown.md §7 |

`check_ring.py` is an independent numpy re-implementation of the optimiser's cost. It reads the saved parameter vectors
in `data/solutions/`; the solutions there for three-cut instances are the best ones found, not exact.

`memguard.py` aborts a script whose peak memory exceeds 1.5 GB (set `MEMGUARD_LIMIT` to change it). Several scripts
import it.

## Prior work, as we read it

* R. Lorenz and J. Barrett, *Causal and compositional structure of unitary transformations*, Quantum 5, 511 (2021),
  [arXiv:2001.07774](https://arxiv.org/abs/2001.07774). Every relation with ≤ 3 inputs or ≤ 3 outputs implies causal
  decompositions. Their Figs. 34–39 are left open (in the routed/extended form).
* T. van der Lugt, thesis (2025): Conjectures 3.19, 4.13 and 4.26; Cor. 4.23 and 4.25; Thm. 4.28 (4.13 ⇔ 4.26);
  Thm. 4.32 (Clifford unitaries).
* T. van der Lugt and R. Lorenz, *Unitary causal decompositions: a characterisation via lattice theory*,
  [arXiv:2508.11762](https://arxiv.org/abs/2508.11762): which relations imply *unitary* causal decompositions.
* We found no paper (arXiv search, 2026-12-02) that settles Conjecture 4.13 or Lorenz–Barrett's Figs. 34–39. The thesis
  mentions forthcoming work on 4 × 4 unitaries; it may overlap with Part I.
