# python3 gl.py page.html [skip] : the source lines that draw the ground (for pen_all/analyze.js GROUND), or with "skip" the cloud puffs (SKIPL)
import sys
H=open(sys.argv[1]).read().split('\n')
G=["if(isW(c)){box(1,-.3-BOT,1,x0,BOT,z0,'#6c4a36');box(1,.12,1","put(g.clone(),'#dcc394',{side:THREE.DoubleSide},false,true)","box(gw,-.3-BOT,gd,gx,BOT,gz,'#6c4a36')",
   "{const bt=c.wet?.16:.08;if(ty-bt>-.3","/* the ground the water cuts into is drawn with the water","if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';","/* wide pavements along both kerbs (","seg(p,.5,.035,",
   "if(c.t==='plaza'&&!c.fore&&","const top=new THREE.Mesh(BGU.mergeGeometries(w.top),m);","sm.customProgramCacheKey=()=>'swash'",
   "new THREE.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.95,side:THREE.DoubleSide})","const flushCell=()=>{MCOL.forEach((a,col)=>"]
S=["mm.scale.set(r*1.15,r*.9,r);mm.position.set(u*len/2","const r=.24+q()*.1,mm=new THREE.Mesh(puff,cm)"]
out=[]
for s in (S if sys.argv[2:]==['skip'] else G):
    L=[i+1 for i,h in enumerate(H) if s in h]
    if len(L)!=1:sys.exit('not once: %s %s'%(s,L))
    out+=L
print(','.join(map(str,out)))
