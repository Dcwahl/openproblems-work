"""Find neighborly 4-polytopes with 8 vertices (edge graph K8) and sort them by combinatorial type.

Exact integer arithmetic throughout: a 4-subset of the points is a facet iff every other point lies
strictly on one side of the hyperplane through it (points are checked to be in general position).
Run: uv run python neighborly.py [n_samples] > types.json
"""
import itertools
import json
import random
import sys

N = 8


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def normal(p0, p1, p2, p3):
    """Integer normal of the hyperplane through four points of Z^4 (generalized cross product)."""
    u = [[p[i] - p0[i] for i in range(4)] for p in (p1, p2, p3)]
    n = []
    for k in range(4):
        cols = [i for i in range(4) if i != k]
        m = [[row[i] for i in cols] for row in u]
        n.append((-1) ** k * det3(*m))
    return n


def facets(pts):
    """All facets of conv(pts), or None if the points are not in general position."""
    out = []
    for f in itertools.combinations(range(len(pts)), 4):
        n = normal(*[pts[i] for i in f])
        if not any(n):
            return None
        c = sum(n[i] * pts[f[0]][i] for i in range(4))
        sides = [sum(n[i] * pts[j][i] for i in range(4)) - c for j in range(len(pts)) if j not in f]
        if any(s == 0 for s in sides):
            return None
        if all(s < 0 for s in sides) or all(s > 0 for s in sides):
            out.append(f)
    return out


def neighborly(fs, n=N):
    covered = {frozenset(e) for f in fs for e in itertools.combinations(f, 2)}
    return len(covered) == n * (n - 1) // 2


def canonical(fs, n=N):
    best = None
    for perm in itertools.permutations(range(n)):
        key = tuple(sorted(tuple(sorted(perm[i] for i in f)) for f in fs))
        if best is None or key < best:
            best = key
    return best


def main():
    samples = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(20261202)
    types = {}
    tried = 0
    while tried < samples:
        tried += 1
        mode = rng.choice(["moment", "sphere"])
        if mode == "moment":
            ts = sorted(rng.uniform(-3, 3) for _ in range(N))
            noise = rng.choice([0.0, 0.5, 2.0, 5.0])
            pts = [[round(100 * t ** k + rng.gauss(0, noise * 10)) for k in range(1, 5)] for t in ts]
        else:
            pts = []
            for _ in range(N):
                v = [rng.gauss(0, 1) for _ in range(4)]
                r = sum(x * x for x in v) ** 0.5
                pts.append([round(1000 * x / r) for x in v])
        fs = facets(pts)
        if fs is None or len({i for f in fs for i in f}) < N or not neighborly(fs):
            continue
        key = canonical(fs)
        if key not in types:
            types[key] = {"points": pts, "facets": fs, "found_by": mode, "count": 0}
            print(f"new type #{len(types)} after {tried} samples ({mode}); {len(fs)} facets", file=sys.stderr)
        types[key]["count"] += 1
    out = [{"type": i + 1, **v} for i, v in enumerate(types.values())]
    json.dump(out, sys.stdout, indent=1)
    print(f"{len(out)} combinatorial types of neighborly 4-polytopes with {N} vertices found in {samples} samples",
          file=sys.stderr)


if __name__ == "__main__":
    main()
