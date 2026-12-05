"""Compile (once) and load the C libraries of this folder with ctypes. cc runs only when a library is missing or
older than its source; libraries go to build/ (not committed)."""
import ctypes, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
EXT = ".dylib" if sys.platform == "darwin" else ".so"

def load(name):
    src = os.path.join(HERE, name + ".c")
    lib = os.path.join(HERE, "build", "lib" + name + EXT)
    if not os.path.exists(lib) or os.path.getmtime(lib) < os.path.getmtime(src):
        os.makedirs(os.path.dirname(lib), exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(lib), suffix=EXT)
        os.close(fd)
        subprocess.run(["cc", "-O2", "-shared", "-fPIC", "-pthread", "-o", tmp, src], check=True)
        os.replace(tmp, lib)
    return ctypes.CDLL(lib)
