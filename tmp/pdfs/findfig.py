from show import *
c,*nums=sys.argv[1:]
for j,p in enumerate(fitz.open(f"build/part-{c}.pdf")):
 for k in nums:
  for r in p.search_for("Figure "+k):
   print(k,j+1,int(r.y0))
