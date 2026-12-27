from pathlib import Path
import fitz,glob,sys
from collections import Counter
d=fitz.open(glob.glob('An*.pdf')[0])
t=Counter()
for n,p in enumerate(d,1):
 a=p.get_images()
 if not a:print(n,'none');continue
 im=d.extract_image(a[0][0])
 t[(im['width'],im['height'],im['ext'])]+=1
 Path(f'tmp/pdfs/source/{n:03}.jpg').write_bytes(im['image'])
print(t.most_common(20))
