"""Scan: at (n,m)=(3,3), identify which weight mu gives a nonzero
a_{n,m}*1_{mu} and compute its matrix / 0-Hecke representability."""
import sys, itertools, time
from collections import defaultdict
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act, w0word
import numpy as np

n, m = 3, 3
N = n + m
V = list(itertools.product(range(1, n + 1), repeat=N))
wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
mus = sorted({wt(v) for v in V})
print(f'All weights of V^{N}: {mus}')

fs_a, xw_a = factors(n, m)
print(f'factors(3,3) = {fs_a}')
print(f'xw = {xw_a}')

# For each mu, apply a_{n,m} to every mu-word and see if anything survives
for mu in mus:
    B_mu = [v for v in V if wt(v) == mu]
    nonzero = 0
    tot_terms = 0
    for v in B_mu:
        out = apply({v: 1}, fs_a)
        if out:
            nonzero += 1
            tot_terms += len(out)
    print(f'  mu={mu}: |B|={len(B_mu)}, a nonzero on {nonzero} words, total output terms {tot_terms}')
