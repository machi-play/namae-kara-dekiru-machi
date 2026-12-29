#!/usr/bin/env python3
"""Test page for the lighthouse's lantern room (lantern): v0 = the app as it is (SRC), v1 = fix_lantern.py --variant 3 on it (the simple one, after the user's picture); the auto-build snippet before </body>;
the index from tools/page/template_index.html.   usage: build.py SRC OUTDIR"""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
FRAMES = [["濃い灰（今）", "#353c47"], ["黒", "#1f2328"], ["こげ茶", "#4a382c"], ["濃い緑", "#2f5d50"], ["紺", "#2c3e5c"], ["銀", "#9aa3ab"], ["白", "#f2f0ea"], ["赤（屋根と同じ）", "#e04848"]]
COLS = [["今の案", "#dcebf2"], ["うすい水色", "#cfe8f4"], ["水色", "#bfe3f2"], ["空色", "#a9daf0"], ["はっきり水色", "#93cfec"], ["少し濃い水色", "#7fc3e6"], ["緑がかった水色", "#a9e0e2"], ["今の灯台の色", "#bfe6f5"]]
PANEL = """<style>#lzp{position:fixed;left:0;right:0;bottom:0;z-index:2147483000;color-scheme:light;background:rgba(255,250,242,.97);color:#26231e;border-top:1px solid #ead9c6;padding:8px 10px;font:600 14px/1.4 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center}
#lzp b{margin-right:4px}#lzp button{font:inherit;min-height:44px;padding:4px 12px 4px 6px;border-radius:999px;border:2px solid #e6c9b6;background:#fff;color:#26231e;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
#lzp button i{width:26px;height:26px;border-radius:50%;border:1px solid #8a8378;flex:none}#lzp button[aria-pressed=true]{border-color:#cf3b1f;background:#fff1ea}#lzp button:focus-visible{outline:3px solid #d65f1c;outline-offset:2px}
#lzp small{font-weight:500;color:#6b6459}body{padding-bottom:250px}</style>
<div id="lzp"><b>灯室の昼の色</b>__BTNS__<span style="flex-basis:100%;height:0"></span><b>質感</b><button type="button" data-m="matte" aria-pressed="true">つやなし（今）</button><button type="button" data-m="gloss" aria-pressed="false">つやつや</button><button type="button" data-m="glass" aria-pressed="false">ガラス風（空のうつりこみ）</button><span style="flex-basis:100%;height:0"></span><b>わくと手すりの色</b>__FBTNS__<small id="lzn"></small></div>
<script>{const P=document.getElementById('lzp'),N=document.getElementById('lzn');let sel='#dcebf2',mode='matte',fr='#353c47';
/* ガラス風: each of the six panes gets the sky's reflection painted on it: lighter toward the top, a little deeper toward the foot, two slanting glints */
const tex=hex=>{const T=window.__lzT,c=document.createElement('canvas');c.width=64;c.height=128;const g=c.getContext('2d'),k=new T.Color(hex),mx=(a,t)=>'#'+k.clone().lerp(new T.Color(a),t).getHexString(),gr=g.createLinearGradient(0,0,0,128);
  gr.addColorStop(0,mx('#ffffff',.3));gr.addColorStop(.4,hex);gr.addColorStop(1,mx('#2f7fb0',.38));g.fillStyle=gr;g.fillRect(0,0,64,128);g.fillStyle='#ffffff';
  [[6,18,.42],[30,6,.24]].forEach(([x,w,a])=>{g.globalAlpha=a;g.beginPath();g.moveTo(x+14,8);g.lineTo(x+14+w,8);g.lineTo(x+w-4,92);g.lineTo(x-4,92);g.closePath();g.fill()});
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=T.RepeatWrapping;t.repeat.set(6,1);return t};
const put=()=>{const F=window.__lzF;if(F&&F.userData.tc!==fr){F.userData.tc=fr;F.color.set(fr)}const z=window.__lz;N.textContent=z?'色：'+sel:'（昼のまちで変わります。夕方と夜は灯りの色です）';if(!z||z.userData.tc===sel+mode)return;z.userData.tc=sel+mode;const m=z.material;if(m.map){m.map.dispose();m.map=null}
  if(mode==='glass'){m.map=tex(sel);m.color.set('#ffffff');m.roughness=.1;m.metalness=.05}else{m.color.set(sel);m.roughness=mode==='gloss'?.06:.25;m.metalness=mode==='gloss'?.2:0}m.needsUpdate=true};
P.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.c?'c':b.dataset.f?'f':'m';if(k==='c')sel=b.dataset.c;else if(k==='f')fr=b.dataset.f;else mode=b.dataset.m;P.querySelectorAll('button[data-'+k+']').forEach(x=>x.setAttribute('aria-pressed',x===b));put()});setInterval(put,400)}</script>""".replace('__FBTNS__', ''.join('<button type="button" data-f="%s" aria-pressed="%s"><i style="background:%s"></i>%s</button>' % (c, 'true' if c == '#353c47' else 'false', c, n) for n, c in FRAMES)).replace('__BTNS__', ''.join('<button type="button" data-c="%s" aria-pressed="false"><i style="background:%s"></i>%s</button>' % (c, c, n) for n, c in COLS))
for k in range(2):
    if k:
        subprocess.run([sys.executable, str(H / 'fix_lantern.py'), '--variant', '3', '--src', str(SRC), '-o', str(D / 'tmp.html')], check=True, capture_output=True)
        t = (D / 'tmp.html').read_text(encoding='utf8'); (D / 'tmp.html').unlink()
    else:
        t = SRC.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    if k:
        # test page only: a handle on the lantern's drum, and a row of day colours to try on it (no rebuild)
        a = "lz.userData.lhLens=lz.material.emissiveIntensity;LG.add(lz);"
        if t.count(a) != 1:
            sys.exit('lens anchor')
        t = t.replace(a, a + "/* [test page] */window.__lz=lit?null:lz;window.__lzT=THREE;window.__lzF=mat('#353c48');")
        # test page only: the lighthouse's dark parts (gallery floor, posts, bars, rings, rails, spike) get a colour key of their own, so the panel can recolour them alone
        for a2, n2 in (("cyl(.32,.3,.06,16,x,gy,z,'#353c47');", 1), ("z+Math.sin(a)*.3,'#353c47')}", 1), ("dk='#353c47',ly=gy+.06", 1)):
            if t.count(a2) != n2:
                sys.exit('frame anchor ' + a2)
            t = t.replace(a2, a2.replace('#353c47', '#353c48'))
        SNIP_K = SNIP + PANEL
    else:
        SNIP_K = SNIP
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP_K + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "てっぺんは水色のつつ。手すりは柱だけ。塔に窓はない"],
     ["v1", "案 シンプル（色を試せる）", "下のボタンで、灯室の昼の色と質感、わくと手すりの色を変えて見られます。灯室は、昼はうすい水色のガラス、夕方と夜はあたたかく光るつつ。黒いわく。黒い手すり、少し広い赤いとんがり屋根と小さな先っぽ。塔に青い小さな窓が2つ。タップすると灯室が2回光る。参考：送ってもらった灯台の絵"]]
S = [["灯の町（5月・昼）", "灯", "2000-05-01"], ["夕灯の町（夕方）", "夕灯", "2000-05-01"], ["夜灯の町（夜）", "夜灯", "2000-05-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
import re
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>灯台のガラスの中：比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the lighthouse as it is now and two proposals with a glazed lantern room showing the lamp inside. Pick a proposal and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
