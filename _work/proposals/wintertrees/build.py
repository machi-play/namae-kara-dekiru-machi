# builds index.html = a snapshot of the app (app_src.html, untouched copy of /home/user/name-town/index.html)
#   + the winter-tree variants (variants.js, placed in the app's scene code next to its own bare-tree builder)
#   + hooks where the app draws a broadleaf tree in winter (WT.v 0 keeps the app's own code path exactly)
#   + the test panel (panel.html, panel.js)
D='/home/user/proposals/wintertrees/'
src=open(D+'app_src.html',encoding='utf-8').read()
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
import os
# the counts measured by render.js (counts.json), shown in the page's table
if os.path.exists(D+'counts.json'):P='window.__WTC='+open(D+'counts.json',encoding='utf-8').read().replace('\n','')+';\n'+P
CSS,BODY,GRID=open(D+'panel.html',encoding='utf-8').read().split('<!--cut-->')
def rep(a,b):
    global src
    assert src.count(a)==1,(a[:70],src.count(a))
    src=src.replace(a,b)
# the variants live beside the app's bareGeo
a="    const M=a=>BGU.mergeGeometries(a.map(g=>g.index?g.toNonIndexed():g));return {bark:M(bark),snow:M(snow)}};\n"
rep(a,a+V+"\n")
# a landmark's tree (treeM): in winter the app draws a snowy conifer; the variants draw their own tree (cherry spots pass the cherry colour)
rep("const treeM0=(col,sd,h)=>{if(WINTER){","const treeM0=(col,sd,h)=>{if(WINTER&&WT.v)return WT.grp(col,sd,h,.33);if(WINTER){")
rep("gr.traverse(m=>{if(m.isMesh)m.castShadow=true});return gr}","gr.traverse(m=>{if(m.isMesh)m.castShadow=true});{let n=0;gr.traverse(m=>{if(m.isMesh)n+=WT.gt(m.geometry)});WT.c0('lm',n,gr,new THREE.Vector3())}return gr}")
# a town plot's tree: near a landmark the app turns a broadleaf into a conifer in winter; the variants keep it broadleaf
rep("con=t.con||winter&&nearLM(x,z);","con=t.con||winter&&!WT.v&&nearLM(x,z);")
rep("if(inst(k,x,y,z,sd*1.7,fitS(k,0,.66*s))){if(winter){cone(.11*s,.13*s,7,x,y+.54*s,z,'#f6f9fc',{},sd);cone(.17*s,.06*s,7,x,y+.36*s,z,'#f6f9fc',{},sd)}return}",
    "if(inst(k,x,y,z,sd*1.7,fitS(k,0,.66*s))){if(winter){cone(.11*s,.13*s,7,x,y+.54*s,z,'#f6f9fc',{},sd);cone(.17*s,.06*s,7,x,y+.36*s,z,'#f6f9fc',{},sd);if(!t.con)WT.c0('cell',WT.models()[k].parts.reduce((n,q)=>n+WT.gt(q.g),0)+42,null,new THREE.Vector3(x,y,z))}return}")
rep("if(winter){/* only conifers keep their needles: every broadleaf tree stands bare */const bg=bareGeo(s,sd);",
    "if(winter&&WT.v&&WT.cell(s,x,y,z,sd))return;\n      if(winter){/* only conifers keep their needles: every broadleaf tree stands bare */const bg=bareGeo(s,sd);WT.c0('cell',WT.gt(bg.bark)+WT.gt(bg.snow),null,new THREE.Vector3(x,y,z));")
# the park's round trees (trunk h*.48, crown radius h*.42 centred at h*.78: top h*1.2), the stadium's small ones (top h*1.04, crown h*.3), the library's (top .45h+1.75r, crown r)
rep("const ptree=(x,z,h,y0=GL)=>{","const ptree=(x,z,h,y0=GL)=>{if(winter&&WT.v){const tm=WT.grp(null,Math.abs(Math.round(x*97+z*31)),h*1.2,.35,'park');tm.position.set(x,y0,z);g.add(tm);return}if(winter)WT.c0('park',108,g,new THREE.Vector3(x,y0,z));")
rep("const ltree=(px,pz,h)=>{","const ltree=(px,pz,h)=>{if(winter&&WT.v){const tm=WT.grp(null,Math.abs(Math.round(px*97+pz*31)),h*1.04,.29,'small');tm.position.set(px,Y0,pz);g.add(tm);return}if(winter)WT.c0('small',104,g,new THREE.Vector3(px,Y0,pz));")
rep("const ptree=(x,z,h,r)=>{","const ptree=(x,z,h,r)=>{if(winter&&WT.v){const H=h*.45+r*1.75,tm=WT.grp(null,Math.abs(Math.round(x*97+z*31)),H,r/H,'park');tm.position.set(x,.04,z);g.add(tm);return}if(winter)WT.c0('park',108,g,new THREE.Vector3(x,.04,z));")
# cherry spots that lose their pink in winter: pass the cherry colour (only read by the variants; the app's winter conifer ignores the colour)
rep("tree(-.78,-.22,.55);tree(.8,.02,.52);","tree(-.78,-.22,.55,winter?'#f38db3':undefined);tree(.8,.02,.52,winter?'#f38db3':undefined);")
# the heart plaza's newer layout puts its two cherries out on the grass (main is being edited: marked only if that code is there)
if src.count("tree(-.76,.76,.46);tree(.76,.76,.44);")==1:rep("tree(-.76,.76,.46);tree(.76,.76,.44);","tree(-.76,.76,.46,winter?'#f38db3':undefined);tree(.76,.76,.44,winter?'#f38db3':undefined);")
rep("const cher=winter?'#e9eef2':","const cher=winter?'#f38db3':")
rep("winter?'#e9eef2':'#5aa35a',tm=treeM(col,77+k,.48)","winter?'#f38db3':'#5aa35a',tm=treeM(col,77+k,.48)")
# the harness needs the camera, controls and the town's root group
rep("  const controls=new OrbitControls(camera,cvs);\n","  const controls=new OrbitControls(camera,cvs);Object.assign(R3,{THREE,camera,controls,scene,renderer});\n")
rep("world=new THREE.Group();scene.add(world);","world=new THREE.Group();scene.add(world);R3.world=world;")
rep("<title>名前からできるまち</title>","<title>冬の木（針葉樹以外）の描き方 — 名前からできるまち 試作</title>")
rep("</head>\n<body>\n",CSS+"</head>\n<body>\n"+BODY)
rep("renderSaved();setMode('one');\n}\n</script>\n</body>","renderSaved();setMode('one');\n"+P+"\n}\n</script>\n"+GRID+"</body>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
