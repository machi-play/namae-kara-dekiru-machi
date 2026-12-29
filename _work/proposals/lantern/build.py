#!/usr/bin/env python3
"""Test page for the lighthouse's lantern room (lantern): v0 = the app as it is (SRC), v1 = fix_lantern.py --variant 3 on it (the simple one, after the user's picture); the auto-build snippet before </body>;
the index from tools/page/template_index.html.   usage: build.py SRC OUTDIR"""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
COLS = [["今の案", "#dcebf2"], ["うすい水色", "#cfe8f4"], ["水色", "#bfe3f2"], ["空色", "#a9daf0"], ["はっきり水色", "#93cfec"], ["少し濃い水色", "#7fc3e6"], ["緑がかった水色", "#a9e0e2"], ["今の灯台の色", "#bfe6f5"]]
PANEL = """<style>#lzp{position:fixed;left:0;right:0;bottom:0;z-index:2147483000;color-scheme:light;background:rgba(255,250,242,.97);color:#26231e;border-top:1px solid #ead9c6;padding:8px 10px;font:600 14px/1.4 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center}
#lzp b{margin-right:4px}#lzp button{font:inherit;min-height:44px;padding:4px 12px 4px 6px;border-radius:999px;border:2px solid #e6c9b6;background:#fff;color:#26231e;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
#lzp button i{width:26px;height:26px;border-radius:50%;border:1px solid #8a8378;flex:none}#lzp button[aria-pressed=true]{border-color:#cf3b1f;background:#fff1ea}#lzp button:focus-visible{outline:3px solid #d65f1c;outline-offset:2px}
#lzp input[type=range]{flex:1 1 220px;min-width:160px;max-width:420px;height:44px;accent-color:#cf3b1f}#lzp label{font-weight:500;font-size:13px;color:#6b6459}#lzs,#rsw{width:34px;height:34px;border-radius:8px;border:1px solid #8a8378;flex:none}
#lzp small{font-weight:500;color:#6b6459}body{padding-bottom:330px}</style>
<div id="lzp"><b>灯室の昼の色</b>__BTNS__<small>質感はガラス風で決定</small><span style="flex-basis:100%;height:0"></span><b>わくと手すりの灰色</b><button type="button" data-t="cool" aria-pressed="true">青みの灰</button><button type="button" data-t="plain" aria-pressed="false">まじりけのない灰</button><button type="button" data-t="warm" aria-pressed="false">あたたかい灰</button><label for="lzl">暗い</label><input type="range" id="lzl" min="8" max="88" step="1" value="24" aria-label="灰色の明るさ"><label for="lzl">明るい</label><button type="button" id="lzr">今の色に戻す</button><i id="lzs"></i><span style="flex-basis:100%;height:0"></span><b>ぼうし（屋根）の赤</b><label for="rh">ピンクより</label><input type="range" id="rh" min="-16" max="22" step="1" value="0" aria-label="屋根の色み"><label for="rh">オレンジより</label><label for="rs">くすんだ</label><input type="range" id="rs" min="35" max="100" step="1" value="71" aria-label="屋根のあざやかさ"><label for="rs">あざやか</label><label for="rl">暗い</label><input type="range" id="rl" min="32" max="78" step="1" value="58" aria-label="屋根の明るさ"><label for="rl">明るい</label><button type="button" id="rr">今の赤に戻す</button><i id="rsw"></i><small id="lzn"></small></div>
<script>{const P=document.getElementById('lzp'),N=document.getElementById('lzn');let sel='#dcebf2',fr='#353c47',tone='cool',rf='#e04848';const RH=document.getElementById('rh'),RS=document.getElementById('rs'),RL=document.getElementById('rl'),RW=document.getElementById('rsw');
/* the roof's red from three sliders (hue about red, how vivid, how light); all at their start it is the app's own #e04848 */
const red=()=>{const T=window.__lzT;if(!T)return;rf=+RH.value===0&&+RS.value===71&&+RL.value===58?'#e04848':'#'+new T.Color().setHSL(((+RH.value+360)%360)/360,+RS.value/100,+RL.value/100,T.SRGBColorSpace).getHexString()};const SL=document.getElementById('lzl'),SW=document.getElementById('lzs');
/* the frame's grey from a tone (a blue grey as now, a plain grey, a warm grey) and a lightness; the first is the app's own #353c47 */
const grey=()=>{const T=window.__lzT;if(!T)return;const l=+SL.value/100,[h,sa]=tone==='cool'?[217/360,.145]:tone==='warm'?[30/360,.1]:[0,0];fr=tone==='cool'&&+SL.value===24?'#353c47':'#'+new T.Color().setHSL(h,sa,l,T.SRGBColorSpace).getHexString()};
/* ガラス風: each of the six panes gets the sky's reflection painted on it: lighter toward the top, a little deeper toward the foot, two slanting glints */
const tex=hex=>{const T=window.__lzT,c=document.createElement('canvas');c.width=64;c.height=128;const g=c.getContext('2d'),k=new T.Color(hex),mx=(a,t)=>'#'+k.clone().lerp(new T.Color(a),t).getHexString(),gr=g.createLinearGradient(0,0,0,128);
  gr.addColorStop(0,mx('#ffffff',.3));gr.addColorStop(.4,hex);gr.addColorStop(1,mx('#2f7fb0',.38));g.fillStyle=gr;g.fillRect(0,0,64,128);g.fillStyle='#ffffff';
  [[6,18,.42],[30,6,.24]].forEach(([x,w,a])=>{g.globalAlpha=a;g.beginPath();g.moveTo(x+14,8);g.lineTo(x+14+w,8);g.lineTo(x+w-4,92);g.lineTo(x-4,92);g.closePath();g.fill()});
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=T.RepeatWrapping;t.repeat.set(6,1);return t};
const put=()=>{grey();red();const R=window.__lzR;if(R&&R.userData.tc!==rf){R.userData.tc=rf;R.color.set(rf)}RW.style.background=rf;const F=window.__lzF;if(F&&F.userData.tc!==fr){F.userData.tc=fr;F.color.set(fr)}SW.style.background=fr;const z=window.__lz;N.textContent='ぼうし：'+rf+'　わく：'+fr+(z?'　灯室：'+sel:'　（灯室の色は昼のまちで変わります）');if(!z||z.userData.tc===sel)return;z.userData.tc=sel;const m=z.material;if(m.map){m.map.dispose();m.map=null}
  {m.map=tex(sel);m.color.set('#ffffff');m.roughness=.1;m.metalness=.05}m.needsUpdate=true};
P.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='rr'){RH.value=0;RS.value=71;RL.value=58;put();return}if(b.id==='lzr'){tone='cool';SL.value=24;P.querySelectorAll('button[data-t]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.t==='cool'));put();return}const k=b.dataset.c?'c':'t';if(k==='c')sel=b.dataset.c;else tone=b.dataset.t;P.querySelectorAll('button[data-'+k+']').forEach(x=>x.setAttribute('aria-pressed',x===b));put()});[SL,RH,RS,RL].forEach(e=>e.addEventListener('input',put));setInterval(put,400)}</script>""".replace('__BTNS__', ''.join('<button type="button" data-c="%s" aria-pressed="false"><i style="background:%s"></i>%s</button>' % (c, c, n) for n, c in COLS))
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
        t = t.replace(a, a + "/* [test page] */window.__lz=lit?null:lz;window.__lzT=THREE;window.__lzF=mat('#353c48');window.__lzR=mat('#e04849');")
        # test page only: the lighthouse's dark parts (gallery floor, posts, bars, rings, rails, spike) get a colour key of their own, so the panel can recolour them alone
        a3 = "new THREE.ConeGeometry(.275,.26,12),x,gy+.36+.13,z),mat('#e04848'));"
        if t.count(a3) != 1:
            sys.exit('roof anchor')
        t = t.replace(a3, a3.replace('#e04848', '#e04849'))  # the roof alone (the tower's red bands keep their colour)
        for a2, n2 in (("cyl(.32,.3,.06,16,x,gy,z,'#353c47');", 1), ("z+Math.sin(a)*.3,'#353c47')}", 1), ("dk='#353c47',ly=gy+.06", 1)):
            if t.count(a2) != n2:
                sys.exit('frame anchor ' + a2)
            t = t.replace(a2, a2.replace('#353c47', '#353c48'))
        SNIP_K = SNIP + PANEL
    else:
        SNIP_K = SNIP
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP_K + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "てっぺんは水色のつつ。手すりは柱だけ。塔に窓はない"],
     ["v1", "案 シンプル（色を試せる）", "下のボタンで、灯室の昼の色、わくと手すりの灰色、ぼうし（屋根）の赤を変えて見られます。質感はガラス風。灯室は、昼はうすい水色のガラス、夕方と夜はあたたかく光るつつ。黒いわく。黒い手すり、少し広い赤いとんがり屋根と小さな先っぽ。塔に青い小さな窓が2つ。タップすると灯室が2回光る。参考：送ってもらった灯台の絵"]]
S = [["灯の町（5月・昼）", "灯", "2000-05-01"], ["夕灯の町（夕方）", "夕灯", "2000-05-01"], ["夜灯の町（夜）", "夜灯", "2000-05-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
import re
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>灯台のガラスの中：比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the lighthouse as it is now and two proposals with a glazed lantern room showing the lamp inside. Pick a proposal and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
