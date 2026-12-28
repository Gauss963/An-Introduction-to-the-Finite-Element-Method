from PIL import Image,ImageOps
from pathlib import Path
q=Path('tmp/pdfs');(q/'slices').mkdir(exist_ok=True);(q/'ocr2').mkdir(exist_ok=True)
lst=[]
for line in (q/'progress').read_text().splitlines():
 if ' length ' not in line:continue
 n=int(line.split()[0])
 im=Image.open(q/f'source/{n:03}.jpg')
 for j,(a,b) in enumerate([(40,500),(420,980),(900,1350)]):
  k=10*n+j
  ImageOps.expand(im.crop((42,a,im.width-37,min(b,im.height))),20,255).save(q/f'slices/{k}.jpg',quality=98)
  lst.append(k)
s=(q/'scan.py').read_text().replace('/pages','/ocr2').replace('source/','slices/').replace('[*range(13,762),*range(1,13)]',repr(lst)).replace('5800','3200').replace('temperature=0','temperature=0.12,repeat_penalty=1.04')
(q/'redo.py').write_text(s)
(q/'startredo').write_text((q/'startocr').read_text().replace('server.log','redolog').replace('scan.py','redo.py').replace('/progress','/redoprogress'))
