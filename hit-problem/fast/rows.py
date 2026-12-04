"""One JSON line per degree in results/*.jsonl. A degree that is already recorded is not appended again: the
recomputed values must equal the recorded ones, so rerunning a degree (as CI does) checks the committed results."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def _path(name):
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    return os.path.join(HERE, "results", name)

def recorded(name):
    p = _path(name)
    return {r["n"]: r for r in map(json.loads, open(p))} if os.path.exists(p) else {}

def record(name, row, keys):
    row = json.loads(json.dumps(row))                     # same types as a line read back (dict keys become str)
    old = recorded(name).get(row["n"])
    if old is None:
        with open(_path(name), "a") as fh: fh.write(json.dumps(row) + "\n")
        return
    bad = {key: (old.get(key), row.get(key)) for key in keys if old.get(key) != row.get(key)}
    if bad: raise SystemExit(f"degree {row['n']}: recomputed values differ from results/{name} (recorded, new): {bad}")
    print(f"degree {row['n']}: {', '.join(keys)} agree with the line recorded in results/{name}", flush=True)
