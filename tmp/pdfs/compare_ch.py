from pathlib import Path
import fitz, re,csv, numpy as np, hashlib
from PIL import Image
d=fitz.open('main.pdf');names=d.resolve_names()
def pix(p,z=1):
 return p.get_pixmap(matrix=fitz.Matrix(z,z)).samples
cover=fitz.open(next(Path('cover').glob('*.pdf')))
a=np.frombuffer(pix(d[0],2),dtype='uint8')
b=np.frombuffer(pix(cover[0],2),dtype='uint8')
print('Cover',a.shape,b.shape, np.mean(a!=b),np.mean(abs(a.astype(float)-b)))
def words(p):
 return [(round(x[0]-65.2 if x[0]>64 else x[0],1),x[4]) for x in p.get_text('words') if 59<x[1]<790]
for r in csv.DictReader(open('proof/chapters.tsv'),delimiter='\t'):
 n=r['chapter']
 c=fitz.open('build/part-'+n+'.pdf')
 first=int(r['first_pdf'])-1
 assert int(r['last_pdf'])==first+len(c)
 missing=[];md=0
 for k,p in enumerate(c):
  ref=d[first+k]
  a,b=words(p),words(ref)
  if [w for x,w in a]!=[w for x,w in b]:missing.append(first+k+1)
  else:
   dx=[x-y for (x,v),(y,t) in zip(a,b)]
   if dx:md=max(md,max(dx)-min(dx))
 print(n,'words differ',len(missing),missing[:10],'dx spread',round(md,1))
for k,v in names.items():
 if k.startswith('original.') and v['to'][1]<86:print('Low marker',k,v['page']+1)
