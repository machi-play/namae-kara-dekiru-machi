#!/usr/bin/env python3
# build_page.py CONFIG.json : a private comparison page (index.html + v0..vN.html) from the current main + a fix script.
# Each vK.html is the app with variant K applied (v0 = the app unchanged) plus one page hook: #n=NAME&b=YYYY-MM-DD in its URL builds that town on load.
import json,sys,subprocess,hashlib,os,html
C=json.load(open(sys.argv[1],encoding='utf8'));OUT=C['out'];os.makedirs(OUT,exist_ok=True)
src=open(C['src'],encoding='utf8').read();print('source md5',hashlib.md5(src.encode()).hexdigest())
HOOK="renderSaved();setMode('one');"
HK=HOOK+"/* [test page] #n=NAME&b=YYYY-MM-DD builds that town on load */{const h=new URLSearchParams(location.hash.slice(1));if(h.get('n')){$('n1').value=h.get('n');$('b1').value=h.get('b')||'2000-07-01';syncMD();setMode('one');go()}}"
for k,v in enumerate(C['variants']):
    if k==0: t=src
    else:
        tmp=OUT+'/_tmp.html';subprocess.run(['python3',C['script'],'--variant',str(v[3]),'--src',C['src'],'-o',tmp],check=True,stdout=subprocess.DEVNULL);t=open(tmp,encoding='utf8').read();os.remove(tmp)
    assert t.count(HOOK)==1;open(f'{OUT}/v{k}.html','w',encoding='utf8').write(t.replace(HOOK,HK))
V=[[f'v{k}',v[0],v[1],v[2]] for k,v in enumerate(C['variants'])]
idx='''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="claude:search" content="%(search)s">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}
nav{display:flex;gap:8px;padding:10px 10px 0;overflow-x:auto;flex:none}nav+nav{padding-bottom:10px}
button{flex:none;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start;max-width:22em}
button small{display:block;font-weight:500;font-size:13px;opacity:.75}
button[aria-pressed=true]{border-color:var(--ac)}
button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
iframe{flex:1;width:100%%;border:0}
</style></head><body>
<nav id="n"></nav><nav id="p"></nav>
<iframe id="f" title="%(title)s"></iframe>
<script>{
const V=%(V)s;
const P=%(P)s;
const n=document.getElementById('n'),p=document.getElementById('p'),f=document.getElementById('f'),E=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
n.innerHTML=V.map(([k,t,s,r])=>`<button data-k="${k}">${E(t)}<small>${E(s)}${r?'<br>'+E(r):''}</small></button>`).join('');
p.innerHTML=P.map(([nm,b,l],i)=>`<button data-p="${i}">${E(l)}<small>${E(nm)}</small></button>`).join('');
const parse=()=>{const [a,b]=location.hash.slice(1).split('-');return [V.some(v=>v[0]===a)?a:'v%(def)s',P[+b]?+b:0]};
const show=()=>{const [k,i]=parse(),[nm,b]=P[i];f.src=k+'.html?t='+i+'#n='+encodeURIComponent(nm)+'&b='+b;for(const x of n.children)x.setAttribute('aria-pressed',x.dataset.k===k);for(const x of p.children)x.setAttribute('aria-pressed',+x.dataset.p===i)};
n.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.k+'-'+parse()[1]});
p.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=parse()[0]+'-'+b.dataset.p});
addEventListener('hashchange',show);show();
}</script>
</body></html>
'''%dict(title=html.escape(C['title']),search=html.escape(C['search']),V=json.dumps(V,ensure_ascii=False),P=json.dumps(C['towns'],ensure_ascii=False),def_=0,**{'def':C.get('def',1)})
open(OUT+'/index.html','w',encoding='utf8').write(idx);print('wrote',OUT,len(V),'variants')
