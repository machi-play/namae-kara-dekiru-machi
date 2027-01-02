#!/usr/bin/env python3
"""arcadegoods: the goods out in front of the shops of the shopping arcade (商店街), and its shops' entrances and windows.

  --goods N   0 as now; 1 tidy: each shop's own display drawn cleaner, in front of its window only (never its door),
              nothing in front of the bookshop, the corner shops やまだや (和菓子屋: a glass showcase) and ひかり堂 (電器店:
              a washing machine, a fridge, a battery rack, a fan / an oil heater) given their own displays;
              2 the same, richer (bare bulbs at the greengrocer, a potted olive at the café, shop flags at the corner shops ...)
  --front N   0 as now; 1 by trade (greengrocer and fishmonger open to the lane, the florist open with its glass doors pushed
              aside, glass doors and display windows for the rest, a wooden door at the café, a noren at やまだや);
              2 Showa: wooden sliding doors (引き戸) on two tracks under a frosted transom (欄間); 3 modern aluminium with
              automatic doors and a rolled-up shutter over the open fronts
  --variant N same as --goods N
  --check     only verify that every anchor occurs exactly once (nothing written)
  -o DST      write here (default: in place)
  --param     (test pages only) read the two choices from window.__AGV / window.__AFV, and leave the parts unmerged
              when window.__AGNOMERGE is set (for the geometry checks)

usage: python3 fix_arcadegoods.py [--goods N] [--front N] [--check] [--param] [-o DST] SRC
Every replacement must match exactly once or nothing is written. With --goods 0 --front 0 the file is left unchanged.
"""
import sys

AGJS = r'''__AGJS__'''

BAKE = r"""()=>{if(__NOMERGE__)return;/* under the roof (no snow) parts of one finish share a material, their colours carried per vertex; the rest merge per material */
          const VC=new Map();[AGR,AGS].forEach(GR=>{GR.updateMatrixWorld(true);const inv=GR.matrixWorld.clone().invert(),BK=new Map(),L=[],vc=GR===AGR;GR.traverse(o=>{if(o.isMesh)L.push(o)});
          L.forEach(o=>{const mt=o.material,f=vc&&!mt.map,pk=f?JSON.stringify([mt.flatShading,mt.roughness,mt.metalness,mt.side,mt.transparent,mt.opacity,mt.depthWrite,mt.emissive.getHex(),mt.emissiveIntensity,mt.name]):mt.uuid,k=pk+'|'+(o.castShadow?1:0);
            let b=BK.get(k);if(!b){let m2=mt;if(f){m2=VC.get(pk);if(!m2){m2=mt.clone();m2.color.set('#ffffff');m2.vertexColors=true;VC.set(pk,m2)}}BK.set(k,b={m:m2,c:o.castShadow,g:[],f})}
            const ge=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();Object.keys(ge.attributes).forEach(a=>{if(a!=='position'&&a!=='normal'&&!(a==='uv'&&mt.map))ge.deleteAttribute(a)});
            if(f){const n=ge.attributes.position.count,ca=new Float32Array(n*3);for(let i=0;i<n;i++){ca[i*3]=mt.color.r;ca[i*3+1]=mt.color.g;ca[i*3+2]=mt.color.b}ge.setAttribute('color',new THREE.BufferAttribute(ca,3))}
            ge.applyMatrix4(inv.clone().multiply(o.matrixWorld));b.g.push(ge)});
          L.forEach(o=>o.geometry.dispose());GR.clear();BK.forEach(b=>{const m=new THREE.Mesh(BGU.mergeGeometries(b.g,false),b.m);m.castShadow=b.c;m.receiveShadow=true;GR.add(m)})})}"""

def edits(gv, fv, param=False):
    js = AGJS.replace('__AGV__', 'window.__AGV|0' if param else str(gv)).replace('__AFV__', 'window.__AFV|0' if param else str(fv))
    js = js.replace('__AGBAKE__', BAKE.replace('__NOMERGE__', '!!window.__AGNOMERGE' if param else 'false'))
    E = []
    # 1. the new helpers, after the old goods (which stay: they are still run, unseen, to keep the random stream)
    a = "const ab=B(.006,.09,.06,'#2b2b2b',fx,.03,pz);ab.rotation.z=e*.15}};"
    E.append((a, a + js.rstrip('\n')))
    # 2. the shop body, with its shopfront recesses cut out under a new front
    a = "/* the building and its plinth */B(w,H,d,wc,cx,.03,pz);"
    E.append((a, "/* the building and its plinth (under a new front, the box has the shopfront recesses cut out below the fascia) */"
                 "if(AFV){const R=Math.min(RD(type),q===NS-1?.1:1),ow=(d-.04)/2-.018,rs=[e>0?[x0,x0+R,pz-ow,pz+ow]:[x0-R,x0,pz-ow,pz+ow]];"
                 "if(q===NS-1){const cc=cx+e*.04,oc=(w-.14)/2-.018;rs.push([cc-oc,cc+oc,pz+d/2-.06,pz+d/2])}agBody(w,H,d,wc,cx,pz,rs)}else B(w,H,d,wc,cx,.03,pz);"))
    # 3. the shopfront and the goods out in front of it
    a = "front(x0-e*.0,.03,pz,-e*Math.PI/2,d-.04,nm,sc);goods(type,x0-e*.04,pz,e);"
    E.append((a, "if(AFV)agFront(x0,.03,pz,-e*Math.PI/2,d-.04,nm,sc,type,Math.min(RD(type),q===NS-1?.1:1));else front(x0-e*.0,.03,pz,-e*Math.PI/2,d-.04,nm,sc);"
                 "if(AGV){/* the old goods are worked through unseen so the random stream stays the same */const _a=g.add;g.add=function(){return this};try{goods(type,x0-e*.04,pz,e)}finally{g.add=_a}agGoods(LF(x0-(AFV?0:e*.013),.03,pz,-e*Math.PI/2),type)/* clear of the old front's sills when it is kept */}else goods(type,x0-e*.04,pz,e);"))
    # 4. the corner shop's street front: what kind of shop it is goes by its name
    a = "front(cx+e*.04,.03,fz,0,w-.14,SN[(si+T.seed)%6],'#3d7cc9');"
    E.append((a, "const cn=SN[(si+T.seed)%6],ck=cn==='やまだや'?'wagashi':cn==='ひかり堂'?'denki':'zakka';/* やまだや a Japanese confectioner, ひかり堂 the electrical shop, the rest general shops */"
                 "if(AFV)agFront(cx+e*.04,.03,fz,0,w-.14,cn,'#3d7cc9',ck,.06);else front(cx+e*.04,.03,fz,0,w-.14,cn,'#3d7cc9');"))
    # 5. its goods (the planter's three random colours are still drawn from the old stream)
    a = "B(.16,.05,.06,'#f1ece2',cx+e*.16,.03,fz+.08);if(!winter)for(let f=0;f<6;f++)add(SPH(.018,8,6),f%2?'#5fae4a':pick(zq,['#f49ab8','#ffffff','#f4c542']),cx+e*.16-.06+f*.024,.095,fz+.08+(f%2?.01:-.01),{flatShading:false},false)}"
    E.append((a, "if(AGV){if(!winter)for(let f=0;f<6;f+=2)zq();agCorner(LF(cx+e*.04,.03,fz+(AFV?0:.011),0,1),ck)}else{" + a + "}"))
    # 6. merge the new parts per material once the shops are built
    a = "/* the roof: a clear barrel vault between the shop rows"
    E.append((a, "agBake();" + a))
    return E

def main(argv):
    gv = fv = 0; check = param = False; src = dst = None; i = 0
    while i < len(argv):
        x = argv[i]
        if x in ('--goods', '--variant'): gv = int(argv[i + 1]); i += 2; continue
        if x == '--front': fv = int(argv[i + 1]); i += 2; continue
        if x == '-o': dst = argv[i + 1]; i += 2; continue
        if x in ('-h', '--help'): print(__doc__); return
        if x == '--check': check = True
        elif x == '--param': param = True
        elif src is None: src = x
        elif dst is None: dst = x
        else: sys.exit('too many arguments')
        i += 1
    if src is None: sys.exit(__doc__)
    if gv not in (0, 1, 2) or fv not in (0, 1, 2, 3): sys.exit('--goods 0..2, --front 0..3')
    dst = dst or src
    t = open(src, encoding='utf-8').read()
    E = edits(gv, fv, param)
    bad = [(a[:70], t.count(a)) for a, b in E if t.count(a) != 1]
    if bad:
        for a, n in bad: print('anchor x%d: %s' % (n, a))
        sys.exit(1)
    if check:
        print('ok: %d anchors, each exactly once' % len(E)); return
    if gv == 0 and fv == 0 and not param:
        open(dst, 'w', encoding='utf-8').write(t); print('goods 0, front 0: unchanged'); return
    for a, b in E: t = t.replace(a, b, 1)
    open(dst, 'w', encoding='utf-8').write(t)
    print('written %s (goods %d, front %d%s)' % (dst, gv, fv, ', param' if param else ''))

if __name__ == '__main__':
    main(sys.argv[1:])
