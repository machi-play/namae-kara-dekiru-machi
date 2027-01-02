# builds the private test page opsun.html from a frozen copy of the app (index_orig.html) + the proposal (fix_opsun.py): every variant in one file,
# picked when the page loads by #v0..#v4 (window.__OSP; a new hash reloads the page so the opening plays again). The app itself is never touched.
# Below the cards: the selected variant's last scene (and one frame mid-way) drawn by the app's own opening code at eight screen sizes, next to 0 現在.
import hashlib, json, sys
D = '/home/user/proposals/opsun/'
sys.path.insert(0, D)
import fix_opsun as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
DEF = int(sys.argv[1]) if len(sys.argv) > 1 else 1
t = ORIG


def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


# the proposal's edits, with its numbers read from window.__OSP; #v0 uses numbers that give exactly today's positions
for a, b in F.edits(None, params={k: f'__OSP.{k}' for k in ('K', 'HS', 'HB', 'SX', 'BX', 'CL')}):
    rep(a, b)
P = {0: dict(K=1e9, HS=.42 / .62, HB=.43 / .62, SX=.32, BX=.68, CL=1)}
for v, p in F.VARIANTS.items():
    if p:
        P[v] = {k: eval(p[k]) for k in ('K', 'HS', 'HB', 'SX', 'BX', 'CL')}
HEAD = ("<script>/* [opsun] the variant is picked when the page loads (#v0..#v4); a new hash reloads it so the opening plays again */"
        f"window.__OSPS={json.dumps(P)};window.__OSV=+((location.hash.match(/^#v([0-4])$/)||[])[1]??{DEF});window.__OSP=__OSPS[__OSV];"
        "addEventListener('hashchange',()=>location.reload())</script>\n")
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n', '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + HEAD)
# page hooks: the opening's own drawing, pointed at another canvas for the gallery, and a still frame at any time for the screenshots
rep("const W0=$('opw'),vp=$('op'),cta=$('octa'),cv=document.createElement('canvas'),c=cv.getContext('2d');vp.prepend(cv);",
    "const W0=$('opw'),vp=$('op'),cta=$('octa');let cv=document.createElement('canvas'),c=cv.getContext('2d');vp.prepend(cv);")
rep("  const loop=now=>{raf=0;",
    "  /* [opsun] page only */window.__opShot=(cnv,tt,prm)=>{const k=[cv,c,__OSP];cv=cnv;c=cnv.getContext('2d');window.__OSP=prm;const o=layout(cv.width,cv.height,1);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;draw(tt,o);[cv,c,window.__OSP]=k;return o.btn};\n"
    "  window.__opStill=tt=>{cancelAnimationFrame(raf);raf=0;T0=performance.now()-tt*1000;show(tt)};\n"
    "  const loop=now=>{raf=0;")

CARDS = [[0, '現在', '太陽は画面の上から20%、鳥は19%。縦長の画面ほど地平線から遠い', ''],
         [1, '横長と同じ間合い', '空の枠（地平線から上、幅の0.9倍まで）の中で、今の横長画面と同じ割合に置く', 'パソコン・iPadの今の絵を基準に、縦長でも同じ構図'],
         [2, '三分割の対角線', '太陽は枠の上1/3の線と左1/3、鳥は下1/3の線の近く（屋根の上）で右へ。左上→右下の対角線', '写真・絵画の三分割法'],
         [3, '低い朝の太陽', '太陽を屋根に近い朝日の高さに下げ、鳥はその反対側の少し高いところ', '絵本の表紙によくある、町の上にのぼる朝日'],
         [4, '少しだけ下げる', '空の枠を幅の1.1倍までにして、今の絵との違いを小さく。雲は半分だけ寄せる', '今の絵からの控えめな修正']]
SIZES = [[390, 844, 'iPhone 14'], [375, 667, 'iPhone SE'], [430, 932, 'iPhone Pro Max'], [360, 800, 'Android'], [360, 780, '19.5:9'], [380, 940, '縦長 2.47:1（報告の画面）'],
         [820, 1180, 'iPad'], [1440, 900, 'PC'], [1280, 720, 'PC 16:9']]
PANEL = """
/* [opsun] comparison cards and gallery (this page only) */
{const C=%s,SZ=%s,css=document.createElement('style');css.textContent=`
  .osp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .osp h2{margin:0 0 6px;font-size:14px;font-weight:900}.osp h3{margin:10px 0 4px;font-size:13px;font-weight:900}
  .osp nav{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}
  .osp a{display:block;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:6px 8px;text-decoration:none}
  .osp a[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .osp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .osp b{font-weight:900;display:block}.osp small{display:block;font-size:11px;opacity:.92;margin-top:2px}.osp i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .osg{display:flex;flex-wrap:wrap;gap:12px 14px;align-items:flex-end}.osg figure{margin:0;display:flex;gap:4px;align-items:flex-end}.osg figcaption{font-size:11px;margin-top:2px}
  .osg canvas{display:block;height:220px;width:auto;border:1px solid #d9d2c3;border-radius:6px}.osg .w canvas{height:150px}.osg div{text-align:center;font-size:10.5px}
  @media (max-width:900px){.osp nav{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:520px){.osp nav{grid-template-columns:1fr}.osg canvas{height:170px}.osg .w canvas{height:110px}}`;
  document.head.appendChild(css);const bx=document.createElement('section');bx.className='osp';bx.setAttribute('aria-label','オープニングの太陽と鳥の位置');
  bx.innerHTML='<h2>オープニングの太陽と鳥の位置</h2><nav aria-label="案">'+C.map(([v,n,d,r])=>`<a href="#v${v}"${v===window.__OSV?' aria-current="true"':''}><b>${v} ${n}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')+'</nav>'
    +`<h3>画面の大きさごと（左：0 現在の最後／中：${window.__OSV} の最後／右：${window.__OSV} の途中 2.6秒）</h3><div class="osg"></div>`;
  document.querySelector('.wrap').prepend(bx);
  const g=bx.querySelector('.osg'),pill=(x,b)=>{x.fillStyle='rgba(255,253,249,.82)';x.beginPath();x.roundRect(b.w-10-98,10,98,22,11);x.fill();x.fillStyle='#6f6558';x.font='700 11px "Zen Maru Gothic",sans-serif';x.textAlign='right';x.textBaseline='middle';x.fillText('タップでスキップ',b.w-20,21)},
    btn=(x,B)=>{x.fillStyle='#d9573b';x.beginPath();x.roundRect(B.x,B.y,B.w,B.h,B.h/2);x.fill();x.fillStyle='#fff';x.font=`900 ${B.f}px "Zen Maru Gothic",sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText('まちをつくる',B.x+B.w/2,B.y+B.h/2)};
  const paint=()=>{g.innerHTML='';SZ.forEach(([w,h,n])=>{const f=document.createElement('figure');if(w>h)f.className='w';
    [[0,7],[window.__OSV,7],[window.__OSV,2.6]].forEach(([v,tt])=>{const d=document.createElement('div'),cn=document.createElement('canvas');cn.width=w;cn.height=h;const B=window.__opShot(cn,tt,__OSPS[v]),x=cn.getContext('2d');
      if(tt>=7){btn(x,B)}else pill(x,{w});d.append(cn,v+(tt<7?' 途中':''));f.appendChild(d)});
    const cap=document.createElement('figcaption');cap.textContent=`${n} ${w}×${h}`;f.firstChild.appendChild(cap);g.appendChild(f)})};
  const go=()=>window.__opShot?paint():setTimeout(go,100);document.fonts.load('900 40px "Zen Maru Gothic"','名前からできる、世界に一つのまちをつくる').then(go,go)}
""" % (json.dumps(CARDS, ensure_ascii=False), json.dumps(SIZES, ensure_ascii=False))
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + PANEL + "}\n</script>")
rep("<title>名前からできるまち</title>", "<title>オープニングの太陽と鳥の位置</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares where the sun and the bird end up in its opening picture story on tall phones, tablets and desktops: measured up from the horizon instead of from the top of the screen. Also called オープニングの太陽と鳥.\">")
open(D + 'opsun.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'default', DEF)
