"""Independent cold-read of PROVE 299 claim.

Claim: let n>=2, N=n+2, mu_n=(1,...,1,3). Let T = a_{n,2} * 1_{mu_n} with factors
from scope297/common.py.  Let w be the (3,n-1)-shuffle long element in S_N:
0-indexed one-line w = (n-1, n, n+1, n-2, n-3, ..., 0).
Then T = - pibar_w as operators on V^{⊗N} (not just on the mu_n block).

Independent impl: pibar matrix built directly via scope297.common.act (bar=1),
not from the agent's precomputed Mi.  T built by applying factors() to the
*characteristic* of mu_n, i.e., T acts as a_{n,m} on mu_n-vectors and as 0 on
all other weights by projection 1_{mu_n}.  We then verify on *all* V^{⊗N} basis
vectors.
"""
import sys, itertools, time
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act

def run(n, N):
    m = N - n
    print(f'\n=== (n,N)=({n},{N}), m={m} ===')
    t0 = time.time()
    V = list(itertools.product(range(1, n+1), repeat=N))
    wt = lambda w: tuple(w.count(c) for c in range(1, n+1))
    mu_n = tuple(1 if c < n else 3 for c in range(1, n+1))
    print(f'  |V|={len(V)}, mu_n={mu_n}')

    # Shuffle-long w in S_N (0-indexed one-line).
    # Top 3 slots: (n-1, n, n+1) increasing; bottom n-1 slots: (n-2, ..., 0) decreasing.
    top = list(range(n-1, n+2))         # length 3, values n-1,n,n+1 -- these are the 3 largest since N=n+2
    bot = list(range(n-2, -1, -1))      # length n-1
    w_perm = tuple(top + bot)
    print(f'  w_perm = {w_perm} (length-check via inversions)')

    # Count inversions of w_perm; that is its Coxeter length.
    invs = sum(1 for i in range(N) for j in range(i+1, N) if w_perm[i] > w_perm[j])
    print(f'  inv(w) = {invs}')

    # Build one reduced word for w_perm by bubble-sort (right-mult by s_i that
    # decreases inversions).  Then build pibar_w by apply() with (i,1) sequence.
    cur = list(w_perm)
    red_word = []
    while True:
        # Find adjacent inversion from left; right-multiply by s_k (positions k,k+1).
        done = True
        for k in range(N-1):
            if cur[k] > cur[k+1]:
                cur[k], cur[k+1] = cur[k+1], cur[k]
                # s_k in 0-index corresponds to generator (k+1) in common.py (1-indexed i).
                red_word.append(k+1)
                done = False
                break
        if done:
            break
    assert tuple(cur) == tuple(sorted(w_perm))
    # But that gave us word with cur = e; we want reduced word of w = s_{i1} s_{i2} ... s_{ik}.
    # The right-mult sort: w * s_{i1} * s_{i2} * ... * s_{ik} = e, so w = s_{ik} ... s_{i1}.
    red_word_w = list(reversed(red_word))
    assert len(red_word_w) == invs
    # Sanity: build w from red_word_w acting on identity by right-mult.
    chk = list(range(N))
    for i in red_word_w:
        pos = i - 1
        chk[pos], chk[pos+1] = chk[pos+1], chk[pos]
    assert tuple(chk) == w_perm, (chk, w_perm)
    print(f'  reduced word for w (1-indexed): {red_word_w}')

    # Build pibar_w as a dict-of-dicts: for each basis word v in V, compute v . pibar_w.
    # Then T as well.  Compare entrywise.
    fs_pibarw = [(i, 1) for i in red_word_w]

    fs_a, _ = factors(n, m)
    print(f'  factors(n,m) = {fs_a}')
    print(f'  bar-stripped sequence of factors = {[g for g,b in fs_a]}')

    # Independent reduced-word check: bar-stripped factors should give w.
    bar_stripped = [g for g, b in fs_a]
    chk2 = list(range(N))
    for i in bar_stripped:
        pos = i - 1
        chk2[pos], chk2[pos+1] = chk2[pos+1], chk2[pos]
    match = tuple(chk2) == w_perm
    print(f'  bar-stripped length = {len(bar_stripped)}, inv(w) = {invs}, match w_perm? {match}')
    print(f'  bar-stripped product acting on identity = {tuple(chk2)}')

    # Compute T|v  for v in V: T = a*1_{mu_n}, so T|v = apply(v, fs_a) if wt(v)==mu_n else 0.
    # Compute R|v for v in V where R = pibar_w.
    # Check that T + R = 0 as operators (every basis vector gives zero sum).
    bad = 0
    bad_example = None
    for v in V:
        # T|v
        if wt(v) == mu_n:
            Tv = apply({v: 1}, fs_a)
        else:
            Tv = {}
        # R|v = v . pibar_w
        Rv = apply({v: 1}, fs_pibarw)
        # Sum
        s = dict(Rv)
        for tgt, c in Tv.items():
            s[tgt] = s.get(tgt, 0) + c
        s = {k: c for k, c in s.items() if c}
        if s:
            bad += 1
            if bad_example is None:
                bad_example = (v, dict(Tv), dict(Rv), s)
    print(f'  T + pibar_w: {bad} basis vectors with nonzero image (expected 0)')
    if bad_example:
        v, Tv, Rv, s = bad_example
        print(f'  first bad v={v}: T|v={Tv}, pibar_w|v={Rv}, sum={s}')
    print(f'  [{time.time()-t0:.2f}s]')
    return bad, (len(bar_stripped), invs, match)


if __name__ == '__main__':
    r24 = run(2, 4)
    r35 = run(3, 5)
    print('\n=== SUMMARY ===')
    print(f'(2,4): T + pibar_w nnz basis images = {r24[0]} (expected 0)')
    print(f'(3,5): T + pibar_w nnz basis images = {r35[0]} (expected 0)')
    print(f'(3,5) bar-stripped factors: length={r35[1][0]}, inv(w)={r35[1][1]}, matches w? {r35[1][2]}')
