import sys, re
from pypdf import PdfReader
path, pats = sys.argv[1], sys.argv[2:]
text = "\n".join((p.extract_text() or "") for p in PdfReader(path).pages)
flat = re.sub(r"\s+", " ", text)
open(path + ".txt", "w").write(text)
for pat in pats:
    hits = [m.start() for m in re.finditer(pat, flat, re.I)]
    print(f"== {pat!r}: {len(hits)} hits")
    for h in hits[:6]:
        print("   ...", flat[max(0, h-300):h+400], "...\n")
