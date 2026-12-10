# Referee report

[`carbon.md`](carbon.md) is a cold review by Gemini 4 Carbon (High) of the README and all scripts, as they stood before commit 6ad5131 was finalised. It found no error in the method or the results. It confirmed:
- the counting argument;
- tree posets = orientations of trees;
- K_P is the top-t coefficient of X_G;
- the dynamic programme and the arithmetic mod 2^61 − 1;
- the per-tree dedupe;
- the generators and all four generating functions.

What we changed in response:
1. Finding 1: the n = 15 cell for Conjecture 1.3 was still a placeholder in the reviewed draft. It was filled from the finished run (log in `results/rooted_13-15.log`). The "largest case" wording is corrected.
2. Finding 2: the claim that no two of all 304,606,922 classes share a value is now stated per n. Chains of different lengths all give 0 for the (n − 1)-variable specialisation, and random points differ between n. Rows n = 1, 2 are added to the table and to `verify.py`.
3. Finding 3: `kp2.c` now rejects m > n (it would have read uninitialised weights; no run used such m). `mergeB.py` skips empty chunk files.
4. Finding 4: the sharpness remark now uses "longest chain has n − 1 or n elements" instead of "height". It also counts the 2n − 3 vanishing posets, covers n = 3, and states that the whole (n − 2)-variable polynomial vanishes. `verify.py` §4 now checks exactly these 2n − 3 posets and is labelled an illustration.
5. Finding 5: the README now says that n-variable determination explains why the test can succeed but is not needed for a success to be valid. It also notes that the (n − 1)-variable specialisation alone already proves Conjecture 1.2 for n ≤ 16.
