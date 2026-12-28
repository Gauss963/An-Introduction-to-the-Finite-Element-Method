from pathlib import Path
import base64, fitz,requests,time,sys,threading
from concurrent.futures import ThreadPoolExecutor
fitz.TOOLS.mupdf_display_errors(False)
out=Path('tmp/pdfs/ocr2')
from queue import Queue
from collections import Counter
def read(n):
 f=out/f'{n:03}.html'
 if f.exists():return
 start=time.time()
 for rep in range(3):
  try:
   data=base64.b64encode((out.parent/f'slices/{n:03}.jpg').read_bytes()).decode()
   content=[dict(type='image_url',image_url=dict(url='data:image/jpeg;base64,'+data)),dict(type='text',text='OCR this image to HTML. Each block is a div with data-label and data-bbox (x0 y0 x1 y1, normalized 0-1000).')]
   res=requests.post('http://127.0.0.1:58749/v1/chat/completions',json=dict(messages=[dict(role='user',content=content)],temperature=0.12,repeat_penalty=1.04,max_tokens=3200),timeout=540)
   res.raise_for_status()
   item=res.json()['choices'][0];s=item['message']['content']
   if '<div' not in s:raise RuntimeError('bad html')
   print(n,len(s),item['finish_reason'],round(time.time()-start,1),flush=True)
   f.with_suffix('.part').write_text(s);f.with_suffix('.part').replace(f)
   return
  except Exception as e:print('Error',n,rep,str(e)[:180],flush=True);time.sleep(6)
with ThreadPoolExecutor(6) as pool: list(pool.map(read,[2880, 2881, 2882, 3740, 3741, 3742, 3820, 3821, 3822, 4090, 4091, 4092, 4110, 4111, 4112, 6880, 6881, 6882, 6920, 6921, 6922, 7010, 7011, 7012, 7020, 7021, 7022, 7030, 7031, 7032, 7040, 7041, 7042, 7050, 7051, 7052, 7070, 7071, 7072, 7080, 7081, 7082, 7090, 7091, 7092]))
