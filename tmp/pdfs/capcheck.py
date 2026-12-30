from config import *
from collections import defaultdict
src=defaultdict(list)
for path in list((root/'pages').glob("*.html")):
 s=path.read_text()
 for kind,label in re.findall(r'(?i)\b(Figure|Table|Fig\.)[~\s]*(P?\d+\.\d+(?:\.\d+)?)',s):
  src[('T' if kind.lower()=='table' else 'F')+label].append(int(path.stem))
for k in parts:
 for l in Path(texfile(k)).read_text().splitlines():
  if l.startswith('% Source PDF '):i=int(l.split()[-1])
  for kind,x in re.findall(r'\\(figcap|bookfig|tabcap)\{([^}]+)',l):
   a=('T' if kind=='tabcap' else 'F')+x
   if i not in src[a]:print(a,i,sorted(set(src[a])))
