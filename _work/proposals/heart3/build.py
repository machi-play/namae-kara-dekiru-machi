# builds index.html = a snapshot of the app (app_src.html, main as of this build) + four switches on the heart plaza + the panel (panel.html, panel.js)
# switches (window.__F/__P/__E/__G, from the URL f/p/e/g; 0 = main as it is):
#  f 冬の家具   1: winter keeps the spring-autumn furniture (pergola bare, cherries in the band, main's lamps, benches, people) under snow; the kale carpet at the old bed's size (.62)
#  p 白い柱     1: the band's posts left out in every season
#  e くぼみの折れ 1: the band's planter and cap mitred at the heart's cleft, so their top faces no longer fold over there
#  g 前庭       1: only a strip as wide as the stair is paved, to the pavement; the rest of the forecourt is the plinth's lawn carried on (snow in winter); in winter the strip is swept down its middle
D='/home/user/proposals/heart3/'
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
# p
hr("/* square stone posts at intervals (not in winter: they stand in the hedge and would poke up through its snow caps as white squares) */if(!winter)for",
   "/* square stone posts at intervals (not in winter: they stand in the hedge and would poke up through its snow caps as white squares; [heart3] p=1: never) */if(!winter&&!window.__P)for")
# e: bend() mitres the band's inner side at the cleft, where the two lobes' offsets cross the axis and the top face folded over: a vertex that would cross x=0
#    goes to the point M where its offset line meets the axis (one M per offset z), so each half stays on its own side and the inner edges meet at M
hr("const bend=(geo,P,y0)=>{","const bend=(geo,P,y0,mitre)=>{")
hr("const L=cum[cum.length-1],pos=geo.attributes.position;let j=0;\n",
   "const L=cum[cum.length-1],pos=geo.attributes.position;let j=0;\n            const nrm=k=>{const a=P[Math.min(k,P.length-2)],b=P[Math.min(k,P.length-2)+1],tl=Math.hypot(b.x-a.x,b.y-a.y)||1;return [-(b.y-a.y)/tl,(b.x-a.x)/tl]},MZ=new Map(),"
   "mz=z=>{if(!MZ.has(z)){let m=null;for(let k=0;k+1<P.length&&m===null;k++){const [ax,az]=nrm(k),[bx,bz]=nrm(k+1),qa=P[k].x+ax*z,qb=P[k+1].x+bx*z;if(qa*qb<0&&Math.abs(P[k].x)<.3){const t=qa/(qa-qb);m=(P[k].y+az*z)*(1-t)+(P[k+1].y+bz*z)*t}}MZ.set(z,m)}return MZ.get(z)};\n")
hr("pos.setXYZ(i,a.x+(b2.x-a.x)*t+nx*z,pos.getY(i)+y0,a.y+(b2.y-a.y)*t+nz*z)}",
   "const px=a.x+(b2.x-a.x)*t;let X=px+nx*z,Z=a.y+(b2.y-a.y)*t+nz*z;if(mitre&&px*X<0&&mz(z)!==null){X=0;Z=mz(z)}pos.setXYZ(i,X,pos.getY(i)+y0,Z)}")
hr("nS,1,1),P,.125),'#ece6dc'","nS,1,1),P,.125,window.__E),'#ece6dc'");hr("nS,1,1),P,.158),'#f6f2ec'","nS,1,1),P,.158,window.__E),'#f6f2ec'")
# g: the strip, and in winter its swept middle narrower than the strip (SH: half its width)
hr("W=fore?.998:.16","W=fore&&!window.__G?.998:.16")
#    and the lawn (snow in winter) carried on from the plinth across the forecourt to the pavement: the slab's own block, top flush with it, so it reads as one surface
hr("const sh=new THREE.Shape([[-.16,y1]","if(fore&&window.__G)B(1.996,.03,1.038,winter?'#eef2f6':'#a3d47e',0,0,1.479,{},false);\n          const sh=new THREE.Shape([[-.16,y1]")
hr("let PM=WM;if(winter){","let PM=WM;if(winter){const SH=window.__G?W*.55:.24;")
hr("s.fillRect(cw/2-.24*256,-20,.48*256,ch+40)","s.fillRect(cw/2-SH*256,-20,2*SH*256,ch+40)");hr("cw/2+(q()-.5)*.6*256","cw/2+(q()-.5)*2.5*SH*256");hr("cw/2+e*.24*256-8","cw/2+e*SH*256-8")
# f
hr("const Y0=.104,KB=.7,","const Y0=.104,KB=window.__F?.62:.7,/* [heart3] f=1: the old bed's size, clear of the year-round furniture */")
hr("          /* globe lamps standing on a small foot on the paving */","          if(!window.__F){/* [heart3] f=0 */\n          /* globe lamps standing on a small foot on the paving */")
hr("g.children.slice(t0).forEach(o=>{o.position.y=.03})}}\n        else{\n","g.children.slice(t0).forEach(o=>{o.position.y=.03})}}}\n        if(!winter||window.__F){/* [heart3] f=1: the year-round furniture in winter too */\n")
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
