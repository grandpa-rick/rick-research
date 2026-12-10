"""SYT enumeration and descent-set counting utilities."""
from __future__ import annotations
import itertools


def comp_descent(alpha):
    s = 0
    D = set()
    for a in alpha[:-1]:
        s += a
        D.add(s)
    return frozenset(D)


def gen_syt(shape):
    """Yield all SYT of given shape (partition tuple)."""
    n = sum(shape)
    rows = [[] for _ in shape]

    def rec(i):
        if i > n:
            yield tuple(tuple(r) for r in rows)
            return
        for r in range(len(shape)):
            if len(rows[r]) < shape[r]:
                if r == 0 or len(rows[r]) < len(rows[r - 1]):
                    rows[r].append(i)
                    yield from rec(i + 1)
                    rows[r].pop()

    yield from rec(1)


def syt_descent_set(T, n):
    pos = {}
    for r, row in enumerate(T):
        for v in row:
            pos[v] = r
    return frozenset(i for i in range(1, n) if pos[i + 1] > pos[i])


def d_alpha_lambda(alpha, lam, N):
    D = comp_descent(alpha)
    return sum(1 for T in gen_syt(lam) if syt_descent_set(T, N) == D)


def partitions(N, max_part=None):
    if max_part is None:
        max_part = N
    out = []

    def f(rem, mp, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for k in range(min(rem, mp), 0, -1):
            f(rem - k, k, cur + [k])

    f(N, max_part, [])
    return out


def N_norton(alpha, beta, N):
    D_alpha = comp_descent(alpha)
    D_beta = comp_descent(beta)
    cnt = 0
    for sigma in itertools.permutations(range(1, N + 1)):
        inv = [0] * N
        for idx, v in enumerate(sigma):
            inv[v - 1] = idx + 1
        ds = frozenset(i + 1 for i in range(N - 1) if sigma[i] > sigma[i + 1])
        dsi = frozenset(i + 1 for i in range(N - 1) if inv[i] > inv[i + 1])
        if ds == D_beta and dsi == D_alpha:
            cnt += 1
    return cnt


def N_restricted(alpha, beta, N, n_bound, mode="le"):
    """Sum d(α,λ)d(β,λ) restricted to partitions λ.
    mode="le": ℓ(λ) <= n_bound
    mode="eq": ℓ(λ) == n_bound
    mode="gt": ℓ(λ) > n_bound
    """
    out = 0
    for lam in partitions(N):
        if mode == "le" and len(lam) > n_bound:
            continue
        if mode == "eq" and len(lam) != n_bound:
            continue
        if mode == "gt" and len(lam) <= n_bound:
            continue
        out += d_alpha_lambda(alpha, lam, N) * d_alpha_lambda(beta, lam, N)
    return out
