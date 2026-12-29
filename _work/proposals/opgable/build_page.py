# builds the private test page opgable.html from a frozen copy of the app (index_orig.html) + fix_opgable.py: every variant in one file, picked when the page
# loads by #v0..#v4 (#v2e etc. opens straight on the last scene and holds it until a tap). A new hash reloads the page so the opening plays again.
# Below: one card per variant with the opening's last scene (portrait / landscape) and a close crop of the same two houses, drawn by the app's own code.
import hashlib, json, sys
D = '/home/user/proposals/opgable/'
sys.path.insert(0, D)
import fix_opgable as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
DEF = int(sys.argv[1]) if len(sys.argv) > 1 else 1
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
rep(F.A_MARK, ''.join(f"if(window.__OGV==={v}){{{F.A_MARK if v == 0 else F.MARK[v]}}}" for v in (0, 1, 2, 3)))
HEAD = ("<script>/* [opgable] variant picked at load (#v0..#v4, +e = start on the last scene and hold it); a new hash reloads */"
        f"{{const m=location.hash.match(/^#v([0-4])(e?)$/);window.__OGV=m?+m[1]:{DEF};window.__OGE=!!(m&&m[2])}}"
        "addEventListener('hashchange',()=>location.reload())</script>\n")
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n', '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + HEAD)
rep("const W0=$('opw'),vp=$('op'),cta=$('octa'),cv=document.createElement('canvas'),c=cv.getContext('2d');vp.prepend(cv);",
    "const W0=$('opw'),vp=$('op'),cta=$('octa');let cv=document.createElement('canvas'),c=cv.getContext('2d');vp.prepend(cv);")
rep("if(t>=DUR&&!auto)auto=setTimeout(", "if(t>=DUR&&!auto&&!window.__OGE)auto=setTimeout(")
rep("  const loop=now=>{raf=0;",
    "  /* [opgable] page only: the opening's drawing on another canvas, for any variant */window.__opShot=(cnv,tt,v)=>{const k=[cv,c,window.__OGV];cv=cnv;c=cnv.getContext('2d');window.__OGV=v;const o=layout(cv.width,cv.height,1);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;draw(tt,o);[cv,c,window.__OGV]=k;return o.btn};\n"
    "  window.__opSkip=()=>skip();\n"
    "  const loop=now=>{raf=0;")
rep("    .then(()=>{if(!W0.isConnected||t>=DUR)return/* already jumped to the last scene */;",
    "    .then(()=>{if(!W0.isConnected||t>=DUR)return/* already jumped to the last scene */;if(window.__OGE){skip();return}")
CARDS = [[0, '現在', '煙突のない家の切妻に、白っぽい無地の丸', ''],
         [1, '丸窓らしく', '少し濃い枠の輪・前の窓と同じ色のガラス・十字の桟の丸窓', '洋館の切妻の丸窓（oeil-de-boeuf、旧古河邸など）'],
         [2, '屋根裏の小窓（四角）', '前の窓と同じ十字の桟の、小さな四角い窓', '屋根裏部屋の妻窓（洋風住宅）'],
         [3, '換気口（ガラリ）', '屋根と同じ傾きの小さな三角に、横の桟が3本', '切妻屋根の妻換気（ガラリ）'],
         [4, 'なし', '煙突のない家は屋根だけ', '']]
PANEL = """
/* [opgable] comparison cards (this page only) */
{const C=%s,css=document.createElement('style');css.textContent=`
  .ogp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .ogp h2{margin:0 0 6px;font-size:14px;font-weight:900}
  .ogp .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px}
  .ogp article{border:1px solid #cfc7b6;background:#fffdf8;border-radius:10px;padding:6px 8px}.ogp article[aria-current=true]{border:2px solid #24231f}
  .ogp b{font-weight:900}.ogp small{display:block;font-size:11px;margin-top:2px}.ogp i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:2px}
  .ogp .lk{display:flex;gap:6px;margin:4px 0}.ogp .lk a{border:1px solid #cfc7b6;border-radius:8px;padding:2px 8px;color:#24231f;text-decoration:none;font-size:11.5px}
  .ogp .lk a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .ogp .im{display:flex;gap:4px;align-items:flex-end;flex-wrap:wrap}.ogp canvas{display:block;border:1px solid #d9d2c3;border-radius:6px;height:160px;width:auto}.ogp canvas.cr{width:100%%;height:auto}`;
  document.head.appendChild(css);const bx=document.createElement('section');bx.className='ogp';bx.setAttribute('aria-label','オープニングの家の切妻の丸');
  bx.innerHTML='<h2>オープニングの家の切妻の丸</h2><div class="cards">'+C.map(([v,n,d,r])=>`<article data-v="${v}"${v===window.__OGV?' aria-current="true"':''}><b>${v} ${n}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}<div class="lk"><a href="#v${v}">オープニング</a><a href="#v${v}e">最後の場面</a></div><div class="im"></div></article>`).join('')+'</div>';
  document.querySelector('.wrap').prepend(bx);
  /* the crop: the green-roof house and its chimney neighbour of the portrait street (ROW 3 and 4), drawn at 4x */
  const crop=v=>{const k=4,w=390*k,h=844*k,big=document.createElement('canvas');big.width=w;big.height=h;window.__opShot(big,7,v);const gy=h*.62,S=w,x0=S*.47,x1=S*.82,y0=gy-S*.27,y1=gy+S*.02,o=document.createElement('canvas');
    o.width=x1-x0;o.height=y1-y0;o.className='cr';o.getContext('2d').drawImage(big,x0,y0,x1-x0,y1-y0,0,0,x1-x0,y1-y0);return o};
  const paint=()=>bx.querySelectorAll('article').forEach(a=>{const v=+a.dataset.v,im=a.querySelector('.im');im.innerHTML='';
    [[390,844],[1440,900]].forEach(([w,h])=>{const cn=document.createElement('canvas');cn.width=w;cn.height=h;window.__opShot(cn,7,v);im.appendChild(cn)});im.appendChild(crop(v))});
  const go=()=>window.__opShot?paint():setTimeout(go,100);document.fonts.load('900 40px "Zen Maru Gothic"','名前からできる、世界に一つのまちをつくる').then(go,go)}
""" % json.dumps(CARDS, ensure_ascii=False)
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + PANEL + "}\n</script>")
rep("<title>名前からできるまち</title>", "<title>オープニングの家の切妻の丸</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares what sits in the gable of the flat houses in its opening picture story: a pale disc, a framed round window, a small square attic window, a slatted gable vent, or nothing. Also called オープニングの切妻.\">")
open(D + 'opgable.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'default', DEF)
