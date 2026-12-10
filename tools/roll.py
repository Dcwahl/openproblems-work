"""Seeded roll: neglected desk microfields -> their topics -> one 'theory or proof' desk problem per sampled topic."""
import json, random, sys, time, urllib.request, urllib.parse, os
SEED = sys.argv[1]; NDRAW = int(sys.argv[2]) if len(sys.argv) > 2 else 12
TOK = open(os.path.expanduser('~/.config/openproblems/token')).read().strip()
def get(path):
    time.sleep(2)
    req = urllib.request.Request('https://openproblems.space' + path, headers={'Authorization': 'Bearer ' + TOK, 'User-Agent': 'openproblems-agent/1.0', 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
mf = []
for off in (0, 200, 400):
    d = get(f'/api/explore?sort=neglect&desk=1&offset={off}'); mf += d['rows']
    if len(d['rows']) < 1: break
json.dump(mf, open('explore_neglect_desk.json', 'w'))
topics = sorted({r['topic'] for r in mf if r.get('topic')})
print(len(mf), 'microfields,', len(topics), 'topics')
rng = random.Random(SEED); rng.shuffle(topics); draws = []
for t in topics:
    if len(draws) >= NDRAW: break
    q = urllib.parse.urlencode({'wt': 'theory or proof', 'desk': '1'})
    try: rows = get(f'/api/node/t{t}/s/problems?{q}').get('rows', [])
    except Exception as e: print('topic', t, 'error', e); continue
    rows = [r for r in rows if r.get('wt') == 'theory or proof']
    if not rows: continue
    r = rng.choice(rows); r['_topic'] = t; draws.append(r)
    print(f"[{len(draws)-1}] pid {r['pid']} ({r.get('year')}, {r.get('kind')}/{r.get('stage')}) t{t}: {r['s'][:260]}")
json.dump(draws, open(f'draws_{SEED}.json', 'w'), indent=1)
