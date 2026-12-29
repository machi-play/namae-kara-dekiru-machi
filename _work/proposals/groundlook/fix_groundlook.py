#!/usr/bin/env python3
"""[groundlook] the town's ground: soft colour across the lawn instead of one flat shade per cell (all seasons, the snow too).

  python3 fix_groundlook.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_groundlook.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  ムラのある芝: soft patches of colour (world-space value noise in the lawn's shader) run across the cells; the per-cell checker tone is cut to a third
  --variant 2  1 + 秋の枯れ芝: the autumn lawn is a darker, olive-brown dormant turf with a scatter of fallen-leaf russet, clearly not the beach's sand
  --variant 3  2 + 踏み跡: worn soil where people walk: desire paths across open lots between two streets, worn ground at the ends of the lawn's flights of steps,
               a worn strip down the open side of a house (the way round to the back); trampled grey snow in winter. No grass tuft grows on a path.
  --variant 4  3 + 木の下: the ground under each tree: thin worn grass round the trunk, in autumn a ring of fallen leaves out past the crown,
               in winter 根開き (the snow melts first in a ring round the trunk, bare earth showing)

Everything is a shader or colour change on meshes that are already there (no new meshes). Nothing draws from the town's random stream, so every town lays out as before.
"""
import argparse, json, os, sys

# ---------------------------------------------------------------- anchors (main)
A_GR = "const GR={'春':'#9fd46f','夏':'#6cbb4e','秋':'#cbb55a','冬':'#eef3f6'};"
A_MAT = "let m=MC.get(k);if(!m){m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},o));MC.set(k,m)}return m};"
A_TONE = "    const capTone=(c,cc)=>{const hv=((c.i*73856093^c.j*19349663)>>>0)%3;return c.t==='grass'||c.fld||c.t==='field'||(LG(c)&&(c.g0||'grass')==='grass')?mix(cc,hv===0?'#fff6d8':'#24361d',hv===1?.035:hv===2?.05:.04):cc};"
A_SLAB = "box(xs[i+1]-xs[i],h,zs[j+1]-zs[j],xc,y,zc,lawnAt(xc,zc),{},0,false)"
A_LIP = "mix(cc,'#3f6b35',.18),{},0,false)"
A_TOP = "if(!c.wet)box(gw,.08-(c.o?.k==='lm'&&LFL[c.o.ref.lm]||0),gd,gx,ty-.08,gz,c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc),{},false);"
A_LAKE = "put(B.flat,lawn,{},false);"
A_WET = "gMat.customProgramCacheKey=()=>'gWet'+(ICE?1:0);"
A_TUFT = "for(let k=0;k<2;k++)cone(.03,.09,4,x0-.35+q()*.7,ty,z0-.35+q()*.7,shade(cc,.18));"
A_LOOP = "    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);"
A_TREE = "x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}"
ANCHORS = [('tree', A_TREE), ('GR', A_GR), ('mat', A_MAT), ('capTone', A_TONE), ('lawnSlab', A_SLAB), ('turf lip', A_LIP), ('cell top', A_TOP), ('lake lawn', A_LAKE),
           ('pond ground', A_WET), ('tufts', A_TUFT), ('cell loop', A_LOOP)]

# 秋's lawn colour per variant (main: '#cbb55a', the beach sand is '#ead39c'): 2-4 dormant zoysia, olive-brown; 5-6 lighter, the lawn just turning (芝が色づき始めた頃)
AUT = {2: '#a09040', 3: '#a09040', 4: '#a09040', 5: '#b2aa55', 6: '#a9ae58'}  # 5 light golden olive, 6 light straw-green
AK = {2: '2', 3: '2', 4: '2', 5: '5', 6: '5'}  # the autumn GLP entry of each variant
WEARV, TREEV = (3, 4), (4,)  # variants with the worn paths, with the ground under the trees
VARIANTS = [0, 1, 2, 3, 4, 5, 6]
WJ, TJ = ('||'.join('v===%d' % v for v in vs) for vs in (WEARV, TREEV))  # the same sets as page-mode JS conditions

# per season: t = the colour shift across a patch (per channel), s = small clumps (brightness), soil = the worn ground, wa = how bare a path gets
# lit, la = the ground under a tree (v4): thin worn grass round the trunk, 秋 a ring of fallen leaves, 冬 根開き (bare earth where the snow melts first round the trunk)
GLP = {'春': ([.16, .09, -.12], .1, '#bb9b74', .8, '#a99470', .45), '夏': ([.16, .1, -.13], .1, '#b39370', .8, '#a08a62', .45),
       '秋': ([.12, .08, -.08], .08, '#9c7c5a', .75, '#d0803f', .75), '冬': ([.1, .08, .04], .03, '#bcc7d1', .8, '#8f7a62', .85),
       '秋2': ([.05, .1, .02], .08, '#8a6a4a', .75, '#d0803f', .75), '秋5': ([.05, .09, .03], .07, '', 0, '', 0)}  # 秋 v2+: the brighter patches keep a little green, the darker go brown
LW = {'2': (.25, .5), '5': (.15, .6)}  # the fallen-leaf wash on each autumn lawn: strength, where the drifts start (higher = sparser)


def glp(page, v):
    keys = ['春', '夏', '秋', '冬'] + (['秋' + x for x in sorted(set(AK.values()))] if page else [])
    def one(k):
        g = '秋' + AK[v] if k == '秋' and not page and v in AK else k
        t, sp, soil, wa, lit, la = GLP[g]
        f = lambda x: ('%g' % x).replace('0.', '.')
        wear = (page or v in WEARV) and soil
        return "'%s':{t:[%s],s:%s%s%s%s}" % (k, ','.join(f(x) for x in t), f(sp), (",lw:[%s]" % ','.join(f(x) for x in LW[g[1:]])) if g[1:] in LW else '',
                                             (",soil:'%s',wa:%s" % (soil, f(wa))) if wear else '', (",lit:'%s',la:%s" % (lit, f(la))) if (page or v in TREEV) and lit else '')
    return '{' + ','.join(one(k) for k in keys) + '}'


def helper(page, v):
    """app scope, after mat(): the ground shader, attached to a material whose options carry gnd:'<variant><season>'"""
    wear = page or v in WEARV
    leaf = page or v in AK
    s = ("\n  /* [groundlook] the lawn's ground (and the snow over it): soft patches of colour across the island, as in the mixed static grass of a model railway's turf (several shades of fibre laid together),\n"
         "     from value noise in the island's own coordinates, so a patch runs on over the seams between cells; a material gets it from its options (gnd: variant and season)"
         + (", the autumn lawn a scatter of fallen-leaf russet" if leaf else "")
         + (", and the worn soil of the footpaths from a map over the island (GLW, set at each build)" if wear else "") + " */\n"
         "  const GLP=" + glp(page, v) + ";\n")
    if wear:
        s += "  const GLW={gW:{value:null},gO:{value:new THREE.Vector3(0,0,1)}" + (",tr:null" if page or v in TREEV else "") + "};\n"
    s += ("  const gnd=(m,k)=>{const v=+k[0],P=GLP[k[1]" + ("+(k[1]==='秋'&&" + json.dumps({str(a): b for a, b in AK.items()}) + "[v]||'')" if page else "") + "],L=c=>{const q=new THREE.Color(c);return 'vec3('+[q.r,q.g,q.b].map(x=>x.toFixed(4)).join(',')+')'},ob=m.onBeforeCompile,ok=m.customProgramCacheKey;\n"
          "    m.onBeforeCompile=(sh,r)=>{ob.call(m,sh,r);" + ("if(" + WJ + "){sh.uniforms.gW=GLW.gW;sh.uniforms.gO=GLW.gO}" if page else "sh.uniforms.gW=GLW.gW;sh.uniforms.gO=GLW.gO;" if wear else "") + "\n"
          "      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vGP;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvGP=transformed;');\n"
          "      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vGP;"
          + ("'+(" + WJ + "?'uniform sampler2D gW;uniform vec3 gO;':'')+'" if page else "uniform sampler2D gW;uniform vec3 gO;" if wear else "") +
          "\\nfloat gnH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}\\nfloat gnV(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(gnH(i),gnH(i+vec2(1,0)),f.x),mix(gnH(i+vec2(0,1)),gnH(i+vec2(1,1)),f.x),f.y);}')\n"
          "        .replace('#include <color_fragment>','#include <color_fragment>\\n{vec2 p=vGP.xz;float a=gnV(p*.55+vec2(3.7,1.3)),b=gnV(p*1.6+vec2(-11.3,4.1)),c=gnV(p*4.8+vec2(5.1,-2.7)),t=clamp((a*.62+b*.38-.5)*3.2,-1.,1.);'\n"
          "          +'vec3 col=diffuseColor.rgb*(1.+t*vec3('+P.t.join(',')+')+(c-.5)*'+P.s+');'\n")
    if leaf:
        s += ("          /* 秋: fallen leaves, a soft russet wash in drifts */\n"
              "          +(P.lw?'col=mix(col,'+L('#a85a30')+','+P.lw[0].toFixed(2)+'*smoothstep('+P.lw[1].toFixed(2)+','+(P.lw[1]+.35).toFixed(2)+',gnV(p*2.6+vec2(9.1,2.3))));':'')\n")
    if page or v in TREEV:
        s += ("          /* under the trees (the map's second channel): worn grass round the trunk, 秋 fallen leaves, 冬 根開き */\n"
              "          +(" + (TJ + "?" if page else "") + "'{float g=texture2D(gW,(p-gO.xy)*gO.z).g;g=smoothstep(.15,.6,g+(b-.5)*.25+(c-.5)*.15);col=mix(col,'+L(P.lit)+','+P.la+'*g);}'" + (":''" if page else "") + ")\n")
    if wear:
        s += ("          /* the footpaths: the map's soft line, its edge broken up by the noise, goes to bare soil (trampled grey snow in winter) */\n"
              "          +(" + (WJ + "?" if page else "") + "'{float w=texture2D(gW,(p-gO.xy)*gO.z).r;w=smoothstep(.22,.55,w+(b-.5)*.24+(c-.5)*.1);col=mix(col,'+L(P.soil)+','+P.wa+'*w);}'" + (":''" if page else "") + ")\n")
    s += ("          +'diffuseColor.rgb=col;}')};\n"
          "    m.customProgramCacheKey=()=>ok.call(m)+'|gnd'+k};")
    return s


def tone(page, v):
    """build scope, beside capTone: the cell's checker tone cut to a third, and the lawn's material options (GK, GO); on the page also the variant switch and the autumn colour"""
    s = ("    /* the lawn's top: each plot a shade lighter or darker than the next ([groundlook] only a third of the step now: the shader's patches do the work, so the cells' seams no longer read as a checkerboard) */\n"
         "    const capTone=(c,cc)=>{const hv=((c.i*73856093^c.j*19349663)>>>0)%3;return c.t==='grass'||c.fld||c.t==='field'||(LG(c)&&(c.g0||'grass')==='grass')?mix(cc,hv===0?'#fff6d8':'#24361d',"
         + ("(GV?.3:1)*" if page else ".3*") + "(hv===1?.035:hv===2?.05:.04)):cc};\n"
         "    /* [groundlook] the material options of the lawn's ground (a plot of grass, a landmark's lawn of grass): its shader's variant and season */\n")
    s += CAPGEO
    if page:
        return ("    /* [groundlook] the comparison page's variant (0: the app as it is) */const GV=window.__GLV|0;GR['秋']=" + json.dumps({str(a): b for a, b in AUT.items()}) + "[GV]||'#cbb55a';\n" + s +
                "    const GK={gnd:GV+T.season},GO=c=>GV&&(c.t==='grass'||LG(c)&&(c.g0||'grass')==='grass')?GK:{};")
    return s + "    const GK={gnd:'" + str(v) + "'+T.season},GO=c=>c.t==='grass'||LG(c)&&(c.g0||'grass')==='grass'?GK:{};"


CAPGEO = ("    /* [groundlook] a plot's top slab: on a side where the next plot's top lies at the same height, the top edge of the slab's side face is let down 2 mm under that top,\n"
          "       so the side face never shows as a thin dark line along the seam between two plots (the faces stay in their planes) */\n"
          "    const seamCap=(c,w,h,d,NT)=>{const g=new THREE.BoxGeometry(w,h,d),P=g.attributes.position;[[0,1,0],[4,-1,0],[16,0,1],[20,0,-1]].forEach(([s,a,b])=>{const n=C[c.i+a]?.[c.j+b];\n"
          "        if(!n||isW(n)||n.wet||n.bsn||MSET.has(n)||n.t==='bridge'||Math.abs(topY(n)-topY(c))>.001||n.o?.k==='lm'&&LFL[n.o.ref.lm]||NT&&(a&&a===NT[0]||b&&b===NT[1]))return;\n"
          "        for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-.002)});return g};\n")


WEAR = r"""    /* [groundlook] 踏み跡 (desire paths, 公園のけもの道): where people cut across open lawn the turf wears down to bare soil. A map over the island (16 texels a cell) that the lawn's shader reads:
       a path across an open lot between two streets where the way round by the streets is much longer (a corner lot's diagonal, a cut-through), or from a street down to the beach or to a flight of steps; at most one a cell,
       worn ground at the top and the foot of each flight of steps on the lawn, and a worn strip down the open side of a house (the way round to its back) */
    const WEARM=(()=>{const K=16,S=N*K,A=new Uint8Array(S*S*4),
        dab=(x,z,r,s,ch=0)=>{for(let v=Math.max(0,Math.floor((z-r+N/2)*K));v<=Math.min(S-1,Math.ceil((z+r+N/2)*K));v++)for(let u=Math.max(0,Math.floor((x-r+N/2)*K));u<=Math.min(S-1,Math.ceil((x+r+N/2)*K));u++){
          const d=Math.hypot((u+.5)/K-N/2-x,(v+.5)/K-N/2-z)/r;if(d<1){const k=(v*S+u)*4+ch;A[k]=Math.max(A[k],Math.round(255*s*(1-d*d)))}}},
        line=(P,r,s)=>{for(let k=0;k+1<P.length;k++){const [x0,z0]=P[k],[x1,z1]=P[k+1],n=Math.max(1,Math.ceil(Math.hypot(x1-x0,z1-z0)*K*2));for(let t=0;t<=n;t++)dab(x0+(x1-x0)*t/n,z0+(z1-z0)*t/n,r,s)}},
        at=(x,z)=>C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],hs=(i,j)=>((i*73856093^j*19349663)>>>0)%1000/1000,
        open=c=>!!c&&!isW(c)&&c.t==='grass'&&!c.o&&!c.fld&&!c.flw&&!c.wet&&!c.pond&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!c.fore&&!c.fst&&!STAIRS.has(c),
        rd=c=>!!c&&c.t==='road'&&!c.rail,lvl=(a,b)=>Math.abs(topY(a)-topY(b))<.01;
      /* the walk along the streets from one street cell to another (cells, any level) */
      const walk=(s,g)=>{const D=new Map([[s,0]]),Q=[s];while(Q.length){const c=Q.shift(),d=D.get(c);if(c===g)return d;if(d>=24)continue;
          [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(n&&(rd(n)||n.t==='bridge')&&!D.has(n)){D.set(n,d+1);Q.push(n)}})}return 99};
      /* the ends: the middle of a lawn cell's edge on a street at its own level, or on the beach (浜への踏み分け道) */
      const E=[];L.all.forEach(c=>{if(!open(c))return;[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if((rd(n)||n?.t==='sand'&&!n.o)&&lvl(n,c))E.push({c,n,a,b,x:WX(c.i)+.5+a*.5,z:WX(c.j)+.5+b*.5})})});
      /* and the top and the foot of each flight of steps on the lawn, a little way out from it */
      LSTAIR.forEach(({c:u,a,b})=>{const f=C[u.i+a]?.[u.j+b],x=WX(u.i)+.5+a*.5,z=WX(u.j)+.5+b*.5;if(open(u))E.push({c:u,n:{t:'stair'},x:x-a*.2,z:z-b*.2});if(open(f))E.push({c:f,n:{t:'stair'},x:x+a*.6,z:z+b*.6})});
      const over=(P,e)=>{const U=new Set();for(let k=0;k+1<P.length;k++){const [x0,z0]=P[k],[x1,z1]=P[k+1],n=Math.ceil(Math.hypot(x1-x0,z1-z0)*20);
          for(let t=0;t<=n;t++){const f=Math.min(.98,Math.max(.02,t/n)),q=at(x0+(x1-x0)*f,z0+(z1-z0)*f);if(!open(q)||q.e!==e)return null;U.add(q)}}return U};
      const cand=[];for(let p=0;p<E.length;p++)for(let r=p+1;r<E.length;r++){const P=E[p],Q=E[r];if(P.n===Q.n)continue;const d=Math.hypot(P.x-Q.x,P.z-Q.z);if(d<1.2||d>4.6)continue;const sP=!rd(P.n),sQ=!rd(Q.n);if(sP&&sQ)continue;
        /* street to street: worth it where the way round is much longer; street to the beach or to a flight of steps: the shortest few */
        const w=sP||sQ?0:walk(P.n,Q.n),sv=sP||sQ?2.4-(d-1.2)*.3:w-d;if(!(sP||sQ)&&(sv<1.4||w<d*1.45))continue;
        /* a gentle bow, as a worn path has: the middle pushed aside by up to a sixth of its length */
        const h=(hs(P.c.i+Q.c.i,P.c.j*3+Q.c.j)-.5)*d/3,mx=(P.x+Q.x)/2-(Q.z-P.z)/d*h,mz=(P.z+Q.z)/2+(Q.x-P.x)/d*h,
          pts=[];for(let k=0;k<=8;k++){const t=k/8,u=1-t;pts.push([u*u*P.x+2*u*t*mx+t*t*Q.x,u*u*P.z+2*u*t*mz+t*t*Q.z])}
        let U=over(pts,P.c.e),use=pts;if(!U){U=over([[P.x,P.z],[Q.x,Q.z]],P.c.e);use=[[P.x,P.z],[Q.x,Q.z]]}if(U)cand.push({sv,U,use})}
      cand.sort((a,b)=>b.sv-a.sv);const taken=new Set();let np=0;
      for(const o of cand){if(np>=Math.max(1,Math.round(N/5)))break;if([...o.U].some(q=>taken.has(q)))continue;o.U.forEach(q=>taken.add(q));line(o.use,.1,1);np++}
      /* the ends of the lawn's flights of steps: the landing at the top and the ground at the foot */
      LSTAIR.forEach(({c:u,a,b})=>{const x=WX(u.i)+.5+a*.5,z=WX(u.j)+.5+b*.5;dab(x-a*.16,z-b*.16,.17,.75);dab(x+a*.5,z+b*.5,.2,.75)});
      /* the open side of a house: a strip from the street front back along its side wall */
      L.all.forEach(c=>{if(c.o?.k!=='b')return;const [a,b]=doorOf(c),x0=WX(c.i)+.5,z0=WX(c.j)+.5;[-1,1].forEach(s=>{const m=C[c.i+b*s]?.[c.j+a*s];if(!open(m)||!lvl(m,c))return;
        line([[x0+b*s*.455+a*.42,z0+a*s*.455+b*.42],[x0+b*s*.455-a*.3,z0+a*s*.455-b*.3]],.05,.62)})});
      const tx=new THREE.DataTexture(A,S,S);tx.magFilter=tx.minFilter=THREE.LinearFilter;tx.needsUpdate=true;if(GLW.gW.value)GLW.gW.value.dispose();GLW.gW.value=tx;GLW.gO.value.set(-N/2,-N/2,1/N);
@@TREE@@      return (x,z)=>{const u=Math.floor((x+N/2)*K),v=Math.floor((z+N/2)*K);return u<0||v<0||u>=S||v>=S?0:A[(v*S+u)*4]/255}})();
"""


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at build time by window.__GLV (0 = the app as it is)."""
    v = variant
    if not page and v == 0:
        return []
    E = []
    if not page and v in AUT:
        E.append((A_GR, A_GR.replace("'秋':'#cbb55a'", "'秋':'" + AUT[v] + "'/* [groundlook] 秋: " + ("dormant zoysia (芝の冬枯れ), olive-brown" if v < 5 else "the lawn just turning (芝が色づき始めた頃), light golden olive") + ", clearly not the beach's sand */")))
    E.append((A_MAT, A_MAT.replace("{m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},o));",
                                   "{const {gnd:gk,...oo}=o;m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);") + helper(page, v)))
    E.append((A_TONE, tone(page, v)))
    E.append((A_SLAB, "box(xs[i+1]-xs[i],h,zs[j+1]-zs[j],xc,y,zc,lawnAt(xc,zc),GO(C[Math.floor(xc+N/2)]?.[Math.floor(zc+N/2)]||{t:'grass'}),0,false)"))
    E.append((A_LIP, "mix(cc,'#3f6b35',.18),GO(c),0,false)"))
    top = ("if(!c.wet){const h=.08-(c.o?.k==='lm'&&LFL[c.o.ref.lm]||0),col=c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc);"
           + ("if(GV)" if page else "") + "put(TR(seamCap(c,gw,h,gd,NT),gx,ty-.08+h/2,gz),col,GO(c));" + ("else box(gw,h,gd,gx,ty-.08,gz,col,{},false)" if page else "") + "}")
    E.append((A_TOP, top))
    E.append((A_LAKE, "put(B.flat,lawn," + ("GV?GK:{}" if page else "GK") + ",false);"))
    E.append((A_WET, A_WET + ("if(GV)" if page else "") + "gnd(gMat,GK.gnd);"))
    if page or v in WEARV:
        tr = ("      /* under each tree as it is set down (the second channel): the trunk's worn ring, 秋 the fallen leaves out past the crown (an evergreen's needles closer in), 冬 根開き round the trunk */\n"
              "      " + ("if(" + TJ.replace('v', 'GV') + ")" if page else "") + "GLW.tr=(t,x,z)=>{const s=Math.max(t.s,.92);dab(x,z,(winter?.2:T.season==='秋'?(t.con?.16:.36):.2)*s,1,1);tx.needsUpdate=true};\n") if page or v in TREEV else ""
        w = WEAR.replace("@@TREE@@", tr)
        if page:
            w = w.replace("    const WEARM=(()=>{", "    GLW.tr=null;const WEARM=!(" + WJ.replace('v', 'GV') + ")?null:(()=>{")
        E.append((A_LOOP, w + A_LOOP))
        E.append((A_TUFT, "for(let k=0;k<2;k++){const tx=x0-.35+q()*.7,tz=z0-.35+q()*.7;/* [groundlook] none on a worn path */if(" + ("!WEARM||" if page else "") + "WEARM(tx,tz)<.3)cone(.03,.09,4,tx,ty,tz,shade(cc,.18))}"))
    if page or v in TREEV:
        E.append((A_TREE, A_TREE + "/* [groundlook] the ground under it */if(GLW.tr)GLW.tr(t,x,z);"))
    return E


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in ANCHORS:
            n = src.count(anc)
            print('%-12s %d' % (name, n))
            bad += n != 1
        for v in VARIANTS[1:]:
            try:
                apply(src, edits(v))
            except SystemExit as e:
                print('variant', v, e); bad += 1
        sys.exit(1 if bad else 0)
    if a.variant is None:
        ap.error('--variant or --check')
    out = apply(src, edits(a.variant))
    dst = a.out or a.src
    if os.path.abspath(dst) == '/home/user/name-town/index.html' and a.out is None:
        print('writing in place:', dst)
    open(dst, 'w', encoding='utf-8').write(out)
    print('ok variant', a.variant, '->', dst)


if __name__ == '__main__':
    main()
