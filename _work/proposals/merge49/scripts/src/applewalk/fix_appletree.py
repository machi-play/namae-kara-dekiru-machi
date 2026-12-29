#!/usr/bin/env python3
"""りんごの木を作り直す (the apple trees of the りんご園 hang their apples as free low-poly apple trees do), on top of 案5.

案5 hung every apple with its centre .45 of its radius outside the clump's round outline, which itself lies outside the clump's flat faces, so the apples
stood off the crown, several stuck out at the side, and two could land on one another. Here the apples follow the rules of the free (CC0) low-poly apple
trees (Quaternius' Apple_4 of his Crops Pack, Klas Karlsson's Apple Tree on the QGIS hub): few, small, spread far apart over the outside of the leaves,
each sunk about half into a clump's own faces. On each crown clump of a tree, an apple goes where a ray from the clump's centre leaves its faces, sunk
just past half (.05 of its radius), never in another clump, inside the cell; none closer than three of its radii to another. The last three of a tree hang
half their size under a clump's underside, straight under its leaves, on the side where the pickers stand (across the row, toward -v), .05 apart
along the row, so a picker standing anywhere on its side has two of them within reach. Each apple still takes its three draws from the plot's random numbers, placed or not, so nothing else in the town
moves; a slot with no good place in six tries (each turned on by the golden angle, or for a hanging one a little nearer the trunk) stays empty.
Summer's green fruit go the same way (none hanging). The apples are a little smaller (radius .016 for .02, nearer the references: about a thirteenth of
the crown across).

Picking (fix_applewalk 案4, autumn): a picker reaches for two real apples of its tree, the two nearest its old reach (two of the hanging ones on its side;
one each round, in turn). When it picks one, that apple leaves the tree (its vertices in the town's batch of apples drawn together to its centre, one small
update) and the same apple, turned the same way, goes down in its hand to the basket; it stays gone 6 s and then grows back over 1.5 s, without
overshoot, before the hand comes back to it. The arm starts at its first apple when the figure is built.

usage: fix_appletree.py --check [--src IN] | [--src IN] -o OUT    (never writes into /home/user/name-town/)
IN is main (md5 8109f9c4...; fix_applewalk --variant 4 and fix_applemesh are applied first) or 案5 itself (both already in it)."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fix_applewalk, fix_applemesh  # noqa: E402

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


# a clump hands back its geometry, so the apples can sit on its faces
CLUMP = ("clump=(x,y,z,r,sy,col,d=0)=>put(ico(r,d).scale(1,sy,1).rotateY(q()*6.28).translate(x,y,z),col),",
         "clump=(x,y,z,r,sy,col,d=0)=>{const g=ico(r,d).scale(1,sy,1).rotateY(q()*6.28).translate(x,y,z);put(g,col);return g},")

# an apple can be given its turn (the plot's draw is then taken where the slot is drawn)
APPLE = ("apple=(x,y,z,r,col)=>put(aG(r,col,q()*6.28).translate(x,y,z),'#ffffff',AMO),",
         "apple=(x,y,z,r,col,yaw=q()*6.28)=>put(aG(r,col,yaw).translate(x,y,z),'#ffffff',AMO),")

# each crown clump of a tree keeps the planes of its faces (CL[k][5])
FACES = ("clump(ex,cy,ez,r,.62,spring?BL[k%2]:k%2?G2:G1,1);CL.push([ex,cy,ez,r,.62]);",
         "CL.push([ex,cy,ez,r,.62,fP(clump(ex,cy,ez,r,.62,spring?BL[k%2]:k%2?G2:G1,1))]);")

OLD_FRUIT = ("const fruitOn=(CL,n,cols,r,el0=-.6,el1=.5)=>{for(let f=0;f<n;f++){const [fx,fy,fz]=onC2(CL[f%CL.length],el0,el1);/* [applemesh] hung on the crown, not half sunk in it */"
             "const cl=CL[f%CL.length],o=(1+.45*r/cl[3])/.92;apple(inX(cl[0]+(fx-cl[0])*o,r),cl[1]+(fy-cl[1])*o,inZ(cl[2]+(fz-cl[2])*o,r),r,cols[f%cols.length])}};")
NEW_FRUIT = (
    "/* [appletree] the apples as free low-poly apple trees hang them (Quaternius' Apple_4, CC0): few and far apart on the outside of the leaves, each sunk"
    " about half into a clump's own faces. fP(g): the planes of a clump's faces, facing out; sdF: how far a point lies outside them; outF(F,o,u): where a ray"
    " from o (inside) along u leaves them, and that face */"
    "const fP=g=>{const p=g.attributes.position,A=new THREE.Vector3(),B=new THREE.Vector3(),C=new THREE.Vector3(),c=new THREE.Vector3();g.computeBoundingBox();g.boundingBox.getCenter(c);const F=[];"
    "for(let i=0;i<p.count;i+=3){const pl=new THREE.Plane().setFromCoplanarPoints(A.fromBufferAttribute(p,i),B.fromBufferAttribute(p,i+1),C.fromBufferAttribute(p,i+2));if(pl.distanceToPoint(c)>0)pl.negate();F.push(pl)}return F},"
    "sdF=(F,v)=>F.reduce((m,pl)=>Math.max(m,pl.distanceToPoint(v)),-1e9),"
    "outF=(F,o,u)=>{let t=1e9,h=null;F.forEach(pl=>{const dn=pl.normal.dot(u);if(dn>1e-6){const s=-pl.distanceToPoint(o)/dn;if(s<t){t=s;h=pl}}});return [t,h]};"
    "/* upF(F,o): how far up from o (below) a line straight up enters the clump, or null if it misses it */"
    "const upF=(F,o)=>{let a=-1e9,b=1e9;F.forEach(pl=>{const dn=pl.normal.y,s=-pl.distanceToPoint(o)/dn;if(dn<-1e-6)a=Math.max(a,s);else if(dn>1e-6)b=Math.min(b,s)});return a<b?a:null};"
    "/* n slots, each on clump f%4 (its three draws: the way out, its height, the turn). The last nh hang under the leaves of the tree at (tx,tz) on the pickers' side:"
    " .125 across the row toward -v, .05 apart along it, half their size below the lowest clump there (its draws move it a little across and along)."
    " A spot must lie in the cell, clear of the other clumps and three radii from every apple already there; six tries, each a golden angle round (a hanging one"
    " a little nearer the trunk). Returns the apples hung (centre, size, colour, turn) */"
    "const fruitOn=(CL,n,cols,r,el0,el1,nh=0,tx=0,tz=0)=>{const U=new THREE.Vector3(),O=new THREE.Vector3(),H=[];"
    "for(let f=0;f<n;f++){const cl=CL[f%CL.length],a0=q()*6.28,e0=q(),yw=q()*6.28,hg=f>=n-nh;O.set(cl[0],cl[1],cl[2]);let p=null,on=cl;"
    "for(let t=0;t<6&&!p;t++){let v;if(hg){const [dx,dz]=DW((f-n+nh-(nh-1)/2)*.05+.008*(e0-.5),-.125-.01*a0/6.28+.012*t);O.set(tx+dx,GY,tz+dz);let y=1e9;"
    "CL.forEach(c=>{const s=upF(c[5],O);if(s!==null&&O.y+s<y){y=O.y+s;on=c}});if(y>1e8)continue;v=O.clone().setY(y-.5*r)}"
    "else{const a=a0+t*2.4,el=el0+(e0+t*.618)%1*(el1-el0);U.set(Math.cos(a)*Math.cos(el),Math.sin(el)*cl[4],Math.sin(a)*Math.cos(el)).normalize();"
    "const [s,pl]=outF(cl[5],O,U);v=O.clone().addScaledVector(U,s).addScaledVector(pl.normal,-.05*r)}"
    "if(Math.abs(v.x-x0)<=.5-r*1.05&&Math.abs(v.z-z0)<=.5-r*1.05&&H.every(w=>w.p.distanceTo(v)>=3*r)&&CL.every(c=>c===on||sdF(c[5],v)>1.1*r))p=v}"
    "if(p){const c=cols[f%cols.length];apple(p.x,p.y,p.z,r,c,yw);H.push({p,r,c,y:yw})}}return H};")

# the trees keep their apples (AP[tree]); autumn's are a little smaller and three of each tree hang
TREES = ("const yellow=(ord+crs)%2===1,FC=yellow?YEL:RED,CLs=[];",
         "const yellow=(ord+crs)%2===1,FC=yellow?YEL:RED,CLs=[],AP=[]/* [appletree] the apples of each tree, as CLs */;")
FRUIT_CALL = ("if(summer){fruitOn(CL,6,[GRN],.015,-.5,.3);bagOn(CL,3,.011)}if(autumn)fruitOn(CL,13,FC,.02,-.6,.5)",
              "if(summer){fruitOn(CL,6,[GRN],.015,-.5,.3);bagOn(CL,3,.011)}if(autumn)AP.push(fruitOn(CL,13,FC,.016,-.6,.5,3,x,z))")

# the picker: two real apples of its tree within reach; the one picked leaves the tree and goes down in the hand, and grows back 6 s later
OLD_PICK = ("if(autumn&&k!==1){const w0=2+r()*6,P=9+r()*4,UP=[.009,.08,.035],DN=[.019,-.02,.022],ap=aMesh(aG(.009,FC[0],0));ap.castShadow=true;V.sh[1].add(ap);"
            "vgo(V.g,s=>{const f=s<w0?P:(s-w0)%P,e=vE(f/1.4)-vE((f-2)/1.4),d=UP.map((u,i)=>u+(DN[i]-u)*e+(i?0:.012*Math.sin(Math.PI*e)));vaim(V.am[1],d);ap.position.set(...d);ap.visible=f>0&&f<1.4&&e<.85;")
NEW_PICK = (
    "if(autumn&&k!==1){/* [appletree] it reaches for the two real apples of its tree nearest its old reach (two of those hanging on its side), one each round in turn;"
    " the one it picks leaves the tree (aSc) and the same apple, turned the same way, goes down in its hand; it grows back on the tree 6 s later, over 1.5 s */"
    "const w0=2+r()*6,P=9+r()*4,UP0=new THREE.Vector3(.009,.08,.035),DN=[.019,-.02,.022],SH=new THREE.Vector3(.021,.105,0).applyAxisAngle(VY,ry).add(V.g.position),"
    "TG=AP[ti].map(a=>({a,u:a.p.clone().sub(SH).applyAxisAngle(VY,-ry)})).sort((x,y)=>x.u.distanceTo(UP0)-y.u.distanceTo(UP0)).slice(0,2),"
    "L=TG.length,HA=TG.map(t=>{t.u=t.u.toArray();const m=aMesh(aG(t.a.r,t.a.c,t.a.y));m.rotation.y=-ry;m.visible=false;V.sh[1].add(m);return m});vaim(V.am[1],TG[0].u);"
    "vgo(V.g,s=>{const f=s<w0?P:(s-w0)%P,e=vE(f/1.4)-vE((f-2)/1.4),m=s<w0?-1:Math.floor((s-w0)/P),UP=TG[(f<2?m:m+1)%L].u,d=UP.map((u,i)=>u+(DN[i]-u)*e+(i?0:.012*Math.sin(Math.PI*e)));vaim(V.am[1],d);"
    "TG.forEach((t,j)=>{const now=m>=0&&j===m%L;aSc(t.a,now?vE((f-6)/1.5):1);HA[j].visible=now&&f>0&&f<1.4&&e<.85;if(HA[j].visible)HA[j].position.set(...d)});")

# aSc(a,k): a tree apple of the town's batch of apples drawn to k of its size about its centre (0: gone; 1: as built); found once, on its first change
SCALE = ("aMesh=g=>{const m=new THREE.Mesh(g,mat('#ffffff',AMO));m.castShadow=m.receiveShadow=true;return m},",
         "aMesh=g=>{const m=new THREE.Mesh(g,mat('#ffffff',AMO));m.castShadow=m.receiveShadow=true;return m},"
         "/* [appletree] aSc(a,k): the tree apple a (its centre a.p, radius a.r) in the town's batch of apples drawn to k of its size about its centre (0: gone,"
         " 1: as built). Its vertices lie together in the batch (one geometry merged), within 1.3 radii of its centre and no other apple's within 3; they are"
         " found once, on the first change, in the batch as the town keeps it (the one carrying the reveal's tags), and only they are sent again */"
         "aSc=(a,k)=>{if((a.k??1)===k)return;if(!a.v){const B=world.children.find(o=>o.isMesh&&o.material===mat('#ffffff',AMO)&&o.userData.rvT);if(!B)return;"
         "const at=B.geometry.attributes.position,R=1.3*a.r;let i0=-1,i1=-1;for(let i=0;i<at.count;i++)if(Math.abs(at.getX(i)-a.p.x)<R&&Math.abs(at.getY(i)-a.p.y)<R&&Math.abs(at.getZ(i)-a.p.z)<R){if(i0<0)i0=i;i1=i}"
         "if(i0<0)return;a.v={at,i0,o:at.array.slice(i0*3,i1*3+3)}}const {at,i0,o}=a.v,c=a.p.toArray();for(let i=0;i<o.length;i++)at.array[i0*3+i]=c[i%3]+(o[i]-c[i%3])*k;"
         "at.addUpdateRange(i0*3,o.length);at.needsUpdate=true;a.k=k},")


def apply(t):
    if '[applemesh]' not in t:
        t = fix_applemesh.apply(fix_applewalk.apply(t, 4))
    if '[applewalk 案4]' not in t:
        sys.exit('needs fix_applewalk --variant 4 under fix_applemesh (案5)')
    for a, b in (CLUMP, APPLE, FACES, (OLD_FRUIT, NEW_FRUIT), TREES, FRUIT_CALL, (OLD_PICK, NEW_PICK), SCALE):
        t = rep(t, a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        u = apply(t)
        assert u.count('\n') == t.count('\n') and 'o=(1+.45*r/cl[3])/.92' not in u and 'ap=aMesh' not in u
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)


if __name__ == '__main__':
    main()
