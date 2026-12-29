#!/usr/bin/env python3
"""bedsnow: the winter look of the stadium plaza's three low raised planters (planter() in the stadium landmark, beside the benches).
Today in winter each is a solid white brick: the stone rim's top whitened by the snow shader and a white "soil" slab standing 2.2 cm
proud of it, straight-sided, no rim, soil or plants showing.
Here, in winter only:
  * the rim is four walls of its own stone colour (no shader snow on it) with a thin rounded line of snow along its top (a flattened capsule half sunk in it);
  * the bed is dark soil 1.2 cm below the rim's top, holding a soft, slightly domed pillow of snow (town white) that peaks 3 mm below the rim's top
    and sinks into the soil toward the walls at an uneven line, so patches of dark soil show at the edges;
  * variant 1 雪の下で休む花壇: a few dark dormant stems and low dark-green evergreen tufts poking through the snow;
    variant 2 冬の葉ボタン: a row of ornamental kale rosettes (dark green outer leaves, purple, a cream heart), the snow lower between and round them.
Spring to autumn are unchanged. Nothing is coplanar (the pillow crosses the soil's top at an angle; the snow lines are curved), nothing floats.

  --variant N  1 (default) or 2      --check  verify every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read   -o DST   where to write (never into the main app's folder)"""
import sys, os

MAIN_DIR = '/home/user/name-town'

OLD = "const planter=(px,pz,w)=>{B(w,.04,.075,'#e3e1de',px,Y0,pz);B(w-.016,.022,.06,winter?'#eef2f5':SC.plg,px,Y0+.04,pz,{},false);"

NEW = r"""/* [bedsnow] a planter in winter (after snowed-in raised beds and 葉ボタン beds in Japanese plazas): its stone rim of four walls keeps its colour, a thin rounded line of snow along its top;
           inside, dark soil 12 mm down holding a soft pillow of snow that peaks 3 mm below the rim and sinks into the soil toward the walls at an uneven line (soil shows in patches there);
           BSV 1: a few dark dormant stems and low evergreen tufts poke through; 2: a row of ornamental kale rosettes, the snow lower round them */
        const BSV=__V__,BSN=(px,pz,w)=>{const D=.075,tx=.008,tz=.0075,H=.04,iw=w-2*tx,id=D-2*tz,sy=Y0+.028,rim='#e3e1de',nos=m=>{m.userData.nosnow=1;return m},SM=mat('#f9fbfd',{flatShading:false,roughness:.95}),r=rng(Math.round(px*1e3+pz*700)+5),K=[];
          [-1,1].forEach(s=>{nos(B(w,H,tz,rim,px,Y0,pz+s*(D-tz)/2));nos(B(tx,H,id,rim,px+s*(w-tx)/2,Y0,pz))});
          nos(B(iw,.028,id,'#3b2f26',px,Y0,pz,{},false));
          [-1,1].forEach(s=>{nos(add(new THREE.CapsuleGeometry(.0034,w-.0078,3,8).rotateZ(Math.PI/2).scale(1,.5,1),SM,px,Y0+H,pz+s*(D-tz)/2,{},false));
            nos(add(new THREE.CapsuleGeometry(.0034,D-.0078,3,8).rotateX(Math.PI/2).scale(1,.5,1),SM,px+s*(w-tx)/2,Y0+H,pz,{},false))});
          if(BSV===2)for(let q=0,n=Math.round(iw/.032);q<n;q++)K.push([px-iw/2+iw*(q+.5)/n,pz+(q%2?.007:-.007)]);
          const T=BSV===2?.006:.0085,g2=new THREE.PlaneGeometry(iw-.002,id-.002,Math.ceil(iw/.004),10).rotateX(-Math.PI/2),P=g2.attributes.position;
          for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i),u=Math.abs(x)/(iw/2),v=Math.abs(z)/(id/2),e=.5+.5*Math.sin((px+x)*173+1.7*Math.sin((pz+z)*211));
            let t=T*(1-u**4)*(1-v**4)*(1+.12*Math.sin(x*390+z*270))-.0035*e*Math.max(u**6,v**6)-.001;
            K.forEach(([kx,kz])=>{t-=.004*Math.exp(-((px+x-kx)**2+(pz+z-kz)**2)/.0001)});P.setY(i,Math.max(-.002,t))}
          g2.computeVertexNormals();nos(add(g2,SM,px,sy,pz,{},false));
          if(BSV===1)for(let q=0,n=Math.max(3,Math.round(iw/.026));q<n;q++){const x=px-iw/2+.008+r()*(iw-.016),z=pz-id/2+.008+r()*(id-.016),h=.012+r()*.008;
            nos(add(new THREE.CylinderGeometry(.0006,.0009,h,4).translate(0,h/2,0).rotateZ((r()-.5)*.5).rotateY(r()*6.28),'#4a3b30',x,sy,z,{},false));
            if(q%2===0)nos(add(new THREE.IcosahedronGeometry(.0045,0).scale(1,.7,1),'#2f4a2e',x+.003,sy+.0085,z,{},false))}
          K.forEach(([kx,kz],q)=>[[.011,'#47684a',.0045],[.008,'#7c4f86',.0068],[.0045,'#efe3ef',.0085]].forEach(([s,c,y])=>{const m=nos(add(new THREE.IcosahedronGeometry(s,1).scale(1,.45,1),c,kx,sy+y,kz,{flatShading:true},false));m.rotation.y=q+s*100}))};
        const planter=(px,pz,w)=>{if(winter){BSN(px,pz,w);return}B(w,.04,.075,'#e3e1de',px,Y0,pz);B(w-.016,.022,.06,winter?'#eef2f5':SC.plg,px,Y0+.04,pz,{},false);"""


def main(a):
    src = dst = None; var = 1; check = False; i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src: sys.exit('--src is required')
    if var not in (1, 2): sys.exit('--variant must be 1 or 2')
    t = open(src, encoding='utf-8').read()
    R = [(OLD, NEW.replace('__V__', str(var)))]
    bad = [(o[:80], t.count(o)) for o, _ in R if t.count(o) != 1]
    if bad:
        for o, c in bad: print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(R)); return
    if not dst: sys.exit('-o is required')
    rd, md = os.path.realpath(dst), os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep): sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    for o, n in R: t = t.replace(o, n)
    open(dst, 'w', encoding='utf-8').write(t); print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])
