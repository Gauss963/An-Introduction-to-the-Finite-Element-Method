from base import *
def clean(s):
 s=re.sub(r'(?<![A-Za-z\\])d(?=(?:[a-zA-Z](?![a-zA-Z])|\\(?:Phi|Psi|Theta|phi|psi|theta|varepsilon|alpha|beta|chi|sigma|Delta|Omega|Gamma|xi|eta|bar|hat|mathbf|bm|lambda|delta)(?![a-zA-Z])|/\\dd))',r'\\dd ',s)
 s=s.replace(r'\dd }',r'\dd}').replace(r'\dd ^',r'\dd^')
 return s
def finish():
 for i in pages:
  s=pages[i]
  s=re.sub(r'\\\[.*?\\\]|\$[^$\n]*\$',lambda m:clean(m[0]),s,flags=re.S)
  s=re.sub(r'"([^"\n]+)"',r'“\1”',s)
  s=re.sub(r'\n\n\n+',r'\n\n',s)
  s=re.sub(r'(\\examplehead\{[^\n]+\})\n\n',r'\1\n',s)
  s=re.sub(r'(\\topic\{[^\n]+\})\n\n',r'\1\n',s)
  pages[i]=s
 save()
