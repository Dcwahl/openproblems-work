import os
import sys
sys.argv = ['symcheck.py'] + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extra_sel.txt')).read().split()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'symcheck.py')).read())
