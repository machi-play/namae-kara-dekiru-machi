#!/usr/bin/env python3
"""zoosign (issue 242): how the zoo gate's name board 「どうぶつえん」 and the paw badge sit on the green arch.
Applies AFTER zoo2 (--variant 2) and zoogate2 (--gate 2): it replaces only zoogate2-g2's gate header, the name board (a box with two sign planes laid
across the arch, the tube running into its ends) and the paw badge (a disc half sunk into the crown). The arch, the gold rings and the red balls stay as they are.

  --variant 1  吊り看板: a smaller board hangs below the arch on two gold rods from clamp bands, the tube clear above it; the badge on a post from a clamp band on the crown
  --variant 2  両面パネル: two thin boards, one on each face of the arch, held off the tube by gold clamp bands and spacers (1.5 cm clear); badge as 1
  --variant 3  帯看板: a curved band welded under the tube that follows the arch, the name set along it; the badge on a post welded to the crown
  --variant 4  冠看板: the board stands on top of the arch on two gold posts from clamp bands, the badge on a post on the board's top edge

usage:  python3 fix_zoosign.py [--check] --variant N --src IN -o OUT
        python3 fix_zoosign.py --param --src IN -o OUT   (test page only: every variant in one file, chosen at build time by window.__ZSV; 0 = as it is)
  --check   only verify that every anchor occurs exactly once in IN (nothing written)
Every anchor must match exactly once or nothing is written. OUT may not be the app itself.
"""
import argparse, os, sys

APP = '/home/user/name-town/index.html'
HEAD = "/* ---- the gate: cream pillars with red balls, a green arch standing on the balls in gold rings, the name board and a paw badge on its crown, grille gates swung wide open ---- */"
BOARD = ("B(.56,.1,.045,'#3f8f45',0,.66,E);sign('どうぶつえん','#3f8f45','#ffffff',.52,.085,0,.705,E+.024);"
         "sign('どうぶつえん','#3f8f45','#ffffff',.52,.085,0,.705,E-.024,Math.PI);")
BADGE = ("/* the paw badge sits on the arch's crown (top .802), clear above the name board */const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.7}),BY=.865;"
         "add(new THREE.CylinderGeometry(.065,.065,.025,24).rotateX(Math.PI/2),'#3f8f45',0,BY,E);[1,-1].forEach(e=>{const f=new THREE.Mesh(new THREE.CircleGeometry(.058,24),pm);"
         "f.position.set(0,BY,E+e*.0130);if(e<0)f.rotation.y=Math.PI;g.add(f)});")

# helpers (the arch is zoogate2-g2's semi-ellipse: centre .668, half-width .32, rise .112, tube .022)
GO = "const GO={flatShading:false,roughness:.45,metalness:.3};"
CL = ("/* a gold clamp band round the arch at x (its centre on the arch's centre line, laid along it); returns the arch's centre height there */"
      "const CL=x=>{const t=Math.acos(x/.32),y=.668+.112*Math.sin(t);add(new THREE.CylinderGeometry(.027,.027,.022,16),'#d8ae4a',x,y,E,GO).rotation.z=Math.atan2(.112*Math.cos(t),-.32*Math.sin(t))-Math.PI/2;return y};")
ROD = "const ROD=(r,x,y0,y1,z=E)=>add(new THREE.CylinderGeometry(r,r,y1-y0,10),'#d8ae4a',x,(y0+y1)/2,z,GO);"
NB = ("/* the name board: a green box with the name printed on its front and back faces (no separate sign planes) */"
      "const NB=(w,h,d,x,y,z)=>{const m=sign('どうぶつえん','#3f8f45','#ffffff',w,h,x,y,z),G=mat('#3f8f45');m.geometry=new THREE.BoxGeometry(w,h,d);m.material=[G,G,G,G,m.material,m.material];m.castShadow=m.receiveShadow=true;return m};")


def MD(y0, by, note):
    """the paw badge: a green disc (the paw printed on both caps, no separate planes) on a gold post from y0 up into its rim; centre at by"""
    return ("/* the paw badge " + note + " */const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.7}),pb=pm.clone(),BY=%s;pb.map=pt.clone();pb.map.flipY=false;pb.map.needsUpdate=true;"
            "{const m=new THREE.Mesh(new THREE.CylinderGeometry(.065,.065,.025,24).rotateX(Math.PI/2).rotateZ(Math.PI/2),[mat('#3f8f45'),pm,pb]);m.position.set(0,BY,E);m.castShadow=true;g.add(m)}"
            "ROD(.007,0,%s,BY-.061);") % (by, y0)


V = {
    1: ("/* ---- the gate: cream pillars with red balls, a green arch standing on the balls in gold rings, the name board hung below it, a paw badge on its crown, grille gates swung wide open ---- */",
        GO + CL + ROD + NB + "/* the name board hangs below the arch (top .695) on two gold rods from clamp bands, the tube clear above it (about 4 cm at the rods) */"
        "NB(.4,.085,.02,0,.6525,E);[-1,1].forEach(e=>ROD(.006,e*.15,.69,CL(e*.15)));",
        MD(".8", ".895", "stands on a gold post from a clamp band on the crown, 2.3 cm clear of the tube")),
    2: ("/* ---- the gate: cream pillars with red balls, a green arch standing on the balls in gold rings, the name on panels clamped to both its faces, a paw badge on its crown, grille gates swung wide open ---- */",
        GO + CL + ROD + NB + "/* the name on two thin panels, one on each face of the arch, held 1.5 cm off the tube by gold clamp bands and spacers */"
        "[-1,1].forEach(s=>NB(.5,.085,.012,0,.72,E+s*.043));[-1,1].forEach(e=>{const y=CL(e*.21);[-1,1].forEach(s=>add(new THREE.BoxGeometry(.012,.012,.0145),'#d8ae4a',e*.21,y,E+s*.03125,GO))});",
        MD(".8", ".895", "stands on a gold post from a clamp band on the crown, 2.3 cm clear of the tube")),
    3: ("/* ---- the gate: cream pillars with red balls, a green arch standing on the balls in gold rings with a curved name band under it, a paw badge on its crown, grille gates swung wide open ---- */",
        GO + ROD + "/* the name on a curved band under the arch that follows it (welded on: its top edge runs inside the tube), the letters set along the curve */"
        "{const A1=.35,A2=Math.PI-.35,S0=.019,S1=.092,DZ=.008,n=48,P=(t,s)=>{const nx=Math.cos(t)/.32,ny=Math.sin(t)/.112,l=Math.hypot(nx,ny);return [.32*Math.cos(t)-s*nx/l,.668+.112*Math.sin(t)-s*ny/l]},"
        "T=[],L=[0];for(let i=0;i<=n;i++){T.push(A1+(A2-A1)*i/n);if(i){const a=P(T[i-1],(S0+S1)/2),b=P(T[i],(S0+S1)/2);L.push(L[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]))}}const LT=L[n],"
        "bt=tex(1024,Math.round(1024*(S1-S0)/LT),(x,w,h)=>{x.fillStyle='#3f8f45';x.fillRect(0,0,w,h);x.fillStyle='#ffffff';x.font=`bold ${Math.round(h*.66)}px sans-serif`;x.textAlign='center';x.textBaseline='middle';"
        "[...'どうぶつえん'].forEach((c,k)=>x.fillText(c,w*(.1+.8*(k+.5)/6),h*.56))}),"
        "Q=[],U=[],I=[],G=[],vx=(p,z,u,v)=>{Q.push(p[0],p[1],z);U.push(u,v);return Q.length/3-1},"
        "face=(z,fl)=>{const lo=T.map((t,i)=>vx(P(t,S1),z,fl?L[i]/LT:1-L[i]/LT,0)),hi=T.map((t,i)=>vx(P(t,S0),z,fl?L[i]/LT:1-L[i]/LT,1));for(let i=0;i<n;i++)fl?I.push(lo[i],lo[i+1],hi[i],lo[i+1],hi[i+1],hi[i]):I.push(lo[i],hi[i],lo[i+1],lo[i+1],hi[i],hi[i+1])},"
        "edge=(sa,sb,za,zb)=>{const a=T.map(t=>vx(P(t,sa),za,0,0)),b=T.map(t=>vx(P(t,sb),zb,0,0));for(let i=0;i<n;i++)I.push(a[i],b[i],a[i+1],a[i+1],b[i],b[i+1])},"
        "cap=(i,f)=>{const v=[[S1,DZ],[S0,DZ],[S0,-DZ],[S1,-DZ]].map(([s,z])=>vx(P(T[i],s),z,0,0));f?I.push(v[0],v[2],v[1],v[0],v[3],v[2]):I.push(v[0],v[1],v[2],v[0],v[2],v[3])};"
        "face(DZ,0);G.push(I.length);face(-DZ,1);G.push(I.length);edge(S0,S0,DZ,-DZ);edge(S1,S1,-DZ,DZ);cap(0,1);cap(n,0);"
        "const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(Q,3));geo.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));geo.setIndex(I);"
        "geo.addGroup(0,G[0],0);geo.addGroup(G[0],G[1]-G[0],0);geo.addGroup(G[1],I.length-G[1],1);geo.computeVertexNormals();"
        "const m=new THREE.Mesh(geo,[new THREE.MeshStandardMaterial(Object.assign({map:bt,roughness:.5},lit?{emissive:'#ffffff',emissiveMap:bt,emissiveIntensity:.6}:{})),mat('#3f8f45')]);"
        "m.position.z=E;m.castShadow=m.receiveShadow=true;g.add(m)}",
        MD(".797", ".895", "stands on a gold post welded to the top of the crown, 2.3 cm clear of the tube")),
    4: ("/* ---- the gate: cream pillars with red balls, a green arch standing on the balls in gold rings with the name board standing on it, a paw badge on the board, grille gates swung wide open ---- */",
        GO + CL + ROD + NB + "/* the name board stands on top of the arch (bottom .83, 2.8 cm over the crown) on two gold posts from clamp bands */"
        "NB(.44,.085,.02,0,.8725,E);[-1,1].forEach(e=>ROD(.006,e*.15,CL(e*.15),.834));",
        MD(".911", "1.0", "stands on a short gold post on the board's top edge")),
}


def edits(variant, param=False):
    if param:
        sw = "".join("else if(ZS===%d){%s%s}" % (k, V[k][1], V[k][2]) for k in sorted(V))
        return [(BOARD, "const ZS=window.__ZSV|0;if(!ZS){" + BOARD + "}"), (BADGE, "if(!ZS){" + BADGE + "}" + sw)]
    if not variant:
        return [(HEAD, HEAD), (BOARD, BOARD), (BADGE, BADGE)]
    head, board, badge = V[variant]
    return [(HEAD, head), (BOARD, board), (BADGE, badge)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, default=0, choices=[0, *V])
    ap.add_argument('--param', action='store_true')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    R = edits(a.variant, a.param)
    for o, n in R:
        c = s.count(o)
        print('%d  %s' % (c, o[:70]))
        if c != 1:
            print('anchor not exact-once; nothing written'); return 1
    if a.check:
        print('ok: all anchors exact-once in', a.src); return 0
    if not a.o:
        print('-o OUT is required'); return 2
    if os.path.realpath(a.o) == os.path.realpath(APP) or os.path.realpath(a.o).startswith('/home/user/name-town/'):
        print('refusing to write into the app folder; write a copy and let the merge apply it'); return 2
    for o, n in R:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, '(variant %s)' % ('param' if a.param else a.variant)); return 0


if __name__ == '__main__':
    sys.exit(main())
