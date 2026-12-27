from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
q=Path('tmp/pdfs')
def go(i):
 t=q/f'layer/{i:03}.tsv'
 if t.exists():return
 out=subprocess.check_output(['tesseract',str(q/f'source/{i:03}.jpg'),'stdout','-l','eng','tsv'],stderr=subprocess.DEVNULL)
 d={}
 for row in out.decode().splitlines()[1:]:
  vals=row.split('\t',11)
  if len(vals)<12 or not vals[-1].strip():continue
  x,y,u,v=map(int,vals[6:10]);r=x+u;s=y+v;k=tuple(vals[1:5])
  l=d.setdefault(k,[x,y,r,s,''])
  l[:]=[min(l[0],x),min(l[1],y),max(l[2],r),max(l[3],s),(l[4]+' '+vals[-1]).strip()]
 t.with_suffix('.txt').write_text('\n'.join(l[-1] for l in d.values()))
 t.write_bytes(out)
 if i%20==0:print(i,flush=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(go,[*range(1,40),*range(753,763),*range(40,753)]))
