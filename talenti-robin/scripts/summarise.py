"""Summary table of a search JSON (same format as search.py prints)."""
import json, sys
res = json.load(open(sys.argv[1])); keys = []
for r in res:
    if (r['N'], r['shape']) not in keys: keys.append((r['N'], r['shape']))
for N, name in keys:
    rows = [r for r in res if r['N'] == N and r['shape'] == name]
    bp = max(rows, key=lambda r: r['point']); bc = max(rows, key=lambda r: r['conc']); bm = max(rows, key=lambda r: r['maxratio'])
    print('N=%2d %-12s point %+.2e (beta %.3g, sigma/V %.2f)  conc %+.2e (beta %.3g)  max-ratio %.4f (beta %.3g)'
          % (N, name, bp['point'], bp['beta'], bp['arg_point'], bc['conc'], bc['beta'], bm['maxratio'], bm['beta']))
print('runs:', len(res), '| max conc %+.2e | max max-ratio %.4f | runs with point > 0: %d' % (max(r['conc'] for r in res), max(r['maxratio'] for r in res), sum(r['point'] > 0 for r in res)))
