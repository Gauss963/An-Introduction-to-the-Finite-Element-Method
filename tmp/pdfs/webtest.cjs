const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('compare.html','utf8'),code=html.split('<script>')[1].split('</script>')[0];
class Element{
 constructor(){this.style={};this.items=[]}
 add(v){this.items.push(v)}
 append(v){this.add(v)}
 replaceChildren(){this.items=[]}
 scrollTo(){}
}
const map={};
const sandbox={location:{hash:''},document:{getElementById:k=>map[k]??=new Element,createElement:()=>new Element,documentElement:{style:{setProperty(){}}}},Option:class {constructor(label,value){this.label=label;this.value=value}},window:{}};
vm.runInNewContext(code,sandbox);
function go(value){
 sandbox.document.getElementById('tag').value=value;
 map.search.onsubmit({preventDefault(){}});
 if(map.error.items.length>0)return map.error.items.length;
 sandbox.window.onhashchange();
 return sandbox.location.hash
}
for(let i=1;i<=761;i++){
 sandbox.location.hash='#'+i;
 sandbox.window.onhashchange();
 assert(fs.existsSync(map.old.src)&&fs.existsSync(map.new.src));
 assert.equal(map.scan.value,i)
}
for(const x of ['14.2.4','圖 13.4.7','圖13.4.8','圖 13.5.7','表 3.2.1','表 5.2.1','例 14.3.1','題 5.8','Box 7.3.1','式 (8.3.2)','頁 725','頁 xv','圖 P4.26','14.2.47a','圖 14.3.2']){
 map.error.items=[];
 console.log(x,go(x),map.error.textContent)
}
console.log(map.graph.items.length,map.section.items.length)
