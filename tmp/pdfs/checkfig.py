from show import *
for k in sys.argv[1:]:
 c,n,p,y,h,w=map(int,k.split(','))
 doc=fitz.open(f'build/part-{c}.pdf')
 pix=doc[p-1].get_pixmap(clip=(60,y,535,y+h),matrix=fitz.Matrix(w/475,w/475))
 pix.save(q/f'fig{c}-{n}.png')
