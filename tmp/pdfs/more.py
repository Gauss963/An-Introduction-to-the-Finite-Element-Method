from pathlib import Path
p=Path('tools/compare.tpl')
s=p.read_text()
s=s.replace("  a=data.figures.filter(r=>r[0].toLowerCase().replace(/\\s/g,'').split('（')[0]===key).map(r=>[r[1],r[3]]);",r"""  a=data.figures.filter(r=>{
   const caption=r[0].toLowerCase().replace(/\s/g,'');
   if(caption===key || (type==='fig.' && caption.split('（')[0]===key))return true;
   if(type!=='problem'||!caption.startsWith('problem')||!caption.includes('–'))return false;
   const [i,j]=id.split('.'), [first,last]=caption.slice(7).split('–').map(z=>z.split('.'));
   return first[0]===i && Number(j)>=Number(first[1]) && Number(j)<=Number(last[1]);
  }).map(r=>[r[1],r[3]]);""")
s=s.replace("btn.onclick=()=>jump(n,page)","btn.onclick=()=>jump(n,page)").replace("'<br>'","'<br>'")
p.write_text(s)
