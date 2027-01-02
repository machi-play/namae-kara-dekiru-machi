# builds the private test page (page/): index.html (cards #v0..#v2, scenes, cameras) + one full copy of the app per card, each made by
# fix_later_ground.py from the frozen copy index_orig.html (v0 = unchanged, v1 = all parts + hedge variant 1, v2 = all parts + hedge variant 2,
# v3 = all parts + hedge variant 1 with the wall flights' landings cut to the steps' width (--top b) and two flights in an inside corner moved apart (--corner b)),
# plus the same page-only hook in each (camera presets, the scene from the frame's hash). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/later_ground/'
sys.path.insert(0, D)
import fix_later_ground as F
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
        "  /* [later_ground] camera presets for the comparison page */\n"
        "  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};\n"
        "  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};\n"
        "  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;")
    rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
        "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


for v in (0, 1, 2, 3):
    t = ORIG if v == 0 else F.apply(ORIG, F.ALL, 2 if v == 2 else 1, 'b' if v == 3 else 'a', 'b' if v == 3 else 'a')
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))

CFG = {
  'cards': [[0, '現在', 'いまの本体そのまま'],
            [1, '案1：生垣の内側を回る', '全項目の修正（擁壁沿いの階段は段を踊り場の幅まで広げる。入り隅でぶつかる段どうしの階段は、段をつなぐほうを同じ段差の別の場所へ移す＝階段A）＋病院：生垣を元の長さに戻し、入口を生垣の右へ。生垣の裏を回って左のレーンから玄関へ、右のレーンで出る一方通行。2本の間に玄関への歩道（参考：郊外の総合病院のロータリー）'],
            [2, '案2：出入口1か所の対面通行', '全項目の修正＋病院：生垣を元の長さに戻し、生垣の右に入口と出口を並べた1か所の出入口。歩道は駐車場の横、横断歩道で島へ（参考：中規模病院の駐車場出入口）'],
            [3, '案1＋階段B', '案1と同じ。ただし擁壁沿いの階段は踊り場を段の幅に切り詰めて手すりも内側へ。入り隅でぶつかる2本の階段は、どちらもその場で隅から離して面の反対側へ寄せる']],
  # [label, lm, name, birthday, scene, camera, cell]
  'topics': [
    ['22 車寄せの段差', [['学校', 'school', '学', '2000-05-01', '秋', 'front'], ['動物園', 'zoo', '虎男', '2000-05-01', '夏', 'front'], ['動物園・別の町', 'zoo', '健光', '2003-01-25', '夏', 'front'],
                        ['温泉', 'onsen', '泉', '2000-05-01', '夏', 'front'], ['市役所・手前に1区画', 'hall', '蓮夏', '1993-02-19', '夏', 'front'], ['病院・手前に1区画', 'hospital', '蓮夏', '1993-02-19', '夏', 'front']]],
    ['23・43 地面の色', [['病院 夏', 'hospital', '健一', '2000-05-01', '夏', 'near'], ['病院 冬', 'hospital', '健一', '2000-05-01', '冬', 'near'], ['市役所 秋', 'hall', '都子', '2000-05-01', '秋', 'near'],
                         ['市役所 冬', 'hall', '都子', '2000-05-01', '冬', 'near'], ['ハートの広場 夏', 'heart', '愛子', '2000-05-01', '夏', 'near'], ['ハートの広場 冬', 'heart', '愛子', '2000-05-01', '冬', 'near'],
                         ['お城 春', 'castle', '姫子', '2000-05-01', '春', 'near'], ['お城 冬', 'castle', '姫子', '2000-05-01', '冬', 'near'], ['温泉 冬', 'onsen', '泉', '2000-05-01', '冬', 'near']]],
    ['24・30 敷地の高さ', [['市役所', 'hall', '都子', '2000-05-01', '夏', 'side'], ['病院', 'hospital', '健一', '2000-05-01', '夏', 'side'], ['温泉', 'onsen', '泉', '2000-05-01', '夏', 'side']]],
    ['26 市役所の駐車場', [['市役所', 'hall', '都子', '2000-05-01', '夏', 'near'], ['市役所・手前に1区画', 'hall', '蓮夏', '1993-02-19', '夏', 'near']]],
    ['31 病院の生垣', [['病院', 'hospital', '健一', '2000-05-01', '夏', 'front'], ['病院・手前に1区画', 'hospital', '蓮夏', '1993-02-19', '夏', 'front']]],
    ['54 病院の低い壁', [['病院 右の壁', 'hospital', '健一', '2000-05-01', '夏', 'side2']]],
    ['61 階段の足元', [['トンネル横の家', '', '炎太', '2000-05-01', '夏', 'near', '10,8']]],
    ['65 擁壁の継ぎ目', [['丘の町', '', '稲穂', '2000-05-01', '夏', 'near', '2,6']]],
    ['66 土手と擁壁の角', [['丘の町', '', '稲穂', '2000-05-01', '夏', 'near', '6,7']]],
    ['67 階段の手すり・壁', [['市役所の町', 'hall', '都子', '2000-05-01', '夏', 'near', '4,8'], ['トンネル横の家', '', '炎太', '2000-05-01', '夏', 'near', '10,8']]],
    ['46 階段（外に出られない扉）', [['丘の町', '', '丘子', '2000-05-01', '春', 'near', '3,8'], ['公園の町', '', '友子', '2000-05-01', '春', 'near', '6,1'], ['田んぼの町', '', '稲穂', '2000-05-01', '夏', 'near', '6,2'],
                                   ['梅の町', '', '梅', '2000-05-01', '春', 'near', '2,6'], ['菊の町', '', '菊', '2000-05-01', '秋', 'near', '6,1'], ['病院の町', 'hospital', '健一', '2000-05-01', '夏', 'near', '3,8']]],
    ['72 段の上の家（旅町ほか）', [['旅町', '', '旅', '2000-07-01', '夏', 'near', '3,4'], ['すももの町', '', '李子', '2000-05-01', '春', 'near', '3,4'],
                                ['三日月の町', '', '三月', '2000-05-01', '夏', 'near', '2,5'], ['公園の町（変化なし）', 'park', '友子', '2000-05-01', '春', 'near', '6,2']]],
    ['247-250 擁壁沿いの階段（足元の床・笠石の角・側面）', [['トンネル横の家', '', '炎太', '2000-05-01', '夏', 'near', '10,8'], ['市役所の町', 'hall', '都子', '2000-05-01', '夏', 'near', '4,8'], ['丘の上の家（5,2）', '', '炎太', '2000-05-01', '夏', 'near', '5,2']]],
    ['257 入り隅で重なる階段（陽翔台）', [['陽翔台', '', '陽翔', '2000-05-01', '春', 'near', '9,9']]],
    ['線路の切通しに向いた玄関（旅町）', [['旅町 (4,3)', '', '旅', '2000-07-01', '夏', 'near', '4,3']]],
  ],
  'cams': [['near', '名所'], ['front', '正面'], ['side', '横'], ['side2', '反対の横'], ['top', '真上'], ['all', '全体']],
}
PAGE = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>地面まわりの残り（比較）</title>
<meta name="claude:search" content="A private comparison page for a small 3D town toy: landmark driveways without steps, landmark lawns in the town's own ground colour, landmark plots level with the ground, the city hall's car park, the hospital's full front hedge in two layouts, new flights of steps so every door can be reached, and cleaner retaining walls, grass edges and stair rails.">
<style>
body{margin:0;background:#efebe3;color:#24231f;font:13px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif}
main{max-width:1180px;margin:0 auto;padding:10px 12px 16px}
h1{font-size:16px;font-weight:900;margin:2px 0 8px}
.vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}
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
<h1>地面まわりの残り（22・23/43・24/30・26・31・46・54・61・65・66・67・72・247-250・257）</h1>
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
