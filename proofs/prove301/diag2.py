"""Diagnostic at (n,m)=(3,3) with CORRECT weight mu = (1^L, 2^{m-2}, 3) = (1,2,3)
(letter 1 once, letter 2 twice, letter 3 three times). This is the PROVE 296/297
B-half witness convention.

Compute M = a_{n,m}*1_{mu} on the mu-block (60-dim). Then search over all
reduced words w in S_6 (= all 720 permutations) for u with M == +/- pibar_u.

If no match: also enumerate reduced words of length up to 12 and try linear
combinations of short 0-Hecke generators.
"""
import sys, itertools, time
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act, w0word
import numpy as np

n, m = 3, 3
N = n + m  # 6

# Three candidate mus
for mu in [(1, 2, 3), (1, 3, 2), (2, 2, 2), (4, 1, 1), (1, 1, 4)]:
    print(f'\n========== mu = {mu} ==========')
    V = list(itertools.product(range(1, n + 1), repeat=N))
    wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
    B = [v for v in V if wt(v) == mu]
    if len(B) == 0:
        print(f'  |B|=0, skip')
        continue
    idx = {v: k for k, v in enumerate(B)}
    fs_a, _ = factors(n, m)
    # Build M for the mu-block
    M = np.zeros((len(B), len(B)), dtype=np.int64)
    for v in B:
        out = apply({v: 1}, fs_a)
        for w, c in out.items():
            if wt(w) == mu:
                M[idx[w], idx[v]] = c
    nz = int(np.count_nonzero(M))
    rk = int(np.linalg.matrix_rank(M.astype(float)))
    print(f'  |B|={len(B)}, nonzero entries of M = {nz}, rank(M) = {rk}')
    if nz == 0:
        print(f'  M = 0 on this block; skip searches')
        continue
    # Show support
    rowsN = [B[i] for i in range(len(B)) if np.any(M[i])]
    colsN = [B[j] for j in range(len(B)) if np.any(M[:,j])]
    print(f'  Support: {len(rowsN)} nonzero rows, {len(colsN)} nonzero cols')
    print(f'  nonzero cols (input words, they are the source): {[tuple(c) for c in colsN]}')
    # Full nonzero entries
    coeffs = sorted(set(M[M!=0].tolist()))
    print(f'  distinct nonzero coefficients: {coeffs}')
    # Rows (output words)
    row_keys = [tuple(r) for r in rowsN]
    print(f'  nonzero rows (output words): {row_keys[:10]}{"..." if len(row_keys)>10 else ""}')

    # Search over all 720 permutations of S_6 for a match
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
    def pibarw_matrix(red_word):
        Mu = np.zeros((len(B), len(B)), dtype=np.int64)
        fs = [(i, 1) for i in red_word]
        for v in B:
            out = apply({v: 1}, fs)
            for w, c in out.items():
                if wt(w) == mu:
                    Mu[idx[w], idx[v]] = c
        return Mu

    t0 = time.time()
    matches = []
    shortest_plus, shortest_minus = None, None
    for p in itertools.permutations(range(N)):
        red = red_word_from_perm(list(p))
        Mu = pibarw_matrix(red)
        if np.array_equal(Mu, M):
            matches.append(('+1', len(red), red, p))
            if shortest_plus is None or len(red) < shortest_plus[0]:
                shortest_plus = (len(red), red, p)
        if np.array_equal(Mu, -M):
            matches.append(('-1', len(red), red, p))
            if shortest_minus is None or len(red) < shortest_minus[0]:
                shortest_minus = (len(red), red, p)
    print(f'  checked 720 permutations in {time.time()-t0:.1f}s')
    print(f'  matches: {len(matches)}')
    if shortest_plus: print(f'    shortest M=+pibar_u: len={shortest_plus[0]}, red={shortest_plus[1]}, perm={shortest_plus[2]}')
    if shortest_minus: print(f'    shortest M=-pibar_u: len={shortest_minus[0]}, red={shortest_minus[1]}, perm={shortest_minus[2]}')

    if not matches:
        print('  No single 0-Hecke element matches M. Checking 0-Hecke span.')
        vecs = []
        for p in itertools.permutations(range(N)):
            red = red_word_from_perm(list(p))
            Mu = pibarw_matrix(red)
            vecs.append(Mu.flatten())
        V_stack = np.array(vecs, dtype=np.int64)
        r_H = np.linalg.matrix_rank(V_stack.astype(float))
        aug = np.vstack([V_stack, M.flatten()[None, :]])
        r_aug = np.linalg.matrix_rank(aug.astype(float))
        print(f'  dim span{{pibar_w on mu-block}} = {r_H}, with M appended = {r_aug}')
        if r_H == r_aug:
            print('  => M IS in span. Not a SINGLE pibar_u, but a sum. Looking for minimal sum size...')
            # Solve: find min number of pibar_u needed. This is a sparsity problem;
            # we do a simple greedy over top-ranked (short length) basis elements.
            # Efficient enough test: for k = 1..6, check all combos of k permutations.
        else:
            print(f'  => M NOT in 0-Hecke span. Extra dim = {r_aug - r_H}')
