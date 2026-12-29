#!/usr/bin/env python3
"""菜の花 (later_list 304): 菜の花 does grow as wide fields, so its field stays; its look and place are made real.
v1: 菜の花畑 - the same field, now plants about chest high on a person, packed close: slender stems, bright lemon-yellow clusters over blue-green leaves,
    with a narrow earth path through the middle; summer: green seed stalks; autumn: tilled bare rows (also the 季 spring field, which is this field)
v2: 河川敷の菜の花 - no field: a strip of 菜の花 along the river bank (else along the water or the island's edge), as on 千葉・横浜 river banks
v3: v1, the path and autumn's tilled rows come down with the plants in the town's reveal, and the path is the same green as the ground round it (only a gap in the plants)
v4: v1, the path and the rows come with the plants, and the path is a soft strip of earth that fades into the green ground at both sides
v5: v3 but the path keeps v1's earth colour (user: 「小道の色とかは現在のままでいい」), and the field's ground is the same lawn as round it (it was a deeper green), so the plot does not show before the plants come (later_list 503)
v6: v3, the field's ground is the lawn too, and a deeper green under the plants comes with them, fading into the lawn at the field's outer edges
--sf (v2 only): the 季 spring flower grows on the bank too (off by default: 季 in spring keeps the v1-style field)
usage: fix_nanohana.py --check | --variant 1|2|3|4|5|6 [--sf] [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
def one(t, a, b):
    if t.count(a) != 1:
        sys.exit('anchor x%d in nanofield.js: %s' % (t.count(a), a[:80]))
    return t.replace(a, b)
def path_js(js, grad, keep=False):
    """v3/v4: the path and the autumn rows are flower instances (FLI), so the reveal brings them down with the plants; v4 grades the path into the ground"""
    js = one(js, "const S=T.season,F=T.lay.all.filter(c=>c.fld),pz=F.reduce((s,c)=>s+WX(c.j)+.5,0)/F.length,P=Math.abs(z0-pz)<.5;\n",
             "const S=T.season,F=T.lay.all.filter(c=>c.fld),pz=F.reduce((s,c)=>s+WX(c.j)+.5,0)/F.length,P=Math.abs(z0-pz)<.5,L=[],cx=x0+(xl+xh)/2;\n")
    js = one(js, "      if(P)box(xh-xl,.006,.07,x0+(xl+xh)/2,ty-.002,pz,'#b89a72',{},0,false);\n",
             ("      if(P)L.push([xh-xl,.14,cx,ty-.002,pz,S==='冬'?'#93a374':'#86b84a','#a8946a']);\n" if grad else
              "      if(P)L.push([xh-xl,.07,cx,ty-.0005,pz,'#b89a72','#b89a72']);\n" if keep else ""))
    js = one(js, "if(!P||Math.abs(z0+v-pz)>.06)box(xh-xl-.02,.008,.05,x0+(xl+xh)/2,ty-.002,z0+v,'#8a6a4a',{},0,false);return}",
             "if(!P||Math.abs(z0+v-pz)>%s)L.push([xh-xl-.02,.05,cx,ty-.002,z0+v,'#8a6a4a','#8a6a4a']);nanoStrips(x0+','+z0,L);return}\n      nanoStrips(x0+','+z0,L);"
             % ('.1' if grad else '.06'))
    return """    /* [nanopath] the field's path and autumn's tilled rows are flower instances (FLI), so the reveal brings them down with the plants and the path is never
       there before the field; each strip is a thin slab whose top fades from edge colour cE at its long sides to cM along its middle */
    function nanoStrips(k,L){if(!L.length)return;const G=L.map(([w,d,cx,cy,cz,cE,cM])=>{const g=new THREE.BoxGeometry(w,.006,d,1,1,cE===cM?1:8).translate(cx,cy,cz),p=g.attributes.position,a=new THREE.Color(cE),b=new THREE.Color(cM),cl=[];
        for(let i=0;i<p.count;i++){const t=1-Math.min(1,Math.abs(p.getZ(i)-cz)/(d/2)),c=a.clone().lerp(b,t*t*(3-2*t));cl.push(c.r,c.g,c.b)}g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));return g});
      FLI.set('nanoStrip|'+k,{parts:[{g:BGU.mergeGeometries(G),m:mat('#ffffff',{vertexColors:true,roughness:.95})}],list:[new THREE.Matrix4()]})}
""" + js
NANOGROUND = """    /* [nanolawn] under the 菜の花 a deeper green (the field's own ground) comes down with the plants (a flower instance, FLI): a sheet just over the lawn whose colour
       fades from the lawn at the field's outer edges (where the next plot is not field) to the deeper green a little way in, so the field has no hard edge */
    function nanoGround(k,x0,ty,z0,xl,xh,zl,zh,cc){if(T.season==='冬')return;const nb=(a,b)=>{const m=C[cc.i+a]?.[cc.j+b];return !!(m&&m.fld)},
        g=new THREE.PlaneGeometry(xh-xl,zh-zl,12,12).rotateX(-Math.PI/2).translate(x0+(xl+xh)/2,ty+.001,z0+(zl+zh)/2),p=g.attributes.position,
        a=new THREE.Color(capTone(cc,capC(cc))),b=new THREE.Color('#86b84a'),cl=[];
      for(let i=0;i<p.count;i++){const u=p.getX(i)-x0,v=p.getZ(i)-z0,d=Math.min(nb(-1,0)?1:u-xl,nb(1,0)?1:xh-u,nb(0,-1)?1:v-zl,nb(0,1)?1:zh-v),t=Math.min(1,Math.max(0,d/.14)),c=a.clone().lerp(b,t*t*(3-2*t));cl.push(c.r,c.g,c.b)}
      g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));FLI.set('nanoGround|'+k,{parts:[{g,m:mat('#ffffff',{vertexColors:true})}],list:[new THREE.Matrix4()]})}
"""
def apply(t, v, sf=False):
    t = G.rep(t, "      if(fk==='momo'){momoField(x0,ty,z0,xl,xh,zl,zh,q,cc,P);return}",
              "      if(fk==='momo'){momoField(x0,ty,z0,xl,xh,zl,zh,q,cc,P);return}\n      if(fk==='nano'){nanoField(x0,ty,z0,xl,xh,zl,zh,q,cc);return}")
    js = open(G.D + '/js/nanofield.js', encoding='utf-8').read()
    if v in (3, 4, 5, 6):
        js = path_js(js, v == 4, v in (5, 6))
    if v in (5, 6):
        t = G.rep(t, "col=c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc)",
                  "col=c.fld&&!nemoB()&&fieldKind()!=='nano'/* [nanolawn] the 菜の花 field's ground is the lawn round it */?(winter?'#93a374':'#86b84a'):capTone(c,cc)")
    if v == 6:
        js = one(js, "      nanoStrips(x0+','+z0,L);", "      nanoStrips(x0+','+z0,L);nanoGround(x0+','+z0,x0,ty,z0,xl,xh,zl,zh,cc);")
        js = NANOGROUND + js
    t = G.rep(t, "    function fieldRows(", js + "    function fieldRows(")
    if v == 2:
        t = G.kind(t, 'nano', 'nanobank.js', dict(at='bank', n=3, lb='河川敷の菜の花', draw=''), sf)
    return t
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2, 3, 4, 5, 6], {'sf': 'v2: the 季 spring flower grows on the bank too'})
