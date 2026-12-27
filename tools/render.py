"""Build the offline comparison images. The original PDF stores one scan per page."""
from pathlib import Path
import pymupdf as fitz
import sys
root=Path(__file__).resolve().parents[1]
for key,pdf in [('old','An Introduction to the Finite Element Method.pdf'),('new','main.pdf')]:
    if len(sys.argv)>1 and key not in sys.argv: continue
    folder=root/'proof'/key
    folder.mkdir(exist_ok=True,parents=True)
    with fitz.open(root/pdf) as d:
        for n,page in enumerate(d,1):
            if key=='old' and n<=761:
                data=d.extract_image(page.get_images()[0][0])
                assert data['ext']=='jpeg'
                (folder/f'{n:03}.jpg').write_bytes(data['image'])
            else:
                z=1400/page.rect.height
                pix=page.get_pixmap(matrix=fitz.Matrix(z,z))
                pix.save(folder/(f'{n:03}.png' if key=='new' else f'{n:03}.jpg'))
    print(key,n)
