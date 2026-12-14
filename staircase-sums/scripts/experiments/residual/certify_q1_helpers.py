"""Shared helpers: H_p(t) and the last index of value m in N(p)."""


def ehr_p(p, t):
    M, rho = divmod(t, 2 * p)
    return p * M * (M + 1) // 2 + (M + 1) * (rho // 2 + 1)


def H(p, t):
    d = -(-t // (4 * p)) if t % 2 == 0 else 0
    dl = 1 if (t % 2 == 0 and 0 < t % (4 * p) < 2 * p) else 0
    return ehr_p(p, t) - d + dl


def last_index_N(p, m):
    return sum(m - p * n + 1 for n in range(m // p + 1)) - 1
