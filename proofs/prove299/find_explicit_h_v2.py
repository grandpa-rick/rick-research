"""Find EXPLICIT h = sum c_w pibar_w = T = a_{n,m}*1_{mu_n}, restricted to the mu_n-weight block.

Since T is zero outside (mu_n, mu_n) block and pibar_w preserves weight, we can
restrict A_mat to columns (i,j) with wt(W[i])==mu_n AND wt(W[j])==mu_n.
This reduces column count from nw^2 to |B|^2 where B = {w: wt(w)==mu_n}.
For (4,6): |B| = 6!/3! = 120, so matrix is 720 x 14400 (~83 MB int64).
For (5,7): |B| = 7!/3! = 840, so matrix is 5040 x 705600 (~28 GB) -- still too big.
"""
import sys, itertools, time, json, numpy as np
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
B = [w for w in W if wt(w) == mu_n]
idxB = {w: k for k, w in enumerate(B)}
nB = len(B)
print(f'[{time.time()-T0:.2f}s] n={n} N={N} nw={nw} nB={nB} mu_n={mu_n}')

# Target T as dict (source B-idx, target B-idx) -> coeff
fs, _ = factors(n, m)
print(f'fs={fs}')

T_row = np.zeros(nB * nB, dtype=np.int64)
for w in B:
    i = idxB[w]
    v = apply({w: 1}, fs)
    for tgt, c in v.items():
        j = idxB[tgt]
        T_row[i * nB + j] = c % P

print(f'[{time.time()-T0:.2f}s] built T; nnz(T_row)={int((T_row % P != 0).sum())}')

# Enumerate all permutations in S_N via BFS, computing pibar_w action ON B only.
# For each w, pibar_w is a nB x nB matrix. We store rows (120 or 720 of them).
# Build pibar_i as nB x nB matrix (sparse via dense int8 ok, nB<=840):
perm0 = tuple(range(N))

# For each i in 0..N-2, Mi[i][src_B, tgt_B] = coeff of v_tgt in v_src.pibar_i.
# v_w.pibar_i = v_w - v_{w s_i} if w_i<w_{i+1} else 0. And w s_i has same weight as w.
Mi = []
for i in range(N-1):
    M = np.zeros((nB, nB), dtype=np.int64)
    for k, w in enumerate(B):
        if w[i] < w[i+1]:
            w2 = w[:i] + (w[i+1], w[i]) + w[i+2:]
            M[k, k] += 1
            M[k, idxB[w2]] -= 1
    Mi.append(M)
print(f'[{time.time()-T0:.2f}s] built pibar generators restricted to B')

# BFS: build pibar_u (nB x nB int64) for each u in S_N.
pibar = {perm0: np.eye(nB, dtype=np.int64)}
order = [perm0]
fr = [perm0]
while fr:
    nxt = []
    for u in fr:
        for i in range(N-1):
            if u[i] < u[i+1]:
                v = u[:i] + (u[i+1], u[i]) + u[i+2:]
                if v not in pibar:
                    pibar[v] = (pibar[u] @ Mi[i]) % P
                    order.append(v)
                    nxt.append(v)
    fr = nxt
print(f'[{time.time()-T0:.2f}s] built {len(pibar)} pibar_w matrices (restricted)')

perms = order
n_perms = len(perms)
D = nB * nB
A_mat = np.zeros((n_perms, D), dtype=np.int64)
for k, w in enumerate(perms):
    A_mat[k] = pibar[w].reshape(-1) % P
# Free memory
pibar = None
print(f'[{time.time()-T0:.2f}s] built A_mat shape={A_mat.shape}')

# Row-reduce; track coefficient of target row.
C = np.eye(n_perms, dtype=np.int64)
g = np.zeros(n_perms, dtype=np.int64)
target = T_row.copy() % P

def inv_mod(a, P=P): return pow(int(a) % P, P-2, P)

Ar = A_mat.copy()
rank = 0
for c in range(D):
    if rank == n_perms: break
    col = Ar[rank:, c] % P
    nz = np.nonzero(col)[0]
    if len(nz) == 0: continue
    j = rank + int(nz[0])
    if j != rank:
        Ar[[rank, j]] = Ar[[j, rank]]
        C[[rank, j]] = C[[j, rank]]
    inv = inv_mod(Ar[rank, c])
    Ar[rank] = (Ar[rank] * inv) % P
    C[rank] = (C[rank] * inv) % P
    tcoef = int(target[c]) % P
    if tcoef:
        target = (target - tcoef * Ar[rank]) % P
        g = (g + tcoef * C[rank]) % P
    for r in range(n_perms):
        if r != rank:
            f = int(Ar[r, c]) % P
            if f:
                Ar[r] = (Ar[r] - f * Ar[rank]) % P
                C[r] = (C[r] - f * C[rank]) % P
    rank += 1
    if rank % 100 == 0:
        print(f'  [{time.time()-T0:.2f}s] rank={rank}')

residual = int((target % P != 0).sum())
print(f'[{time.time()-T0:.2f}s] rank(A on B)={rank}, residual target nnz after reduction={residual}')

if residual != 0:
    print('ERROR: target not in row-space of A (restricted to B)!')
    sys.exit(1)

c_coeffs = g % P
nnz = int((c_coeffs != 0).sum())
print(f'nonzero coefficients: {nnz} / {n_perms}')

def small(v):
    v = int(v) % P
    if v > P // 2: return v - P
    return v

solution = {}
for k, w in enumerate(perms):
    v = int(c_coeffs[k])
    if v != 0:
        solution[str(w)] = small(v)

# verify
check = np.zeros(D, dtype=np.int64)
for k, w in enumerate(perms):
    v = int(c_coeffs[k])
    if v != 0:
        check = (check + v * A_mat[k]) % P
diff = int(((check - T_row) % P != 0).sum())
print(f'verification diff nnz: {diff}')

def descents(w):
    return tuple(i+1 for i in range(len(w)-1) if w[i] > w[i+1])
def length(w):
    return sum(1 for i in range(len(w)) for j in range(i+1, len(w)) if w[i] > w[j])

length_hist = {}
desc_hist = {}
val_hist = {}
for k, w in enumerate(perms):
    v = int(c_coeffs[k])
    if v != 0:
        L = length(w)
        length_hist[L] = length_hist.get(L, 0) + 1
        D_ = descents(w)
        desc_hist[D_] = desc_hist.get(D_, 0) + 1
        sv = small(v)
        val_hist[sv] = val_hist.get(sv, 0) + 1

print(f'Length hist: {sorted(length_hist.items())}')
print(f'Descent-set hist:')
for d, ct in sorted(desc_hist.items()):
    print(f'  {d}: {ct}')
print(f'Value hist: {sorted(val_hist.items())}')
for w, c in sorted(solution.items(), key=lambda kv: (sum(1 for i in range(len(eval(kv[0])))-1 for j in range(i+1, len(eval(kv[0]))) if eval(kv[0])[i]>eval(kv[0])[j]) if False else 0, kv[0])):
    print(f'  {w}: {c}')

with open(f'/home/agent/projects/proofs/prove299/h_{n}_{N}.json', 'w') as f:
    json.dump(solution, f, indent=1)
print(f'[{time.time()-T0:.2f}s] saved h_{n}_{N}.json with {nnz} nonzero entries')
