"""Verify the structural claim: pre-kill state (at step k = n+1-l_1) has every basis
vector w satisfying:
  w[1..k] is a permutation of {l_1, l_1+1, ..., n}  (k values)
  w[k+1] is in {1, 2, ..., l_1}
hence w[k] >= l_1 >= w[k+1], descent/equal, kill by pibar_{s_k}.
"""
import sys, itertools
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import act, w0word

def fs_I2(n, m):
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    return ([(i, 1) for i in w0word(1, n-1)]
          + [(n, 1)]
          + [(i, 1) for i in w0word(n+1, n+m-1)]
          + [(i, 1) for i in xw])


def enumerate_aux_vmus(n, m):
    L = n - m + 1
    H = tuple(range(L+1, n+1))
    out = []
    # Case A: t' = H, t_1 = L
    t1 = L
    tail = (t1,) + H
    v_mu = tuple(range(1, n+1)) + tail
    out.append(('A', v_mu, t1, H))
    # Case B: t_1 in [1, L-1], t' = [L, n] \ {j}
    for t1 in range(1, L):
        for j in range(L+1, n+1):
            tp = tuple(x for x in range(L, n+1) if x != j)
            tail = (t1,) + tp
            v_mu = tuple(range(1, n+1)) + tail
            out.append(('B', v_mu, t1, tp))
    return out


def apply_prefix(v_mu, fs, upto):
    vec = {v_mu: 1}
    for idx in range(upto):
        vec = act(vec, fs[idx][0], fs[idx][1])
        if not vec:
            return vec
    return vec


def check_structure(v_mu, n, m, verbose=False):
    """Check structural claim at pre-kill state."""
    l1 = v_mu[n]  # tail[0]
    if l1 < 2:
        return None
    k = n + 1 - l1
    fs = fs_I2(n, m)

    # Find the pre-kill prefix: P + s_n + Q + s_{n-1} s_{n-2} ... s_{k+1}
    # i.e., the first |P| + 1 + |Q| + (n-1-k) generators
    lenP = len(w0word(1, n-1))
    lenQ = len(w0word(n+1, n+m-1))
    prefix_len = lenP + 1 + lenQ + (n - 1 - k)

    vec = apply_prefix(v_mu, fs, prefix_len)
    if not vec:
        if verbose:
            print(f"  Pre-kill: killed already")
        return "killed early"

    # Check structural claim
    target_set = frozenset(range(l1, n+1))  # {l_1, ..., n}
    target_tail_set = frozenset(range(1, l1+1))  # {1, ..., l_1}

    violations = 0
    for w in vec:
        # w[1..k] should be perm of target_set
        prefix = tuple(w[:k])
        if frozenset(prefix) != target_set:
            violations += 1
            if verbose and violations < 5:
                print(f"    VIOLATION: w={w}, w[1..{k}]={prefix} not perm of {sorted(target_set)}")
            continue
        # w[k+1] should be in target_tail_set
        if w[k] not in target_tail_set:
            violations += 1
            if verbose and violations < 5:
                print(f"    VIOLATION: w={w}, w[{k+1}]={w[k]} not in {sorted(target_tail_set)}")
            continue

    # Also check: w[k] >= l1 and w[k+1] <= l1 (so s_k kills)
    kill_ok = all(w[k-1] >= l1 >= w[k] for w in vec)

    return {
        'l1': l1, 'k': k, 'prefix_len': prefix_len,
        'supp_size': len(vec), 'violations': violations,
        'kill_ok': kill_ok,
    }


def main():
    for (n, m) in [(3, 3), (4, 3), (4, 4), (5, 3), (5, 4), (5, 5), (6, 3), (6, 4), (6, 5), (6, 6), (7, 4), (7, 5)]:
        print(f"\n=== (n,m)=({n},{m}) ===")
        aux_cases = enumerate_aux_vmus(n, m)
        for (case, v_mu, t1, tp) in aux_cases:
            l1 = v_mu[n]
            if l1 < 2:
                continue
            result = check_structure(v_mu, n, m, verbose=True)
            if result is None:
                continue
            k = result['k']
            print(f"  {case} v_mu={v_mu}: l_1={l1}, k={k}, "
                  f"prefix_len={result['prefix_len']}, |supp|={result['supp_size']}, "
                  f"violations={result['violations']}, kill_ok={result['kill_ok']}")


if __name__ == "__main__":
    main()
