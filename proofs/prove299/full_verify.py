"""Verify T = -pibar_w on FULL V^N (not just B block). If true, this is the exact identity.

Note: T = a*1_{mu_n} is zero off B. If -pibar_w is also zero off B when acting (because
e.g. the reduced word structure forces killing on other weights), then the identity is
exact in H_N(0)-acting-on-V^N. Otherwise we only have equality as matrices restricted to B.
"""
import sys, itertools, time, numpy as np
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors

n, N = int(sys.argv[1]), int(sys.argv[2])
m = N - n
P = 1000000007

T0 = time.time()
W = list(itertools.product(range(1, n+1), repeat=N))
idx = {w: k for k, w in enumerate(W)}
nw = len(W)
wt = lambda w: tuple(w.count(c) for c in range(1, n+1))
mu_n = tuple(1 if c < n else 3 for c in range(1, n+1))
print(f'n={n} N={N} nw={nw}')

# Apply factors with bars (correct a) to each basis word w.
fs, _ = factors(n, m)

# Build T as full nw x nw matrix.
T = np.zeros((nw, nw), dtype=np.int64)
for w in W:
    i = idx[w]
    if wt(w) != mu_n:
        # T = a * 1_{mu_n}, which zeroes non-mu_n sources.
        continue
    v = apply({w: 1}, fs)
    for tgt, c in v.items():
        T[i, idx[tgt]] = c % P

# Build pibar_w_pred on FULL V^N using reduced word.
red_word = [g for g, b in fs]
first = list(range(n-1, N))
second = list(range(n-2, -1, -1))
w_pred = tuple(first + second)
print(f'w_pred={w_pred}, reduced_word={red_word}, len={len(red_word)}')

# pibar_i on V^N: nw x nw matrix.
Mi = []
for i in range(N-1):
    M = np.zeros((nw, nw), dtype=np.int64)
    for k, w in enumerate(W):
        if w[i] < w[i+1]:
            w2 = w[:i] + (w[i+1], w[i]) + w[i+2:]
            M[k, k] += 1
            M[k, idx[w2]] -= 1
    Mi.append(M)

R = np.eye(nw, dtype=np.int64)
for g in red_word:
    R = (R @ Mi[g-1]) % P
print(f'[{time.time()-T0:.2f}s] computed pibar_w_pred on full V^N')

diff = (T + R) % P
nd = int((diff != 0).sum())
print(f'T + pibar_w_pred nonzero entries (full): {nd}')
# Check: are nonzero entries only at (i,j) with wt(W[i])!=mu_n?
if nd > 0:
    # Analyze: which weights are involved?
    bad_src_wts = set()
    bad_tgt_wts = set()
    for i in range(nw):
        for j in range(nw):
            if diff[i,j] % P != 0:
                bad_src_wts.add(wt(W[i]))
                bad_tgt_wts.add(wt(W[j]))
    print(f'Bad source weights: {bad_src_wts}')
    print(f'Bad target weights: {bad_tgt_wts}')
    # Is pibar_w_pred nonzero on sources with weight != mu_n?
    # Equivalently: is R acting on v_u = 0 for u with wt(u) != mu_n?
    for u in W:
        if wt(u) == mu_n: continue
        row = R[idx[u]] % P
        if (row != 0).any():
            print(f'  Nonzero R[u] for u={u}, wt={wt(u)}, |supp|={int((row!=0).sum())}')
            break  # just one example
