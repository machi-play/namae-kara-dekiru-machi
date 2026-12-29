# builds the private test page fuji.html from a frozen copy of the app (index_orig.html) + the proposal (fix_fuji.py, every variant in one file,
# chosen by window.__FJV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v4 藤棚だけ, #v6 区画をなくす, #v8 遠くからも紫 (1-3, 5 and 7 are no longer on the page)
import hashlib, json, sys
D = '/home/user/proposals/fuji/'
sys.path.insert(0, D)
import fix_fuji as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [fuji] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '藤の花（藤棚・遠くからも紫に）',
  'def': 8,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '花畑は薄紫の小さな五弁花、花壇には高さ.24の細い藤が何本も（花房は丸い粒9つ）', ''],
            [4, '藤棚だけ', '花畑に木の藤棚（紫が主で、5区画に1株ずつ白藤とうす紅藤）。花壇には藤のかわりに菜の花を、藤があった場所に1株ずつ', '足利フラワーパーク・亀戸天神：藤は藤棚で見る花'],
            [6, '区画をなくす', '4の藤棚。花壇はただの芝生（ほかの空き地と同じ、草が2株ずつ）', '藤棚の下と芝生だけの公園（藤棚のある児童公園など）'],
            [8, '遠くからも紫', '6の町で、藤棚の上を葉と花のこんもりした屋根に（上や遠くからは薄紫の屋根で、木組みは縁と柱だけ見える）。外側の花房は長く、紫は少し濃く。白藤とうす紅藤は4と同じく5区画に1株ずつ', '足利フラワーパークの大藤・亀戸天神・河内藤園：上から見ると藤棚は葉と花房の屋根']],
  # [name, birthday, label]
  'towns': [['藤子', '2000-05-01', '丘の上'], ['藤田', '1995-04-20', '川沿い'], ['藤野', '1988-05-12', '町3']],
  'cams': [['town', '町全体（藤棚とまわり）'], ['field', '藤棚（いつもの距離）'], ['close', '藤棚アップ'], ['walk', '歩く高さ'], ['plot', '花壇'], ['all', '全体（遠景）']],
  'camDef': {'close': {'az': .6, 'el': .42, 'd': 1.5, 'dy': .15}, 'walk': {'el': .18, 'd': .85, 'dy': .1}, 'plot': {'az': .6, 'el': .35, 'd': 1.0, 'dy': .2},
             'field': {'az': .6, 'el': .75, 'd': 7, 'dy': 0}, 'town': {'az': .6, 'el': .85, 'd': 13, 'dy': 0}},
}
TOWNS = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
if TOWNS:
    CFG['towns'] = TOWNS
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__FJCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares versions of the wisteria (藤) grown in towns whose name holds 藤: the current small saplings and a wooden wisteria trellis (藤棚) over the flower field, with the flower plots around it as rapeseed or plain lawn, and a trellis with a canopy of leaves and flowers that reads purple from afar.\">")
open(D + 'fuji.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
