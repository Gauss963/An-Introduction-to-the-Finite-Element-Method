import fitz,sys,numpy as np
from pathlib import Path
dest=Path(sys.argv[1])
a=fitz.open('main.pdf');b=fitz.open(dest/'main.pdf')
print(len(a),len(b),a.get_toc()==b.get_toc(),a.resolve_names()==b.resolve_names())
for n,(u,v) in enumerate(zip(a,b),1):
 if u.get_text()!=v.get_text():print('text',n)
 if u.get_pixmap().samples!=v.get_pixmap().samples:
  x,y=[np.frombuffer(p.get_pixmap().samples,dtype=np.uint8).reshape(p.get_pixmap().height,-1,3) for p in [u,v]]
  d=np.abs(x.astype(int)-y)
  j,i=np.where(d.max(-1)>0)
  print(n,d.max(),len(j),(i.min(),j.min(),i.max(),j.max()),d.mean())
for p in [Path('compare.html'),*Path('proof').glob('*.tsv')]:
 if p.read_bytes()!=(dest/p).read_bytes():print('diff',p)
