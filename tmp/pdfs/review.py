from config import *
from collections import Counter
import sys, unicodedata
def words(s):
 s=unicodedata.normalize('NFKC',s).lower()
 s=re.sub(r'[-\xad]\s*\n','',s)
 return re.findall('[a-z]{4,}',s)
for c in sys.argv[1:]:
 text=Path(texfile(c)).read_text()
 tags=re.findall(r'\\tag\{(\d+\.\d+\.\d+[a-z]?)\}',text)
 for k in sorted(set(t.rsplit('.',1)[0] for t in tags)):
  a=[t for t in tags if t.startswith(k+'.')]
  b=[int(re.search(r'\d+',t.split('.')[-1])[0]) for t in a]
  gaps=sorted(set(range(1,max(b)+1))-set(b))
  if gaps:print('gap',k,gaps)
  if sorted(b)!=b: print('order',k,b)
  if len(set(a))!=len(a):print('dup',Counter(a).most_common(4))
 for i,s in re.findall(r'% Source PDF (\d+)\s*(.*?)(?=% Source PDF |\Z)',text,re.S):
  i=int(i)
  a=(root/f'layer/{i:03}.txt').read_text()
  a=re.sub(r'(?m)^.*(?:CHAPTER|INTRODUCTION TO THE FINITE).*\n','',a)
  z=re.sub(r'\\[a-zA-Z]+',' ',s)
  miss=set(words(a))-set(words(z))-{'figure','table','chapter','grad','curl'}
  add=set(words(z))-set(words(a))-{'source','figure','htbp','figures','enumerate','itemize','aligned','array','equation','gathered','tabular','cases','left','right','center','pmatrix','bmatrix','label','multline'}
  if add or miss:print(i, ' '.join(sorted(miss))[:100],'|',' '.join(sorted(add))[:128])
  for v in re.findall(r'\\\[(.*?)\\\]|\$([^$]*)\$',s,re.S):
   t=''.join(v)
   if re.search(r'(?<![a-zA-Z\\])(?:d[A-Za-z\\]|d\^|d/|grad|curl|div|e\^)',t):print('math',i,t[:84])
 print(c,len(tags),'tags',text.count(r'\section{'),'sections',text.count(r'\problem{'),'problems',text.count(r'\bookfig{'),'figures')
