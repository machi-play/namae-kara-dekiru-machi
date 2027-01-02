#!/usr/bin/env python3
"""梨棚をていねいに描く。棚は平らな板をやめ、針金の上に葉のかたまりをのせて、すき間から下が見える。
8〜10月は、短い軸で棚の下にさがる梨。（案3〜6の軸は、はじめの0.6倍の長さ：next_week B26）
--variant 1 和梨：少しつぶれた丸い実、黄土色の肌に細かな点
--variant 2 1 に加えて、いくつかは白い紙の袋をかぶったまま（袋かけ）
--variant 3 写真のような梨園：苔むした灰色の幹が弓なりに分かれ、太い枝が針金のすぐ下を横にのびる。
            明るい若葉の棚から、黄緑がかった梨がたくさんさがる
--variant 4 3 の幹と梨に、卵形の梨の葉を一枚ずつ重ねた棚
--variant 5 3 の幹と梨に、町の木と同じもこもこの葉のかたまりを重ねた棚
--variant 6 4 を軽くしたもの（4かるく）：同じ葉の並びと色のまま、一枚を三角4つで描き、まとめて一度に作る
usage: fix_nashi.py --variant N --src IN -o OUT | --check [--src IN]
本番そのまま、また fix_revealfall.py のあとでも当たる。"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
# the pears
OLD="if(inM(8,10))for(let f=0;f<10;f++)put(TR(SPH(.024,8,6),x0-.36+q()*.72,top-.016-.019,z0-.36+q()*.72),o.fc)"
# the canopy
OLD2="if(cov)box(.88,.016,.88,x0,top-.016,z0,mo===4?'#f4f2e8':inM(10,11)?'#a8a04a':'#5f9a45');\n          else for"
# the two trees
OLD3="[[.3,.5],[.7,.5]].forEach(([u,v])=>{const px=x0-.5+u,pz=z0-.5+v;cyl(.02,.03,.34,6,px,ty,pz,wood);bare(px,ty+.2,pz,.17)});"

def NEW(v):
    v=3 if v>3 else v
    bag='true' if v==2 else 'false'
    n,sp,clr,r0,dr,pa,pb,pd=(26,.05,.07,.016,.006,'#b0852e','#d9a845','#ecc979') if v==3 else (12,.07,.21,.019,.004,'#b8893a','#d6b15a','#ead39a')
    return ("if(inM(8,10)){/* [nashi] the pears (和梨, after the 幸水・豊水 of 千葉・鳥取 pear trellises): a little flattened, "
      +("a yellow-green gold skin, many of them, " if v==3 else "a russet gold skin, ")+
      "with fine pale dots (lenticels), darker at the bottom, each hanging on a short stalk from the wires just under the canopy, spaced apart and clear of the trunks and limbs"
      +("; some still in their white paper bags (袋かけ)" if v==2 else "")+" */"
      f"const FR=[],ST=[],BG=[],P=[],pc=new THREE.Color(),pa=new THREE.Color('{pa}'),pb=new THREE.Color('{pb}'),pd=new THREE.Color('{pd}'),bt=top-{'.028' if v==3 else '.03'};"
      f"for(let f=0,t=0;f<{n}&&t<200;t++){{const fx=x0-.4+q()*.8,fz=z0-.4+q()*.8;if(P.some(([a,b])=>Math.hypot(a-fx,b-fz)<{sp})||[.3,.7].some(u=>Math.hypot(x0-.5+u-fx,z0-fz)<{clr}))continue;P.push([fx,fz]);f++;"
      f"const r={r0}+{dr}*q(),cy=bt-.004-r*.88;if({bag}&&f%3===1){{const g=new THREE.CylinderGeometry(.01,.02,.044,8,1);g.translate(fx,bt-.022,fz);g.deleteAttribute('uv');BG.push(g.toNonIndexed());continue}}"
      "const g=new THREE.SphereGeometry(r,16,12).scale(1,.88,1);g.deleteAttribute('uv');const p=g.attributes.position,cl=new Float32Array(p.count*3);"
      "for(let i=0;i<p.count;i++){pc.copy(pa).lerp(pb,.5+.45*p.getY(i)/(r*.88));if(q()<.1)pc.lerp(pd,.35);pc.toArray(cl,i*3)}"
      "g.setAttribute('color',new THREE.BufferAttribute(cl,3));g.translate(fx,cy,fz);FR.push(g);"
      "const s=new THREE.CylinderGeometry(.0016,.0022,top-.006-cy-r*.88,5);s.translate(fx,(top-.006+cy+r*.88)/2,fz);s.deleteAttribute('uv');ST.push(s.toNonIndexed())}"
      "if(FR.length)put(BGU.mergeGeometries(FR),'#ffffff',{vertexColors:true,flatShading:false});if(ST.length)put(BGU.mergeGeometries(ST),'#6b5a3a');if(BG.length)put(BGU.mergeGeometries(BG),'#efe9da')}")

LEAF4=("/* [nashi] the canopy seen from above is not one flat green board: the wires are always there, and while in leaf they are hidden under a layer of "
  "single pear leaves (卵形で先のとがった葉) at every tilt, overlapping, lighter on top, a few hanging down below the wires, with small gaps where the light and the pears show; "
  "white with blossom in April, yellowing in November, after the harvest */"
  "if(cov){const LG=[],lc=mo===4?['#f6f4ea','#ece9da','#8fb86a']:mo===11?['#b9aa4c','#a99f46','#93a044']:['#4f8f38','#3f7f30','#5f9c42','#468636'],c3=new THREE.Color(),"
  "W=x=>.42*Math.pow(Math.sin(Math.PI*x),.8)*(1-.3*x),N=4,V=[];for(let k=0;k<N;k++){const x0=k/N,x1=(k+1)/N,w0=W(x0),w1=W(x1),y0=-.12*w0,y1=-.12*w1;"
  "V.push(x0,0,0,x1,y1,w1,x0,y0,w0, x0,0,0,x1,0,0,x1,y1,w1, x0,0,0,x0,y0,-w0,x1,y1,-w1, x0,0,0,x1,y1,-w1,x1,0,0)}"
  "const LT=new THREE.BufferGeometry();LT.setAttribute('position',new THREE.Float32BufferAttribute(V,3));"
  "for(let i=0;i<1100;i++){const lx=x0-.44+q()*.88,lz=z0-.44+q()*.88,hang=q()<.1,s=.042+.02*q(),g=LT.clone().scale(s,s,s).rotateZ(hang?-.9-.5*q():(q()-.5)*.7).rotateX((q()-.5)*.6).rotateY(q()*6.28);"
  "g.translate(lx,top-.003-(hang?.006:.016*q()),lz);const P=g.attributes.position,cl=new Float32Array(P.count*3);c3.set(lc[Math.floor(q()*lc.length)]);if(hang)c3.multiplyScalar(.85);"
  "for(let j=0;j<P.count;j++)c3.toArray(cl,j*3);g.setAttribute('color',new THREE.BufferAttribute(cl,3));LG.push(g)}"
  "const M=BGU.mergeGeometries(LG);M.computeVertexNormals();put(M,'#ffffff',{vertexColors:true,side:THREE.DoubleSide})}"
  "\n          for")
# variant 6: 4 made light: the same leaves (same draws, so the same places, tilts, sizes and colours, and the pears after them stay put), each one 4 triangles
# (base, two shoulders a side, tip, folded along the midrib) instead of 16, written straight into one array instead of 1100 merged clones
LEAF6=("/* [nashi] the canopy seen from above is not one flat green board: the wires are always there, and while in leaf they are hidden under a layer of "
  "single pear leaves (卵形で先のとがった葉) at every tilt, overlapping, lighter on top, a few hanging down below the wires, with small gaps where the light and the pears show; "
  "white with blossom in April, yellowing in November, after the harvest. Each leaf is four triangles folded along its midrib, all written into one geometry */"
  "if(cov){const lc=mo===4?['#f6f4ea','#ece9da','#8fb86a']:mo===11?['#b9aa4c','#a99f46','#93a044']:['#4f8f38','#3f7f30','#5f9c42','#468636'],c3=new THREE.Color(),"
  "W=x=>.47*Math.pow(Math.sin(Math.PI*x),.8)*(1-.3*x),S=[.3,.65].map(x=>[x,-.12*W(x),W(x)]),"
  "LV=[[0,0,0],S[0],S[1], [0,0,0],S[1],[1,0,0], [0,0,0],[S[1][0],S[1][1],-S[1][2]],[S[0][0],S[0][1],-S[0][2]], [0,0,0],[1,0,0],[S[1][0],S[1][1],-S[1][2]]].map(a=>new THREE.Vector3(...a)),"
  "NL=1100,pos=new Float32Array(NL*36),col=new Float32Array(NL*36),m=new THREE.Matrix4(),e=new THREE.Euler(0,0,0,'YXZ'),qt=new THREE.Quaternion(),sv=new THREE.Vector3(),tv=new THREE.Vector3(),v=new THREE.Vector3();"
  "for(let i=0;i<NL;i++){const lx=x0-.44+q()*.88,lz=z0-.44+q()*.88,hang=q()<.1,s=.042+.02*q(),rz=hang?-.9-.5*q():(q()-.5)*.7,rx=(q()-.5)*.6,ry=q()*6.28;"
  "tv.set(lx,top-.003-(hang?.006:.016*q()),lz);m.compose(tv,qt.setFromEuler(e.set(rx,ry,rz)),sv.set(s,s,s));c3.set(lc[Math.floor(q()*lc.length)]);if(hang)c3.multiplyScalar(.85);"
  "for(let j=0;j<12;j++){v.copy(LV[j]).applyMatrix4(m).toArray(pos,i*36+j*3);c3.toArray(col,i*36+j*3)}}"
  "const M=new THREE.BufferGeometry();M.setAttribute('position',new THREE.BufferAttribute(pos,3));M.setAttribute('color',new THREE.BufferAttribute(col,3));M.computeVertexNormals();put(M,'#ffffff',{vertexColors:true,side:THREE.DoubleSide})}"
  "\n          for")
LEAF5=("/* [nashi] the canopy seen from above is not one flat green board: the wires are always there, and while in leaf the leaves make a lumpy roof over them, "
  "like the town's own tree crowns: overlapping low-poly clumps of every size, light green on top and darker underneath, a few small holes where the wires and the pears show; "
  "white with blossom in April, yellowing in November, after the harvest */"
  "if(cov){const LG=[],lc=mo===4?['#f6f4ea','#ece9da','#c9dcae']:mo===11?['#b9aa4c','#a99f46','#93a044']:['#4f8f38','#5f9c42','#468636'],c3=new THREE.Color(),dk=new THREE.Color('#3f6f30');"
  "for(let i=0;i<70;i++){const lx=x0-.42+q()*.84,lz=z0-.42+q()*.84,r=.04+.04*q(),g=new THREE.IcosahedronGeometry(1,0).scale(r*(.8+.4*q()),r*(.55+.25*q()),r*(.8+.4*q()));g.rotateY(q()*6.28);"
  "g.translate(lx,top-.004+.01*q(),lz);const P=g.attributes.position,cl=new Float32Array(P.count*3);c3.set(lc[Math.floor(q()*lc.length)]);"
  "for(let j=0;j<P.count;j++){const c=c3.clone();if(P.getY(j)<top-.004)c.lerp(dk,.45);c.toArray(cl,j*3)}g.setAttribute('color',new THREE.BufferAttribute(cl,3));g.deleteAttribute('uv');LG.push(g.toNonIndexed())}"
  "put(BGU.mergeGeometries(LG),'#ffffff',{vertexColors:true})}"
  "\n          for")
def NEW2(v):
    if v==4:return LEAF4
    if v==5:return LEAF5
    if v==6:return LEAF6
    if v==3:lc,n,rr,sk,yy="['#74b04f','#62a044','#88bf5f']",9,(.04,.025),.2,.38
    else:lc,n,rr,sk,yy="['#5f9a45','#6fa64e','#4f8a3c']",8,(.05,.028),.14,.42
    st=.88/n
    return ("/* [nashi] the canopy seen from above is not one flat green board: the wires are always there, and while in leaf the branches' leaves lie on them in "
      "soft low clumps, two or three greens (white with blossom in April, yellowing in November, after the harvest), with gaps between them where the wires and the pears below show */"
      f"if(cov){{const LG=[],lc=mo===4?['#f6f4ea','#ece9da','#8fb86a']:inM(10,11)?['#b4a64a','#a39a44','#8f9a40']:{lc},c3=new THREE.Color();"
      f"for(let a=0;a<{n};a++)for(let b=0;b<{n};b++){{if(q()<{sk})continue;const r={rr[0]}+{rr[1]}*q(),g=new THREE.IcosahedronGeometry(1,1).scale(r,r*{yy},r*(.8+.4*q()));g.rotateY(q()*6.28);"
      f"g.translate(x0-.44+{st/2:.4f}+a*{st:.4f}+(q()-.5)*.04,top-.01+.006*q(),z0-.44+{st/2:.4f}+b*{st:.4f}+(q()-.5)*.04);const P=g.attributes.position,cl=new Float32Array(P.count*3);"
      "c3.set(lc[Math.floor(q()*lc.length)]);for(let i=0;i<P.count;i++)c3.toArray(cl,i*3);g.setAttribute('color',new THREE.BufferAttribute(cl,3));g.deleteAttribute('uv');LG.push(g.toNonIndexed())}"
      "put(BGU.mergeGeometries(LG),'#ffffff',{vertexColors:true})}"
      "\n          for")

# variant 3: the trees as in an old pear orchard: a short mossy grey trunk that leans and parts into two arching limbs, each running out
# just under the wires, with a pale grey branch off it; all inside the cell and under the wires (top-.03)
NEW3=("[[.3,.5],[.7,.5]].forEach(([u,v],k)=>{const px=x0-.5+u,pz=z0-.5+v,rod=(a,b,r,c)=>{const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),l=d.length(),g=new THREE.CylinderGeometry(r*.8,r,l+r,6);"
  "g.translate(0,l/2,0);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));g.translate(a[0],a[1],a[2]);put(g,c)},"
  "y1=ty+.16,yw=top-.034,a0=(k?Math.PI:0)+(q()-.5)*.4,s=[px+Math.cos(a0+1.6)*.035,y1,pz+Math.sin(a0+1.6)*.035];"
  "/* [nashi] the trunk, mossy grey, bowed: out from its foot, then back up to where it parts */const mt=[px+Math.cos(a0+1.6)*-.03,ty+.08,pz+Math.sin(a0+1.6)*-.03];rod([px,ty,pz],mt,.032,'#6f6e55');rod(mt,s,.03,'#7c7a60');"
  "[a0+.9,a0-.9].forEach((a,i)=>{const m=[s[0]+Math.cos(a)*.09,yw-.02,s[2]+Math.sin(a)*.09],e=[s[0]+Math.cos(a)*.24,yw,s[2]+Math.sin(a)*.24];"
  "rod(s,m,.022,'#857f6a');rod(m,e,.016,'#a8a291');const b2=a+(i?-1:1)*1.1;rod(m,[m[0]+Math.cos(b2)*.14,yw,m[2]+Math.sin(b2)*.14],.009,'#b3ad9e')})});")

def build(t,v):
    E=[(OLD2,NEW2(v)),(OLD,NEW(v))]+([(OLD3,NEW3)] if v>=3 else [])
    for o,n in E:
        if t.count(o)!=1:sys.exit('anchor count %d: %s'%(t.count(o),o[:50]))
        t=t.replace(o,n)
    return t

ap=argparse.ArgumentParser();ap.add_argument('--variant',type=int,default=1);ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--check',action='store_true')
a=ap.parse_args();t=open(a.src,encoding='utf-8').read()
if a.check:
    for v in (1,2,3,4,5,6):build(t,v)
    print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.abspath(a.o).startswith('/home/user/name-town'):sys.exit('refuse to write main')
open(a.o,'w',encoding='utf-8').write(build(t,a.variant));print('wrote',a.o)
