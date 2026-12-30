import fitz,sys, numpy as np
from PIL import Image
a,b=fitz.open('main.pdf'),fitz.open(sys.argv[1]+'/main.pdf')
res=Image.new('RGB',(1920,2200),'#e7e9f1')
y=0
for n,(u,v) in enumerate(zip(a,b),1):
 assert u.get_text()==v.get_text()
 l,r=u.get_text('words'),v.get_text('words')
 if l==r:continue
 assert [w[4:] for w in l]==[w[4:] for w in r],n
 d=np.array([w[:4] for w in l])-np.array([w[:4] for w in r])
 print(n,np.abs(d).max(0),np.any(d!=0,axis=1).sum())
 box=np.array([w[:4] for w,t in zip(l,r) if w!=t])
 x1,y1,x2,y2=40,min(box[:,1])-9,549,max(box[:,3])+9
 for i,p in enumerate([u,v]):
  m=p.get_pixmap(matrix=fitz.Matrix(1.85,1.85),clip=fitz.Rect(x1,y1,x2,y2))
  res.paste(Image.frombytes('RGB',(m.width,m.height),m.samples),(i*960,y))
 y+=m.height+5
print(y)
res.crop((0,0,1920,y)).save('tmp/pdfs/diff-review.png')
