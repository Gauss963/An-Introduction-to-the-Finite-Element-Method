from pathlib import Path
import re
root=Path('tmp/pdfs')
book=Path('An Introduction to the Finite Element Method.pdf')
parts=[str(i) for i in range(1,15)]
starts=dict(zip(parts,[13,39,115,167,244,302,354,419,534,585,614,641,673,717]))
ends=dict(zip(parts,list(starts.values())[1:]+[762]))
ends={k:i-1 for k,i in ends.items()}
titles=dict(zip(parts,'''Introduction
Mathematical Preliminaries, Integral Formulations, and Variational Methods
Second-Order Differential Equations in One Dimension: Finite Element Models
Second-Order Differential Equations in One Dimension: Applications
Beams and Frames
Eigenvalue and Time-Dependent Problems
Computer Implementation
Single-Variable Problems in Two Dimensions
Interpolation Functions, Numerical Integration, and Modeling Considerations
Flows of Viscous Incompressible Fluids
Plane Elasticity
Bending of Elastic Plates
Computer Implementation of Two-Dimensional Problems
Prelude to Advanced Topics'''.splitlines()))
def texfile(c):return 'chapter'+str(c)+'.tex'
def chapter(i):return next((c for c in parts if starts[c]<=i<=ends[c]),'front')
def folio(i):return i-next(o for j,o in [(641,6),(614,7),(585,8),(534,9),(419,10),(244,11),(13,12)] if i>=j)
def scan(f):return f+next(o for j,o in [(635,6),(607,7),(577,8),(525,9),(409,10),(233,11),(1,12)] if f>=j)
