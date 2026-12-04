# Multinomial submodel with known group sums: can the submodel do worse?

**Problem (openproblems.space pid 441532213007).** Sheena, *Efficiency of maximum likelihood estimation for a multinomial distribution with known probability sums*, Information Geometry (2025), doi:10.1007/s41884-025-00179-y; [arXiv:1906.05461](https://arxiv.org/abs/1906.05461). The site quotes: "we conjecture that in some cases the submodel may yield a higher risk than the full model."

**Status: settled in the source paper itself.** The next sentence of the abstract reads "We confirm this conjecture by presenting an explicit example". The paper's example is a simulation. This folder adds exact, simulation-free examples. The smallest can be checked by hand.

## The setting in plain terms

A table of cell probabilities m_ij is split into groups i. The group totals c_i = Σ_j m_ij are known in advance. We observe n multinomial draws, with X_ij the count in cell (i, j) and X_i· the count in group i.

- The **full model** ignores the known totals and estimates m_ij by X_ij / n.
- The **submodel** uses them: it estimates m_ij by c_i · X_ij / X_i·.

Risk is the expected Kullback–Leibler divergence D[m̂ : m] = Σ m̂ log(m̂ / m). Following the paper, the risk is conditional on every group count being nonzero, since the submodel is undefined otherwise. Using more information usually lowers the risk. The conjecture says it sometimes does not.

## Example A: four cells, three draws (by hand)

Two groups of two cells, all m_ij = 1/4 (so c_1 = c_2 = 1/2), and n = 3.

The groups are both nonempty only when one group gets 2 draws and the other 1 (probability 3/4). By symmetry, suppose group 1 has 2 draws. Then with probability 1/2 they land in the same cell, and otherwise in different cells.

| outcome (probability) | full-model D | submodel D |
|---|---|---|
| same cell (1/2) | (2/3) log(8/3) + (1/3) log(4/3) | log 2 |
| different cells (1/2) | log(4/3) | (1/2) log 2 |
| **risk** | **(7/3) log 2 − log 3 ≈ 0.51873** | **(3/4) log 2 ≈ 0.51986** |

The submodel's risk minus the full model's is log 3 − (19/12) log 2. This is positive because 3^12 = 531441 > 2^19 = 524288. So the submodel is worse, by about 0.2%.

## Example B: an unconditional version

Example A depends on conditioning out the empty-group outcomes. Example B does not.

Take ten cells in two groups of five, all m_ij = 1/10, and n = 10. Exact enumeration of all 92,378 outcomes gives:

- full model risk 0.532401656967;
- submodel risk 0.539375992125 (ratio 1.0131).

A group is empty with probability only 2^-9. Whatever the submodel does on those outcomes (its D is at least 0, and the full model's is at most log 10), it still loses, by at least 0.00246.

## The paper's own Example 1, computed exactly

The paper simulates a 2 × 100 table, with 10^4 samples per entry. Given the group counts, each cell count is binomial, so the risks are finite sums. [`paper_example1.py`](paper_example1.py) evaluates them to 30 digits.

| | exact full | exact sub | paper's simulation (full, sub) |
|---|---|---|---|
| Ex1-1, n = 100 | 1.004441 | 1.006661 | 1.004589, 1.006799 |
| Ex1-1, n = 200 | 0.571440 | 0.571577 | 0.571158, 0.571305 |
| Ex1-1, n = 1000 | 0.104159 | 0.103769 | 0.104093, 0.103697 |
| Ex1-2, n = 100 | 0.801100 | 0.805504 | 0.800707, 0.804596 |
| Ex1-2, n = 1000 | 0.107915 | 0.107897 | 0.107846, 0.107870 |

The exact values agree with the simulations to within simulation error. There are three details, none of which affects the conclusion:

1. **Example 1-2's probabilities.** The arXiv text prints m_1j = 1/2000, m_2j = 9/2000, j = 1, …, 200. That does not fit a table with 100 cells per group. The reading m_1j = 1/1000, m_2j = 9/1000 (j = 1, …, 100) reproduces the paper's simulated numbers; the printed reading gives a full-model risk of 1.28 at n = 100, against the paper's 0.80.
2. **Where the submodel is worse, exactly.** In Example 1-1 it is worse for n = 3 to 218 (the two risks are equal at n = 2). In Example 1-2 it is worse for n = 26 to 936. The paper explains the effect with a two-term asymptotic formula for the difference of the risks. That formula puts the upper end at n ≈ 197.5 in Example 1-1 and n ≈ 900 in Example 1-2, close to the exact 218 and 936. Being asymptotic, it does not capture the small-n end, where the exact computation shows the submodel is better (n ≤ 25 in Example 1-2). The paper's simulation at n = 1000 in Example 1-2 shows the submodel slightly worse (ratio 1.0002), but the exact ratio is 0.99983. The simulated gap is within about one standard error of the exact one: by our own simulation, the paired standard error there is about 5 × 10^-5.
3. **Table error bars.** The numbers in parentheses (e.g. 5.3e-6 at n = 100) match the standard deviation of D divided by 10^4. The standard error of a mean of 10^4 samples is the standard deviation divided by √10^4 = 100, which is 100 times larger (about 5.3e-4 there).

These notes are about arXiv v2 (2021). We could not retrieve the published 2025 version, which may already differ.

## Files and how to run

- [`check.py`](check.py): Examples A (symbolic, sympy) and B (exact enumeration at 50 digits, cross-checked by binomial sums), including the unconditional margin. Run `pip install sympy==1.14.0 && python check.py`; it takes about 10 s.
- [`paper_example1.py`](paper_example1.py): the paper's Example 1 at 30 digits. Run `python paper_example1.py`, `python paper_example1.py --crossover 1000` for the exact ranges above, or `python paper_example1.py --printed` for Example 1-2 read literally.

Not refereed. Example A can be checked by hand.
