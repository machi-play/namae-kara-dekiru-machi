#!/usr/bin/env python3
"""arcadewin: the upper-floor windows of the shopping arcade (商店街) shops, varied shop by shop.
Applies AFTER fix_arcadegoods.py --goods 1 --front 1 (D1, the trade-specific entrances): it needs that change's helpers (LF, PX, agBake).

  --variant N  0 as now (nothing changed); 1 tidy: white sash windows and aluminium ribbon windows taking turns;
               2 by shop: rail-fronted sliding windows, sash windows, a ribbon, a bay, 看板建築 small windows, a 出格子 lattice;
               3 Showa timber: 虫籠窓, 出格子 lattices, a timber balcony rail, a wooden bay; 4 看板建築: rows of small steel windows under a band
  --check      only verify that every anchor occurs exactly once (nothing written)
  -o DST       write here (default: in place)
  --param      (test pages only) read the choice from window.__AWV

usage: python3 fix_arcadewin.py [--variant N] [--check] [--param] [-o DST] SRC
Every replacement must match exactly once or nothing is written. With --variant 0 the file is left unchanged.
"""
import sys

AWJS = r'''        /* ---- [arcadewin] the shops' upper-floor windows, varied shop by shop after real 商店街 streetscapes. AWV: 0 as before;
           1 tidy: white sash windows and aluminium ribbon windows taking turns (renovated arcades such as 武蔵小山 Palm);
           2 by shop: a different kind on each shop (the mixed fronts of 戸越銀座 and 砂町銀座);
           3 Showa timber: low 虫籠窓, 出格子 lattices, a wooden bay, a timber balcony rail (谷中銀座, 柴又帝釈天参道);
           4 看板建築: flat fronts with rows of small steel windows under a patina band (神田須田町, 江戸東京たてもの園).
           One kind to a building, on every face it shows and on every upper floor, all heads on one line per floor (the 2nd floor under the arcade's roof too, the 3rd clear above its ribs),
           so the row stays tidy. Frames go with the shop bodies and are merged with them; every window's glass is its own mesh so the night pass can leave about half of them dark.
           The glass is cut round the glazing bars, which go back to the wall between its pieces, so no glass face lies a few millimetres behind a bar's face, and its face
           stands 6.5 mm out from the wall behind it (both flickered with a 16-bit depth buffer) ---- */
        const AWV=__AWV__,AWG=new THREE.Group();g.add(AWG);
        const AWC={white:'#f4f1ea',alu:'#b9bfc4',dark:'#4a4f55',wood:'#6b4a2f',pat:'#5f8f80',char:'#5a4c42'};
        /* [kind, count, frame colour, width, height] for each shop; the 3rd floor repeats the 2nd, a bay window becoming a pair of sash windows there */
        const AWT={1:{veg:['sash',3,'white'],bread:['rib',1,'alu',.3],book:['sash',2,'white'],flower:['rib',2,'alu',.15],cafe:['sash',3,'white'],fish:['rib',1,'alu',.24]},
          2:{veg:['rail',2,'alu'],bread:['sash',3,'white'],book:['rib',1,'dark',.3],flower:['bay',1,'white'],cafe:['kan',3,'pat'],fish:['lat',2,'wood']},
          3:{veg:['mush',2,'char'],bread:['lat',2,'wood'],book:['rail',2,'wood'],flower:['lat',1,'wood',.18],cafe:['bay',1,'wood'],fish:['mush',1,'char',.2]},
          4:{veg:['kan',4,'pat'],bread:['kan',3,'dark',.034,.075],book:['kan',2,'pat',.07,.06],flower:['kan',3,'white'],cafe:['bay',1,'pat'],fish:['kan',4,'dark',.034,.075]}};
        /* a wall's frame: origin on the wall face at ground level, +z out of the wall; frames under the glass roof take no snow, panes go to AWG */
        const awF=(px,pz,ry,out)=>{const q=new THREE.Group();q.position.set(px,0,pz);q.rotation.y=ry;AWG.add(q);return {p:LF(px,0,pz,ry,out),q}};
        const awB=(F,x0,x1,y0,y1,z0,z1,c)=>PX(F.p,x0,x1,y0,y1,z0,z1,c,{},false);
        /* a window's glass, cut round the bars in front of it (cx, cy: their [from,to] spans across and up); its pieces are merged into one mesh, kept a BoxGeometry
           (it is a set of boxes) so the night pass still takes it for one pane and lights or darkens the window as a whole */
        const awS=(a,b,cs)=>{const o=[];cs.slice().sort((p,q)=>p[0]-q[0]).forEach(([p,q])=>{o.push([a,p]);a=q});o.push([a,b]);return o.filter(([p,q])=>q-p>1e-5)};
        const awP=(F,x0,x1,y0,y1,z0,z1,day,cx=[],cy=[])=>{const gs=[];awS(x0,x1,cx).forEach(([a,b])=>awS(y0,y1,cy).forEach(([c,d])=>gs.push(new THREE.BoxGeometry(b-a,d-c,z1-z0).translate((a+b)/2,(c+d)/2,(z0+z1)/2))));
          const m=new THREE.Mesh(gs.length>1?new THREE.BoxGeometry().copy(BGU.mergeGeometries(gs)):gs[0],mat(lit?winLit:day||glass,gO));m.receiveShadow=true;F.q.add(m);return m};
        /* one window with its head at H: a casing round the opening (in pieces that only meet edge to edge), the pane, upright and level bars in front, a sill, a head trim */
        const awW=(F,u,H,w,h,c,o={})=>{const t=o.t||.005,a=u-w/2,b=u+w/2,y0=H-h,Z=.0005,zc=o.zc||.008;
          awB(F,a-t,b+t,H,H+t,Z,zc,c);awB(F,a-t,b+t,y0-t,y0,Z,zc,c);awB(F,a-t,a,y0,H,Z,zc,c);awB(F,b,b+t,y0,H,Z,zc,c);
          const bt=o.bt||.004,cx=[],cy=[];for(let k=1;k<(o.nv||1);k++){const x=a+k*w/(o.nv);cx.push([x-bt/2,x+bt/2]);awB(F,x-bt/2,x+bt/2,y0,H,Z,.0075,c)}
          (o.hb||[]).forEach(f=>{const y=y0+f*h;cy.push([y-bt/2,y+bt/2]);awB(F,a,b,y-bt/2,y+bt/2,Z,.0075,c)});awP(F,a,b,y0,H,Z,.0065,o.day,cx,cy);
          if(o.sill!==false)awB(F,a-t-.004,b+t+.004,y0-t-.006,y0-t,Z,o.sd||.013,o.sc||c);
          if(o.head)awB(F,a-t-.004,b+t+.004,H+t,H+t+.007,Z,.011,o.sc||c)};
        /* the kinds, each laid out as n openings of width w centred on the face (L its half-length) */
        const awK=(F,L,H,K,top)=>{let [k,n,cn,w,h]=K;const c=AWC[cn];if(top&&k==='bay'){k='sash';n=2}
          const W0={sash:.046,rib:.3,rail:.13,bay:.15,lat:.13,kan:.042,mush:.12}[k],H0={sash:.1,rib:.058,rail:.075,bay:.085,lat:.085,kan:.052,mush:.04}[k],G0={sash:.045,rib:.06,rail:.07,bay:0,lat:.07,kan:.034,mush:.06}[k];
          w=w||W0;h=h||H0;const g0=Math.min(G0,n>1?(2*L-n*w)/(n-1):0);
          for(let i=0;i<n;i++){const u=(i-(n-1)/2)*(w+g0),a=u-w/2,b=u+w/2;
            if(k==='sash')awW(F,u,H,w,h,c,{hb:[.5],head:1});/* 上げ下げ窓: tall, the meeting rail halfway, a head trim */
            else if(k==='rib')awW(F,u,H,w,h,c,{nv:Math.max(2,Math.round(w/.065)),t:.004,sd:.01});/* 横連窓: a low band of panes */
            else if(k==='kan'){awW(F,u,H,w,h,c,{hb:[.68],t:.004,sd:.009,bt:.003});/* 看板建築: small steel windows with a transom bar */
              if(i===0){const r=(n-1)/2*(w+g0)+w/2+.016;awB(F,-r,r,H+.024,H+.034,.0005,.006,c)}/* a band over the row, as on the flat fronts */}
            else if(k==='rail'){awW(F,u,H,w,h,c,{nv:2,sd:.022});/* 引き違い窓 with a low rail on its deep sill */const y=H-h-.005,r0=.015,r1=.019;
              awB(F,a-.009,b+.009,y+.034,y+.038,r0,r1,c);for(let x=a-.007;x<=b+.0071;x+=(w+.014)/Math.round((w+.014)/.02))awB(F,x-.0015,x+.0015,y,y+.034,r0+.0005,r1-.0005,c)}
            else if(k==='bay'){const D=.026;/* 出窓: a box out from the wall, glazed in front, closed at the sides, on a shelf under a cap */
              awB(F,a-.012,b+.012,H-h-.01,H-h,.0005,D+.006,c);awB(F,a-.012,b+.012,H,H+.01,.0005,D+.008,c);awB(F,a-.006,a,H-h,H,.0005,D,c);awB(F,b,b+.006,H-h,H,.0005,D,c);
              const cx=[];for(let q=1;q<3;q++){const x=a+q*w/3;cx.push([x-.002,x+.002]);awB(F,x-.002,x+.002,H-h,H,D-.003,D+.0024,c)}awP(F,a,b,H-h,H,D-.003,D,null,cx)}
            else if(k==='lat'){/* 出格子: close-set wooden bars standing a little out in front of the pane */const d=.018,t=.006,cx=[];
              awB(F,a-t,b+t,H,H+.008,.0005,d,c);awB(F,a-t,b+t,H-h-.008,H-h,.0005,d,c);awB(F,a-t,a,H-h,H,.0005,d,c);awB(F,b,b+t,H-h,H,.0005,d,c);
              const nb=Math.round(w/.013);for(let j=1;j<nb;j++){const x=a+j*w/nb;cx.push([x-.002,x+.002]);awB(F,x-.002,x+.002,H-h,H,.0005,.014,c)}awP(F,a,b,H-h,H,.0005,.0065,'#c9c2b0',cx)}
            else if(k==='mush'){/* 虫籠窓: a low slit in a plastered surround, thick plaster bars before a paper screen */const y1=H-.015,y0=y1-h,t=.008,cx=[];
              awB(F,a-t,b+t,y1,y1+t,.0005,.01,c);awB(F,a-t,b+t,y0-t,y0,.0005,.01,c);awB(F,a-t,a,y0,y1,.0005,.01,c);awB(F,b,b+t,y0,y1,.0005,.01,c);
              const nb=Math.round(w/.016);for(let j=1;j<nb;j++){const x=a+j*w/nb;cx.push([x-.003,x+.003]);awB(F,x-.003,x+.003,y0,y1,.0005,.0075,c)}awP(F,a,b,y0,y1,.0005,.0065,'#e9e2cf',cx)}}};
        /* every upper floor of one building: the lane side (under the roof on the 2nd floor, above it on the 3rd), the outer side, and the street or back end of the end shops */
        const awUp=(e,q,type,fl,x0,x1,cx,pz,d)=>{const K=AWT[AWV][type],Hs=[.515,.79];
          for(let f=1;f<fl;f++){const H=Hs[f-1],top=f>1;
            awK(awF(x0,pz,-e*Math.PI/2,top),.24,H,K,top);awK(awF(x1,pz,e*Math.PI/2,1),.24,H,K,top);
            if(q===NS-1)awK(awF(cx,pz+d/2,0,1),.2,H,K,top);if(q===0)awK(awF(cx,pz-d/2,Math.PI,1),.2,H,K,top)}};
'''

def edits(v, param):
    js = AWJS.replace('__AWV__', 'window.__AWV|0' if param else str(v))
    E = []
    # 1. the helpers, after the arcadegoods merge helper and before the shops are built
    a = "\n        [-1,1].forEach(e=>{for(let q=0;q<NS;q++){const si=q+(e>0?NS:0)"
    E.append((a, "\n" + js.rstrip('\n') + a))
    # 2. the upper floors on the lane side and the outer side
    a = "/* upper floors: windows on the lane side above the roof line and on the outer side */for(let f=1;f<fl;f++){"
    E.append((a, "/* upper floors: windows on the lane side and on the outer side (and the end shops' street or back end) */if(AWV)awUp(e,q,type,fl,x0,x1,cx,pz,d);else for(let f=1;f<fl;f++){"))
    # 3. the corner shop's street front: its upper windows now come from awUp
    a = "for(let f=1;f<fl;f++)[-1,1].forEach(s=>{const wy=.03+.32+(f-1)*.2+.05;B(.12,.1,.012,'#f4f1ea',cx+s*.15,wy-.01,fz+.004,{},false);"
    E.append((a, "if(!AWV)" + a))
    # 4. the back end of the first shops: the ground floor windows stay, the upper ones come from awUp
    a = "if(q===0){const bz=pz-d/2;for(let f=0;f<fl;f++)"
    E.append((a, "if(q===0){const bz=pz-d/2;for(let f=0;f<(AWV?1:fl);f++)"))
    return E

def main(argv):
    v = 0; check = param = False; src = dst = None; i = 0
    while i < len(argv):
        x = argv[i]
        if x == '--variant': v = int(argv[i + 1]); i += 2; continue
        if x == '-o': dst = argv[i + 1]; i += 2; continue
        if x in ('-h', '--help'): print(__doc__); return
        if x == '--check': check = True
        elif x == '--param': param = True
        elif src is None: src = x
        elif dst is None: dst = x
        else: sys.exit('too many arguments')
        i += 1
    if src is None: sys.exit(__doc__)
    if v not in (0, 1, 2, 3, 4): sys.exit('--variant 0..4')
    dst = dst or src
    t = open(src, encoding='utf-8').read()
    if 'const agBake=' not in t: sys.exit('apply fix_arcadegoods.py --goods 1 --front 1 first (its helpers are needed)')
    E = edits(v, param)
    bad = [(a[:70], t.count(a)) for a, b in E if t.count(a) != 1]
    if bad:
        for a, n in bad: print('anchor x%d: %s' % (n, a.strip()))
        sys.exit(1)
    if check:
        print('ok: %d anchors, each exactly once' % len(E)); return
    if v == 0 and not param:
        open(dst, 'w', encoding='utf-8').write(t); print('variant 0: unchanged'); return
    for a, b in E: t = t.replace(a, b, 1)
    open(dst, 'w', encoding='utf-8').write(t)
    print('written %s (variant %d%s)' % (dst, v, ', param' if param else ''))

if __name__ == '__main__':
    main(sys.argv[1:])
