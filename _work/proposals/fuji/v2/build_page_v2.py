# builds the private test page fuji_v2.html from a frozen copy of main (v2/index_orig.html, md5 19dc9ccb...) + fix_fuji_v2.py's trellis, switchable at
# build time by window.__FJV: #v0 = main unchanged (今), #v1 = 藤棚 (fix_fuji_v2.py). The page keeps FLC.fuji so #v0 still draws main's field.
import hashlib, json, sys
D = '/home/user/proposals/fuji/'
sys.path.insert(0, D)
import fuji_body as J, fix_fuji_v2 as F
t = open(D + 'v2/index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
rep(F.A_FIELD, J.fjk(4) + J.RAC + J.SPRAY + J.trellis('v4') + F.A_FIELD + J.FIELD.format(G="&&window.__FJV===1"))
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [fuji] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene});window.__R3=R3;""")
CFG = {
  'title': '藤棚（もう一度）',
  'def': 1,
  'cards': [[0, '今', 'いまの町：花畑は薄紫の小さな五弁花', ''],
            [1, '藤棚', '花畑に木の藤棚（紫が主で、5区画に1株ずつ白藤とうす紅藤）。花壇はほかの町と同じ芝生。12/13に選んだ形', '足利フラワーパーク・亀戸天神：藤は藤棚で見る花']],
  'towns': [['藤子', '2000-05-01', '藤子'], ['藤田', '1995-04-20', '藤田'], ['藤野', '1988-05-12', '藤野']],
  'cams': [['town', '町全体（藤棚とまわり）'], ['field', '藤棚（いつもの距離）'], ['close', '藤棚アップ'], ['walk', '歩く高さ'], ['all', '全体（遠景）']],
  'camDef': {'close': {'az': .6, 'el': .42, 'd': 1.5, 'dy': .15}, 'walk': {'el': .18, 'd': .85, 'dy': .1},
             'field': {'az': .6, 'el': .75, 'd': 7, 'dy': 0}, 'town': {'az': .6, 'el': .85, 'd': 13, 'dy': 0}},
}
if len(sys.argv) > 1:
    CFG['towns'] = json.loads(sys.argv[1])
P = open(D + 'src/panel.js', encoding='utf-8').read().replace('#v0, #v4, #v6, #v8', '#v0, #v1')
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__FJCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing the current flower field of towns whose name holds 藤 with a wooden wisteria trellis (藤棚) over that field.\">")
open(D + 'v2/fuji_v2.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
