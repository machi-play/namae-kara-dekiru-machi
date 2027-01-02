# builds index.html (live page) = app copy (index_orig.html) + mountain variants (variants.js) + test panel (panel.js)
import hashlib,json
D='/home/user/proposals/mountain/'
src=open(D+'index_orig.html',encoding='utf-8').read()
print('src md5',hashlib.md5(src.encode('utf-8')).hexdigest())
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
META=json.load(open(D+'meta.json',encoding='utf-8'))
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
# the variant code sits just before the terrain loop (everything it uses is defined by then)
rep("    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);\n      if(isW(c)){box(1,-.3-BOT,1,x0,BOT,z0,'#6c4a36');",
    V+"\n    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);\n      if(isW(c)){box(1,-.3-BOT,1,x0,BOT,z0,'#6c4a36');")
# a mountain cell of a variant (or none at all, for the cost baseline) is drawn by the variant
rep("      const rockSide=c.e>=3&&T.ter==='山あい';",
    "      if(MSET.has(c)&&(MV||window.__MNONE)){box(1,-.3-BOT,1,x0,BOT,z0,'#6c4a36');if(MV&&!window.__MNONE)mtnCell(c,x0,z0);continue}\n      const rockSide=c.e>=3&&T.ter==='山あい';")
# pinned mountain cells (tunnel hills, groves) keep the app's block, in the variant's colours
rep("      const g=GR[T.season];if(T.ter!=='山あい')return","      if(MV&&T.ter==='山あい'&&c.e>=3&&c.t==='grass')return mtnFlat(c);const g=GR[T.season];if(T.ter!=='山あい')return")
rep("{const bt=c.wet?.16:.08;if(ty-bt>-.3)box(gw,ty-bt+.3,gd,gx,-.3,gz,rockSide?'#958a7f':'#8d603f')}","{const bt=c.wet?.16:.08;if(ty-bt>-.3)box(gw,ty-bt+.3,gd,gx,-.3,gz,rockSide?(MV?mtnSide(c):'#958a7f'):'#8d603f')}")
# 富士山型 3c reaches the clouds' height: they float a little above its summit instead
rep("const ch=L.maxE*STEP+3.4;","const ch=Math.max(L.maxE*STEP+3.4,MV===3&&!window.__MNONE?GMAX+1.3:0);")
# after all merged meshes: the variant's own extra meshes
rep("    yield;flush(world);flushI(world);","    yield;flush(world);flushI(world);mtnFlush&&mtnFlush();{const sc=sun.shadow.camera,k=N*(MV?(window.__mtSC||.9):.9);sc.left=sc.bottom=-k;sc.right=sc.top=k;sc.updateProjectionMatrix()}window.__mtB=(window.__mtB||0)+1;")
rep("if(reset){resetPose(camera,need);controls.target.set(0,-N*.22,0)}","if(reset){resetPose(camera,need);controls.target.set(0,-N*.22,0);if(window.__mtDY){camera.position.y+=window.__mtDY;controls.target.y+=window.__mtDY}}")
# a tall summit (富士山型 3b/3c): the whole-island view steps back just enough to keep it in frame
rep("const t=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),need=Math.max(N*1.08/(2*t),N*1.5/(2*t*camera.aspect));",
 "const t=Math.tan(THREE.MathUtils.degToRad(camera.fov/2));let need=Math.max(N*1.08/(2*t),N*1.5/(2*t*camera.aspect));"
 "window.__mtDY=0;if(window.__mtSummit&&world){/* [mountain] a tall summit stays inside the frame of the starting view: first look a little higher (the island sinks in the frame), then step back, until it is below 88% of the height */"
 "const tc=camera.clone();tc.aspect=camera.aspect;tc.updateProjectionMatrix();world.updateMatrixWorld(true);const S=world.localToWorld(new THREE.Vector3(...window.__mtSummit)),B=world.localToWorld(new THREE.Vector3(N/2,-.3,N/2));"
 "const wd=Math.max(N*1.08/(2*t),N*1.5/(2*t*Math.max(1,camera.aspect))),mn=wd*.26*(camera.aspect<1?.8:1);"
 "const pose=(k,dy)=>{const D=need*k,f=Math.min(1,Math.max(0,(D-mn)/(D*1.08-mn))),ty=THREE.MathUtils.lerp(.35,-N*.22+dy,f);resetPose(tc,D);tc.position.y+=ty+N*.22;tc.lookAt(0,ty,0);tc.updateMatrixWorld(true);return [S.clone().project(tc).y,B.clone().project(tc).y]};"
 "const cmin=Math.min(pose(1,0)[1],-.6);let k=1,dy=0,ok=false;for(;k<1.8&&!ok;k+=.02){for(dy=0;dy<N*.6;dy+=.1){const [sy,by]=pose(k,dy);if(by<cmin)break;if(sy<=.88){ok=true;break}}if(ok)break}"
 "need*=k;window.__mtFitK=k;window.__mtDY=dy}")
# camera: presets bypass the zoom-height rule while active
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance))),lo=",
    "    if(!window.__MCAM){const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance))),lo=")
rep("ty=THREE.MathUtils.lerp(.35,-N*.22*(1-lo),f),dy=ty-controls.target.y;","ty=THREE.MathUtils.lerp(.35,-N*.22*(1-lo)+(window.__mtDY||0),f),dy=ty-controls.target.y;")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [mountain] camera presets: 全体 = the app's own view; 正面 / 斜め / 低い目線 frame the mountain from the town */
  R3.mtView=kind=>{if(!world)return false;world.updateMatrixWorld(true);controls.autoRotate=false;zoomTo=null;rotLeft=0;const M=window.__mtInfo;
    if(kind==='all'||!M){window.__MCAM=false;controls.maxPolarAngle=THREE.MathUtils.degToRad(80);resetPose(camera,fitD);controls.target.set(0,-N*.22,0);if(window.__mtDY){camera.position.y+=window.__mtDY;controls.target.y+=window.__mtDY}controls.update();syncUI();return true}
    const tw=new THREE.Vector3(M.cx,M.cy,M.cz),dir=new THREE.Vector3(M.dx,0,M.dz).normalize(),TP=Math.max(M.top,window.__mtTop||0),xt=TP-M.top;let pos,tg;
    if(kind==='front'){tg=tw.clone().setY(M.top*.55+xt*.5);pos=tw.clone().addScaledVector(dir,M.R*2.4+5.2+xt*1.3).setY(M.top*.85+2.2+xt*.6)}
    else if(kind==='oblique'){const d2=dir.clone().applyAxisAngle(new THREE.Vector3(0,1,0),.8);tg=tw.clone().setY(M.top*.5+xt*.5);pos=tw.clone().addScaledVector(d2,M.R*2.3+5+xt*1.3).setY(M.top*1.1+3.2+xt*.7)}
    else if(kind==='near'){tg=tw.clone().setY(M.top*.5);pos=tw.clone().addScaledVector(dir.clone().applyAxisAngle(new THREE.Vector3(0,1,0),.35),M.R*1.15+2.4).setY(M.top*.75+1.3)}
    else{tg=tw.clone().setY(M.top*.75+xt*.6);pos=new THREE.Vector3(M.lx,M.ly+.3,M.lz)}
    window.__MCAM=true;controls.maxPolarAngle=THREE.MathUtils.degToRad(89.5);controls.minDistance=Math.min(controls.minDistance,.5);
    controls.target.copy(world.localToWorld(tg.clone()));camera.position.copy(world.localToWorld(pos.clone()));controls.update();syncUI();return true};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim});window.__R3=R3;""")
rep("renderSaved();setMode('one');\n","renderSaved();setMode('one');\nwindow.__MVS="+json.dumps(META['VS'],ensure_ascii=False)+";window.__MTOWNS="+json.dumps(META['TOWNS'],ensure_ascii=False)+";window.__MOPTS="+json.dumps(META['OPTS'],ensure_ascii=False)+";\n"+P+"\n")
rep("<title>名前からできるまち</title>","<title>山の描き方 比較（3D）</title>\n<meta name=\"claude:search\" content=\"名前からできるまちの山の描き方を比べる試作ページ。今の段々の山と、里山・北アルプス・富士山型・棚田と杉林の案を切り替え、季節・昼と夕方・カメラ位置を変えて山あいの町を3Dで見比べる。低ポリゴンの箱庭風。\">")
open(D+'live.html','w',encoding='utf-8').write(src)
print('ok',len(src))
