"""Compare two certificate sets A_{q.txt, invariance.txt.gz, dual.txt.gz} and B_... by content (not gzip bytes).
Usage: python same_cert.py A B   (A, B are path prefixes such as data/rank6_39)"""
import gzip, sys
a, b = sys.argv[1], sys.argv[2]
for suffix, opener in (("_q.txt", open), ("_invariance.txt.gz", gzip.open), ("_dual.txt.gz", gzip.open)):
    x, y = opener(a + suffix, "rt").read(), opener(b + suffix, "rt").read()
    assert x == y, f"{a + suffix} and {b + suffix} differ"
    print(f"{a + suffix}: identical to the recomputed file ({x.count(chr(10))} lines)")
