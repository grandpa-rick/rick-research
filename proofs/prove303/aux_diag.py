"""PROVE 303 aux-block diagnostic.

Goal: for aux v_mu = (1,2,...,n, l_1, ..., l_m) with l_i distinct ascending from [L,n],
check I_2(v_mu) = 0 case by case, and expose the 'first descent kill' point if any.

Key diagnostic: find a reduced word for u(n,m) such that applying it to v_mu hits a
descent/equal early.  Also run the baseline bar-strip factors(n,m) order and see
when the signed sum must cancel rather than die immediately.
"""
import sys, itertools, json
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, w0word, wt, asc, act

from collections import defaultdict

def fs_I1(n, m):
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    return ([(i, 1) for i in w0word(1, n-1)]
          + [(i, 1) for i in w0word(n+1, n+m-1)]
          + [(i, 1) for i in xw])

def fs_I2(n, m):
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    return ([(i, 1) for i in w0word(1, n-1)]
          + [(n, 1)]
          + [(i, 1) for i in w0word(n+1, n+m-1)]
          + [(i, 1) for i in xw])


def enumerate_aux_vmus(n, m):
    """Enumerate all aux v_mu with v_mu = (1,...,n, l_1, l_2, ..., l_m) where
    l_i distinct ascending from [L, n] (if t'=H, t_1=L; if t'!=H, t_1 in [1,L-1]).
    Returns list of (v_mu, mu) tuples.
    """
    L = n - m + 1
    H = tuple(range(L+1, n+1))
    out = []
    # Case A: t' = H (= [L+1, n]), t_1 = L
    t1 = L
    tail = (t1,) + H
    v_mu = tuple(range(1, n+1)) + tail
    mu = wt(v_mu, n)
    # For this to be aux (not lockstep), we need t_1 not in H.  L not in H iff L <= L+1-1 iff L < L+1, which is always true (well, as long as L < L+1 trivially).  So t_1 = L is in H iff L >= L+1, impossible.  So this case is always aux.
    out.append(('A', v_mu, mu, t1, H))
    # Case B: t_1 in [1, L-1], t' = [L, n] \ {j} for j in [L+1, n]
    for t1 in range(1, L):
        for j in range(L+1, n+1):
            tp = tuple(x for x in range(L, n+1) if x != j)
            tail = (t1,) + tp
            v_mu = tuple(range(1, n+1)) + tail
            mu = wt(v_mu, n)
            out.append(('B', v_mu, mu, t1, tp))
    return out


def trace_I2(v_mu, n, m, verbose=False):
    """Apply I_2 step by step and record intermediate signed sums.  Returns dict with
    key = step index, value = size of signed sum at that point.
    """
    fs = fs_I2(n, m)
    vec = {v_mu: 1}
    sizes = [(0, len(vec))]
    for idx, (i, b) in enumerate(fs, start=1):
        vec = act(vec, i, b)
        sizes.append((idx, len(vec), (i, b)))
        if not vec:
            if verbose:
                print(f"    KILLED at step {idx} gen ({i}, b={b})")
            return vec, sizes
    return vec, sizes


def alt_I2_reduced_words(n, m):
    """Yield a variety of reduced words for u(n,m), by permuting commuting factors.

    Standard reduced word (barstrip): w0(1,n-1) + [n] + w0(n+1,n+m-1) + xw.
    Alternative: w0(n+1,n+m-1) + w0(1,n-1) + [n] + xw  (P and Q commute).
    """
    N = n + m
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    P = w0word(1, n-1)
    Q = w0word(n+1, n+m-1)
    # Option 1: standard bar-strip order
    yield 'standard', [(i,1) for i in P] + [(n,1)] + [(i,1) for i in Q] + [(i,1) for i in xw]
    # Option 2: Q before P (they commute, both supports disjoint from n and from each other)
    yield 'Q_first', [(i,1) for i in Q] + [(i,1) for i in P] + [(n,1)] + [(i,1) for i in xw]
    # Option 3: short exercise -- apply s_n first, then w0(1,n-1) etc.  But s_n doesn't commute with P or Q, so we'd need to conjugate.
    # Instead: reversed barstrip
    rev = list(reversed([(i,1) for i in P] + [(n,1)] + [(i,1) for i in Q] + [(i,1) for i in xw]))
    yield 'reversed', rev
    # Option 4: directly compute u(n,m) and take its reduced word via standard algorithm (bubble sort)
    # u in 0-indexed: block A, B, C, D, E
    A = list(range(n-1, n-m, -1))
    B = [n]
    C = list(range(n+m-1, n, -1))
    D = list(range(n-m, 0, -1))
    E = [0]
    u = A + B + C + D + E
    # Reduced word via bubble sort (find leftmost descent, apply s_i)
    w = list(u)
    red = []
    changed = True
    while changed:
        changed = False
        for i in range(len(w)-1):
            if w[i] > w[i+1]:
                # Apply s_i to w to sort it slightly (reduces to id eventually)
                # Standard bubble sort gives a reduced word for u
                w[i], w[i+1] = w[i+1], w[i]
                red.append(i+1)  # 1-indexed
                changed = True
                break
    # red is the reduced word that takes u -> e, so u = s_{red[-1]} ... s_{red[0]}
    # Reversed: u = s_{red[0]} s_{red[1]} ... with left-to-right
    red_u = list(reversed(red))
    yield 'bubble', [(i,1) for i in red_u]


def main():
    for (n, m) in [(4, 3), (5, 3), (5, 4), (5, 5), (6, 4), (6, 5)]:
        L = n - m + 1
        H = tuple(range(L+1, n+1))
        aux = enumerate_aux_vmus(n, m)
        print(f"=== (n,m) = ({n},{m}), L={L}, H={H}, {len(aux)} aux cases ===")
        for (case, v_mu, mu, t1, tp) in aux:
            tail = v_mu[n:]
            l1 = tail[0]
            print(f"  [{case}] v_mu={v_mu}, mu={mu}, l_1={l1}, l_>=2?={l1>=2}, t'={tp}")
            if l1 < 2:
                continue
            # Trace standard order
            res, sizes = trace_I2(v_mu, n, m, verbose=False)
            print(f"    standard trace step sizes: {[s[1] for s in sizes]}")
            print(f"    I_2(v_mu) = {res if len(res) < 5 else '... (|supp|=%d)' % len(res)}")
            # Try alternative reduced words
            for name, fs_alt in alt_I2_reduced_words(n, m):
                vec = {v_mu: 1}
                kill_step = None
                for idx, (i, b) in enumerate(fs_alt):
                    vec = act(vec, i, b)
                    if not vec:
                        kill_step = idx + 1
                        break
                print(f"    reduced word '{name}': |word|={len(fs_alt)}, kill_step={kill_step}, final |supp|={len(vec)}")
            print()


if __name__ == "__main__":
    main()
