# builds index.html = a snapshot of the app (app_src.html, a read-only copy of /home/user/name-town/index.html)
#   + the cabin glass variants (cabin.js, put in place of the cabin's glass line; WG.v 0 runs the app's own code exactly)
#   + open cabins get benches by night as well as by day, and a ceiling lamp and a softly lit floor at night
#   + the wheel can be stopped at a fixed angle (WG.stop), and the wheel is noted for the camera presets
#   + the test panel (panel.html, panel.js); counts.json (from counts.js) fills the cost table
import os
D='/home/user/proposals/wheelglass/'
src=open(D+'app_src.html',encoding='utf-8').read()
C=open(D+'cabin.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
if os.path.exists(D+'counts.json'):P='window.__WGC='+open(D+'counts.json',encoding='utf-8').read().replace('\n','')+';\n'+P
CSS,BODY=open(D+'panel.html',encoding='utf-8').read().split('<!--cut-->')
def rep(a,b):
    global src
    assert src.count(a)==1,(a[:70],src.count(a))
    src=src.replace(a,b)
GL="const gl=clipY(SUPER(a-.0015,b-.0015,n,cy),yw+.0015,true);"
rep(GL+"ext(gl,gOut);if(!lit)ext(gl,gIn);",GL+"\n"+C)
# variants 5-7: the waist line raised (yw0 = the floor, where the waist was; yw = the new waist). The solid body still ends at the floor; above it a 6 mm wall
#   follows the outline up to the new waist on each side, and a 1.8 mm panel closes each end between the walls, so the cabin is a tub with the benches inside it.
#   The glass, the waist bars, the mullions and the night posts all follow yw, so the glass still starts 1.5 mm above the (new) waist, 1.5 mm inside the shell.
rep("yw=top-H+H*.38","yw0=top-H+H*.38,yw=top-H+H*({5:.53,6:.53,7:.46}[window.WG.v]||.38)")
rep("ext(clipY(out,yw,false),red);",
    "ext(clipY(out,yw0,false),red);\n"
    "            if(yw>yw0+1e-6){const tw=.006,inr=SUPER(a-tw,b-tw,n,cy),band=P0=>clipY(clipY(P0,yw0,true),yw,false),side=(P0,sg)=>band(P0).filter(p=>p[0]*sg>1e-9).sort((p,q)=>p[1]-q[1]);"
    "[-1,1].forEach(sg=>ext(side(out,sg).concat(side(inr,sg).reverse()),red));"
    "const lp=shp(band(inr));[-1,1].forEach(s=>P(new THREE.ExtrudeGeometry(lp,{depth:.0018,bevelEnabled:false,curveSegments:1}).translate(0,0,s>0?D/2-.0018:-D/2),red))}")
# the night post down the middle of each end belongs to the glass there: only where the ends keep their glass
rep("if(lit)P(BX(.009,roofY-yw+.012,.006,0,(roofY+yw)/2,s*(D/2+.002)),red)","if(lit&&(WV===0||WV===2||WV===5||WV===7))P(BX(.009,roofY-yw+.012,.006,0,(roofY+yw)/2,s*(D/2+.002)),red)")
# open cabins: a lamp under the roof (its top 2 mm into the roof band) and the floor glowing softly (a 2 mm plate whose top is 1 mm above the floor), at dusk and night; benches by day and night
B0="if(!lit){[-1,1].forEach(s=>{P(BX(.03,.01,D-.03,s*(a-.04),yw+.0045,0),wht);P(BX(.01,.05,D-.03,s*(a-.022),yw+.005,0),wht)});\n              P(new THREE.CylinderGeometry(.003,.003,2*(a-.022),5).rotateZ(Math.PI/2).translate(0,yw+.024,0),wht)}"
B1=("const OPEN=WV>=1&&WV<=3;if(lit&&OPEN){const LE=mat('#ffe9c4',Object.assign({},emis,{emissiveIntensity:night?1.1:.8}));/* one material for lamp, floor and ceiling: one mesh per cabin */"
    # the lamp: its top 2 mm into the roof band, hanging 1 cm
    "P(BX(.06,.01,.06,0,top-.007,0),LE);"
    # the floor glowing softly: a 2 mm plate whose top is 1 mm above the floor (the glass's old underside was 1.5 mm up and is gone where the cabin is open)
    "P(BX(2*(xw-.008),.002,D-.024,0,yw0,0),LE);"
    # the ceiling lit by the lamp: a lining under the roof band, from 2 to 5.5 mm inside the shell (the band reaches 3 mm in), stopping 6 mm short of each end frame; its ends lie on outline points past those where the roof band and the mullions end, so no end face shares their planes
    "{const ix=out.map((p,i)=>i).filter(i=>out[i][1]>roofY+.008),o3=ix.map(i=>[out[i][0]-nrm[i][0]*.002,out[i][1]-nrm[i][1]*.002]),inn=ix.map(i=>[out[i][0]-nrm[i][0]*.0055,out[i][1]-nrm[i][1]*.0055]).reverse();ext(o3.concat(inn),LE,D-.012,-(D-.012)/2)}}\n"
    # benches and the rail: by day as now; in an open cabin at night they show too, warmed a little by the lamp
    "            if(!lit||OPEN){const BW=lit?mat('#efdcc0',Object.assign({},emis,{emissiveIntensity:.22})):wht;[-1,1].forEach(s=>{P(BX(.03,.01,D-.03,s*(a-.04),yw0+.0045,0),BW);P(BX(.01,.05,D-.03,s*(a-.022),yw0+.005,0),BW)});\n              P(new THREE.CylinderGeometry(.003,.003,2*(a-.022),5).rotateZ(Math.PI/2).translate(0,yw0+.024,0),BW)}")
rep(B0,B1)
# the wheel: noted for the presets; WG.stop holds it at WG.a0
rep("grp.traverse(m=>{if(m.isMesh&&!m.material.transparent)m.castShadow=true});anim.push(t=>{const a=t*.00022;",
    "grp.traverse(m=>{if(m.isMesh&&!m.material.transparent)m.castShadow=true});(R3.WH||(R3.WH=[])).push({grp,wh,gond,R,Rp});anim.push(t=>{const a=window.WG.stop?window.WG.a0:t*.00022;")
# the harness needs the camera, controls, renderer and the town's root group
rep("  const controls=new OrbitControls(camera,cvs);\n","  const controls=new OrbitControls(camera,cvs);Object.assign(R3,{THREE,camera,controls,scene,renderer});\n")
rep("world=new THREE.Group();scene.add(world);","world=new THREE.Group();scene.add(world);R3.world=world;R3.WH=[];")
# a camera preset holds its own target height (the app otherwise lifts the target toward the town when zoomed in)
rep("controls.target.y+=dy;camera.position.y+=dy}","if(!R3.noLift){controls.target.y+=dy;camera.position.y+=dy}}")
rep("<title>名前からできるまち</title>","<title>観覧車のゴンドラ ガラス比較</title>\n<meta name=\"claude:search\" content=\"A 3D test page comparing five glass treatments for the Ferris wheel cabins of a small toy-like island town. Switch between the current all-glass cabin, open ends, open sides, fully open cabins and painted end panels with a small window, by day, night or winter, from close-up, face-on, three-quarter, grazing or whole-island views.\">")
rep("</head>\n<body>\n",CSS+"</head>\n<body>\n"+BODY)
rep("renderSaved();setMode('one');\n}\n</script>\n</body>","renderSaved();setMode('one');\n"+P+"\n}\n</script>\n</body>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
