#!/usr/bin/env python3
# builds the private test page lhbeam.html from a frozen copy of the app (index_orig.html) + the proposal (fix_lhbeam.py, every variant in one file,
# chosen by window.__LBV when the town is built) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged (現在), #v1.. the proposals
import hashlib, json, sys
D = '/home/user/proposals/lhbeam/'
sys.path.insert(0, D)
import fix_lhbeam as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG


def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a))
    t = t.replace(a, b)


for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks: landmark places, a hold on the frame loop (for still pictures at a chosen moment), a pose the draw loop keeps (as the catalog's), sync build
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;R3.lms.push([k,x,y,z,face,S]);")
rep("R3.buildGen=function*(T){WT.yc=0;", "R3.buildGen=function*(T){R3.lms=[];WT.yc=0;")
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;draw(t)}",
    "function frame(t){requestAnimationFrame(frame);if(R3.hold||!world||R3.busy||document.hidden||!onScreen)return;draw(t)}")
rep("/* when zoomed in, look at the town rather than the rock below it */\n    {", "/* when zoomed in, look at the town rather than the rock below it */\n    if(!R3.catOn){")
rep("R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
    "R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};"
    "R3.lb={THREE,camera,controls,scene,renderer,get world(){return world},get anim(){return anim},draw:t=>draw(t),"
    "build:T=>{R3.rvStop();R3.catOn=false;firstFit=true;const g=R3.buildGen(T);R3.busy=g;try{for(const _ of g);}finally{R3.busy=null}controls.autoRotate=false;rotLeft=0;zoomTo=null;zf=null;fit(true)},"
    "home:()=>{R3.catOn=false;zoomTo=null;rotLeft=0;fit(true)},"
    # the catalog's 白い灯台 card: target 0.7 above the lighthouse's foot, 35 deg round from the way in, 22 deg up, 5.5 away
    "cat:(o={})=>{const e=R3.lms.find(l=>l[0]==='light');if(!e)return false;const deg=Math.PI/180,d=o.d??5.5,el=(o.el??22)*deg,az=e[4]+(o.az??35)*deg;controls.minDistance=Math.min(controls.minDistance,.45);"
    "world.updateMatrixWorld(true);const tg=world.localToWorld(new THREE.Vector3(e[1],e[2]+(o.dy??.7),e[3]));controls.target.copy(tg);"
    "camera.position.set(tg.x+d*Math.cos(el)*Math.sin(az),tg.y+d*Math.sin(el),tg.z+d*Math.cos(el)*Math.cos(az));camera.lookAt(tg);R3.catOn=true;controls.update();return true}};")
# the app's opening, demo and how-to are not used here (as on the catalog page): the stage shows the town at once
rep("}else play()};introPlay(IH);", "}else play()};")
rep("\nintroDemo();\n", "\n")
rep("{const W0=$('opw'),vp=$('op'),", "if(0){const W0=$('opw'),vp=$('op'),")
_l = t.split('\n')
_i = [k for k, l in enumerate(_l) if l.startswith('<div id="opw" class="opw">')]
assert len(_i) == 1
del _l[_i[0]]
t = '\n'.join(_l)
rep('<div class="fig pre" id="fig">', '<div class="fig" id="fig">')
rep('<div id="intro" class="intro">', '<div id="intro" class="intro" hidden>')
CFG = {
    'title': '灯台の光が海を照らす',
    'def': F.REC,
    'cards': [[0, '現在', '夜にしても光の帯が一度も出ない。灯台の足もとの広場と砂浜を「陸」と見なして、どの向きでも消している', '']] + [[v] + F.CARDS[v] for v in F.VARIANTS if v],
    # [name, month, time, season label]
    'towns': [['灯', '5', '夜', '灯・夜'], ['光', '8', '夜', '光・夏の夜'], ['輝', '1', '夜', '輝・冬の夜'], ['灯', '10', '夕方', '灯・夕方']],
    'cams': [['all', '全体'], ['cat', 'カタログの今の構図'], ['catn', '陸側から海へ（カタログ案）']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n", "renderSaved();setMode('one');\nwindow.__LBCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the lighthouse's rotating beams at night: today they are almost never seen; the proposals let them sweep clearly over the sea. Also called 灯台の光.\">")
open(D + 'lhbeam.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
