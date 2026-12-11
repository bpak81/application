"""Usage: python3 merge.py <base.pdf> <out.pdf> <page>=<overlay.pdf> ...
Stamps each overlay onto the given 1-based page of base."""
import sys
from pypdf import PdfReader, PdfWriter

base, out, *pairs = sys.argv[1:]
w = PdfWriter(clone_from=PdfReader(base))
for pair in pairs:
    n, ov = pair.split('=')
    w.pages[int(n) - 1].merge_page(PdfReader(ov).pages[0])
w.write(out)
