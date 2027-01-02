# builds index.html = a snapshot of the app (app_src.html, an untouched copy of /home/user/name-town/index_before_whale.html; building() is the same in the live app)
#   + the window styles (variants.js, placed next to the app's house builder)
#   + two hooks in building(): the house's style is chosen once, then each window / balcony door is drawn by it (WIN.v 0 runs the app's own code exactly)
#   + the test panel (panel.html, panel.js); counts.json (from shoot.js) fills the cost table
import os
D='/home/user/proposals/windows/'
src=open(D+'app_src.html',encoding='utf-8').read()
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
if os.path.exists(D+'counts.json'):P='window.__WNC='+open(D+'counts.json',encoding='utf-8').read().replace('\n','')+';\n'+P
CSS,BODY=open(D+'panel.html',encoding='utf-8').read().split('<!--cut-->')
def rep(a,b):
    global src
    assert src.count(a)==1,(a[:70],src.count(a))
    src=src.replace(a,b)
# the styles live beside the house builder (they use its box/put/lit/glass/winLit/emis)
rep("    function building(o,c,x0,ty,z0){",V+"    function building(o,c,x0,ty,z0){")
# once per house: its style, and a note of where it stands (for the camera presets and the checks)
rep("      const door=doorOf(c);\n      [[1,0],[-1,0],[0,1],[0,-1]].forEach(n=>{",
    "      const door=doorOf(c);const WS=window.WIN.v?wnHouse(o):null;(R3.HS||(R3.HS=[])).push({x:x0,y:y0,z:z0,w,d,h,n:door,apt:!!o.apt,shop:!!o.shop,fl:o.fl,s:WS?WS.s:'now'});\n      [[1,0],[-1,0],[0,1],[0,-1]].forEach(n=>{")
# a window
rep("          const zz=y0+f*fh+fh*.3,on=r()<(o.lv?.5:night?.2:.45);let [px,pz]=at(u,.008);",
    "          const zz=y0+f*fh+fh*.3,on=r()<(o.lv?.5:night?.2:.45);if(WS){WS.win(at,n,u,zz,on,f,isD);return}let [px,pz]=at(u,.008);")
# a balcony door
rep("const on=r()<(o.lv?.5:night?.2:.45),fb=y0+f*fh+.03,dh=Math.min(.3,fh*.82);let [px,pz]=at(u,.008);box(.17,dh,.022,px,fb,pz,frame,{},ry,false);\n            [px,pz]=at(u,.016);box(.125,dh-.03,.02,px,fb+.01,pz,on&&lit?winLit:glass,on&&lit?emis:{roughness:.25},ry,false);\n            [px,pz]=at(u,.018);box(.008,dh-.03,.02,px,fb+.01,pz,frame,{},ry,false);",
    "const on=r()<(o.lv?.5:night?.2:.45),fb=y0+f*fh+.03,dh=Math.min(.3,fh*.82);let px,pz;if(WS)WS.door(at,n,u,fb,dh,on);else{[px,pz]=at(u,.008);box(.17,dh,.022,px,fb,pz,frame,{},ry,false);\n            [px,pz]=at(u,.016);box(.125,dh-.03,.02,px,fb+.01,pz,on&&lit?winLit:glass,on&&lit?emis:{roughness:.25},ry,false);\n            [px,pz]=at(u,.018);box(.008,dh-.03,.02,px,fb+.01,pz,frame,{},ry,false)}")
# the harness needs the camera, controls, renderer and the town's root group; the house list starts empty each build
rep("  const controls=new OrbitControls(camera,cvs);\n","  const controls=new OrbitControls(camera,cvs);Object.assign(R3,{THREE,camera,controls,scene,renderer});\n")
rep("world=new THREE.Group();scene.add(world);","world=new THREE.Group();scene.add(world);R3.world=world;R3.HS=[];")
# a camera preset holds its own target height (the app otherwise lifts the target toward the town when zoomed in); the 全体 view clears it
rep("controls.target.y+=dy;camera.position.y+=dy}","if(!R3.noLift){controls.target.y+=dy;camera.position.y+=dy}}")
rep("<title>名前からできるまち</title>","<title>家の窓枠の直し方 — 名前からできるまち 試作</title>")
rep("</head>\n<body>\n",CSS+"</head>\n<body>\n"+BODY)
rep("renderSaved();setMode('one');\n}\n</script>\n</body>","renderSaved();setMode('one');\n"+P+"\n}\n</script>\n</body>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
