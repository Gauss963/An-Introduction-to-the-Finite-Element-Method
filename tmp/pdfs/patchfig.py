from pathlib import Path
def fix(k,*pairs):
 p=Path('figures/fig-'+k+'.tex')
 s=p.read_text()
 for a,b in pairs:
  assert a in s,(k,a)
  s=s.replace(a,b)
 p.write_text(s)
