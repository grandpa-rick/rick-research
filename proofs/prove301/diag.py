"""PROVE 301 diagnostic: at (n,m)=(3,3), N=6, test whether a_{n,m}*1_{mu_y}
collapses to +/- pi_bar_u for any single 0-Hecke element u.

Conventions (from scope297/common.py):
  - Right action pibar_i: for word w, if w_i<w_{i+1} then pibar(w)=w - s_i w,
    else pibar(w)=0.
  - Hence pibar^2 = pibar in this convention (NOT the -pibar convention).
  - The PROVE 300 identity is a_{n,2}*1_{mu_n} = -pibar_w. So we look for
    constants c in {-1, +1} and a reduced word u with a_{3,3}*1_{mu_y} = c*pibar_u.
  - We work in mu_y-block: mu_y = (m+1, 1, ..., 1) with y = n-1 ones.
    For (3,3): mu_y = (4,1,1), size 30.

Plan:
  (i)  Build matrix M of a_{n,m}*1_{mu_y} on mu_y-block (30 x 30).
  (ii) Enumerate candidate 0-Hecke elements u = s_{i_1}*...*s_{i_k} in S_6
       (reduced words). For each, build its matrix M_u on mu_y-block and
       test if M == +/- M_u.
  (iii) If no match: compute dim of span{ pibar_w on mu_y-block : w in S_6 }
        and the "distance" of M from that span.
"""
import sys, itertools, time
from collections import defaultdict
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act, w0word

n, m = 3, 3
N = n + m  # = 6

# -- weight mu_y = (m+1, 1, 1, ..., 1), y = n-1 ones
mu_y = (m + 1,) + (1,) * (n - 1)  # = (4, 1, 1)
print(f'(n,m)=({n},{m}), N={N}, mu_y={mu_y}')

# -- basis of mu_y-block of V^{⊗N}
#    Note: with mu_y = (4,1,1), the alphabet is {1,2,3}; words have four 1's,
#    one 2, one 3. There are 6!/4!/1!/1! = 30 such words.
V = list(itertools.product(range(1, n + 1), repeat=N))
wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
B = [v for v in V if wt(v) == mu_y]
print(f'|mu_y-block| = {len(B)}  (expected {6*5})')
idx = {v: k for k, v in enumerate(B)}

# -- compute M = a_{n,m} on mu_y-block.
#    a_{n,m} by right-action: for each basis word v in B, apply factors(n,m)
#    (which is a list of (gen, bar) pairs applied in order). The output is a
#    vector; filter to mu_y-weight entries (should be only mu_y weight since
#    the right action preserves weight).
fs_a, xw_a = factors(n, m)
print(f'factors(n,m) = {fs_a}')
print(f'xw = {xw_a} (length {len(xw_a)})')

# Build matrix M (30 x 30) with entry M[w, v] = coefficient of w in a*v.
# i.e., columns indexed by input v, rows by output w.
import numpy as np
M = np.zeros((len(B), len(B)), dtype=np.int64)
for v in B:
    out = apply({v: 1}, fs_a)
    for w, c in out.items():
        assert wt(w) == mu_y, f'weight escape {v} -> {w}'
        M[idx[w], idx[v]] = c
print(f'||M||_0 = {int(np.count_nonzero(M))} nonzero entries')
print(f'rank(M) via numpy: {np.linalg.matrix_rank(M.astype(float))}')


def pibarw_matrix(red_word):
    """Build matrix of pibar_{s_{i_1}} * ... * pibar_{s_{i_k}} on mu_y-block.
    red_word is a list of generator indices in {1,...,N-1}. Right-action
    convention: v . pibar_{i_1} . pibar_{i_2} . ... (i.e., first operator
    applied is pibar_{i_1}). We APPLY as apply(v, [(i_1,1), (i_2,1), ...]).
    """
    M_u = np.zeros((len(B), len(B)), dtype=np.int64)
    fs = [(i, 1) for i in red_word]
    for v in B:
        out = apply({v: 1}, fs)
        for w, c in out.items():
            if wt(w) == mu_y:
                M_u[idx[w], idx[v]] = c
    return M_u


# -- Enumerate reduced words in S_6 up to length cutoff.
# Length(w) in S_6 is at most 15. We enumerate ALL reduced words, pruning
# non-reduced, and check matches.

def is_reduced(word):
    """Check a word is reduced in S_N by multiplying as permutations."""
    p = list(range(N))
    for i in word:
        p[i-1], p[i] = p[i], p[i-1]
    # Count inversions
    inv = sum(1 for a in range(N) for b in range(a+1, N) if p[a] > p[b])
    return inv == len(word)


# BFS over reduced words: group by permutation. Better: for each permutation
# in S_6, compute pibar matrix and compare to M (with sign). But S_6 has 720
# elements; each needs its full matrix.
#
# For efficiency, let's enumerate all 720 permutations of S_6, compute one
# reduced word per permutation via bubble sort, and check both +M_u and -M_u.

best = None  # (sign, length, reduced_word, permutation)

def red_word_from_perm(p):
    """Bubble sort to get a reduced word for permutation p (0-indexed one-line).
    Returns list of 1-indexed generator positions (meaning s_i)."""
    cur = list(p)
    ops = []
    while True:
        done = True
        for k in range(len(cur) - 1):
            if cur[k] > cur[k+1]:
                cur[k], cur[k+1] = cur[k+1], cur[k]
                ops.append(k + 1)
                done = False
                break
        if done:
            break
    # cur is now sorted. The applied swaps form a reduced word for p^{-1}...
    # we want w such that applying s_i from identity gives p. Reverse.
    return list(reversed(ops))


matches = []
t0 = time.time()
perms_checked = 0
for p in itertools.permutations(range(N)):
    red = red_word_from_perm(list(p))
    # Verify
    cur = list(range(N))
    for i in red:
        cur[i-1], cur[i] = cur[i], cur[i-1]
    assert tuple(cur) == tuple(p), f'red word check failed'
    M_u = pibarw_matrix(red)
    perms_checked += 1
    if np.array_equal(M_u, M):
        matches.append(('+1', len(red), red, p))
    if np.array_equal(M_u, -M):
        matches.append(('-1', len(red), red, p))

print(f'Checked {perms_checked} permutations in {time.time()-t0:.1f}s')
print(f'Found {len(matches)} exact matches (M = +/- pibar_u)')
for mt in matches[:5]:
    print(f'  sign={mt[0]} len={mt[1]} red_word={mt[2]} perm={mt[3]}')

if not matches:
    print('\nNo single-element 0-Hecke representation found.')
    print('Checking rank/span structure next.')

    # dim of span{ pibar_w . 1_{mu_y} : w in S_6 } restricted to mu_y block.
    # This is the image of the regular rep of H_N(0) projected to mu_y-block.
    # We stack the vec(M_u) for all 720 permutations and compute rank.
    vecs = []
    for p in itertools.permutations(range(N)):
        red = red_word_from_perm(list(p))
        M_u = pibarw_matrix(red)
        vecs.append(M_u.flatten())
    vecs = np.array(vecs, dtype=np.int64)
    print(f'Stacked matrix of shape {vecs.shape}')
    rank_H = np.linalg.matrix_rank(vecs.astype(float))
    print(f'dim span{{ pibar_w : w in S_6 }} on mu_y-block = {rank_H}')

    # Is M in that span?
    aug = np.vstack([vecs, M.flatten()[None, :]])
    rank_aug = np.linalg.matrix_rank(aug.astype(float))
    print(f'rank with M appended = {rank_aug}')
    if rank_aug == rank_H:
        print('M IS in the 0-Hecke span (but not as a single pibar_u).')
        # Find the shortest linear combination
    else:
        print('M is NOT in the 0-Hecke span!')
        print(f'Distance = {rank_aug - rank_H} extra dimension(s).')
