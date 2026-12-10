"""Compare predicted vs observed Cartan when both are available."""
from __future__ import annotations
import json
import sys
from pathlib import Path


def compare_file(obs_path, pred_path):
    obs = json.loads(Path(obs_path).read_text())
    pred = json.loads(Path(pred_path).read_text())

    assert obs['n'] == pred['n'] and obs['N'] == pred['N']
    n, N = obs['n'], obs['N']

    obs_alphas = [tuple(a) for a in obs['alphas']]
    pred_alphas = [tuple(a) for a in pred['alphas']]
    obs_C = obs['cartan']
    pred_C = pred['cartan']

    # Check alphas match (same set, same order)
    if set(obs_alphas) != set(pred_alphas):
        print(f"(n,N)=({n},{N}): alphas differ")
        return False

    # Reorder pred to match obs
    pred_idx = {a: i for i, a in enumerate(pred_alphas)}

    ok = True
    diffs = []
    r = len(obs_alphas)
    for i in range(r):
        for j in range(r):
            pi = pred_idx[obs_alphas[i]]
            pj = pred_idx[obs_alphas[j]]
            if obs_C[i][j] != pred_C[pi][pj]:
                ok = False
                diffs.append((obs_alphas[i], obs_alphas[j], obs_C[i][j], pred_C[pi][pj]))
    if ok:
        print(f"(n,N)=({n},{N}): ✓ All {r*r} entries match prediction")
    else:
        print(f"(n,N)=({n},{N}): ✗ {len(diffs)} entries differ")
        for a, b, o, p in diffs[:5]:
            print(f"  C[{a},{b}] obs={o} pred={p}")
    return ok


if __name__ == "__main__":
    pairs = [
        ('cartan_2_6.json', 'cartan_2_6_predicted.json'),
        ('cartan_3_5.json', 'cartan_3_5_predicted.json'),
        ('cartan_4_4.json', 'cartan_4_4_predicted.json'),
    ]
    base = Path('/home/agent/projects/proofs/prove309/')
    for obs, pred in pairs:
        o = base / obs
        p = base / pred
        if not o.exists():
            print(f"[skip] {obs} not computed yet")
            continue
        if not p.exists():
            print(f"[skip] {pred} not computed yet")
            continue
        compare_file(str(o), str(p))
