"""Check the printed cubic triangular basis directly from (9.2.17)."""
from pathlib import Path
import re
import sympy as sp

def check():
    text=(Path(__file__).resolve().parents[1]/'chapter9.tex').read_text()
    eq=next(t for t in text.splitlines() if r'\tag{9.2.17}' in t)
    parts=re.findall(r'\\psi_(?:\{\d+\}|\d)\s*&=\s*([^,&\\]*(?:\\frac\{[19]\}\{2\})?[^,&\\]*)',eq)
    assert len(parts)==10
    a,b=sp.symbols('a b')
    vals={'L_1':a,'L_2':b,'L_3':1-a-b}
    def factor(t):
        if t in vals:return vals[t]
        if t.isnumeric():return sp.Integer(t)
        if t.startswith('('):return 3*vals[t[2:5]]-int(t[-2])
        return sp.Rational(int(t[6]),2)
    def parse(t):
        t=t.replace(' ','')
        fs=re.findall(r'\\frac\{[19]\}\{2\}|\(3L_[123]-[12]\)|L_[123]|\d+',t)
        assert ''.join(fs)==t
        return sp.prod(factor(f) for f in fs)
    polys=[parse(t) for t in parts]
    nodes=[(3,0),(2,1),(1,2),(0,3),(0,2),(0,1),(0,0),(1,0),(2,0),(1,1)]
    assert sp.expand(sum(polys))==1
    A=sp.Matrix([[p.subs({a:sp.Rational(i,3),b:sp.Rational(j,3)}) for p in polys] for i,j in nodes])
    assert A==sp.eye(10),A
    print('9.2.17: all 100 nodal values agree. Sum is identically 1.')
if __name__=='__main__':check()
