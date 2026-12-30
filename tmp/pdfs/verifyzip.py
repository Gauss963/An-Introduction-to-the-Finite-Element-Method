import fitz,sys
from pathlib import Path
dest=Path(sys.argv[1])
a=fitz.open('main.pdf');b=fitz.open(dest/'main.pdf')
assert len(a)==len(b)
assert a.get_toc()==b.get_toc()
assert a.resolve_names()==b.resolve_names()
for n,(u,v) in enumerate(zip(a,b),1):
 assert u.get_text()==v.get_text(),n
 assert u.get_pixmap().samples==v.get_pixmap().samples,n
for p in [Path('compare.html'),*Path('proof').glob('*.tsv')]:
 assert p.read_bytes()==(dest/p).read_bytes(),p
print(len(a),'pages match at 72 dpi, full text, bookmarks, anchors, HTML and TSV all match')
