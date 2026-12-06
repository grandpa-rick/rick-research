"""Verify the conjecture: a_{n,m} * 1_{mu_n} = - pibar_w on the mu_n-weight block, where
w = (n-1, n, ..., N-1, n-2, n-3, ..., 0) in 0-indexed one-line notation.

Takes n and N; computes both sides on the mu_n block only, compares mod P.
Fast even for (5,7).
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
wt = lambda w: tuple(w.count(c) for c in range(1, n+1))
mu_n = tuple(1 if c < n else 3 for c in range(1, n+1))
B = [w for w in W if wt(w) == mu_n]
idxB = {w: k for k, w in enumerate(B)}
nB = len(B)
print(f'[{time.time()-T0:.2f}s] n={n} N={N} nB={nB}')

# Target T on B block.
fs, _ = factors(n, m)
T_mat = np.zeros((nB, nB), dtype=np.int64)
for w in B:
    v = apply({w: 1}, fs)
    for tgt, c in v.items():
        T_mat[idxB[w], idxB[tgt]] = c % P
print(f'[{time.time()-T0:.2f}s] T built, nnz={int((T_mat%P!=0).sum())}')

# Build predicted permutation w_pred (0-indexed one-line).
first = list(range(n-1, N))        # (n-1, n, ..., N-1)
second = list(range(n-2, -1, -1))  # (n-2, ..., 0)
w_pred = tuple(first + second)
print(f'w_pred = {w_pred}')

# Reduced word: the generator sequence in fs (ignoring bars).
red_word = [g for g, b in fs]
# Verify: product of s_g acting on identity = w_pred.
check_perm = list(range(N))
for g in red_word:
    i = g - 1
    check_perm[i], check_perm[i+1] = check_perm[i+1], check_perm[i]
assert tuple(check_perm) == w_pred, (check_perm, w_pred)
print(f'red_word of length {len(red_word)} matches w_pred.')

# Compute pibar_w_pred on the B block using the reduced word, pibar-generators.
# pibar_i on v_w in B: if w_i<w_{i+1}, v_w -> v_w - v_{ws_i}; else 0.
# Build M_i and multiply.
Mi = []
for i in range(N-1):
    M = np.zeros((nB, nB), dtype=np.int64)
    for k, w in enumerate(B):
        if w[i] < w[i+1]:
            w2 = w[:i] + (w[i+1], w[i]) + w[i+2:]
            M[k, k] += 1
            M[k, idxB[w2]] -= 1
    Mi.append(M)
print(f'[{time.time()-T0:.2f}s] built Mi generators (nB={nB})')

# pibar_{w_pred} = prod of M_{g} along red_word (right action convention).
R = np.eye(nB, dtype=np.int64)
for g in red_word:
    R = (R @ Mi[g-1]) % P
print(f'[{time.time()-T0:.2f}s] computed pibar_w_pred on B')

# Compare T_mat vs -R mod P.
diff = (T_mat + R) % P
nd = int((diff != 0).sum())
print(f'T + pibar_w_pred nonzero entries: {nd} (should be 0 for conjecture T = -pibar_w_pred)')
if nd == 0:
    print(f'CONJECTURE HOLDS at (n={n}, N={N}).')
else:
    print(f'CONJECTURE FAILS at (n={n}, N={N}).')
    # Try other signs just in case
    for sgn in [+1]:
        d = (T_mat - sgn * R) % P
        print(f'  T - {sgn}*pibar_w_pred nnz:', int((d!=0).sum()))
