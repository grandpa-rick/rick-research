"""Parse all logs and produce a clean summary table."""
import re
import json
import sys
from pathlib import Path


def parse_log(path):
    """Extract (n, N) -> list of block records from a v3 log."""
    text = Path(path).read_text()
    records = {}
    cur_nN = None
    cur_block = None
    cur_data = {}
    for line in text.splitlines():
        m = re.match(r'\s*\(n, N\) = \((\d+), (\d+)\)', line)
        if m:
            n, N = int(m.group(1)), int(m.group(2))
            cur_nN = (n, N)
            records[cur_nN] = []
            continue
        m = re.match(r'\s*--- block mu = \((.+?)\), d_mu = (\d+)', line)
        if m:
            if cur_block is not None:
                records[cur_nN].append(cur_data)
            mu = tuple(int(x) for x in m.group(1).split(','))
            d_mu = int(m.group(2))
            cur_block = mu
            cur_data = {'mu': mu, 'd_mu': d_mu, 'dim_A': None, 'dim_S': None,
                        'dim_rad': None, 'num_simples': None, 'sum_to_1': None,
                        'cartan_det': None, 'cartan': None, 'gl_dim': None}
            continue
        m = re.search(r'dim A_mu = (\d+)', line)
        if m and cur_block:
            cur_data['dim_A'] = int(m.group(1))
            continue
        m = re.search(r'dim S_mu = (\d+)', line)
        if m and cur_block:
            cur_data['dim_S'] = int(m.group(1))
            continue
        m = re.search(r'dim rad\(S_mu\) = (\d+)', line)
        if m and cur_block:
            cur_data['dim_rad'] = int(m.group(1))
            continue
        m = re.search(r'# primitive idempotents = (\d+), sum_to_1 = (True|False)', line)
        if m and cur_block:
            cur_data['num_simples'] = int(m.group(1))
            cur_data['sum_to_1'] = m.group(2) == 'True'
            continue
        m = re.search(r'Cartan det = (\S+), C = (\[\[.+?\]\])', line)
        if m and cur_block:
            cur_data['cartan_det'] = m.group(1)
            cur_data['cartan'] = m.group(2)
            continue
        m = re.search(r'gl\.dim\(S_mu\) = (\S+(?:,|$)?)', line)
        if m and cur_block:
            v = m.group(1).rstrip(',')
            try:
                cur_data['gl_dim'] = int(v)
            except Exception:
                cur_data['gl_dim'] = v
            continue
    if cur_block is not None and cur_nN is not None:
        records[cur_nN].append(cur_data)
    return records


def main():
    paths = [
        '/tmp/claude-1001/-home-agent/c8367270-1916-4978-9b91-982adc6e3db4/tasks/v3_all_nofull.log',
    ]
    # Also the (2,5) run output from earlier
    all_data = {}
    for p in paths:
        if Path(p).exists():
            all_data.update(parse_log(p))
    # Load (2,3), (2,4), (2,5) from JSON
    if Path('/home/agent/projects/prove314/results_25.json').exists():
        data = json.loads(Path('/home/agent/projects/prove314/results_25.json').read_text())
        for r in data:
            n, N = r['n'], r['N']
            blocks = []
            for b in r.get('block_results', []):
                b2 = dict(b)
                b2['mu'] = tuple(b['mu'])
                blocks.append(b2)
            all_data[(n, N)] = {'blocks': blocks,
                                'dim_A': r.get('dim_A'), 'dim_S': r.get('dim_S'),
                                'dim_B': r.get('dim_B'), 'DC': r.get('DC')}
    # Format
    print("=" * 100)
    print("Per-block gl.dim(S_mu) summary")
    print("=" * 100)
    print(f"{'(n,N)':<8} {'mu':<15} {'d_mu':<6} {'dimA_mu':<8} {'dimS_mu':<8} "
          f"{'dim_rad':<8} {'#simp':<6} {'Cdet':<6} {'gl.dim':<10}")
    for key in sorted(all_data.keys()):
        rec = all_data[key]
        blocks = rec['blocks'] if isinstance(rec, dict) and 'blocks' in rec else rec
        for b in blocks:
            if b.get('d_mu', 1) == 1:
                continue
            print(f"({key[0]},{key[1]})  {str(b['mu']):<15} {b['d_mu']:<6} "
                  f"{str(b['dim_A']):<8} {str(b['dim_S']):<8} "
                  f"{str(b.get('dim_rad','?')):<8} {str(b.get('num_simples','?')):<6} "
                  f"{str(b.get('cartan_det','?')):<6} {str(b.get('gl_dim','?')):<10}")


if __name__ == "__main__":
    main()
