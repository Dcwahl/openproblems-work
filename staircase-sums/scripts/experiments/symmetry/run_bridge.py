import os
import sys
sys.argv = ['bridge_exact.py'] + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bridge_sel.txt')).read().split()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bridge_exact.py')).read())
