import os
import json, sys, subprocess
rs = [json.loads(l)['r'] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'results', 'table_q12_r10_all.jsonl'))]
sys.argv = ['symcheck.py'] + rs
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'symcheck.py')).read())
