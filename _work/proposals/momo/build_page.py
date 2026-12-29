# builds the private test page momo.html from a frozen copy of the app (work/v12p/main_174e.html, main with plots v5: a 桃 town's plots are lawn) + fix_momo.py
# (variant 12 in two forms, chosen by window.__MOMOV, the colours by FLC.momo) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged; #v12 花桃の里（株立ちの木） with smooth crowns (fix_momo.py --variant 12 --plain), the default; #v120 the same trees as before,
#   their crowns freckled flower by flower (fix_momo.py --variant 12)
import hashlib, json, sys
D = '/home/user/proposals/momo/'
sys.path.insert(0, D)
import fix_momo as F
ORIG = open(D + 'work/v12p/main_174e.html', encoding='utf-8').read()  # copy of main md5 174e0912233d5f4b23dd5aaf1f4bbfc9
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# 12 (smooth) and 120 (freckled) draw their 花桃の里 (their walks recorded for the walk camera); v0 keeps main's field
def walked(src, n):
    s = src.replace('function momoField(', 'function momoField%d(' % n, 1)
    a = "      /* the walk: a gravel strip"
    assert s.count(a) == 1
    return s.replace(a, "      (window.__mWk=window.__mWk||[]).push([x0,ty,z0,ax,pc,sl,sh]);\n" + a)
rep(F.A_FLD, walked(F.plain(F.FIELD12), 12) + walked(F.FIELD12, 120) + F.A_FLD + "(window.__mFld=window.__mFld||[]).push([x0,ty,z0]);")
rep(F.A_FLD2, F.A_FLD2 + "      if(fk==='momo'&&window.__MOMOV>=12){(window.__MOMOV===12?momoField12:momoField120)(x0,ty,z0,xl,xh,zl,zh,q,cc,P);return}\n")
# page hooks (as on the other comparison pages): camera presets, a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [momo] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,fade,N,composer});window.__R3=R3;""")
C12 = json.loads(F.VARIANTS[12]['colors'][5:].replace("'", '"'))
CFG = {
  'title': '桃の花（花桃の里）',
  'def': 12,
  # [hash number, name, what it is, reference, label shown instead of the number]
  'cards': [[0, '現在', '花畑は他の季節と同じ淡いピンクの星形の花、区画は芝生のまま', ''],
            [12, F.VARIANTS[12]['name'] + '・なめらか', '株立ちの木の花桃の里。樹冠の形と、房の間のくぼみや下側の濃い陰はそのまま、表面の花一つずつのつぶつぶ模様をなくして、なめらかな一色に', F.VARIANTS[12]['ref']],
            [120, F.VARIANTS[12]['name'] + '・つぶつぶ（前）', '同じ木で、樹冠の表面に花一つずつのつぶつぶ模様がある、これまでの12', '', '12前']],
  'col': {0: ['#ff9ec4', '#ffb8d4'], 12: C12, 120: C12},
  'towns': [['桃子', '2000-03-03', '桃子（海辺）'], ['もも', '2011-04-10', 'もも（海辺）'], ['桃太', '1995-07-21', '桃太']],
  'scenes': [['momo', '桃のまち']],
  'cams': [['walk', '花桃の道'], ['close', '花のアップ'], ['far', '遠景（全体）']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__MMCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares versions of the peach blossom (桃の花): the current field, and a 花桃の里 of low-branching flowering peach trees along a walk, with smooth crowns or with crowns freckled flower by flower.\">")
open(D + 'momo.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
