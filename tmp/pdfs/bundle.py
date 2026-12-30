from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import tempfile
files=sorted(p for pat in ['compare.html','main.tex','cover.tex','publication.tex','preface.tex','chapter*.tex','figures/*.tex','tools/*.py','tools/*.tpl','*.md','proof/*.tsv'] for p in Path('.').glob(pat))
dest=Path(tempfile.mkdtemp(prefix='source-',dir='tmp/pdfs'))
a='finite-element-method-latex.zip'
with ZipFile(a,'w',ZIP_DEFLATED,compresslevel=9) as z:
 for p in files:z.write(p)
with ZipFile(a) as z:
 assert z.testzip() is None
 z.extractall(dest)
for p in files:assert p.read_bytes()==(dest/p).read_bytes()
print(dest)
