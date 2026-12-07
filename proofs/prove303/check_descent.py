"""Check at each step whether the current state is killed by the NEXT generator
via universal-descent (every term individually descent/equal at that position)
or via signed-sum cancellation."""
import sys
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import act, w0word

def fs_I2(n, m):
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    return ([(i, 1) for i in w0word(1, n-1)]
          + [(n, 1)]
          + [(i, 1) for i in w0word(n+1, n+m-1)]
          + [(i, 1) for i in xw])


def is_descent(w, i_1indexed):
    """Position i (1-indexed): check w[i] >= w[i+1]."""
    return w[i_1indexed - 1] >= w[i_1indexed]


def kill_analysis(v_mu, n, m):
    fs = fs_I2(n, m)
    vec = {v_mu: 1}
    for idx, (i, b) in enumerate(fs):
        vec = act(vec, i, b)
        if not vec:
            print(f"  step {idx+1} (s_{i}): KILLED")
            break
        if idx + 1 < len(fs):
            next_gen, _ = fs[idx + 1]
            desc_all = all(is_descent(w, next_gen) for w in vec)
            print(f"  step {idx+1} (s_{i}): |supp|={len(vec)}, next s_{next_gen}: universal-descent?={desc_all}")


def main():
    for (n, m, v_mu) in [
        (4, 3, (1,2,3,4,2,3,4)),
        (5, 3, (1,2,3,4,5,3,4,5)),
        (5, 3, (1,2,3,4,5,2,3,5)),
        (5, 4, (1,2,3,4,5,2,3,4,5)),
        (6, 4, (1,2,3,4,5,6,3,4,5,6)),
    ]:
        print(f"=== (n,m)=({n},{m}), v_mu={v_mu} ===")
        kill_analysis(v_mu, n, m)
        print()


if __name__ == "__main__":
    main()
