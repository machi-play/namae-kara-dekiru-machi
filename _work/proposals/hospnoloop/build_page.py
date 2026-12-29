# builds the private test page (page/): index.html (cards #v0..#v2, scenes, cameras) + one full copy of the app per card, each made by
# fix_hospnoloop.py from the frozen copy index_orig.html (v0 = unchanged main, v1 / v2 = --variant 1 / 2),
# plus the same page-only hook in each (camera presets, the scene from the frame's hash). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/hospnoloop/'
sys.path.insert(0, D)
import fix_hospnoloop as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
HOOK = open(D + 'src/hook.js', encoding='utf-8').read()


def hook(t):
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
        "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n"
        "  /* [hospnoloop] camera presets for the comparison page */\n"
        "  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};\n"
        "  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};\n"
        "  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;")
    rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
        "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


for v in (0, 1, 2):
    t = ORIG if v == 0 else F.apply(ORIG, v)
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))

CFG = {
  'cards': [[0, '現在', 'いまの本体そのまま：ロータリー（車寄せ案1）。左から入り玄関前を通って右へ出る（駐車場は道路より明るい灰色、道路との境に段差の線）'],
            [1, '案1：駐車場の出入口1か所', 'ロータリーなし。玄関から歩道まで白い通路がまっすぐ（生垣の右端のすき間）。駐車場は通路の右に入口・出口共用の出入口1か所、前は植え込み。救急入口はそのまま。駐車場のアスファルトは道路と同じ色、道路との段差なし。道路との境目は、アスファルト・縁石・通路が一続きで歩道まで延び、つなぎ目の線や草のすき間はない。出入口の両側は縁石が切り下げで終わる（参考：ロータリーのない街なかの中規模総合病院の正面、市役所の案26と同じ形）'],
            [2, '案2：＋道路沿いの乗降場', '案1に加え、通路の右に道路沿いの短い乗降場（停車帯）。車は道路から寄せて停まり、後ろの乗降ホームから通路へ。駐車場の出入口はその右。色・段差・道路との境目は案1と同じ（参考：ロータリーのない病院・駅の「一般車乗降場」）']],
  # [label, lm, name, birthday, scene, camera]
  'topics': [
    ['病院（手前が道路）', [['健一 夏', 'hospital', '健一', '2000-05-01', '夏', 'near'], ['健一 冬', 'hospital', '健一', '2000-05-01', '冬', 'near'],
                         ['蓮夏 夏（敷地の前に1区画）', 'hospital', '蓮夏', '1993-02-19', '夏', 'near'], ['蓮夏 冬', 'hospital', '蓮夏', '1993-02-19', '冬', 'near'],
                         ['彩香 夏', 'hospital', '彩香', '2002-01-14', '夏', 'near'], ['健一 夜', 'hospital', '健一', '2000-05-01', '夜', 'near']]],
  ],
  'cams': [['top', '真上'], ['front', '正面'], ['near', '斜め'], ['all', '全体']],
}
PAGE = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>病院のロータリーをなくす（比較）</title>
<meta name="claude:search" content="A private comparison page for a small 3D town toy: the hospital landmark without its drop-off loop, in two layouts (a car park with one way in beside a straight entrance walk; the same with a short drop-off bay along the street), against the current loop.">
<style>
body{margin:0;background:#efebe3;color:#24231f;font:13px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif}
main{max-width:1180px;margin:0 auto;padding:10px 12px 16px}
h1{font-size:16px;font-weight:900;margin:2px 0 8px}
.vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
a.vb{display:block;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:7px 9px;text-decoration:none}
a.vb b{display:block;font-weight:900}a.vb small{display:block;font-size:11.5px;margin-top:2px}
a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
.row{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin-top:8px}
.gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:4px;min-width:3em}
button{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:32px;cursor:pointer}
button[aria-pressed=true]{background:#24231f;border-color:#24231f;color:#fff}
button:focus-visible,a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
iframe{display:block;width:100%;height:78vh;min-height:520px;border:1px solid #cfc7b6;border-radius:12px;margin-top:10px;background:#fff}
@media (max-width:760px){.vs{grid-template-columns:1fr}}
</style></head><body><main>
<h1>病院のロータリーをなくす（12/11）</h1>
<nav class="vs" id="cards" aria-label="案"></nav>
<div class="row" id="tp" role="group" aria-label="項目"></div>
<div class="row" id="sc" role="group" aria-label="場面"></div>
<div class="row" id="cm" role="group" aria-label="カメラ"></div>
<iframe id="fr" title="町"></iframe>
</main><script>
const CFG=__CFG__,$=id=>document.getElementById(id),ST={v:1,t:0,s:0,cam:null};
const pv=()=>{const m=location.hash.match(/^#v(\\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1]))ST.v=+m[1]};pv();
const sc=()=>CFG.topics[ST.t][1][ST.s];
const src=()=>{const [,lm,n,b,s,cam,cell]=sc(),q=[['lm',lm],['n',n],['b',b],['sc',s],['cam',ST.cam||cam]];if(cell)q.push(['cell',cell]);return 'v'+ST.v+'.html#'+q.map(([k,v])=>k+'='+encodeURIComponent(v)).join('&')};
let cur='';const load=()=>{const s=src();if(s===cur)return;cur=s;$('fr').src=s};
const draw=()=>{$('cards').innerHTML=CFG.cards.map(([v,t,d])=>`<a class="vb" href="#v${v}"${v===ST.v?' aria-current="true"':''}><b>${v} ${t}</b><small>${d}</small></a>`).join('');
  $('tp').innerHTML='<span class="gl">項目</span>'+CFG.topics.map(([t],i)=>`<button type="button" data-t="${i}" aria-pressed="${i===ST.t}">${t}</button>`).join('');
  $('sc').innerHTML='<span class="gl">場面</span>'+CFG.topics[ST.t][1].map((s,i)=>`<button type="button" data-s="${i}" aria-pressed="${i===ST.s}">${s[0]}</button>`).join('');
  const c0=ST.cam||sc()[5];$('cm').innerHTML='<span class="gl">カメラ</span>'+CFG.cams.map(([k,t])=>`<button type="button" data-c="${k}" aria-pressed="${k===c0}">${t}</button>`).join('')};
addEventListener('hashchange',()=>{pv();draw();load()});
document.addEventListener('click',e=>{const b=e.target.closest('[data-t],[data-s],[data-c]');if(!b)return;
  if(b.dataset.t){ST.t=+b.dataset.t;ST.s=0;ST.cam=null}else if(b.dataset.s){ST.s=+b.dataset.s;ST.cam=null}else ST.cam=b.dataset.c;draw();load()});
draw();load();
</script></body></html>
"""
open(D + 'page/index.html', 'w', encoding='utf-8').write(PAGE.replace('__CFG__', json.dumps(CFG, ensure_ascii=False)))
print('ok')
