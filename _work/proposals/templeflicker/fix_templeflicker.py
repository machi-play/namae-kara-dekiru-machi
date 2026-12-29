#!/usr/bin/env python3
"""[templeflicker] お寺と五重塔 (landmark 'temple'): the main hall's eave flickers, its roof does not meet the rafters and beam, the pine's branches float, and a low rail bars the hall's doors.

  python3 fix_templeflicker.py --variant N --src IN.html -o OUT.html   write the patched app to OUT (refuses to write the main app)
  python3 fix_templeflicker.py --check --src IN.html                   only verify that every anchor occurs exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  面戸板で閉じる: the rafters stand 6 mm proud of the beam (no shared top face), and a dark wooden board hangs from a row of the
               roof's own vertices down into the beam, so the roof meets the hall, the gate, the bell pavilion (now framed on four sides, its bell hung
               from a cross-beam) and the stone lanterns with no see-through gap; the hall's low front rail (高欄) is removed; every pine branch starts on the trunk's axis (after the 面戸板 and 支輪 that close the eaves of 唐招提寺金堂, and a 鐘楼's 頭貫 on four sides)

Every replacement is exact-once. Nothing draws from the town's random stream.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
  # 1. jroof: an optional closing board (面戸) hung from the j-th row of the roof's own vertices, so it meets the roof exactly
  ("each surface concave, its eave line sagging a little and its corners swept up */\n"
   "        const jroof=(w,d,h,rl,lift,col,px,py,pz,ry=0)=>{const NU=14,NV=7,P=[],",
   "each surface concave, its eave line sagging a little and its corners swept up.\n"
   "           sk=[j,colour,y,X,Z]: a closing board (面戸) from the roof's j-th row of vertices (a ring round all four surfaces) down to y, straight down or to a rectangle of half-sizes X,Z, so the roof meets what carries it with no gap */\n"
   "        const jroof=(w,d,h,rl,lift,col,px,py,pz,ry=0,sk)=>{const NU=14,NV=7,P=[],S=[],"),
  ("for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const p00=pt(i/NU,j/NV),p10=pt((i+1)/NU,j/NV),p01=pt(i/NU,(j+1)/NV),p11=pt((i+1)/NU,(j+1)/NV);P.push(p00,p10,p11,p00,p11,p01)}});",
   "for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const p00=pt(i/NU,j/NV),p10=pt((i+1)/NU,j/NV),p01=pt(i/NU,(j+1)/NV),p11=pt((i+1)/NU,(j+1)/NV);P.push(p00,p10,p11,p00,p11,p01)}\n"
   "            if(sk){const [j,,yb,X,Z]=sk,v=j/NV,xr=w/2*(1-v)+rl/2*v,zr=d/2*(1-v),lo=q=>v3(X?q.x*X/xr:q.x,yb,Z?q.z*Z/zr:q.z);for(let i=0;i<NU;i++){const a0=pt(i/NU,v),a1=pt((i+1)/NU,v);S.push(a0,lo(a0),lo(a1),a0,lo(a1),a1)}}});"),
  ("const ge=new THREE.BufferGeometry().setFromPoints(P);ge.computeVertexNormals();const m=add(ge,col,px,py,pz,{side:THREE.DoubleSide});m.rotation.y=ry;",
   "const ge=new THREE.BufferGeometry().setFromPoints(P);ge.computeVertexNormals();const m=add(ge,col,px,py,pz,{side:THREE.DoubleSide});m.rotation.y=ry;\n"
   "          if(sk){const gs=new THREE.BufferGeometry().setFromPoints(S);gs.computeVertexNormals();add(gs,sk[1],px,py,pz,{side:THREE.DoubleSide}).rotation.y=ry}"),
  # 2. the gate's roof closes down onto its top beam
  ("jroof(.58,.38,.13,.26,.045,tile,0,T6+.405,gz);",
   "jroof(.58,.38,.13,.26,.045,tile,0,T6+.405,gz,0,[4,'#3e2a20',-.01]);"),
  # 3. the main hall: rafters 6 mm proud of the beam's top (they shared its top face and flickered), and the roof closed down into the beam
  ("B(W+.05,.05,D+.05,'#7a4a2e',0,by+.27,hz);for(let q=0;q<12;q++)B(.03,.03,D+.08,'#5a321e',-W/2+q*W/11,by+.29,hz);\n"
   "          jroof(W+.28,D+.3,.33,.42,.075,tile,0,by+.32,hz);",
   "/* the beam (桁), the rafters standing proud of its top so no faces coincide, and the roof closed down into the beam by a dark wooden board (面戸板) */\n"
   "          B(W+.05,.05,D+.05,'#7a4a2e',0,by+.27,hz);for(let q=0;q<12;q++)B(.03,.036,D+.08,'#5a321e',-W/2+q*W/11,by+.29,hz);\n"
   "          jroof(W+.28,D+.3,.33,.42,.075,tile,0,by+.32,hz,0,[3,'#3e2a20',-.015]);"),
  # 4a. the low rail (高欄) across the hall's front ran in front of the doors and past the corner pillars: the user does not want it, so it goes (nothing rests on it)
  ("/* wooden doors in the middle bays, lattice panels either side, a rail low across the front */",
   "/* wooden doors in the middle bay, lattice panels either side */"),
  ("\n          B(W+.06,.012,.012,wd2,0,by+.06,PZ+.03);\n", "\n"),
  # 4. the stone lanterns' caps sit down on their light boxes
  ("jroof(.12,.12,.04,0,.015,stone2,px,T6+.215,pz);",
   "jroof(.12,.12,.04,0,.015,stone2,px,T6+.215,pz,0,[5,stone2,-.005]);"),
  # 5. the bell pavilion: tie beams on all four sides and a cross-beam the bell hangs from; the roof closed down onto the frame
  ("[-1,1].forEach(b=>B(.28,.025,.025,wd,bx,T6+.35,bz+b*.12));\n"
   "          jroof(.46,.46,.14,.12,.055,tile,bx,T6+.375,bz);",
   "[-1,1].forEach(b=>B(.28,.025,.025,wd,bx,T6+.35,bz+b*.12));/* side beams and the bell's cross-beam fit between the front and back beams */[-1,0,1].forEach(a=>B(.025,.025,.215,wd,bx+a*.12,T6+.35,bz));\n"
   "          jroof(.46,.46,.14,.12,.055,tile,bx,T6+.375,bz,0,[4,'#3e2a20',-.005,.12,.12]);"),
  ("bg.position.set(bx,T6+.33,bz);g.add(bg);const bm=mat('#5f7f6a',{metalness:.5,roughness:.45,flatShading:false});",
   "bg.position.set(bx,T6+.33,bz);g.add(bg);const bm=mat('#5f7f6a',{metalness:.5,roughness:.45,flatShading:false});/* the bell's crown (龍頭) up into the cross-beam */add(new THREE.CylinderGeometry(.01,.01,.022,8),bm,bx,T6+.344,bz);"),
  # 6. the pine: every branch starts on the trunk's axis (below its top), so none floats beside it
  ("const pine=(px,pz,s,lean)=>{const tc='#5a4636',nc='#2f5f3a';rod(px,.03,pz,px+lean*.12*s,.3*s,pz,.018*s,tc);const PD=[];[[.12,.24,.13,0],[.2,.34,.11,1],[.06,.4,.09,-1],[.16,.47,.07,0]].forEach(([dx,y,r,dz])=>{const x=px+lean*dx*s,z=pz+dz*.06*s;rod(px+lean*.1*s,y*s*.8,pz,x,y*s,z,.008*s,tc);",
   "const pine=(px,pz,s,lean)=>{const tc='#5a4636',nc='#2f5f3a',top=.3*s,ax=y=>px+lean*.12*s*(y-.03)/(top-.03);rod(px,.03,pz,ax(top),top,pz,.018*s,tc);const PD=[];[[.12,.24,.13,0],[.2,.34,.11,1],[.06,.4,.09,-1],[.16,.47,.07,0]].forEach(([dx,y,r,dz])=>{const x=px+lean*dx*s,z=pz+dz*.06*s,ys=Math.min(y*s*.8,top-.02*s);/* each branch starts on the trunk's axis (the pads and their snow caps stay where they were) */rod(ax(ys),ys,pz,x,y*s,z,.008*s,tc);"),
]


# ---- (b) later 187 「寺の微妙に他より高い地面をなくして」: the precinct level with the ground round it ----
EDITS_B = [
  # the temple joins the landmarks whose own ground is let into the plot (as the castle's lawn): the ground under its plot stops 3 cm short and the landmark stands 3 cm lower
  ("LFL={hall:.02,hospital:.02,onsen:.03,castle:.03}", "LFL={hall:.02,hospital:.02,onsen:.03,castle:.03,temple:.03}"),
  # its footpath starts at the gate's stone and lies 4 mm over the paving (no step up to the gate)
  ("temple:{w:.4,c:'#d2cabb'}", "temple:{w:.4,c:'#d2cabb',v0:.81,h:.004}"),
  ("a raised precinct paved in pale stone, entered up a few steps through a strong roofed gate",
   "a precinct paved in pale stone, level with the ground round it, entered through a strong roofed gate"),
  ("const wd='#c8402a',wd2='#6b3f26',tile=winter?'#e9edf1':'#474c57',stone='#d3cec4',stone2='#bdb7ab',gold='#e0b43a',wall='#f5f1e8',TOP=.08;",
   "const wd='#c8402a',wd2='#6b3f26',tile=winter?'#e9edf1':'#474c57',stone='#d3cec4',stone2='#bdb7ab',gold='#e0b43a',wall='#f5f1e8',TOP=.03;"),
  ("        B(1.92,.03,1.92,grass,0,0,0,{},false);\n"
   "        /* the precinct: a stone platform with a dressed edge, its paving drawn on one plane (pale slabs, a lighter walk from the gate to the hall) */\n"
   "        B(1.8,.05,1.8,stone2,0,.03,0);\n",
   "        /* the precinct, level with the ground round it: a lawn border in the ground's own colour (lawnSlab, as the castle's) round the paving, which is drawn on one plane\n"
   "           at the ground's height, filling the border's opening exactly (pale slabs, a lighter walk from the gate to the hall) */\n"
   "        {/* per plot cell along each side: where a river runs past, the border stops 2 cm short, against the inner face of the bank's coping stone, which reaches that far into the plot */\n"
   "          const P=.88,cf=Math.round(Math.cos(face)),sf=Math.round(Math.sin(face)),rv=(u,v)=>{const q=C[Math.floor(x+u*cf+v*sf+N/2)]?.[Math.floor(z-u*sf+v*cf+N/2)];return !!q&&q.t==='river'},lm=(u,v)=>rv(u,v)?.98:1;\n"
   "          [-1,1].forEach(s=>{[-1,1].forEach(h=>{const a=h<0?-lm(-1.02,s*.5):0,b=h<0?0:lm(1.02,s*.5),e=lm(h*.5,s*1.02);lawnSlab(x,y,z,face,a,b,s<0?-e:P,s<0?-P:e,TOP);\n"
   "            const f=lm(s*1.02,h*.5);lawnSlab(x,y,z,face,s<0?-f:P,s<0?-P:f,h<0?-P:0,h<0?0:P,TOP)})})}\n"),
  ("pl.position.set(0,TOP+.006,0)", "pl.position.set(0,TOP,0)"),
  ("        /* steps up to the precinct at the front */B(.6,.025,.034,stone,0,.03,.94);B(.6,.05,.034,stone,0,.03,.917-.0);\n", ""),
  ("const T6=TOP+.006;", "const T6=TOP;/* the paving's height */"),
  # the gate's stone is a low threshold (8 mm) the footpath runs up to; the pillars stand on it, their tops where they were
  ("B(.6,.02,.3,stone,0,T6,gz);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>CY(.026,.028,.36,10,wd,a*.21,T6+.02,gz+b*.09,{flatShading:false}));",
   "B(.6,.008,.3,stone,0,T6,gz);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>CY(.026,.028,.372,10,wd,a*.21,T6+.008,gz+b*.09,{flatShading:false}));"),
  ("p.position.y=TOP-.022", "p.position.y=T6-.028"),
]

# ---- (c) later 186 「五重の塔だけど、一個一個の段が分かれて見える」: one connected tower ----
PAGODA_OLD = [
  "{/* set out beyond the main hall's eaves, so its storeys stand clear of that roof */const px=-.66,pz=-.38,st=[];B(.42,.06,.42,stone,px,T6,pz);let y=T6+.06;\n"
  "          for(let t=0;t<5;t++){const w=.2-t*.017,h=.1;B(w,h,w,wd,px,y,pz);for(let s=0;s<4;s++){const a=s*Math.PI/2;/* a pagoda has no lights inside: its panels are dark wood */add(new THREE.BoxGeometry(w*.5,h*.5,.006),'#7a4a2e',px+Math.sin(a)*(w/2+.004),y+h*.5,pz+Math.cos(a)*(w/2+.004),{},false).rotation.y=a}\n"
  "            y+=h;st.push([w,y]);B(w+.04,.02,w+.04,'#5a321e',px,y,pz);jroof(w+.2,w+.2,.065,0,.04,tile,px,y+.012,pz);y+=.068}",
  "if(lit&&night){const O=[];st.forEach(([w,yt],k)=>{const hh=k<st.length-1?.168:.1,yc=yt-.1+hh/2,w2=Math.min(w,(st[k+1]||[w])[0])-.024;O.push(new THREE.BoxGeometry(w2,hh,w2).translate(px,yc,pz),new THREE.BoxGeometry(w+.2,hh,.008).translate(px,yc,pz-w/2-.025))});",
]
PAGODA_JS = r"""{/* set out beyond the main hall's eaves, so its storeys stand clear of that roof */const px=-.66,pz=-.38,st=[];B(.42,.06,.42,stone,px,T6,pz);let y=T6+.06;
          /* [pagoda] one connected tower (%REF%): each storey's walls between pillars, a head beam, a bracket layer (組物) and rafters (垂木) under its roof, so the roof grows out of the wall;
             each upper storey stands on a floor (縁) laid on the roof below, with a railing (高欄) round it; the storeys narrow evenly (逓減). PG: colours and sizes */
          const PG=%PG%,RH=.065,RL=.04,PM=new Map(),pb=(geo,c)=>{if(!PM.has(c))PM.set(c,[]);PM.get(c).push(geo)},bx=(w,h,d,c,x,y0,z,ry=0)=>pb(new THREE.BoxGeometry(w,h,d).rotateY(ry).translate(x,y0+h/2,z),c),
            /* the roof's height over its base at distance r from the axis, R its half-width: mid-side (rfM), over the hip (rfC), and anywhere on a side at u along it (rfU) -- jroof's own surface */
            rfU=(r,u,R)=>{const v=Math.max(0,1-r/R),t=Math.min(1,Math.abs(u)/Math.max(1e-6,(1-v)*R));return RH*Math.pow(v,1.7)+RL*Math.pow(t,3)*Math.pow(1-v,2)-RL*.25*(1-t*t)*(1-v)},
            rfM=(r,R)=>rfU(r,0,R),rfC=(r,R)=>rfU(r,r,R),
            /* a straight member under the roof from r0 to r1 at u (or along the hip), kept 3 mm under its concave surface all the way; a hip member is checked at its side edges too, where the swept-up corner falls away (up to 1 cm lower than on the hip line) */
            under=(r0,r1,uf,R,c,rad,hip)=>{const f=r=>hip?Math.min(rfC(r,R),rfU(r+.0055,r-.0055,R)):rfU(r,uf(r),R),y0=f(r0),y1=f(r1);let dn=.003+rad;for(let k=1;k<8;k++){const r=r0+(r1-r0)*k/8,yl=y0+(y1-y0)*k/8;dn=Math.max(dn,yl-f(r)+.003+rad)}return [y0-dn,y1-dn]};
          let rbP=0,RP=0;
          for(let t=0;t<5;t++){const w=PG.w0-(PG.w0-PG.w4)*t/4,hb=PG.h[t],R=(w+.2)/2;let yb=y;
            if(t){/* the floor (縁) on the roof below, half-size e, its underside just inside that roof's surface, its top clear of it; a railing (高欄) round it: rails along x a little higher than along z, so no faces meet */
              const e=w/2+.03;let top=rfM(w/2,RP)+.008;for(let k=0;k<=6;k++)top=Math.max(top,rfC(w/2-.01+(e-w/2+.01)*k/6,RP)+.005);
              const sb=rbP+rfM(e,RP)-.003;yb=rbP+top;bx(2*e,yb-sb,2*e,PG.floor,px,sb,pz);
              const ri=e-.008;[-1,1].forEach(s=>{bx(2*e-.004,.005,.005,PG.rail,px,yb+.021,pz+s*ri);bx(2*e-.004,.004,.004,PG.rail,px,yb+.008,pz+s*ri);
                bx(.005,.005,2*ri,PG.rail,px+s*ri,yb+.016,pz);bx(.004,.004,2*ri,PG.rail,px+s*ri,yb+.002,pz);
                [-e/2,0,e/2].forEach(u=>{bx(.01,.033,.01,PG.rail,px+u,yb-.003,pz+s*ri);bx(.01,.033,.01,PG.rail,px+s*ri,yb-.003,pz+u)})})}
            /* the walls, pillars at the corners and either side of the middle bay (into the floor and the head beam), a framed door in the middle bay and lattice windows (連子窓) in the side bays */
            B(w,hb,w,PG.wall,px,yb,pz);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>bx(.016,hb+.006,.016,PG.pil,px+a*w/2,yb-.003,pz+b*w/2));
            const dh=hb*.72;for(let s=0;s<4;s++){const a=s*Math.PI/2,sn=Math.sin(a),cs=Math.cos(a),P=(o,u)=>[px+sn*o+cs*u,pz+cs*o-sn*u];
              [-1,1].forEach(q=>{const [x,z]=P(w/2+.003,q*w/6);bx(.012,hb+.006,.012,PG.pil,x,yb-.003,z,a)});
              /* door, its centre joint, its lintel; windows and their slats: each 3 mm proud of the one behind and 3 mm short of its top and bottom, so no faces meet */
              {const [x,z]=P(w/2+.003,0);bx(w/3-.012,dh,.006,PG.door,x,yb,z,a)}{const [x,z]=P(w/2+.006,0);bx(.005,dh-.006,.006,PG.dline,x,yb+.003,z,a)}{const [x,z]=P(w/2+.004,0);bx(w/3-.014,.01,.008,PG.pil,x,yb+dh,z,a)}
              [-1,1].forEach(q=>{const [x,z]=P(w/2+.003,q*w/3);bx(w/3-.022,hb*.4,.006,PG.win,x,yb+hb*.3,z,a);[-1,0,1].forEach(k=>{const [x2,z2]=P(w/2+.006,q*w/3+k*(w/3-.022)/4);bx(.004,hb*.4-.006,.006,PG.slat,x2,yb+hb*.3+.003,z2,a)})})}
            /* the head beam, two stepped bracket courses (組物) and the rafters (垂木) out to the eaves; hip rafters (隅木) under the swept-up corners; the roof starts right at the upper course's edge */
            const yh=yb+hb;bx(w+.026,.014,w+.026,PG.beam,px,yh-.002,pz);bx(w+.06,.014,w+.06,PG.br1,px,yh+.012,pz);bx(w+PG.b2,.016,w+PG.b2,PG.br2,px,yh+.026,pz);
            /* the roof's base set so its surface passes 1 mm over the upper course's outer top edge (no gap, nothing through) */const re=w/2+PG.b2/2,rb=yh+.042-rfM(re,R)+.001,r0=re-.006,r1=R-.02,sp=PG.rs;
            for(let s=0;s<4;s++){const a=s*Math.PI/2,sn=Math.sin(a),cs=Math.cos(a);for(let u=-(r1-.012);u<=r1-.012+1e-6;u+=sp){const ra=Math.max(r0,Math.abs(u)+.008);if(ra>r1-.01)continue;
              const [ya,yb2]=under(ra,r1,()=>u,R,PG.raft,PG.rr);const A=new THREE.Vector3(px+sn*ra+cs*u,rb+ya,pz+cs*ra-sn*u),Bv=new THREE.Vector3(px+sn*r1+cs*u,rb+yb2,pz+cs*r1-sn*u),
                g2=new THREE.BoxGeometry(PG.rr*2,PG.rr*2,A.distanceTo(Bv)).lookAt(Bv.clone().sub(A));g2.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2);pb(g2,PG.raft)}}
            [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{const h0=r0-.01,h1=R-.006,[ya,yb2]=under(h0,h1,null,R,PG.raft,.007,1),A=new THREE.Vector3(px+a*h0,rb+ya,pz+b*h0),Bv=new THREE.Vector3(px+a*h1,rb+yb2,pz+b*h1),
              g2=new THREE.BoxGeometry(.014,.014,A.distanceTo(Bv)).lookAt(Bv.clone().sub(A));g2.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2);pb(g2,PG.raft)});
            jroof(w+.2,w+.2,RH,0,RL,tile,px,rb,pz);st.push([w,yb,rb]);rbP=rb;RP=R;y=rb+.056}
          PM.forEach((l,c)=>add(BGU.mergeGeometries(l,false),c,0,0,0));"""
OCC_NEW = ("if(lit&&night){const O=[];st.forEach(([w,yb,rb],k)=>{const yt=k<st.length-1?st[k+1][1]:rb+.065,hh=yt-yb,yc=yb+hh/2,w2=Math.min(w,(st[k+1]||[w])[0])-.024;"
           "O.push(new THREE.BoxGeometry(w2,hh,w2).translate(px,yc,pz),new THREE.BoxGeometry(w+.2,hh,.008).translate(px,yc,pz-w/2-.025))});")
STYLES = {
  3: ("after the vermilion five-storey pagodas of 浅草寺 and 日光東照宮: vermilion pillars, beams, brackets and railings, white plaster walls, dark doors",
      "{w0:.2,w4:.13,h:[.108,.094,.09,.086,.08],wall:'#f5f1e8',pil:wd,beam:wd,br1:wd,br2:'#efe6cf',b2:.09,raft:'#8f3326',floor:'#6b3f26',rail:wd,door:'#5a321e',dline:'#3e2a20',win:'#3a2a20',slat:wd,rs:.022,rr:.003}"),
  4: ("after the unpainted pagodas of 東寺 and 法隆寺: weathered timber and white plaster, a stronger taper, deeper brackets and close-set rafters",
      "{w0:.2,w4:.115,h:[.11,.095,.09,.085,.078],wall:'#f2ede2',pil:'#7a5a3e',beam:'#7a5a3e',br1:'#6b4a32',br2:'#7a5a3e',b2:.1,raft:'#5e412c',floor:'#5e412c',rail:'#6b4a32',door:'#5e412c',dline:'#3e2a20',win:'#4a3526',slat:'#9a7a5a',rs:.016,rr:.003}"),
}


def pagoda(v):
    ref, pg = STYLES[v]
    return [(PAGODA_OLD[0], PAGODA_JS.replace('%REF%', ref).replace('%PG%', pg)), (PAGODA_OLD[1], OCC_NEW)]


ALL = EDITS + EDITS_B + pagoda(3)


def edits(variant):
    if variant in (0, 1, 2):
        return [[], EDITS, EDITS + EDITS_B][variant]
    return EDITS + EDITS_B + pagoda(variant)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3, 4])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(o[:80], t.count(o)) for o, _ in ALL if t.count(o) != 1]
    if bad:
        for o, n in bad:
            print('anchor x%d: %s' % (n, o))
        sys.exit(1)
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(ALL))
        return
    if a.variant is None or not a.o:
        ap.error('--variant and -o are required unless --check')
    if os.path.realpath(a.o) == os.path.realpath(MAIN) or os.path.realpath(a.o).startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        sys.exit('refusing to write into the main app folder: ' + a.o)
    for o, n in edits(a.variant):
        assert t.count(o) == 1, o[:80]
        t = t.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('variant %d written to %s' % (a.variant, a.o))


if __name__ == '__main__':
    main()
