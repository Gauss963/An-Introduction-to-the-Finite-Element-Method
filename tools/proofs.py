"""Index printed folios, PDF destinations and TeX source lines after compiling
with tectonic --keep-intermediates --keep-logs main.tex. Run from any folder.
"""
from collections import defaultdict
from pathlib import Path
import csv, json, re
import pymupdf as fitz

root=Path(__file__).resolve().parents[1]
out=root/'proof'
out.mkdir(exist_ok=True)
d=fitz.open(root/'main.pdf')
names=d.resolve_names()
def target(k):
    return names[k]['page']+1
def dump(name,columns,rows):
    with (out/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)

toc=d.get_toc()
prefix=target('chapter.1')-1
assert prefix==16 and toc[0]==[1,'Preface',15]
aux=(root/'main.aux').read_text()
labels={k:target(v) for k,v in re.findall(r'\\newlabel\{((?:fig|tab):[^}]+)\}.*?\{((?:figure|table)\.caption\.\d+)\}',aux)}
contents=[s for s in (root/'main.toc').read_text().splitlines() if s.startswith(r'\contentsline')]
assert len(contents)==len(toc)
for (level,title,p),line in zip(toc[1:],contents[1:]):
    page,link=re.search(r'\}\{(\d+)\}\{([^{}]+)\}%',line).groups()
    assert int(page)+prefix==p==target(link),(title,page,p,link)
texts=['']+[''.join(p.get_text().split()) for p in d]
def locate(s,lo,hi):
    hits=[p for p in range(lo,min(len(d),hi)+1) if s in texts[p]]
    assert len(hits)==1,(s,lo,hi,hits)
    return hits[0]

# A few floats are placed before or after the source-page marker to keep the paragraph together.
original={'1.2.1':15,'1.4.2':26,'1.4.3':27,'2.2.1':44,'2.2.3':47,'3.2.2':119,
          '5.2.2':246,'5.2.4':250,'5.2.6':252,'5.3.1':272,'6.1.6':321,'6.2.6':346,
          '8.2.1':422,'8.2.9':435,'8.2.10':438,'8.2.12':440,'8.2.15':444,'8.2.17':447,
          '8.3.5':462,'8.3.6':462,'8.4.1':464,'10.6.1':600,'10.6.2':601,'10.6.7':606,
          '10.6.8':606,'10.6.11':608,'11.5.1':626,'11.7.2':632}
roman='iii iv v vii viii ix x xi xii xiii xv xvi'.split()
folio=dict(enumerate(roman,1))
front=['Title','Publication','About the Author']+['Contents']*7+['Preface']*2
show=[];sections=[];body={};eq=[];fig=[];tables=[];chap=[];items=[]
graphics=defaultdict(list);tags=defaultdict(list)
ams=iter(sorted((int(k[4:]),target(k)) for k in names if k.startswith('AMS.')))
head=iter(toc[1:])
def drawing(label,n,p,stem):
    source='figures/'+stem+'.tex'
    assert (root/source).is_file(),source
    fig.append([label,n,folio[n],p,source,f,j,'TikZ'])
    graphics[n].append([label,p])
for n,title in enumerate(front,1):
    body[n]=['main.tex',next(j for j,l in enumerate((root/'main.tex').read_text().splitlines(),1) if 'tableofcontents' in l),title,'']
for f in ('publication.tex','preface.tex'):
    for j,s in enumerate((root/f).read_text().splitlines(),1):
        if s.startswith('% Source PDF '):
            n=int(s.split()[-1])
            body[n][:2]=[f,j]
        for x in re.findall(r'\\input\{figures/([^}]+)\}',s):
            drawing(x,n,n+2,x)
for f in sorted(root.glob('chapter*.tex')):
    for n,v in re.findall(r'% Source PDF (\d+)\n(?:(?!% Source PDF).)*?\\origpage\{(\d+)\}',f.read_text(),re.S):
        assert int(n) not in folio
        folio[int(n)]=int(v)
assert set(folio)==set(range(1,762))
assert [folio[i] for i in range(13,762)]==[p for p in range(1,756) if p not in (232,408,524,576,606,634)]
for c in range(1,15):
    f=f'chapter{c}.tex'
    base=len(eq);ng=len(fig);nt=len(tables);key=str(c);title0=''
    for j,s in enumerate((root/f).read_text().splitlines(),1):
        if s.startswith('% Source PDF '):
            n=int(s.split()[-1])
            body[n]=[f,j,title0,key]
        if re.search(r'\\(?:chapter|section|subsection|backsection)[\[{]',s):
            level,title,p=next(head)
            if level==1:
                title0=title;first=p;start=n;sec=0
                assert p==target('chapter.'+str(c))
            elif r"\backsection" in s:
                key=f'{c} '+title.split()[0]
            elif level==2:
                sec+=1;sub=0;key=f'{c}.{sec}'
            else:
                sub+=1;key=f'{c}.{sec}.{sub}'
            name=key.split()[0]+' '+title
            body[n][2:]=[title0,key]
            sections.append([key,title,n,folio[n],p,f,j])
            show.append([n,name,p])
        for tag,manual in re.findall(r'\\tag\{([^}]+)\}|\\hfill\s*\((\d+\.\d+\.\d+)\)',s):
            v=tag or manual
            p=next(ams)[1] if tag else locate('('+v+')',first,first+60)
            assert '('+v+')' in texts[p],(v,p)
            eq.append([v,key,n,folio[n],p,f,j])
            tags[n].append([v,p])
        for k in re.findall(r'\\(?:tabcap\{|label\{tab:)([^}]+)',s):
            v=k.split('-')[0];p=labels['tab:'+k]
            m=119 if k=='3.2.1' else n
            assert 'Table'+v in texts[p],(v,p)
            tables.append([v,m,folio[m],p,f,j])
            graphics[m].append(['Table '+v,p])
            if v=='7.3.1':graphics[380].append(['Table 7.3.1（續）',p])
        if r'\caption*{' in s:
            v=tables[-1][0]
            p=locate('Table'+v+'Continued',tables[-1][3]+n-tables[-1][1],tables[-1][3]+n-tables[-1][1])
            graphics[n].append(['Table '+v+'（續）',p])
        for x in re.findall(r'\\(?:bookfig|figcap)\{([^}]+)',s):
            p=labels['fig:'+x]
            assert 'Figure'+x in texts[p],(x,p)
            label='Fig. '+x
            if x in ('13.5.7','13.5.8'):label+='（內文 '+x.replace('13.5','13.4')+'）'
            drawing(label,original.get(x,n),p,'fig-'+x)
        for x in re.findall(r'\\supportcell\{[^}]*\}\{(\d+)\}',s):
            drawing('Table 5.2.1（'+x+'）',n,labels['tab:5.2.1'],'table-5.2.1-'+x)
        for x in re.findall(r'\\input\{figures/(fig-[^}]+)\}',s):
            if x in ('fig-P5.signs','fig-8.2.10-order','fig-9.3.3-skew'):
                p=target('original.'+str(folio[n]))
                if x=='fig-9.3.3-skew':p=locate('0.2972',p,p+2)
                drawing(x[4:],n,p,x)
            if '-gauss' in x or '-tri' in x:
                v=x.split('-')[1]
                drawing('Table '+v+'（'+x.split('-')[-1]+'）',n,labels['tab:'+v],x)
        for kind,x in re.findall(r'\\(problem|examplehead|hypertarget)\{([^}]+)',s):
            if kind=='hypertarget' and not x.startswith('box.'):continue
            label={'examplehead':'Example','problem':'Problem','hypertarget':'Box'}[kind]
            v=x.removeprefix('box.')
            p=target(label.lower()+'.'+v)
            assert v.replace('--','–') in texts[p],(v,p)
            items.append([label,v,n,folio[n],p,f,j])
            graphics[n].append([label+' '+v.replace('--','–'),p])
    last=target('chapter.'+str(c+1))-1 if c<14 else len(d)
    chap.append([c,title0,f,start,n,first,last,len(eq)-base,len(fig)-ng,len(tables)-nt])
assert next(ams,None) is None and next(head,None) is None
assert set(a[4] for a in fig)=={str(p.relative_to(root)) for p in (root/'figures').glob('*.tex')}
pages=[]
for n in range(1,762):
    f,j,t,key=body[n]
    if n<=12:
        k=a=b=n+(2 if n<=3 else 3 if n<=10 else 4)
        y=0
    else:
        dest='original.'+str(folio[n])
        k=a=target(dest)
        y=round(d[k-1].rect.height-names[dest]['to'][1],1)
        if y>739 and n<761 and target('original.'+str(folio[n+1]))>k:k+=1
        b=len(d)
        if n<761:
            v='original.'+str(folio[n+1]);b=target(v)
            if b>a and (names[v]['to'][1]>748 or any(r[3]==n+1 for r in chap)):b-=1
        if any(r[3]==n for r in chap):k=a=target('chapter.'+key.split('.')[0])
    q=[a,b,k]+[r[4] for r in sections if r[2]==n]+[v for _,v in graphics[n]+tags[n]]
    pages.append([n,folio[n],t,key,k,min(q),max(q),f,j,','.join(v for v,_ in tags[n]),','.join(v for v,_ in graphics[n]),y])
dump('pages','scan folio title section pdf first_pdf last_pdf file line tags items marker_y_pt',pages)
dump('sections','section title scan folio pdf file line',sections)
dump('chapters','chapter title file first_scan last_scan first_pdf last_pdf tags figures tables',chap)
dump('figures','label scan folio pdf file parent line method',fig)
dump('tables','number scan folio pdf file line',tables)
dump('equations','tag section scan folio pdf file line',eq)
dump('items','kind number scan folio pdf file line',items)
print('scans',len(pages),'pdf',len(d),'tags',len(eq),'tables',len(tables),'figure uses',len(fig))
print('uncovered',set(range(3,len(d)+1))-{i for r in pages for i in range(r[5],r[6]+1)})
print('long',[(r[0],r[5],r[6])for r in pages if r[6]-r[5]>2])
data=dict(pages=pages,sections=show,figures=[[name,n,'',v] for n in range(1,762) for name,v in graphics[n]],eqs=[[x[0],x[2],x[4]] for x in eq])
html=(root/'tools'/'compare.tpl').read_text().replace('__SCANS__',str(len(pages))).replace('__LENGTH__',str(len(d))).replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')))
(root/'compare.html').write_text(html,encoding='utf-8')
