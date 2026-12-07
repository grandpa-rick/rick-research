"""PROVE 301 extension: (n,m)=(4,3), N=7. Test whether a_{n,m}*1_{mu_main}
collapses to a SINGLE 0-Hecke generator pibar_u on its main nonzero weight block.

Strategy:
  (1) Scan all weights of V^7, identify nonzero mu blocks for a_{n,m}.
  (2) Pick the 'main witness' block: this is the B-half lockstep witness
      following PROVE 296/297, mu_main = (1,2,3,...,n) adjusted to total
      multiplicity = N. For (4,3) this is mu=(1,2,2,2)? Let's just pick the
      block corresponding to the PROVE 300 convention: the block that gives
      the lockstep witness. We'll enumerate and auto-discover.
  (3) On each nonzero-block, brute force search over |S_N| permutations for
      u with M = +/- pibar_u.
"""
import sys, itertools, time
from collections import defaultdict
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act, w0word
import numpy as np

n, m = 4, 3
N = n + m  # = 7
print(f'(n,m)=({n},{m}), N={N}')

V = list(itertools.product(range(1, n + 1), repeat=N))
wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))

fs_a, xw_a = factors(n, m)
print(f'factors({n},{m}) = {fs_a}')
print(f'xw = {xw_a}')

mus = sorted({wt(v) for v in V})

# Step 1: find nonzero mu blocks
print(f'\nStep 1: Scan for nonzero weight blocks (a_{{{n},{m}}} supports)')
nonzero_mus = []
for mu in mus:
    B_mu = [v for v in V if wt(v) == mu]
    nz = 0
    for v in B_mu:
        out = apply({v: 1}, fs_a)
        if out:
            nz += 1
    if nz > 0:
        nonzero_mus.append((mu, len(B_mu), nz))
        print(f'  mu={mu}: |B|={len(B_mu)}, nonzero on {nz} words')

# Step 2: build M and brute force per block
def red_word_from_perm(p):
    cur = list(p); ops = []
    while True:
        done = True
        for k in range(len(cur) - 1):
            if cur[k] > cur[k+1]:
                cur[k], cur[k+1] = cur[k+1], cur[k]
                ops.append(k + 1); done = False; break
        if done: break
    return list(reversed(ops))

for mu, bsz, nz in nonzero_mus:
    print(f'\n========== mu = {mu}, |B|={bsz}, nz-cols={nz} ==========')
    B = [v for v in V if wt(v) == mu]
    idx = {v: k for k, v in enumerate(B)}
    M = np.zeros((len(B), len(B)), dtype=np.int64)
    for v in B:
        out = apply({v: 1}, fs_a)
        for w, c in out.items():
            if wt(w) == mu:
                M[idx[w], idx[v]] = c
    nzM = int(np.count_nonzero(M))
    rk = int(np.linalg.matrix_rank(M.astype(float)))
    print(f'  nonzero entries of M = {nzM}, rank(M) = {rk}')
    coeffs = sorted(set(M[M != 0].tolist()))
    print(f'  distinct coefficients: {coeffs}')

    def pibarw_matrix(red_word):
        Mu = np.zeros((len(B), len(B)), dtype=np.int64)
        fs = [(i, 1) for i in red_word]
        for v in B:
            out = apply({v: 1}, fs)
            for w, c in out.items():
                if wt(w) == mu:
                    Mu[idx[w], idx[v]] = c
        return Mu

    # Brute force over |S_N|=5040 perms
    t0 = time.time()
    matches_plus = []
    matches_minus = []
    shortest_plus, shortest_minus = None, None
    for p in itertools.permutations(range(N)):
        red = red_word_from_perm(list(p))
        Mu = pibarw_matrix(red)
        if np.array_equal(Mu, M):
            matches_plus.append((len(red), red, p))
            if shortest_plus is None or len(red) < shortest_plus[0]:
                shortest_plus = (len(red), red, p)
        if np.array_equal(Mu, -M):
            matches_minus.append((len(red), red, p))
            if shortest_minus is None or len(red) < shortest_minus[0]:
                shortest_minus = (len(red), red, p)
    print(f'  checked {5040} permutations in {time.time()-t0:.1f}s')
    print(f'  matches: M=+pibar_u: {len(matches_plus)}, M=-pibar_u: {len(matches_minus)}')
    if shortest_plus:
        print(f'    shortest M=+pibar_u: len={shortest_plus[0]}, red={shortest_plus[1]}, perm={shortest_plus[2]}')
    if shortest_minus:
        print(f'    shortest M=-pibar_u: len={shortest_minus[0]}, red={shortest_minus[1]}, perm={shortest_minus[2]}')

    # For comparison: (m+1,n-1)-shuffle-long element of S_{n+m}
    # The (a,b)-shuffle-long element of S_{a+b} is the longest element of
    # the parabolic quotient S_{a+b}/(S_a x S_b), or the longest permutation
    # that is an (a,b)-shuffle. The max-length element taking (1..a, a+1..a+b)
    # to (a+1..a+b, 1..a) is w = (a+1,...,a+b,1,...,a) with length a*b.
    a_sh, b_sh = m + 1, n - 1   # (m+1, n-1) = (4, 3) for (n,m)=(4,3)
    shuf = list(range(a_sh, a_sh + b_sh)) + list(range(0, a_sh))
    red_shuf = red_word_from_perm(shuf)
    print(f'  ({a_sh},{b_sh})-shuffle-long element: perm={tuple(shuf)}, red={red_shuf}, len={len(red_shuf)}')
