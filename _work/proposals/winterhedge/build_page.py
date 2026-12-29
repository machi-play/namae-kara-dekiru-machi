# builds a private test page folder: index.html (cards, place / camera / season / time buttons, the town in an iframe) and one app per card, each with the same
# page-only hooks: landmark groups tagged with their key, camera presets, a town made for the chosen place and season, and a message listener for the panel.
#   python3 build_page.py --src MAIN            page/: 継ぎ目なし -- v0 = main (winterhedge v1 merged), v1 = main + fix_hedgeseam.py, v2 = main + fix_hedgeseam.py --summer
#   python3 build_page.py --variants            page_variants/: 冬の生垣 -- v0 = index_orig.html (md5 f63e4ddd...), vN = it + fix_winterhedge.py --variant N (winter only)
# The app itself is never touched.
import hashlib, json, os, sys
D = '/home/user/proposals/winterhedge/'
sys.path.insert(0, D)
import fix_winterhedge as F
import fix_hedgeseam as FS
A = sys.argv[1:]
VARIANTS = '--variants' in A
SRC = D + 'index_orig.html' if VARIANTS else A[A.index('--src') + 1]
ORIG = open(SRC, encoding='utf-8').read()
print('source', SRC, 'md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
OUT = D + ('page_variants/' if VARIANTS else 'page/')
os.makedirs(OUT, exist_ok=True)

# [label, landmark, close-view target (landmark-local), camera offset from it]
PLACES = [['公園・入口', 'park', [-.2, .1, .88], [.32, .3, .62]],
          ['公園・角', 'park', [.84, .12, .84], [-.5, .32, -.42]],
          ['公園・植え込み', 'park', [.62, .08, .28], [-.25, .2, .3]],
          ['図書館', 'library', [-.75, .12, .8], [.4, .32, .62]],
          ['スタジアム', 'stadium', [-.7, .08, .92], [.3, .28, .5]],
          ['ハートの広場', 'heart', [0, .1, .3], [0, 1.0, 1.6]],
          ['展望タワー', 'tower', [-.7, .15, .82], [.3, .35, .6]],
          ['お城', 'castle', [-.32, .1, .7], [.3, .32, .55]],
          ['お寺', 'temple', [-.6, .14, .82], [.3, .32, .55]],
          ['動物園', 'zoo', [-.95, .08, -1.33], [.35, .35, .55]],
          ['市役所', 'hall', [-.74, .1, .9], [.3, .3, .55]]]
V_PLACES = PLACES
V_CARDS = [[0, '現在', '共用の生垣は濃い緑で、上に小さな雪のクッション（肩は緑のまま）。公園・図書館・スタジアムの四角い生垣は真っ白な箱', ''],
         [1, '雪をかぶった常緑の生垣（おすすめ）', '葉は冬の濃い緑。上と肩をやわらかく丸い雪がおおい、外へ少し張り出す。丸い株は頂から肩まで雪。公園・図書館・スタジアムの生垣も同じ', '雪の日のツゲ・イヌツゲの刈り込み生垣'],
         [2, '冬囲い', '生垣を わら（こも）で包み、縄を2本まわして縛る。上にうすく雪。丸い株は わらで包み、肩に縄、頂でしばった わらの先が出る', '札幌・東北の庭の冬囲い（こも巻き・縄がけ）'],
         [4, '落葉した生垣', '葉が落ちた灰茶色の細かい枝のかたまり。上と横から小枝の先がのぞき、雪が小さなかたまりで枝に引っかかる', '冬のドウダンツツジの生垣'],
         [5, 'サザンカの生垣', 'つやのある濃い緑の葉に、赤とピンクの五弁の花が横に咲く。上には うすい雪', '冬に咲くサザンカ・寒椿の生垣'],
         [3, '雪吊り（見送り）', '生垣は高さ10〜14cmほどの低い刈り込みで、雪吊りは松などの高い木のもの。縄が細すぎて見えず、生垣には合わないため作らない', '兼六園の雪吊り']]
S_PLACES = [['公園・入口', 'park', [-.2, .1, .88], [.32, .3, .62]],
            ['公園・角', 'park', [.84, .12, .84], [-.5, .32, -.42]],
            ['公園・全体', 'park', [0, .05, .1], [.55, .8, 1.15]],
            ['公園・植え込み', 'park', [.62, .08, .28], [-.25, .2, .3]],
            ['図書館', 'library', [-.75, .12, .8], [.4, .32, .62]],
            ['スタジアム', 'stadium', [-.6, .1, .92], [.35, .35, .6]]]
S_CARDS = [[0, 'いま（冬の生垣 1 を入れた本番）', '公園・図書館・スタジアムの生垣は四角いブロックを並べたもの。冬はブロックごとに雪がのり、継ぎ目が線になって見える。春〜秋も ブロックの継ぎ目あり', ''],
           [1, '継ぎ目なし（冬）（おすすめ）', '冬は ひと続きの刈り込み生垣：角でつながり、上に ひと続きのやわらかい雪。入口などの切れ目だけ残す。春〜秋は いまのまま', '雪の日のツゲの刈り込み生垣'],
           [2, '継ぎ目なし（春〜秋も）', '1 と同じ形を 春〜秋にも。いまの四角いブロックの並び（わざと二色）をやめ、ひと続きの緑の生垣にする', 'ツゲ・イヌツゲの刈り込み生垣']]
PLACES, CARDS, TITLE = (V_PLACES, V_CARDS, '冬の生垣') if VARIANTS else (S_PLACES, S_CARDS, '継ぎ目のない生垣')
DESC = ('A private test page for a small 3D town toy comparing winter looks for its clipped hedges (the park\'s ring of hedges, library, stadium, heart plaza, tower, castle, temple, zoo and city hall): as they are, snow-capped evergreen, straw-wrapped winter guard (冬囲い), bare enkianthus twigs with caught snow, and sasanqua in flower. Also called 冬の生垣.' if VARIANTS else
        'A private test page for a small 3D town toy comparing its clipped hedges (the park\'s ring and flower boxes, the library, the stadium plaza) built from square blocks with seams against one continuous clipped hedge per run, in winter with a soft roll of snow and in summer. Also called 継ぎ目のない生垣.')
DEF = 1

HOOKS = [
    ("const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);",
     "const g=new THREE.Group();g.userData.S=S;g.userData.lmk=k;g.position.set(x,y,z);g.rotation.y=face;world.add(g);", 1),
    ("const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=face;world.add(g);",
     "const g=new THREE.Group();g.userData.lmk=k;g.position.set(x,y,z);g.rotation.y=face;world.add(g);", 2),
    ("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,", 1),
    ("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
     """  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [winterhedge page] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""", 1),
]

HOOK_JS = r"""/* [winterhedge page] (this page only): the town for the panel's place and season; the panel (the parent page) sends {wh,t,c,m,s} */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const PL=window.__WHPL,st={t:0,c:'near',m:'昼',s:'冬'};
  {const q=new URLSearchParams(location.hash.slice(1));if(q.has('t'))st.t=+q.get('t');if(q.has('c'))st.c=q.get('c');if(q.has('m'))st.m=q.get('m');if(q.has('s'))st.s=q.get('s')}
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),P=PL[st.t]||PL[0],e=[...LM,...LMX].find(l=>l.k===P[1]),fx=new Set(T.fx);if(e){T.A={...T.A,lm:e};T.lm2=null}
    T.time=st.m;T.season=st.s;if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${st.s}・${T.time}」`;return T};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg(),P=PL[st.t]||PL[0];let g=null;world.updateMatrixWorld(true);world.traverse(o=>{if(o.userData.lmk===P[1]&&!g)g=o});
    if(st.c==='all'||!g){R3.fitAll();return}const t=g.localToWorld(new THREE.Vector3(...P[2])),p=g.localToWorld(new THREE.Vector3(P[2][0]+P[3][0]*1.6,P[2][1]+P[3][1]*1.6,P[2][2]+P[3][2]*1.6));/* the app's view is taller than the sheet's: a little further back */
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,p.distanceTo(t)*.9);R3.setPose({p,t});window.__lgLock=true};
  let built='';
  const rebuild=()=>{if(!town||!R3.ready)return false;$('n1').value='雪菜';$('b1').value='1990-01-15';syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}R3.build(town);built=PL[st.t][1]+st.m+st.s;
    const w=setInterval(()=>{if(!R3.busy){clearInterval(w);setTimeout(camTo,300)}},100);return true};
  addEventListener('message',e=>{const d=e.data;if(!d||!d.wh)return;Object.assign(st,{t:d.t,c:d.c,m:d.m,s:d.s||'冬'});if(PL[st.t][1]+st.m+st.s!==built)rebuild();else camTo()});
  $('n1').value='雪菜';$('b1').value='1990-01-15';syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);/* the app's first town of a session is not the usual case: build again, as when one makes a second town */rebuild()}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}"""


def app(src, v):
    t = src
    for a, b, n in HOOKS:
        assert t.count(a) == n, (a[:80], t.count(a))
        t = t.replace(a, b)
    a = "renderSaved();setMode('one');\n}\n</script>"
    assert t.count(a) == 1
    t = t.replace(a, "renderSaved();setMode('one');\nwindow.__WHPL=" + json.dumps(PLACES, ensure_ascii=False) + ";\n" + HOOK_JS + "\n}\n</script>")
    a = "<title>名前からできるまち</title>"
    assert t.count(a) == 1
    t = t.replace(a, '<title>%s %s</title>' % (TITLE, v))
    return t


for v, *_ in CARDS:
    if v == 3:
        continue
    src = ORIG
    rs = (F.reps(v) if v else []) if VARIANTS else (FS.reps(v == 2) if v else [])
    for a, b in rs:
        assert src.count(a) == 1, a[:80]
        src = src.replace(a, b)
    open(OUT + 'v%d.html' % v, 'w', encoding='utf-8').write(app(src, v))

SHELL = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@</title>
<meta name="claude:search" content="@DESC@">
<style>
body{margin:0;background:#f6f3ec;color:#24231f;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif}
.crp{margin:8px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px}
.crp h1{margin:0 0 6px;font-size:15px;font-weight:900;display:flex;align-items:center;gap:8px}
.crp h1::before{content:'';width:22px;height:12px;border-radius:3px;background:linear-gradient(180deg,#f4f6f8 0 35%,#2f6a2f 35%);border:1px solid #9a9488}
.vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
a.vb{display:block;text-align:left;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:6px 8px;text-decoration:none;cursor:pointer}
a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
a.vb.off{cursor:default;opacity:.6;background:#efebe2}
.vb b{font-weight:900;display:block}.vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
.row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
.gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
button{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer}
button[aria-pressed=true]{background:#24231f;border-color:#24231f;color:#fff}
button:focus-visible,a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
iframe{display:block;width:calc(100% - 16px);height:86vh;margin:0 8px 8px;border:1px solid #d9d2c3;border-radius:14px;background:#fff}
@media (max-width:900px){.vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:520px){.vs{grid-template-columns:repeat(1,minmax(0,1fr))}}
</style></head><body>
<section class="crp" aria-label="@TITLE@"><h1>@TITLE@</h1><nav class="vs" aria-label="案" id="vs"></nav>
<div class="row"><div class="gr" role="group" aria-label="場所" id="pl"><span class="gl">場所</span></div>
<div class="gr" role="group" aria-label="カメラ" id="cm"><span class="gl">カメラ</span></div>
@SEASON@<div class="gr" role="group" aria-label="時間" id="tm"><span class="gl">時間</span></div></div></section>
<iframe id="app" title="まち"></iframe>
<script>
const CARDS=@CARDS@,PLACES=@PLACES@,DEF=@DEF@,ST={v:DEF,t:0,c:'near',m:'昼',s:'冬'};
const $=id=>document.getElementById(id),fr=$('app');
$('vs').innerHTML=CARDS.map(([v,t,d,r])=>v===3?`<a class="vb off" aria-disabled="true"><b>${v} ${t}</b><small>${d}</small><i>参考：${r}</i></a>`:`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('');
$('pl').insertAdjacentHTML('beforeend',PLACES.map((p,i)=>`<button type="button" data-t="${i}">${p[0]}</button>`).join(''));
$('cm').insertAdjacentHTML('beforeend',[['near','近く'],['all','全体']].map(([k,t])=>`<button type="button" data-c="${k}">${t}</button>`).join(''));
$('tm').insertAdjacentHTML('beforeend',['昼','夜'].map(t=>`<button type="button" data-m="${t}">${t}</button>`).join(''));
if($('se'))$('se').insertAdjacentHTML('beforeend',['冬','夏'].map(t=>`<button type="button" data-s="${t}">${t}</button>`).join(''));
const sync=()=>{document.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));document.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',ST.t===+b.dataset.t));
  document.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',ST.c===b.dataset.c));document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',ST.m===b.dataset.m));document.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',ST.s===b.dataset.s))};
const load=()=>{fr.src=`v${ST.v}.html#t=${ST.t}&c=${ST.c}&m=${encodeURIComponent(ST.m)}&s=${encodeURIComponent(ST.s)}`};
const send=()=>fr.contentWindow&&fr.contentWindow.postMessage({wh:1,t:ST.t,c:ST.c,m:ST.m,s:ST.s},'*');
let shown=-1;const fromHash=()=>{const m=location.hash.match(/^#v(\\d)$/);ST.v=m&&CARDS.some(c=>c[0]===+m[1]&&c[0]!==3)?+m[1]:DEF;if(ST.v!==shown){shown=ST.v;load()}sync()};
addEventListener('hashchange',fromHash);
document.body.addEventListener('click',e=>{const b=e.target.closest('[data-t],[data-c],[data-m],[data-s]');if(!b)return;if(b.dataset.t)ST.t=+b.dataset.t;if(b.dataset.c)ST.c=b.dataset.c;if(b.dataset.m)ST.m=b.dataset.m;if(b.dataset.s)ST.s=b.dataset.s;sync();send()});
fromHash();
</script></body></html>
"""
SEASON = '' if VARIANTS else '<div class="gr" role="group" aria-label="季節" id="se"><span class="gl">季節</span></div>'
sh = SHELL.replace('@DESC@', DESC).replace('@SEASON@', SEASON).replace('@TITLE@', TITLE).replace('@CARDS@', json.dumps(CARDS, ensure_ascii=False)).replace('@PLACES@', json.dumps([p[:2] for p in PLACES], ensure_ascii=False)).replace('@DEF@', str(DEF))
open(OUT + 'index.html', 'w', encoding='utf-8').write(sh)
print('ok', sorted(os.listdir(OUT)))
