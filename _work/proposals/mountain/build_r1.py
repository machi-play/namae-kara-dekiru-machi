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
# after all merged meshes: the variant's own extra meshes
rep("    yield;flush(world);flushI(world);","    yield;flush(world);flushI(world);mtnFlush&&mtnFlush();window.__mtB=(window.__mtB||0)+1;")
# camera: presets bypass the zoom-height rule while active
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance))),lo=",
    "    if(!window.__MCAM){const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance))),lo=")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [mountain] camera presets: 全体 = the app's own view; 正面 / 斜め / 低い目線 frame the mountain from the town */
  R3.mtView=kind=>{if(!world)return false;world.updateMatrixWorld(true);controls.autoRotate=false;zoomTo=null;rotLeft=0;const M=window.__mtInfo;
    if(kind==='all'||!M){window.__MCAM=false;controls.maxPolarAngle=THREE.MathUtils.degToRad(80);resetPose(camera,fitD);controls.target.set(0,-N*.22,0);controls.update();syncUI();return true}
    const tw=new THREE.Vector3(M.cx,M.cy,M.cz),dir=new THREE.Vector3(M.dx,0,M.dz).normalize();let pos,tg;
    if(kind==='front'){tg=tw.clone().setY(M.top*.55);pos=tw.clone().addScaledVector(dir,M.R*2.4+5.2).setY(M.top*.85+2.2)}
    else if(kind==='oblique'){const d2=dir.clone().applyAxisAngle(new THREE.Vector3(0,1,0),.8);tg=tw.clone().setY(M.top*.5);pos=tw.clone().addScaledVector(d2,M.R*2.3+5).setY(M.top*1.1+3.2)}
    else{tg=tw.clone().setY(M.top*.75);pos=new THREE.Vector3(M.lx,M.ly+.3,M.lz)}
    window.__MCAM=true;controls.maxPolarAngle=THREE.MathUtils.degToRad(89.5);controls.minDistance=Math.min(controls.minDistance,.5);
    controls.target.copy(world.localToWorld(tg.clone()));camera.position.copy(world.localToWorld(pos.clone()));controls.update();syncUI();return true};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim});window.__R3=R3;""")
rep("renderSaved();setMode('one');\n","renderSaved();setMode('one');\nwindow.__MVS="+json.dumps(META['VS'],ensure_ascii=False)+";window.__MTOWNS="+json.dumps(META['TOWNS'],ensure_ascii=False)+";\n"+P+"\n")
rep("<title>名前からできるまち</title>","<title>山の描き方 比較（3D）</title>\n<meta name=\"claude:search\" content=\"名前からできるまちの山の描き方を比べる試作ページ。今の段々の山と、里山・北アルプス・富士山型・棚田と杉林の案を切り替え、季節・昼と夕方・カメラ位置を変えて山あいの町を3Dで見比べる。低ポリゴンの箱庭風。\">")
open(D+'live.html','w',encoding='utf-8').write(src)
print('ok',len(src))
