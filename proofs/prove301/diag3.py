"""Does a_{3,3}*1_{mu} equal -pibar_u GLOBALLY on V^{⊗N}?
Match at mu-block is cheap; test on full V^6 (729 words)."""
import sys, itertools, time
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act, w0word
import numpy as np

n, m = 3, 3
N = n + m
V = list(itertools.product(range(1, n + 1), repeat=N))
wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
fs_a, _ = factors(n, m)

def apply_a_1mu(mu, v):
    """a_{n,m} applied to 1_{mu}(v); 1_{mu} is the projection to mu-block."""
    if wt(v) != mu:
        return {}
    return apply({v: 1}, fs_a)

def apply_pibar(red_word, v):
    fs = [(i, 1) for i in red_word]
    return apply({v: 1}, fs)

# Test cases from diag2.py
cases = [
    ((1, 2, 3), '-1', [1, 2, 3, 4, 5, 4, 1]),
    ((1, 3, 2), '-1', [1, 2, 3, 4, 5, 4, 1]),
    ((2, 2, 2), '+1', [4, 5, 4, 1, 2, 1]),
]
for mu, sign, red in cases:
    print(f'\n--- mu={mu}, candidate sign={sign}, reduced_word={red}, ell={len(red)} ---')
    sign_val = 1 if sign == '+1' else -1
    disagree = 0
    for v in V:
        L = apply_a_1mu(mu, v)
        R = apply_pibar(red, v)
        # Compare sign*R with L: L = sign * R should hold
        diff = dict(L)
        for w, c in R.items():
            diff[w] = diff.get(w, 0) - sign_val * c
        diff = {w: c for w, c in diff.items() if c}
        if diff:
            disagree += 1
    print(f'  disagreement count on V^{N}: {disagree}/{len(V)}')

# So the match was only on the mu-block. In PROVE 300, the match was global.
# Now, the real question: what is a_{n,m}*1_{mu_y} where mu_y = (m+1,1,...,1) = (4,1,1)?
# At that weight, a vanishes entirely. So the "shuffle-long collapse" at (3,3) for the
# task's requested mu_y is TRIVIALLY = 0, which is -pibar_{identity} in a degenerate sense.

# But the natural PROVE 296 witness mu is (1,2,3), and there a_{n,m}*1_{mu} is nonzero
# and equals -pibar_u on the mu-block for a specific u. Let's check if GLOBALLY
# a_{n,m}*1_{mu=(1,2,3)} equals -pibar_u + (correction on other weights).

# But pibar_u preserves weight (right action), so it decomposes as a sum of block maps.
# So "a_{n,m}*1_{mu} = -pibar_u on mu-block + 0 elsewhere". The question is whether
# a_{n,m}*1_{mu} = -pibar_u*1_{mu} for the right u (global statement).
print('\n--- Global statement test: a_{3,3}*1_{mu} vs -pibar_u * 1_{mu} ---')
for mu, sign, red in cases:
    sign_val = 1 if sign == '+1' else -1
    disagree = 0
    for v in V:
        L = apply_a_1mu(mu, v)  # zero if wt(v) != mu
        # right-apply pibar_u then project? No: pibar_u * 1_{mu} means
        # first project to mu-block, then apply pibar_u.
        if wt(v) == mu:
            R = apply_pibar(red, v)
        else:
            R = {}
        diff = dict(L)
        for w, c in R.items():
            diff[w] = diff.get(w, 0) - sign_val * c
        diff = {w: c for w, c in diff.items() if c}
        if diff:
            disagree += 1
            if disagree <= 2:
                print(f'   disagreement at v={v}: diff={diff}')
    print(f'  mu={mu}: disagreement count with pibar_u*1_mu: {disagree}/{len(V)}')
