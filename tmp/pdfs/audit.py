from pathlib import Path
import fitz,re
d=fitz.open('main.pdf')
toc=[l for l in open('main.toc') if l.startswith('\\contentsline')]
assert len(d.get_toc())==len(toc)
print('Pages',len(d),'bookmarks',len(toc))
for row,line in zip(d.get_toc(),toc):
 n=int(re.findall(r'\}\{(\d+)\}\{[^{}]+\}%',line)[0])+16 if row[1]!='Preface' else 15
 if n!=row[2]:print('Bad link',row,n)
 pg=d[n-1]
 a=' '.join(pg.get_text().replace('-\n','').replace('ﬁ','fi').replace('ﬂ','fl').split())
 if a.endswith(row[1]):print('orphan?',n,row[1])
a=d.resolve_names()
print('Contents links',sum(len(d[n].get_links())for n in range(6,13)))
print('Blanks', [p.number+1 for p in d if not p.get_contents() or not p.get_text() and not p.get_drawings()])
print('Bitmap pages',[p.number+1 for p in d if p.get_images()])
print('Overflow', [p.number+1 for p in d if any(x[0]<43 or x[2]>553 or x[3]>815 for x in p.get_text("words"))])
