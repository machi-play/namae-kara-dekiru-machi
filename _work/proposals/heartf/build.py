# builds index.html = a snapshot of the app (app_src.html: main with the heart plaza finished — forecourt strip paving, no white posts, cleft mitred)
# + one switch on the heart plaza + the panel (panel.html, panel.js); ported from ../heart3 (its f switch)
# switch window.__F, from the URL f (0 = main as it is):
#  f 冬の家具  1: winter keeps the spring-autumn furniture (pergola bare, cherries in the band, main's lamps, benches, people) under snow;
#              the kale carpet at the old bed's size (.62), the snow bank round it and the swept lines drawn to fit
D='/home/user/proposals/heartf/'
src=open(D+'app_src.html',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
CSS,BODY=open(D+'panel.html',encoding='utf-8').read().split('<!--cut-->')
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
i=src.index("      else if(k==='heart'){");j=src.index("      else if(k==='castle'){",i);H=src[i:j]
def hr(a,b):
    global H
    assert H.count(a)==1,(a[:70],H.count(a))
    H=H.replace(a,b)
# the main changes must be in the snapshot
assert '/* square stone posts' not in H and 'if(fore)B(1.996' in H and 'P,.125,true)' in H, 'snapshot lacks the finished heart'
# f
hr("const Y0=.104,KB=.7,","const Y0=.104,KB=window.__F?.62:.7,/* [heartf] f=1: the old bed's size, clear of the year-round furniture */")
#   the snow bank round the bed drawn at the bed's size, and no swept lines to f=0's bench fronts
hr("[[-.525,.29],[.525,.29]].forEach(","(window.__F?[]:[[-.525,.29],[.525,.29]]).forEach(")
hr("s.lineTo(X(a*.775),Yc(c*.775)):s.moveTo(X(a*.775),Yc(c*.775))","s.lineTo(X(a*BK),Yc(c*BK)):s.moveTo(X(a*BK),Yc(c*BK))")
hr("heart(s,.775);s.stroke()","heart(s,BK);s.stroke()")
hr("const sur=g.children.slice(),","const BK=window.__F?.695:.775/* [heartf] the bank round the bed */,sur=g.children.slice(),")
hr("          /* globe lamps standing on a small foot on the paving */","          if(!window.__F){/* [heartf] f=0 */\n          /* globe lamps standing on a small foot on the paving */")
hr("g.children.slice(t0).forEach(o=>{o.position.y=.03})}}\n        else{\n","g.children.slice(t0).forEach(o=>{o.position.y=.03})}}}\n        if(!winter||window.__F){/* [heartf] f=1: the year-round furniture in winter too */\n")
hr("        {const BS=.62;","        if(!winter){const BS=.62;")
hr("          {const vq=rng(T.seed^0x7e1);","          if(!winter){const vq=rng(T.seed^0x7e1);")
src=src[:i]+H+src[j:]
# hooks for the panel: the cameras and the heart's group
rep("function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);",
    "function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);(R3.lmG=R3.lmG||{})[k]=g;")
rep("  const controls=new OrbitControls(camera,cvs);\n","  const controls=new OrbitControls(camera,cvs);Object.assign(R3,{camera,controls});\n")
rep("</head>\n<body>\n",CSS+"</head>\n<body>\n"+BODY)
rep("renderSaved();setMode('one');\n}\n</script>\n</body>","renderSaved();setMode('one');\n"+P+"\n}\n</script>\n</body>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
