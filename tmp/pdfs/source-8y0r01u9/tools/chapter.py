"""Build just the front matter or a single numbered chapter with Tectonic."""
from pathlib import Path
import argparse,subprocess
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('part',choices=['front',*map(str,range(1,15))])
k=parser.parse_args().part
out=root/'build'
out.mkdir(exist_ok=True)
s=(root/'main.tex').read_text(encoding='utf8')
if k=='front':
    s=s.split(r'\mainmatter')[0]
else:
    s=s.split(r'\begin{document}')[0]+r'\begin{document}\mainmatter'+'\n'
    s+='\\setcounter{chapter}{%d}\n\\input{chapter%s}\n'%(int(k)-1,k)
p=out/f'part-{k}.tex'
p.write_text(s+'\\end{document}\n',encoding='utf8')
subprocess.run(['tectonic','--keep-logs','-Z','search-path='+str(root),str(p)],check=True,cwd=root)
