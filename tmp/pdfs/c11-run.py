from base import *
for n in (22,68,72,76,86):line(n,vectors)
page(615,lambda s:re.sub(r'\bv(?=[_)$,])',r'\\nu',s))
S=r'\begin{Bmatrix}\sigma_{xx}\\\sigma_{yy}\\\sigma_{xy}\end{Bmatrix}'
E=r'\begin{Bmatrix}\varepsilon_{xx}\\\varepsilon_{yy}\\2\varepsilon_{xy}\end{Bmatrix}'
def C(c):
 return r'\begin{bmatrix} c_{11} & c_{12} & 0 \\ c_{12} & c_{22} & 0 \\ 0 & 0 & c_{66} \end{bmatrix}'.replace('c_',c+'_')
line(43,r'\['+E+'='+C('s')+S+r'\tag{11.2.9b}\]')
line(48,r'\['+S+'='+C(r'\hat c')+E+r'\tag{11.2.11}\]')
def join(s):
 tag=re.search(r'\\tag\{.*?\}',s)[0]
 return r'\[\begin{aligned}'+s[2:-2].replace(tag,'').replace('\\]\n\\[',r' \\ ').replace(' = ',' &= ')+r'\end{aligned}'+tag+r'\]'
block(63,64,join)
for n in [62,69]:line(n,lambda s:r'\topic{'+s+'}')
line(78,lambda s:s.replace(r'\sigma = \mathbf{C}\varepsilon',r'\bm\sigma = \mathbf{C}\bm\varepsilon'))
edit(618,('c_{ij} = c_{ij}', 'c_{ji} = c_{ij}'),(r'\bar{\sigma}',r'\bar{\bm\sigma}'))
for i in list(pages):
 if i>618:del pages[i]
from finalize import finish
finish()
