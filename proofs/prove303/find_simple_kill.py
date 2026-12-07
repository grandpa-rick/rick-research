"""PROVE 303: Find a reduced word for u(n,m) that kills v_mu via Lemma 1' at
some intermediate step.  I.e. find u = u_1 * w_0^{(a..b)} * u_2 reduced, with
v_mu * pibar_{u_1} supported on terms each having a repeated letter in
positions [a, b+1].

Strategy:
- Start from v_mu.
- Repeatedly apply left-descent generators from u (via left-multiplication: reduce u
  by removing a left-descent, apply pibar of that generator to the current signed sum).
- At each stage, check if the current signed sum is supported on terms with a
  common repeated-letter range.  If yes, output that reduced word prefix.

Simpler probe: just look at the state right BEFORE a kill in the 'standard' word
and see if that state has a common structure susceptible to Lemma 1'.
"""
import sys, itertools
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, w0word, wt, act
from collections import defaultdict

def fs_I2(n, m):
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    return ([(i, 1) for i in w0word(1, n-1)]
          + [(n, 1)]
          + [(i, 1) for i in w0word(n+1, n+m-1)]
          + [(i, 1) for i in xw])


def trace_and_inspect(v_mu, n, m, kill_step):
    """Apply I_2 up to step (kill_step - 1), output the surviving signed sum."""
    fs = fs_I2(n, m)
    vec = {v_mu: 1}
    for idx, (i, b) in enumerate(fs):
        vec = act(vec, i, b)
        if idx + 1 == kill_step - 1:
            break
    return vec


def common_repeated_letter_range(vec):
    """For each basis vector w in vec, find a position range [a, b] (1-indexed) such
    that w[a..b] has a repeated letter.  Return the minimum such [a, b] that is
    common to all basis vectors.  I.e. intersection of per-term repeated-letter
    ranges."""
    if not vec:
        return None

    def find_repeated_ranges(w):
        """Return list of (a, b) with 1-indexed positions a <= b such that w[a..b]
        contains a repeated letter.  Minimal ranges only."""
        ranges = []
        for a in range(len(w)):
            for b in range(a+1, len(w)):
                sub = w[a:b+1]
                if len(set(sub)) < len(sub):
                    ranges.append((a+1, b+1))  # 1-indexed
                    break  # minimal for this a
        return ranges

    # For each w, find its minimal repeated ranges; intersect to find common ranges.
    # Instead, just find the SMALLEST a and LARGEST b such that [a, b] is a common
    # repeated-letter range (for all w, w[a..b] contains repeat).
    # Try: for each (a, b), check if ALL w in vec have a repeat in w[a..b].
    N = len(next(iter(vec)))
    good = []
    for a in range(1, N+1):
        for b in range(a+1, N+1):
            length = b - a + 1
            ok = True
            for w in vec:
                sub = w[a-1:b]
                if len(set(sub)) == len(sub):
                    ok = False
                    break
            if ok:
                good.append((a, b, length))
    return good


def analyze_case(v_mu, n, m, verbose=True):
    """For a given v_mu, find the earliest step in the standard I_2 word at which
    the current state has a common repeated-letter range that supports a
    Lemma-1' kill (via a parabolic longest element appearing as a right factor
    of the remaining word)."""
    fs = fs_I2(n, m)
    N = n + m
    vec = {v_mu: 1}
    if verbose:
        print(f"  v_mu={v_mu}")
    kill_candidates = []
    for idx, (i, b) in enumerate(fs):
        vec = act(vec, i, b)
        if not vec:
            if verbose:
                print(f"    step {idx+1}: KILLED")
            break
        good = common_repeated_letter_range(vec)
        if verbose and idx < 15:
            print(f"    step {idx+1} gen=s_{i}: |supp|={len(vec)}, common-repeat ranges count={len(good)}")
            if good:
                # Pick shortest one
                shortest = min(good, key=lambda x: x[2])
                print(f"      shortest common repeat range: positions [{shortest[0]}, {shortest[1]}]")
        kill_candidates.append((idx+1, good))
    return kill_candidates


def main():
    for (n, m) in [(4, 3), (5, 3), (5, 4)]:
        L = n - m + 1
        print(f"\n=== (n,m) = ({n},{m}), L={L} ===")
        # Enumerate aux cases with l_1 >= 2
        from aux_diag import enumerate_aux_vmus
        aux_cases = enumerate_aux_vmus(n, m)
        for (case, v_mu, mu, t1, tp) in aux_cases:
            l1 = v_mu[n]
            if l1 < 2:
                continue
            print(f"\n{case}: v_mu={v_mu}, l_1={l1}")
            analyze_case(v_mu, n, m, verbose=True)


if __name__ == "__main__":
    main()
