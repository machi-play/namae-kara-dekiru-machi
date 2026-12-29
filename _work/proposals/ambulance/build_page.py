# builds the private test page (page/): index.html (cards #v0..#v4, the close-ups and the wide shot as pictures, a live frame) + one full copy
# of the app per card made by fix_ambulance.py from the frozen copy index_orig.html (v0 = unchanged main), each with the same page-only hook
# (scene and camera from the frame's hash). The pictures come from work/shots (work/shots.js). The app itself is never touched.
import hashlib, json, os, shutil, sys
D = '/home/user/proposals/ambulance/'
sys.path.insert(0, D)
import fix_ambulance as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
HOOK = open(D + 'src/hook.js', encoding='utf-8').read()
os.makedirs(D + 'page/img', exist_ok=True)


def hook(t):
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
        "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n"
        "  /* [ambulance] camera presets for the comparison page */\n"
        "  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};\n"
        "  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};\n"
        "  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


for v in (0, 1, 2, 3, 4):
    t = ORIG if v == 0 else F.apply(ORIG, v)
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))
    for sc in ('day', 'night'):
        for k in ('side', 'back', 'q34', 'wide'):
            shutil.copy(D + 'work/shots/v%d_%s_%s.png' % (v, sc, k), D + 'page/img/v%d_%s_%s.png' % (v, sc, k))

CFG = {
  # [variant, name, description, reference]
  'cards': [[0, '現在', '白い箱型の車体、赤い腰の帯と屋根前の赤ランプ、横に白地の「救急車」の札。後ろは救急入口の赤い枠に1cmほどめり込んでいる', ''],
            [1, '高規格救急車', '運転席の上まで続く高い屋根、短い鼻先、屋根の前に横長の赤い警光灯。赤い帯＋オレンジの細線、左に引き戸、後ろは観音開き、横と後ろに赤い「救急」', 'トヨタ ハイメディック（東京消防庁などの高規格救急車）'],
            [2, '2B型救急車（標準ルーフ）', '低い屋根のワンボックス。屋根の前に赤い回転灯2つとサイレン、赤い帯1本、すりガラスに赤い「救急」、後ろははね上げのバックドア', '1990年代の消防本部のハイエース救急車（標準ルーフの2B型）'],
            [3, '新しい高規格救急車', '高い屋根に細いLEDの警光灯、バンパーにも赤い点滅灯。太い赤帯、横と屋根に赤いスター・オブ・ライフ、後ろのドアに赤白の反射シェブロン', '近年の高規格救急車（後部の反射シェブロン、スター・オブ・ライフ。赤十字は救急車には使えない）'],
            [4, '昭和の救急車（ワゴン型）', '長いボンネットの低いワゴン。屋根に赤い回転灯1つとクロームのサイレン、フェンダーミラー、丸いライト、クロームのバンパー、細い赤線と「救急」', 'トヨタ クラウン／日産 セドリックの救急車（1960〜70年代、地方で長く使われた型）']],
  'views': [['side', '横（左側）'], ['back', '後ろ（建物を外して）'], ['q34', '斜め前'], ['wide', '病院全体']],
  'scenes': [['day', '昼'], ['night', '夜']],
  'towns': [['健一', '2000-05-01'], ['蓮夏', '1993-02-19'], ['彩香', '2002-01-14']],
  'cams': [['q34', '斜め前'], ['side', '横'], ['top', '真上'], ['wide', '病院全体'], ['all', '町全体']],
}
PAGE = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>救急車のデザイン（比較）</title>
<meta name="claude:search" content="A private comparison page for a small 3D town toy: four designs for the ambulance parked at the hospital's emergency entrance, after real Japanese ambulances (a high-roof HIMEDIC type, a standard-roof 1990s van with rotating beacons, a recent high-spec type with rear chevrons and the star of life, a 1960s-70s station-wagon ambulance), against the current one; close-ups by day and night and a live view.">
<style>
body{margin:0;background:#efebe3;color:#24231f;font:13px/1.45 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif}
main{max-width:1200px;margin:0 auto;padding:10px 12px 18px}
h1{font-size:16px;font-weight:900;margin:2px 0 8px}
h2{font-size:13px;font-weight:900;margin:14px 0 4px}
.vs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}
a.vb{display:block;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:7px 9px;text-decoration:none}
a.vb b{display:block;font-weight:900}a.vb small{display:block;font-size:11.5px;margin-top:2px}
a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
.ref{margin:8px 0 0;font-size:12px;color:#5d5648}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin-top:6px}
figure{margin:0;background:#fffdf8;border:1px solid #cfc7b6;border-radius:10px;overflow:hidden}
figure img{display:block;width:100%;height:auto;cursor:zoom-in}
figcaption{font-size:11.5px;padding:3px 7px;color:#5d5648}
.row{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin-top:8px}
.gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:4px;min-width:3em}
button{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:32px;cursor:pointer}
button[aria-pressed=true]{background:#24231f;border-color:#24231f;color:#fff}
button:focus-visible,a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
iframe{display:block;width:100%;height:72vh;min-height:500px;border:1px solid #cfc7b6;border-radius:12px;margin-top:8px;background:#fff}
dialog{border:0;padding:0;background:transparent;max-width:96vw}dialog img{display:block;max-width:96vw;max-height:92vh;border-radius:10px}
dialog::backdrop{background:rgba(20,18,14,.8)}
@media (max-width:900px){.vs{grid-template-columns:repeat(2,minmax(0,1fr))}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head><body><main>
<h1>救急車のデザイン（12/11）</h1>
<nav class="vs" id="cards" aria-label="案"></nav>
<p class="ref" id="ref"></p>
<div id="shots"></div>
<h2>動かして見る</h2>
<div class="row" id="tw" role="group" aria-label="町"></div>
<div class="row" id="sc" role="group" aria-label="時間"></div>
<div class="row" id="cm" role="group" aria-label="カメラ"></div>
<iframe id="fr" title="町"></iframe>
<dialog id="dl"><img id="dli" alt=""></dialog>
</main><script>
const CFG=__CFG__,$=id=>document.getElementById(id),ST={v:1,t:0,s:'昼',cam:'q34'};
const pv=()=>{const m=location.hash.match(/^#v(\\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1]))ST.v=+m[1]};pv();
const src=()=>{const [n,b]=CFG.towns[ST.t];return 'v'+ST.v+'.html#'+[['n',n],['b',b],['sc',ST.s],['cam',ST.cam]].map(([k,v])=>k+'='+encodeURIComponent(v)).join('&')};
let cur='';const load=()=>{const s=src();if(s===cur)return;cur=s;$('fr').src=s};
const draw=()=>{const c=CFG.cards.find(c=>c[0]===ST.v);
  $('cards').innerHTML=CFG.cards.map(([v,t,d])=>`<a class="vb" href="#v${v}"${v===ST.v?' aria-current="true"':''}><b>${v} ${t}</b><small>${d}</small></a>`).join('');
  $('ref').textContent=c[3]?'参考：'+c[3]:'いまの本体そのまま';
  $('shots').innerHTML=CFG.scenes.map(([s,sl])=>`<h2>${sl}</h2><div class="grid">`+CFG.views.map(([k,l])=>`<figure><img src="img/v${ST.v}_${s}_${k}.png" alt="${c[1]}・${sl}・${l}" loading="lazy" width="1800" height="1200"><figcaption>${l}</figcaption></figure>`).join('')+'</div>').join('');
  $('tw').innerHTML='<span class="gl">町</span>'+CFG.towns.map(([n],i)=>`<button type="button" data-t="${i}" aria-pressed="${i===ST.t}">${n}</button>`).join('');
  $('sc').innerHTML='<span class="gl">時間</span>'+CFG.scenes.map(([,s])=>`<button type="button" data-s="${s}" aria-pressed="${s===ST.s}">${s}</button>`).join('');
  $('cm').innerHTML='<span class="gl">カメラ</span>'+CFG.cams.map(([k,t])=>`<button type="button" data-c="${k}" aria-pressed="${k===ST.cam}">${t}</button>`).join('')};
addEventListener('hashchange',()=>{pv();draw();load()});
document.addEventListener('click',e=>{const im=e.target.closest('figure img');if(im){$('dli').src=im.src;$('dli').alt=im.alt;$('dl').showModal();return}
  if(e.target.closest('dialog')){$('dl').close();return}
  const b=e.target.closest('[data-t],[data-s],[data-c]');if(!b)return;
  if(b.dataset.t)ST.t=+b.dataset.t;else if(b.dataset.s)ST.s=b.dataset.s;else ST.cam=b.dataset.c;draw();load()});
draw();load();
</script></body></html>
"""
open(D + 'page/index.html', 'w', encoding='utf-8').write(PAGE.replace('__CFG__', json.dumps(CFG, ensure_ascii=False)))
print('ok')
