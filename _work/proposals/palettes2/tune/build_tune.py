#!/usr/bin/env python3
"""builds the colour-comparing page for 街並みの色 (palettes2): tune/index.html (one file; the app is only read).

  tune/work/b.html   the app + fix_palettes2.py --variant B (the calm whole-town palettes, as the app would be)
  tune/index.html    the same app with, for this test page only: a handle on the material cache, the camera and the town,
                     the making-of skipped as soon as the town's 3D is built, the town set down at once (no falling-in),
                     and a panel over the app that recolours the houses' roofs, walls and window frames live (no rebuild)

The panel changes only colours of materials the app already made: a palette colour and every colour the app derives from it
(the ridge cap, the door hood, the stone plinth, a flat's floor bands, the door when it follows the roof, ...) are each set to
the same derivation of the chosen colour.
"""
import json, os, subprocess, sys
D = '/home/user/proposals/palettes2/'
P = D + 'tune/'
SRC = '/home/user/name-town/index.html'
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
os.makedirs(P + 'work', exist_ok=True)
subprocess.run([sys.executable, D + 'fix_palettes2.py', '--src', SRC, '-o', P + 'work/b.html', '--variant', 'B'], check=True)
app = open(P + 'work/b.html', encoding='utf-8').read()


def sub(t, old, new):
    assert t.count(old) == 1, old[:60]
    return t.replace(old, new)


# ---- test-page-only hooks inside the app's module
t = sub(app, "const MC=new Map();", "const MC=new Map();/* [tune] */window.PALTUNE={MC,THREE,cam:camera,ctl:controls,world:()=>world,lay:()=>rvL};")
t = sub(t, "if(!M||reduce.matches)", "if(!M||reduce.matches||window.PALTUNE_FAST)")
t = sub(t, "render3D(T,()=>tok===mkTok,()=>{ready=true;open();",
        "render3D(T,()=>tok===mkTok,()=>{ready=true;open();/* [tune] */window.PALTUNE_F={mix,shade};window.PALTUNE_T=T;fin();")
# no guided tour over the town (it would move the camera while colours are compared)
t = sub(t, "dn.hidden=false;R3.co&&R3.co.go(T,hits,lab,()=>tok===mkTok);", "dn.hidden=false;")

# ---- the colours to compare (plain names; the first of each list is the palette as built)
ROOFS = [('茶黒', '#3f3430'), ('こげ茶', '#5e4436'), ('赤茶', '#8a4f3c'), ('瓦の灰', '#7b7c80'), ('濃い灰', '#55575c'),
         ('スレートの青灰', '#5f6b78'), ('緑青', '#5f8f7e'), ('テラコッタ', '#b0603f'), ('黒（前の案）', '#2f2b2a')]
WALLS = {'れんが通り': [('赤れんが', ['#a9533d', '#b45f47', '#9d4c38', '#b0583f']), ('茶れんが', ['#8e5a46', '#9a6550', '#84523f', '#946049']),
                    ('明るいれんが', ['#c47a5c', '#cd8667', '#bb7155', '#c98063'])],
         '港の白壁': [('白', ['#fbfaf6', '#f4f1e8', '#f7f5ef', '#efece2']), ('生成り', ['#f3ead8', '#ece1cb', '#f6efe1', '#e8dcc4']),
                  ('うすい灰', ['#e8eaea', '#dfe2e3', '#eef0ef', '#d9dcdc'])]}
FRAMES = {'れんが通り': [('白', '#f4f1ea'), ('クリーム', '#eadfc8'), ('こげ茶', '#4e3a2e'), ('壁に合わせる', 'wall')],
          '港の白壁': [('白', '#f4f1ea'), ('クリーム', '#eadfc8'), ('こげ茶', '#4e3a2e'), ('壁に合わせる', 'wall'), ('屋根の色（前の案）', 'roof')]}
TOWNS = [('匠', '匠|2000-05-01', 'れんがの町'), ('真', '真|2000-05-01', '白壁の町')]

PANEL = r"""<style>
#pt{position:fixed;top:0;right:0;bottom:0;width:330px;z-index:2147483000;color-scheme:light;background:rgba(255,250,242,.96);color:#26231e;
  font:500 14px/1.5 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;border-left:1px solid #ead9c6;overflow:auto;padding:12px 12px 40px;box-shadow:-4px 0 18px rgba(80,50,20,.12)}
#pt *{box-sizing:border-box}#pt [hidden]{display:none!important}
#pt h1{font-size:16px;margin:0 0 4px}#pt .hp{font-size:12px;color:#6b6459;margin:0 0 10px}
#pt fieldset{display:block;border:1px solid #ead9c6;border-radius:12px;margin:0 0 10px;padding:6px 10px 10px;background:#fff}
#pt legend{font-weight:800;font-size:13px;padding:0 6px;color:#9a3a14;margin:0}
#pt .bt{display:flex;flex-wrap:wrap;gap:6px}
#pt button{font:inherit;font-weight:700;font-size:13px;min-height:40px;padding:4px 10px;border-radius:999px;border:1.5px solid #e6c9b6;background:#fff;color:#26231e;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
#pt button:hover{border-color:#cf3b1f}#pt button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}
#pt button:focus-visible{outline:3px solid #d65f1c;outline-offset:2px}
#pt i{display:inline-block;width:18px;height:18px;border-radius:50%;border:1px solid rgba(0,0,0,.25);flex:none}
#pt small{font-weight:500;font-size:11px;opacity:.8}
#pt .st{font-weight:700;margin:6px 0;color:#9a3a14}#pt .st:empty{display:none}
#pt textarea{width:100%;height:56px;font:12px/1.4 ui-monospace,monospace;border:1px solid #dcc8b6;border-radius:8px;padding:6px;background:#fff;color:#26231e;resize:vertical}
#ptx{position:fixed;right:10px;bottom:10px;z-index:2147483001;font:700 14px system-ui,sans-serif;min-height:44px;padding:0 16px;border-radius:999px;border:0;background:#d65f1c;color:#fff;cursor:pointer;display:none}
#pt[hidden]+#ptx{display:block}
@media (max-width:760px){#pt{top:auto;left:0;width:auto;height:44dvh;border-left:0;border-top:1px solid #ead9c6}}
</style>
<aside id="pt" aria-label="色をくらべる">
 <h1>屋根・壁・窓わくの色をくらべる（ためし用）</h1>
 <p class="hp">ボタンを押すと、その場で家の色が変わります。指で町を回したり近づいたりして見てください。「今の案」は、町ぜんぶを落ち着いた色にした案の色です。</p>
 <p class="st" id="ptst">まちを作っています…</p>
 <fieldset><legend>まち</legend><div class="bt" id="ptw">@TOWNS@</div></fieldset>
 <fieldset><legend>見る場所</legend><div class="bt"><button type="button" id="ptn">大通りの家を近くで見る</button><button type="button" id="ptf">町ぜんぶ</button></div></fieldset>
 <fieldset><legend>屋根の色</legend><div class="bt" id="ptr"></div></fieldset>
 <fieldset id="ptwf"><legend>壁の色</legend><div class="bt" id="ptwl"></div></fieldset>
 <fieldset id="ptff"><legend>窓わくとドアまわりの色</legend><div class="bt" id="ptfl"></div></fieldset>
 <fieldset><legend>選んだ色</legend><textarea id="ptj" readonly aria-label="選んだ色"></textarea><div class="bt"><button type="button" id="ptc">選んだ色をコピー</button><button type="button" id="pth">パネルをたたむ</button></div></fieldset>
</aside><button type="button" id="ptx">色のパネルを出す</button>
<script>/* colour panel for 街並みの色 (this test page only) */(()=>{
window.PALTUNE_FAST=1;
const $=id=>document.getElementById(id),ROOFS=@ROOFS@,WALLS=@WALLS@,FRAMES=@FRAMES@,KEY='paltune.';
if(!location.hash)history.replaceState(null,'',location.pathname+location.search+'#'+encodeURIComponent('匠|2000-05-01'));
const here=decodeURIComponent(location.hash.slice(1));
$('ptw').querySelectorAll('button').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.h===here);b.addEventListener('click',()=>{if(b.dataset.h===here)return;location.hash=encodeURIComponent(b.dataset.h);location.reload()})});
const st=s=>{$('ptst').textContent=s};
let H,F,T,base,S={r:0,w:0,f:0},home=null;
const sw=(c,n,on,k,i)=>`<button type="button" data-k="${k}" data-i="${i}" aria-pressed="${on}"><i style="background:${c}"></i>${n}</button>`;
/* every colour the app derives from a palette colour (see the house drawing): roof → ridge cap, door hood (and the door, when it follows the roof);
   wall → stone plinth and steps, a flat's floor bands and parapet, balcony fronts */
const fns=()=>{const m=F.mix,s=F.shade,dk=T.pal.dk,D=x=>m(x,'#000000',dk),stn=x=>m(x,'#8f877c',.55);
  return {r:[x=>x,x=>s(x,.3),x=>s(x,.1)].concat(dk!=null?[D,x=>m(D(x),'#ffffff',.12),x=>s(D(x),.2)]:[]),
    w:[x=>x,stn,x=>m(stn(x),'#ffffff',.25),x=>m(stn(x),'#ffffff',.3),x=>m(stn(x),'#ffffff',.4),x=>s(x,.14),x=>s(x,.1),x=>m(x,'#dfe7ee',.6)],f:[x=>x]}};
const targets=()=>{const m=F.mix,s=F.shade,R=S.r?ROOFS[S.r-1][1]:null,r=R?[R,m(R,'#ffffff',.06),s(R,.06)]:base.r,
  W=(WALLS[T.pal.n]||[])[S.w-1],w=W?W[1]:base.w,Fr=(FRAMES[T.pal.n]||[])[S.f-1],fv=Fr?Fr[1]:null,
  f=fv==='wall'?m(w[0],'#3a3a3a',.12):fv==='roof'?m(r[0],'#000000',.3):fv||base.f;return {r,w,f:[f]}};
const apply=()=>{const fn=fns(),tg=targets(),map=new Map();
  for(const g of ['r','w','f'])base[g].forEach((c,i)=>fn[g].forEach(f=>{const a=f(c);if(!map.has(a))map.set(a,f(tg[g][i]))}));
  for(const [k,mt] of H.MC){const to=map.get(k.slice(0,7));if(to&&mt.color)mt.color.set(to)}
  try{localStorage.setItem(KEY+T.pal.n,JSON.stringify(S))}catch(e){}
  const nm=(L,i,d)=>i?L[i-1][0]:d;
  $('ptj').value=`${T.name}（${T.pal.n}）　屋根：${nm(ROOFS,S.r,'今の案')}　壁：${nm(WALLS[T.pal.n]||[],S.w,'今の案')}　窓わく：${nm(FRAMES[T.pal.n]||[],S.f,'今の案')}`;show()};
const show=()=>{$('ptr').innerHTML=sw(base.r[0],'今の案',!S.r,'r',0)+ROOFS.map(([n,c],i)=>sw(c,n,S.r===i+1,'r',i+1)).join('');
  const W=WALLS[T.pal.n],Fr=FRAMES[T.pal.n];$('ptwf').hidden=!W;$('ptff').hidden=!Fr&&!T.pal.tr;
  if(W)$('ptwl').innerHTML=sw(base.w[0],'今の案',!S.w,'w',0)+W.map(([n,c],i)=>sw(c[0],n,S.w===i+1,'w',i+1)).join('');
  $('ptfl').innerHTML=sw(base.f[0],'今の案',!S.f,'f',0)+(Fr||[]).map(([n,c],i)=>sw(c==='wall'||c==='roof'?targets().f[0]:c,n,S.f===i+1,'f',i+1)).join('')};
$('pt').addEventListener('click',e=>{const b=e.target.closest('button[data-k]');if(!b||!T)return;S[b.dataset.k]=+b.dataset.i;apply()});
/* the camera: close to a house on the main street, seen along the street; or back to the first view */
const near=()=>{const {THREE:K,cam,ctl}=H,L=H.lay(),Wd=H.world(),N=L.N,r0=Math.floor(N*.6);
  const hs=L.all.filter(c=>c.o&&c.o.k==='b'&&!c.o.apt&&Math.abs(c.j-r0)===1);if(!hs.length)return;hs.sort((a,b)=>Math.abs(a.i-N/2)-Math.abs(b.i-N/2));const c=hs[0];
  Wd.updateMatrixWorld(true);const x=c.i-N/2+.5,z=c.j-N/2+.5,t=Wd.localToWorld(new K.Vector3(x,0,z)),s=Wd.scale.x;
  const sd=Math.sign(r0-c.j),dw=Wd.localToWorld(new K.Vector3(x,0,z+sd)).sub(Wd.localToWorld(new K.Vector3(x,0,z))).normalize();
  ctl.autoRotate=false;ctl.minDistance=Math.min(ctl.minDistance,3*s);ctl.target.copy(t);cam.position.copy(t).add(new K.Vector3().setFromSphericalCoords(4.6*s,K.MathUtils.degToRad(50),Math.atan2(dw.x,dw.z)+.6));ctl.update()};
$('ptn').addEventListener('click',()=>{if(T)near()});
$('ptf').addEventListener('click',()=>{if(!home)return;H.ctl.target.copy(home[1]);H.cam.position.copy(home[0]);H.ctl.update()});
$('ptc').addEventListener('click',async()=>{const b=$('ptc');let ok=false;try{await navigator.clipboard.writeText($('ptj').value);ok=true}catch(e){}
  if(!ok){$('ptj').select();try{ok=document.execCommand('copy')}catch(e){}}b.textContent=ok?'コピーしました':'上の文字を選んでコピーしてください';setTimeout(()=>b.textContent='選んだ色をコピー',2200)});
$('pth').addEventListener('click',()=>{$('pt').hidden=true});$('ptx').addEventListener('click',()=>{$('pt').hidden=false});
/* wait for the town: the panel works once it is built and set down */
const w=setInterval(()=>{H=window.PALTUNE;F=window.PALTUNE_F;T=window.PALTUNE_T;if(!H||!F||!T||!H.world())return;clearInterval(w);
  base={r:T.pal.r.slice(),w:T.pal.w.slice(),f:[T.pal.tr||'#f4f1ea']};home=[H.cam.position.clone(),H.ctl.target.clone()];
  try{Object.assign(S,JSON.parse(localStorage.getItem(KEY+T.pal.n)||'{}'))}catch(e){}st('');apply()},100);
window.PALTUNE_UI={near,set:(k,i)=>{S[k]=i;apply()}};
})()</script>
"""
towns = ''.join('<button type="button" data-h="%s">%s<small>%s</small></button>' % (h, n, s) for n, h, s in TOWNS)
j = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
panel = PANEL.replace('@TOWNS@', towns).replace('@ROOFS@', j(ROOFS)).replace('@WALLS@', j(WALLS)).replace('@FRAMES@', j(FRAMES))
t = sub(t, '</body>', panel + GO + '</body>')
t = sub(t, '<title>', '<title>（ためし用）屋根・壁・窓わくの色 ')
open(P + 'index.html', 'w', encoding='utf-8').write(t)
print('ok', P + 'index.html', len(t))
