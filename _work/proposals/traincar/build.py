# builds traincar.html from a frozen copy of the app (index_orig.html); the app itself is never touched.
#   #v0 = the app's train unchanged; #v1..#v4 = redesigned cars on top of the held train fixes (line .09 nearer the platform, floor level with the deck,
#   pantograph on the wire, longer wait out of sight, lights by direction)
import json
D='/home/user/proposals/traincar/';S=D+'src/'
R=lambda f:open(S+f,encoding='utf-8').read()
CFG={"title":"電車の車両デザイン 比較（試作）","def":1,"bday":"2000-07-01",
 "cards":[[0,"現在","今のアプリの電車（変更なし）","—","#e8ecef"],
  [1,"通勤形ステンレス","銀の車体に路線色の帯（町の色）、黒い顔、4ドア、パンタ2基","参考：JR東日本 E233系・E231系などの通勤電車","linear-gradient(#c9cdd2 0 40%,#2f9e5a 40% 60%,#c9cdd2 60%)"],
  [2,"ローカル線","丸い顔、アイボリーに緑と黄の線、2ドア","参考：JR東日本 E129系・キハE130系などの地方線の車両","linear-gradient(#f1eee4 0 55%,#efc23a 55% 65%,#2f7a4c 65%)"],
  [3,"国鉄急行形","クリームと赤、丸い運転台に貫通扉、おでこの前照灯、2段窓、片開きドア（窓つき）2か所、中間車にひし形パンタ","参考：国鉄165系・455系など（国鉄急行色）","linear-gradient(#b2343d 0 30%,#efe3bd 30% 75%,#b2343d 75%)"],
  [4,"新しいローカル線","白い車体に大きな窓の黒い帯、オレンジの線、黒いパノラマの顔、パンタ2基","参考：JR西日本 227系など近年の地方線の新型電車","linear-gradient(#1e2226 0 50%,#f3f3f0 50% 70%,#e0562a 70% 80%,#f3f3f0 80%)"]],
 "times":["昼","夕方","夜"],
 "towns":[["旅","トンネル"],["駅","島のはし"]],
 "camFirst":"side",
 "cams":[["side","電車の横"],["front","先頭"],["panto","パンタグラフ"],["under","台車と床下"],["tun","トンネル・線路の端"],["all","全体"]],
 "camDef":{"side":{"f":"mid","dir":[0.25,0,-1],"el":0.13,"d":2.0,"avoid":1},"front":{"f":"front","dir":[-1,0,-0.75],"el":0.16,"d":0.8,"avoid":1},
   "panto":{"f":"panto","dir":[0.55,0,-1],"el":0.42,"d":0.42,"avoid":1},"tun":{"f":"tun","dir":[0.45,0,-1],"el":0.3,"d":2.1,"avoid":1},"under":{"f":"bogie","dir":[-0.6,0,-1],"el":0.06,"d":0.45,"avoid":1}}}
class P:
  def __init__(s):s.t=open(D+'index_orig.html',encoding='utf-8').read()
  def rep(s,a,b,cnt=1):
    assert s.t.count(a)==cnt,(a[:90],s.t.count(a));s.t=s.t.replace(a,b)
p=P()
p.rep("<title>名前からできるまち</title>","<title>"+CFG['title']+"</title>\n<meta name=\"claude:search\" content=\"名前からできるまちの電車の車両デザインを作り直した試作。今の電車と、通勤形ステンレス・ローカル線・国鉄急行形・新しいローカル線の四つの案を、駅のある町で昼・夕方・夜に見比べる。\">")
p.rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));","if(!reduce.matches&&!window.__simHold)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));")
p.rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,","    if(!window.__npLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
p.rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [traincar] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__npLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__npLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
# the station: the held line shift (gap 1 cm) and the ballast cut back clear of the platform, for the new cars only
p.rep("const TZ=-.5,stc=T.pal.r[1]","const TCV=(window.__TC||{}).v|0,TZ0=-.5,TZ=TCV?-.41:-.5,stc=T.pal.r[1]")
p.rep("const track=(x0,x1,y0)=>{const L=x1-x0,cx=(x0+x1)/2;B(L,.006,.3,'#8a847a',cx,y0,TZ,{},false);for(let q=0;q<Math.round(L/.075);q++)B(.025,.008,.24,'#7a6a58',",
      "const track=(x0,x1,y0,cut)=>{const L=x1-x0,cx=(x0+x1)/2;if(TCV&&cut){const z0=TZ-.15,z1=-.315;B(L,.006,z1-z0,'#8a847a',cx,y0,(z0+z1)/2,{},false)}else B(L,.006,.3,'#8a847a',cx,y0,TZ,{},false);for(let q=0;q<Math.round(L/.075);q++)B(.025,.008,TCV?.17:.24,'#7a6a58',")
p.rep("B(1.92,.01,.36,'#9c968c',0,.03,TZ,{},false);track(-.96,.96,.04);","if(TCV){const z0=TZ-.18,z1=-.315;B(1.92,.01,z1-z0,'#9c968c',0,.03,(z0+z1)/2,{},false);track(-.96,.96,.04,1)}else{B(1.92,.01,.36,'#9c968c',0,.03,TZ,{},false);track(-.96,.96,.04)}")
p.rep("if(lo>0)camera.rotateX(lo*.15)","if(lo>0&&!window.__npLock)camera.rotateX(lo*.15)")
p.rep("R.cells.every(c=>Math.abs(rc(c)[1]-TZ)<.1)","R.cells.every(c=>Math.abs(rc(c)[1]-TZ0)<.1)")
p.rep("const xe=sg*(1+R.cells.length);xs[key]=xe;","const xe=sg*(1+R.cells.length);xs[key]=TCV&&R.end==='tunnel'?xe-sg*.072:xe;")
p.rep("lm.userData.m=m;","lm.userData.m=m;lm.userData.lx=lx;")
p.rep("arm.userData.e=e;","arm.userData.e=e;arm.userData.lx=lx;")
# the train: v0 = the app's code, held at the platform when asked; v1..v4 = the new cars
t=p.t;a=t.index("          [-.42,0,.42].forEach((cx,ci)=>{const L=.4;");e0="(o.userData.m>0?0:1))?1.6:0})})";b=t.index(e0,a)+len(e0)
orig=t[a:b].replace("anim.push(t=>{const u=(t%per)/per;","anim.push(t=>{const u=window.__tcHold?.42:(t%per)/per;")
assert orig.count("window.__tcHold")==1
foc="{const LD=(ext?ext.neg.open:true)?1:-1;g.updateMatrix();const W=(a,b,c)=>new THREE.Vector3(a,b,c).applyMatrix4(g.matrix);window.__tcFoc={mid:{p:W(0,.19,TZ),face},front:{p:W(LD*.6,.17,TZ),face,mx:LD>0},panto:{p:W(TCV===3?0:TCV?.42:0,.36,TZ),face},bogie:{p:W(-.29,.1,TZ),face},station:{p:W(0,.2,-.2),face},tun:{p:W(ext&&ext.pos.tinfo&&!(ext.neg.tinfo)?xs.pos-.75:xs.neg+.75,.2,TZ),face}};window.__tcTZ=TZ;window.__tcTr=tr}"
p.t=t[:a]+"if(TCV){"+R('variants.js')+R('cars.js')+"}else{"+orig+"}"+foc+t[b:]
p.rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\nwindow.__TCCFG="+json.dumps(CFG,ensure_ascii=False)+";\n"+R('panel.js')+"\n}\n</script>")
open(D+'traincar.html','w',encoding='utf-8').write(p.t);print('ok',len(p.t))
