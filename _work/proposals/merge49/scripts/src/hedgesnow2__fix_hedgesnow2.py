#!/usr/bin/env python3
"""hedgesnow2: the snow on the winter clipped hedges and shrubs, redone after real snow on clipped shrubs
(雪が積もった刈りこみの植えこみ・ツツジの玉散らし). Today each hedge wears a thick blue-grey box "lid" over exactly its upper
half, with a straight horizontal lower edge and an overhanging slab lip. Here instead:
  * on the top a soft pillow of snow, thickest over the middle, rounding down over the shoulders (no lip, no shelf) and
    ending part way down them at an uneven line;
  * the sides stay green, with soft patches of snow caught on their upper part, thinning downward, with a broken lower edge;
  * the same white as the town's snow (the snow shader's colour), shaded only by the light (smooth normals).
How: one sheet over the top and down the sides of each block / bush / swept run, lying t off the leaves along their normal;
t (hsT) comes from smooth noise; where t < 0 the sheet is inside the hedge and does not show, so its visible edges wander
where t passes 0 (no straight line, nothing floating, no coplanar faces: no z-fighting).
Hedge kinds changed: hedgeW boxes (the shared clipped hedges: city hall planters and lawn strip, office/house hedges ...),
hedgeW round bushes (玉散らし rows, the heart band's lobes, rose/park beds ...), hedgeR swept hedges (the park's ring, flower
boxes, library, stadium plaza ...), and the heart garden's low clipped box rim (a soft rounded roll instead of a slab).

  --variant N  1 (default) 上にふんわり: the top pillow and a little snow clinging on the upper sides
               2 1 after a heavier fall: a fuller pillow and more, deeper patches on the sides
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required; never into the main app's folder)
Every replacement must match exactly once or nothing is written."""
import sys, os, json

MAIN_DIR = '/home/user/name-town'

# T: the pillow's thickness over the middle; lo..hi: how far down the shoulder it reaches (1 = the whole shoulder);
# D: the deepest the side patches reach below the shoulder (a part of the hedge's height); Ts: their thickness; bl: how much of the sides they leave bare (higher: fewer holes)
HSP = {1: dict(T=.0075, lo=.45, hi=.9, D=.1, Ts=.0016, bl=0),
       2: dict(T=.009, lo=.7, hi=1.15, D=.3, Ts=.0022, bl=.45)}

HELPER = r"""const SNW='#d3dbe6';
  /* [hedgesnow2] the snow on the winter hedges, after snow on clipped shrubs (雪の積もった刈りこみの植えこみ、ツツジの玉散らし): a soft pillow on the top, thickest over the middle, rounding down over the
     shoulders and ending at an uneven line part way down them; below it the sides stay green but for soft patches caught on their upper part, thinning downward to a broken lower edge.
     Each is one sheet over the top and down the sides lying t off the leaves along their normal: hsT(a,lam,sh,H,px,pz,x,y,z,tk,k) is t at a point a down from the top's flat edge (a<0: on the top,
     lam 0 at its middle .. 1 at its edge; sh the shoulder's length, H the hedge's height; px,pz the edge point it hangs from; x,y,z where it is; never below -tk; k the noise's scale, smaller for bigger hedges). Where t<0 the sheet is inside
     the hedge and does not show, so its edges wander where t passes 0 (smooth noise): no straight line, nothing floating, no faces lying on the leaves. HSW: the town snow's white (the snow shader's); HSB: the blue-grey of snow in its own shade, toward which a bush's or a swept hedge's snow turns over its shoulders and down its sides, so its outline reads against the white ground; ho: 0 for no holes in the side patches */
  const HSW=new THREE.Color().setRGB(.95,.966,.985),HSB=new THREE.Color().setRGB(.6,.67,.8),HSP=__HSP__,hs2=(a,b,v)=>{const k=Math.min(1,Math.max(0,(v-a)/(b-a)));return k*k*(3-2*k)},
    hn=(x,y,z)=>.5*(Math.sin(x*1.7+y*.6+z*2.3+1.9*Math.sin(z*1.3+y*.9))+Math.sin(z*1.9-x*1.1+y*1.4+1.5*Math.sin(x*2.1+.4))),
    hsT=(a,lam,sh,H,px,pz,x,y,z,tk,k,ho=1)=>{const P=HSP,e1=hn(px*k+3.1,.7,pz*k-1.2),e2=hn(px*k*1.9-4.3,2.1,pz*k*1.9+.6),e3=hn(x*k+1.1,y*k,z*k-2.2),
        Tt=P.T*(.62+.38*(1-Math.min(1,lam)**2))*(1+.12*hn(x*k*.9,5.3,z*k*.9)),Ae=Math.max(1e-4,sh*(P.lo+(P.hi-P.lo)*(.5+.5*e1))),tp=a<0?Tt:a<Ae?Tt*(1-.85*(a/Ae)**2):Tt*.15-(a-Ae)*1.5,
        Ds=sh+P.D*H*(.2+.8*(.5+.5*e2)),ts=(a<Ds?P.Ts*(1-.45*Math.max(0,a)/Ds):P.Ts*.55-(a-Ds)*1.5)-ho*(P.Ts+tk)*hs2(P.bl,P.bl+.3,-e3);
      return Math.max(-tk,tp,ts)},
    /* the edge of a rectangle (half sizes hx,hz) as [x,z,dx,dz] (dx,dz its outward unit), every st or less, each corner turned in 30° steps */
    hsPer=(hx,hz,st)=>{const C=[[hx,-hz],[hx,hz],[-hx,hz],[-hx,-hz]],N=[[1,0],[0,1],[-1,0],[0,-1]],L=[];
      for(let i=0;i<4;i++){const a=C[i],b=C[(i+1)%4],m=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/st)),a0=Math.atan2(N[i][1],N[i][0]);
        for(let k=0;k<m;k++)L.push([a[0]+(b[0]-a[0])*k/m,a[1]+(b[1]-a[1])*k/m,N[i][0],N[i][1]]);
        for(let k=0;k<3;k++){const t=a0+k*Math.PI/6;L.push([b[0],b[1],Math.cos(t),Math.sin(t)])}}return L};"""

CAP_OLD = '    const cap=(b,T,o,pat)=>{const n=b.R?8:6,h=n/2,c=new THREE.BoxGeometry(1,1,1,n,1,n),C=c.attributes.position,\n        m=(s,lo,hi,hw,o)=>{const k=Math.round(Math.abs(s)*n),f=s<0?lo:hi,a=!f?k/h*(hw-.004):o>0?(k<h?k/(h-1)*hw:hw+o):k/h*(hw+o);return [s<0?-a:a,f?Math.min(1,k/(o>0?h-1:h)):0,f&&o>0&&k===h?1:0]};\n      for(let i=0;i<C.count;i++){const [x,vx,rx]=m(C.getX(i),b.f[0],b.f[1],b.w/2,o),[z,vz,rz]=m(C.getZ(i),b.f[2],b.f[3],b.d/2,o),v=Math.max(vx,vz),rim=Math.max(rx,rz),\n          y0=ys(b,b.x+Math.max(-b.w/2,Math.min(b.w/2,x)),b.z+Math.max(-b.d/2,Math.min(b.d/2,z)));\n        C.setXYZ(i,b.x+x,C.getY(i)>0?y0+T*(.45+.55*(1-v**4))+nz(x+b.q,1,z)*.003*(1-v)-rim*.004:y0-.004-rim*.002,b.z+z)}\n      const I=c.index.array,g3=c.groups[3];c.setIndex([...I.slice(0,g3.start),...I.slice(g3.start+g3.count)]);c.clearGroups();/* no underside: it lies inside the block */\n      snow(c,b.y+b.h-.01,b.y+b.h+T,pat)};\n    const dome=(b,TM,th,pat)=>{const c=new THREE.SphereGeometry(1,14,5,0,Math.PI*2,0,TM),C=c.attributes.position;\n      for(let i=0;i<C.count;i++){const x=C.getX(i),y=C.getY(i),z=C.getZ(i),f=1.06+th*(1-Math.acos(Math.min(1,y))/TM)+nz(x+b.q,y,z)*.02;C.setXYZ(i,b.x+x*b.ax*f,b.y+y*b.ay*f,b.z+z*b.az*f)}\n      snow(c,b.y+b.ay*Math.cos(TM),b.y+b.ay*(1.06+th),pat)};'

CAP_NEW = r"""    /* [hedgesnow2] sheet(P,nr,M): nr rings of M points [x,y,z,shade,blue-grey share] (each ring closed, the first innermost, turning from +x toward +z) as one smooth white surface */
    const sheet=(P,nr,M)=>{const g=new THREE.BufferGeometry(),ps=new Float32Array(nr*M*3),ca=new Float32Array(nr*M*3),I=[];
      P.forEach((p,i)=>{ps[i*3]=p[0];ps[i*3+1]=p[1];ps[i*3+2]=p[2];const m=p[4]||0;ca[i*3]=(HSW.r+(HSB.r-HSW.r)*m)*p[3];ca[i*3+1]=(HSW.g+(HSB.g-HSW.g)*m)*p[3];ca[i*3+2]=(HSW.b+(HSB.b-HSW.b)*m)*p[3]});
      for(let r=0;r+1<nr;r++)for(let j=0;j<M;j++){const A=r*M+j,B=r*M+(j+1)%M;I.push(A,B,B+M,A,B+M,A+M)}
      g.setAttribute('position',new THREE.BufferAttribute(ps,3));g.setAttribute('color',new THREE.BufferAttribute(ca,3));g.setIndex(I);g.computeVertexNormals();parts.push(g.toNonIndexed())};
    /* a block b (rounded box: top b.y+b.h, shoulders of radius b.R): rings from the middle of the top out to its flat edge, over the shoulder (10 steps) and down the sides */
    const cap=b=>{const R=b.R,hx=b.w/2-R,hz=b.d/2-R,hy=b.y+b.h-R,sh=R*Math.PI/2,am=sh+Math.min(HSP.D*b.h+.004,b.h-R-.004),L=hsPer(hx,hz,.0035),RA=[],P=[];
      [0,.3,.55,.75,.9,1].forEach(l=>RA.push([-1,l]));for(let q=1;q<=10;q++)RA.push([sh*q/10,1]);for(let a=sh+.0022;a<am;a+=.0022)RA.push([a,1]);RA.push([am,1]);
      RA.forEach(([a,l])=>L.forEach(([ix,iz,dx,dz])=>{let X,Y,Z,nx,ny,nw;
        if(a<0){X=ix*l;Z=iz*l;Y=b.y+b.h;nx=nw=0;ny=1}
        else if(a<=sh){const f=a/R,s=Math.sin(f),c2=Math.cos(f);X=ix+dx*R*s;Z=iz+dz*R*s;Y=hy+R*c2;nx=dx*s;ny=c2;nw=dz*s}
        else{X=ix+dx*R;Z=iz+dz*R;Y=hy-(a-sh);nx=dx;ny=0;nw=dz}
        const t=hsT(a,l,sh,b.h,b.x+ix,b.z+iz,b.x+X,Y,b.z+Z,.003,75);P.push([b.x+X+nx*t,Y+ny*t,b.z+Z+nw*t,a>sh?.96:1])}));
      sheet(P,RA.length,L.length)};
    /* a round bush b (ellipsoid, radii ax ay az): the top within .3 rad of the crown, its shoulder on to .95 rad, then down the sides; 3 mm out (its leaves stand up to that far out) */
    const dome=b=>{const Rm=(b.ax+b.az)/2,t0=.3,sh=(.95-t0)*Rm,dep=Math.min(HSP.D*2*b.ay+.006,(1.7-.95)*Rm),tm=.95+dep/Rm,TH=[0,.1,.2,t0],M=40,P=[];
      for(let q=1;q<=8;q++)TH.push(t0+(.95-t0)*q/8);for(let q=1,n=Math.ceil(dep/.004);q<=n;q++)TH.push(.95+(tm-.95)*q/n);
      TH.forEach(th=>{const s=Math.sin(th),c2=Math.cos(th),a=th<t0?-1:(th-t0)*Rm;
        for(let j=0;j<M;j++){const ph=j/M*Math.PI*2,ux=s*Math.cos(ph),uz=s*Math.sin(ph),nx=ux/b.ax,ny=c2/b.ay,nw=uz/b.az,nl=Math.hypot(nx,ny,nw),X=b.x+b.ax*ux,Y=b.y+b.ay*c2,Z=b.z+b.az*uz,
            t=.003+hsT(a,th/t0,sh,2*b.ay,b.x+b.ax*Math.cos(ph),b.z+b.az*Math.sin(ph),X,Y,Z,.012,30,0);P.push([X+nx/nl*t,Y+ny/nl*t,Z+nw/nl*t,1,.15+.5*hs2(t0,1.25,th)])}});
      sheet(P,TH.length,M)};"""

RR_OLD = '      if(sn){const sr=(s,d,f)=>{const F=at(s),Q=prof(d),w=hw-d,rr=Math.max(0,R-d),H=u.h-d,\n          sc=(X,Y)=>{c.copy(SC).multiplyScalar(.8+.2*Math.max(0,Math.min(1,(Y-u.h+.01)/(T+.01))));const Wp=pt(F,X,Y,c);if(hs(Wp[0]*1.7,Wp[1]*.3,Wp[2]*2.3)>.32){c.setRGB(Wp[3],Wp[4],Wp[5]).lerp(SH,.6);Wp[3]=c.r;Wp[4]=c.g;Wp[5]=c.b}return Wp},\n          o=[sc(-(w-.006),H-rr-.011),sc(-(w+sw(s,3,d)+.004),H-rr-.005)];\n        for(let q=3;q<=13;q++){const [x,y,ex,ey]=Q[q],v=Math.min(1,Math.abs(x)/w),t=sw(s,q,d)+f*(.004+(T-.004)*(1-v**4)+.0008*hs(s*11,q,3.1));o.push(sc(x+ex*t,y+ey*t))}\n        o.push(sc(w+sw(s,13,d)+.004,H-rr-.005),sc(w-.006,H-rr-.011));return o};\n      sweep(SN,[sr(.25*R,R,.2),...S.filter(s=>s>.5*R-1e-9&&s<L-.5*R+1e-9).map(s=>sr(s,dl(s),1)),sr(L-.25*R,R,.2)],\n        pt(at(.25*R),0,u.h-R-.008,SC),pt(at(L-.25*R),0,u.h-R-.008,SC));}'

RR_NEW = r"""      /* [hedgesnow2] the snow: one sheet across the run from part way down one side, over the shoulders and the top, to part way down the other, on the hedge's own swayed profile
         (QF: places along the profile, q+fraction between its points; <0 and >=100 down the sides), t (hsT, 1.2 mm clear of the leaves' sway) off it; f thins it (the drawn-in rings at the ends, inside the hedge) */
      if(sn){const dep=Math.min(HSP.D*u.h+.004,(u.h-R)*.9),ns=Math.ceil(dep/.004),QF=[];for(let i=ns;i>0;i--)QF.push(-i/ns);for(let q=3;q<=13;q+=.5)QF.push(q);for(let i=1;i<=ns;i++)QF.push(100+i/ns);
        const sr=(s,d,f)=>{const F=at(s),Q=prof(d),w=hw-d,rr=Math.max(0,R-d),H=u.h-d,sh=rr*Math.PI/2,dq=Math.min(dep,(H-rr)*.9)/Math.max(1e-6,(H-rr)/3),
            B=Q.map(([x,y,ex,ey],q)=>{const e=sw(s,q,d);return [x+ex*e,y+ey*e,ex,ey]});
          return QF.map(v=>{const qf=v<0?3+v*dq:v>=100?13+(v-100)*dq:v,q=Math.min(15,Math.floor(qf)),fr=qf-q,A=B[q],C=B[q+1],x=A[0]+(C[0]-A[0])*fr,y=A[1]+(C[1]-A[1])*fr;
            let ex=A[2]+(C[2]-A[2])*fr,ey=A[3]+(C[3]-A[3])*fr;const l=Math.hypot(ex,ey)||1;ex/=l;ey/=l;
            const a=qf<3?sh+H-rr-y:qf<6?rr*(6-qf)*Math.PI/6:qf<=10?-1:qf<=13?rr*(qf-10)*Math.PI/6:sh+H-rr-y,E=pt(F,x<0?-w:w,H,c),W0=pt(F,x,y,c),
              t=f*(.0012+hsT(a,Math.min(1,Math.abs(x)/Math.max(1e-6,w-rr)),sh,u.h,E[0],E[2],W0[0],W0[1],W0[2],.004,16,0));
            c.copy(HSW).lerp(HSB,a<0?.3*Math.min(1,Math.abs(x)/Math.max(1e-6,w-rr))**3:.3+.4*hs2(0,Math.max(1e-4,sh*1.3),a));return pt(F,x+ex*t,y+ey*t,c)})};
        sweep(SN,[sr(.25*R,R,.2),...S.filter(s=>s>.5*R-1e-9&&s<L-.5*R+1e-9).map(s=>sr(s,dl(s),1)),sr(L-.25*R,R,.2)],
          pt(at(.25*R),0,u.h-R-.008,SC),pt(at(L-.25*R),0,u.h-R-.008,SC));}"""


def reps(v):
    return [
        ("const SNW='#d3dbe6';", HELPER.replace('__HSP__', json.dumps(HSP[v], separators=(',', ':')))),
        (CAP_OLD, CAP_NEW),
        ("box:(A,b)=>{if(b.top)A.cap(b,.017,.004,.32)},bush:(A,b)=>A.dome(b,.95,.12,.32)};",
         "box:(A,b)=>{if(b.top)A.cap(b)},bush:(A,b)=>A.dome(b)};"),
        # the snow keeps its own smooth normals; the leaves keep their facets (face normals of the unindexed parts)
        ("const geo=BGU.mergeGeometries(A.parts);geo.computeVertexNormals();HEDGEW.set(key,geo)}",
         "A.parts.forEach(p=>{if(!p.attributes.normal)p.computeVertexNormals()});const geo=BGU.mergeGeometries(A.parts);HEDGEW.set(key,geo)}"),
        ("const m=new THREE.Mesh(HEDGEW.get(key),mat('#ffffff',{vertexColors:true,flatShading:true,roughness:.9}));",
         "const m=new THREE.Mesh(HEDGEW.get(key),mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.9}));"),
        ("SC=new THREE.Color(SNW),SH=new THREE.Color(HWX.show),", "SC=HSW.clone(),SH=new THREE.Color(HWX.show),"),
        # winter runs: a station every 6 mm (not 2), so the snow's edge and patches along the run are drawn finely enough
        ("for(let a=0;a+1<P.length;a++){const k=Math.ceil((sv[a+1]-sv[a])/.02);",
         "for(let a=0;a+1<P.length;a++){const k=Math.ceil((sv[a+1]-sv[a])/(sn?.006:.02));"),
        (RR_OLD, RR_NEW),
        # the heart garden's low clipped box rim: a soft rounded roll of the town's white along its top (was a blue-grey slab)
        ("if(winter)exS(shp(hp(.013),hp(.031)),Y0+.055,.012,mat(SNW,{flatShading:false,roughness:.95}),{t:.003,s:.003});",
         "if(winter)exS(shp(hp(.011),hp(.033)),Y0+.052,.014,mat('#'+HSW.getHexString(),{flatShading:false,roughness:.95}),{t:.005,s:.005});"),
    ]


def main(a):
    src = dst = None
    var = 1
    check = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    if var not in HSP:
        sys.exit('--variant must be 1 or 2')
    t0 = open(src, encoding='utf-8').read()
    R = reps(var)
    bad = [(o[:80], t0.count(o)) for o, _ in R if t0.count(o) != 1]
    if bad:
        for o, c in bad:
            print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(R))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    md = os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    t = t0
    for o, n in R:
        t = t.replace(o, n)
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])
