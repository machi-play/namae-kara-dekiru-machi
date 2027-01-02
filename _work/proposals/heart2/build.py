# builds index.html = a snapshot of the app (app_src.html) + heart-bed variants (variants.js) + test panel (panel.html, panel.js)
# hv=0 is the app's own heart plaza, untouched. hv>=1 keeps the app's outer kerb, hedge band and flagstone walk (cut from the app's own code, mended as below; in winter dressed by surround_winter.js)
# and replaces only what stands inside the walk: the heart bed, its furniture and the people.
D='/home/user/proposals/heart2/'
src=open(D+'app_src.html',encoding='utf-8').read()
V=open(D+'variants.js',encoding='utf-8').read()
SW=open(D+'surround_winter.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
H=open(D+'panel.html',encoding='utf-8').read()
CSS,BODY,GRID=H.split('<!--cut-->')
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:60],src.count(a))
    src=src.replace(a,b)
# the surround: the app's own code from the ground slab up to (not including) the heart bed, used verbatim by every variant
a=src.index("      else if(k==='heart'){")
s0=src.index("        B(1.92,.03,1.92,winter?'#eef2f6':'#a3d47e',0,0,0,{},false);",a)
s1=src.index("        /* the heart bed: a low hedge ring, soil, flowers packed in */",a)
SUR=src[s0:s1]
# the variants' copy of the surround is mended:
# the path box at the way in had its top at the flagstones' height (.104) where the two overlap at the heart's point (z-fighting): now .0005 lower;
# the white square stone posts (with caps) set every .42 along the band stood inside the hedge and poked up through it as white squares: removed;
# in winter the band's hedges are made by HDG (surround_winter.js): green with snow caps;
# the band's planter and cap boxes were .02/.026 longer than the path they are bent along, so their ends folded back on themselves (slivers flat on the kerb top): now exactly as long
for a,b in [("new THREE.BoxGeometry(.32,.074,.24)","new THREE.BoxGeometry(.32,.0735,.24)"),("m.position.set(0,.067,.86)","m.position.set(0,.06675,.86)"),
            ("\n            for(let d=.02;d<L;d+=.42){let j=cum.findIndex(c=>c>=d);const p=P[Math.max(0,j)];const pp=add(new THREE.BoxGeometry(.05,.17,.05),'#f1ece4',p.x,.185,p.y);add(new THREE.BoxGeometry(.062,.014,.062),'#faf7f2',p.x,.277,p.y,{},false)}",""),
            ("const hm=hedgeM(sl,","const hm=HDG(sl,"),
            ("new THREE.BoxGeometry(L+.02,.05,.15,nS,1,1)","new THREE.BoxGeometry(L,.05,.15,nS,1,1)"),("new THREE.BoxGeometry(L+.026,.01,.158,nS,1,1)","new THREE.BoxGeometry(L,.01,.158,nS,1,1)")]:
    assert SUR.count(a)==1,a
    SUR=SUR.replace(a,b)
rep("      else if(k==='heart'){","      else if(k==='heart'&&(window.__HV|0)>0){\n"+SW+"        /* [heart2] the app's surround (its code, with the mends above) */\n"+SUR+V+"\n        }\n      else if(k==='heart'){")
L=open(D+'heartlib.js',encoding='utf-8').read()
rep("const R3={ready:false,pending:null,build:null};",L+"const R3={ready:false,pending:null,build:null};")
rep("function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);",
    "function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);(R3.lmG=R3.lmG||{})[k]=g;")
rep("  const controls=new OrbitControls(camera,cvs);\n","  const controls=new OrbitControls(camera,cvs);Object.assign(R3,{THREE,camera,controls,scene,renderer});\n")
rep("</head>\n<body>\n",CSS+"</head>\n<body>\n"+BODY)
rep("renderSaved();setMode('one');\n}\n</script>\n</body>","renderSaved();setMode('one');\n"+P+"\n}\n</script>\n"+GRID+"</body>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
