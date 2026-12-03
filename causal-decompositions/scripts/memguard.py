"""Abort the process if its peak resident memory exceeds LIMIT bytes.

Imported for its side effect by the heavier scripts, so that a mistake in an array size cannot exhaust the
machine's memory. ru_maxrss is reported in bytes on macOS and in KiB on Linux."""
import os, resource, sys, threading, time
LIMIT = float(os.environ.get('MEMGUARD_LIMIT', 1.5e9))
_SCALE = 1 if sys.platform == 'darwin' else 1024
def _watch():
    while True:
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * _SCALE
        if rss > LIMIT:
            print(f'MEMORY GUARD: peak RSS {rss/1e9:.2f} GB > {LIMIT/1e9:.1f} GB, aborting', flush=True); os._exit(3)
        time.sleep(0.2)
threading.Thread(target=_watch, daemon=True).start()
