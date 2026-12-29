# builds the private test page (page/): index.html (cards #v0, #v1, scenes, cameras) + one full copy of the app per card, each made by
# fix_schoolfence.py from the frozen copy index_orig.html (v0 = unchanged main, v1 = the fix),
# plus the same page-only hook in each (camera presets, the scene from the frame's hash). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/schoolfence/'
sys.path.insert(0, D)
import fix_schoolfence as F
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
        "  /* [schoolfence] camera presets for the comparison page */\n"
        "  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};\n"
        "  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};\n"
        "  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;")
    rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
        "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    # page only: a preset low eye inside the yard (as in the report's screenshot) is not lifted over the smoothed floor of the trees and the building
    rep("if(!RV){const lift=floorAt(camera.position.x,camera.position.z)", "if(!RV&&!window.__lgLock){const lift=floorAt(camera.position.x,camera.position.z)")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


for v in (0, 1):
    t = ORIG if v == 0 else F.apply(ORIG)
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))

CFG = {
  'cards': [[0, '現在', 'いまの本体そのまま：校庭の左右の柵は上の横棒1本だけで支柱がなく、奥の端が宙に浮いて終わっている'],
            [1, '修正：柵の端は必ず支柱で終わる', '前・左右の4本の柵とも上下2本の横棒、角と左右の奥の端に太めの端柱、門側は門柱で受ける。間柱は約0.12ごとに等間隔、横棒は柱から柱まで（はみ出しなし）（参考：学校の校庭のネットフェンス／パイプ柵の端柱・コーナー柱・間柱）']],
  # [label, lm, name, birthday, scene, camera]
  'topics': [
    ['学校の柵', [['学 秋', 'school', '学', '2000-05-01', '秋', 'fence'], ['学 夏', 'school', '学', '2000-05-01', '夏', 'fence'], ['学 冬', 'school', '学', '2000-05-01', '冬', 'fence'],
                ['学 夜', 'school', '学', '2000-05-01', '夜', 'fence'], ['健一 秋', 'school', '健一', '2000-05-01', '秋', 'fence'], ['彩香 春', 'school', '彩香', '2002-01-14', '春', 'fence']]],
  ],
  'cams': [['fence', '柵（右）'], ['fenceL', '柵（左）'], ['mid', '校庭の中から'], ['near', '斜め'], ['top', '真上'], ['all', '全体']],
}
PAGE = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>学校の柵の端（比較）</title>
<meta name="claude:search" content="A private comparison page for a small 3D town toy: the school yard fence, current (side rails ending in mid-air) against the fix (every fence run starts and ends on a post).">
<style>
body{margin:0;background:#efebe3;color:#24231f;font:13px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif}
main{max-width:1180px;margin:0 auto;padding:10px 12px 16px}
h1{font-size:16px;font-weight:900;margin:2px 0 8px}
.vs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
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
<h1>学校の柵の端（12/11）</h1>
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
