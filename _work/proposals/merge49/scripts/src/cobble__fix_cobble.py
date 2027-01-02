#!/usr/bin/env python3
"""cobble: 石畳の街並み towns (palette 石畳の旧市街, pal 3) get stone-paved streets. Every other town is unchanged.

Now (v0): pal only picks the wall and roof colours; the streets are plain asphalt ('#74777d', winter '#cdd3d8') with white
markings and pale concrete pavements ('#dcdcd8').

  variant 1  すべて石畳: every street cell of the town is paved with large granite blocks (about 40 x 80 cm against the figures:
             courses .045 along the street, stones .09 across) in straight courses across the street, each course half a stone along
             from the last (running bond, as in the stone-paved streets of a castle town such as 名古屋城 Hommachi), light to mid grey
             with a gentle tone per stone, thin darker joints, one darker course laid lengthwise along each kerb, a slight sheen.
             No centre line and no stop lines; a zebra crossing stays where it was but in pale granite slabs (inlaid stone, no paint).
  variant 2  大通りは舗装、路地は石畳: the main street (the row every town is built on) stays asphalt with its markings; the cross
             streets, the back lanes (区画道路) and the stretch of the main street in front of a landmark's plaza are paved the same
             way, with a band of granite kerb stones where the stone street meets the asphalt. The house card says 「石畳の路地に、…」.

  Both: the town's pavements are stone slabs (granite kerb along the carriageway, three courses of slabs behind it). Everything is
  drawn in the shaders of the road top and the pavement (world coordinates and a small per-town map of the street cells): no new
  geometry, so the layout and every random draw stay as they are. The stones are big enough to read from the start view (a course
  is about four to five pixels there); the joints keep at least a pixel's width and fade out before they come closer than about three
  pixels apart, and a stone's own tone fades into the mean as it shrinks, so nothing shimmers. In winter the streets stay the pale
  packed snow they are now, the stones showing faintly through it close up with snow in the joints; the pavements keep the app's snow.

  --variant N  1 (default) or 2
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into /home/user/name-town)

usage: python3 fix_cobble.py --src SRC -o DST [--variant N]   |   python3 fix_cobble.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import argparse
import os
import sys

MAIN_DIR = os.path.realpath('/home/user/name-town')

# ---- the two shaders (global: the material cache is shared between towns, so the per-town map is a uniform) ----
SHADER = r"""  /* [cobble] 石畳の旧市街: the streets' granite blocks and the pavements' slabs, drawn in the shader of the road top (COBR) and of the pavement (COBP)
     from the town's own coordinates and a map of its street cells (COBU.uCM, one texel a cell: r cobbled, g the street's way (i, j or a crossing),
     b the sides where a cobbled street meets asphalt (a band of kerb stones), a any street). The joints fade out before they come
     closer than about three pixels apart and a stone's tone fades into the mean as it shrinks (fwidth), so no pattern shimmers in the far view. Winter (uCW): the packed snow of the streets, the
     stones showing through it faintly close up, snow in the joints */
  const COBU={uCM:{value:null},uCN:{value:1},uCW:{value:0}},
    cobSh=pv=>sh=>{Object.assign(sh.uniforms,COBU);
      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vCbP;varying float vCbN;').replace('#include <begin_vertex>','#include <begin_vertex>\nvCbP=transformed;vCbN=normal.y;');
      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vCbP;varying float vCbN;uniform sampler2D uCM;uniform float uCN,uCW;\nfloat cbH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}\nfloat cbLn(float d,float P,float w){float h=max(.0008,w*.75);return (1.-smoothstep(P*.12,P*.3,w))*(1.-smoothstep(h,h+w,d));}\nfloat cbV(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(cbH(i),cbH(i+vec2(1,0)),f.x),mix(cbH(i+vec2(0,1)),cbH(i+vec2(1,1)),f.x),f.y);}')
        .replace('#include <color_fragment>','#include <color_fragment>\nfloat cbS=0.;{vec2 P=vCbP.xz+uCN*.5,ci=floor(P),f=P-ci-.5;vec4 cm=texture2D(uCM,(ci+.5)/uCN);float w=length(fwidth(vCbP.xz)),mo=cbV(vCbP.xz*2.3)*.5+cbV(vCbP.xz*7.)*.5;vec3 col;'
          +(pv?/* the pavement: a kerb of long granite stones along the carriageway, then three courses of slabs (staggered) */
            'float fd=1.-smoothstep(.0022,.006,w),ax=abs(f.x),az=abs(f.y);bool X=cm.a<.5?ax>az:cm.g>.75?(ax>.37&&az>.37?ax<az:ax>az):abs(cm.g-.5)<.25;float ac=X?ax:az,al=X?vCbP.z:vCbP.x,d;'
            +'if(ac<.389){float q=al/.075;d=min(min(fract(q),1.-fract(q))*.075,abs(ac-.389));col=vec3(.50,.48,.44)*(.92+.16*cbH(vec2(floor(q),3.)));}'
            +'else{float r=(ac-.389)/.037,k=floor(r),q=al/.06+cbH(vec2(k,7.)),m=floor(q);vec2 id=vec2(k,m);d=min(min(fract(r),1.-fract(r))*.037,min(fract(q),1.-fract(q))*.06);col=mix(vec3(.46,.43,.38),vec3(.42,.41,.39),cbH(id))*(.88+.24*cbH(id+5.1));}'
            +'float jt=1.-smoothstep(.0007,.0007+w,d);col=mix(vec3(.44,.42,.38)*(.94+.12*mo),mix(col,vec3(.17,.16,.14),jt),fd);col*=mix(1.,1.-.45*cbLn(d,.037,w),1.-fd);if(vCbN<.5)col=vec3(.47,.45,.41);cbS=(1.-jt)*fd*.5;'
            :/* the carriageway: large granite pavers (about 40 x 80 cm against the figures) in straight courses across the street, each course half a stone along from the last
               (running bond), a light to mid grey with a gentle tone of its own, thin darker joints; along each kerb one darker course laid lengthwise. The joints keep at least a pixel's
               width and fade out before they come closer than about three pixels apart; a stone's own tone fades into the mean once the stones are only a few pixels across */
            'bool J=abs(cm.g-.5)<.25;float s=J?vCbP.z:vCbP.x,u=J?f.x:f.y,k=floor(s/.045),t=(u+.37)/.09+.5*mod(k,2.),eg=step(.33,abs(u)),'
            +'d1=eg>.5?min(min(fract(s/.09),1.-fract(s/.09))*.09,abs(abs(u)-.33)):min(fract(s/.045),1.-fract(s/.045))*.045,d2=eg>.5?1.:min(fract(t),1.-fract(t))*.09;'
            +'vec2 id=eg>.5?vec2(floor(s/.09),sign(u)*7.):vec2(k,floor(t));float jt=max(cbLn(d1,.045,w),cbLn(d2,.09,w)),fs=1.-smoothstep(.009,.02,w),h1=cbH(id),h2=cbH(id+17.3);'
            +'vec3 st=mix(vec3(.40,.37,.33),vec3(.35,.34,.32),mix(.5,h1,fs))*mix(1.,.86+.28*h2,fs)*(.94+.12*mo)*(1.-.22*eg);'
            /* seen from the furthest view, where a stone is a pixel or two: blocks of three courses by two stones (staggered as the stones are) each take a tone of their own and their outlines stay as faint joints, so the street still reads as mottled stone; they fade in as the single stones fade out */
            +'{float fm=1.-fs,K=floor(k/3.),q=(t+mod(K,2.))*.5;st*=mix(1.,.8+.4*cbH(vec2(K,floor(q))+31.7),fm);jt=max(jt,.6*fm*max(cbLn(min(fract(s/.135),1.-fract(s/.135))*.135,.135,w),cbLn(min(fract(q),1.-fract(q))*.18,.18,w)));}'
            +'col=mix(st,vec3(.15,.145,.14),jt*.85);cbS=(1.-jt)*.6;'
            /* where it meets asphalt: a band of kerb stones across the street at that edge of the cell */
            +'float eb=floor(cm.b*255./16.+.5),kb=0.;if(mod(eb,2.)>.5)kb=max(kb,f.x);if(mod(floor(eb/2.),2.)>.5)kb=max(kb,-f.x);if(mod(floor(eb/4.),2.)>.5)kb=max(kb,f.y);if(mod(floor(eb/8.),2.)>.5)kb=max(kb,-f.y);'
            +'if(kb>.474){float q=(abs(f.x)>abs(f.y)?vCbP.z:vCbP.x)/.09;jt=cbLn(min(min(fract(q),1.-fract(q))*.09,kb-.474),.09,w);col=mix(vec3(.50,.48,.45),vec3(.14,.13,.12),jt);cbS=(1.-jt)*.5;}'
            +'if(uCW>.5){col=mix(diffuseColor.rgb,mix(diffuseColor.rgb*1.04,mix(diffuseColor.rgb,col*1.3,.3),1.-jt),fs);cbS=0.;}'
            /* the slab's side faces (at a drop, the island's edge) stay plain, as the asphalt's: the stones are only on top */
            +'if(vCbN<.5){col=diffuseColor.rgb;cbS=0.;}')
          +'diffuseColor.rgb=col;}')
        .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.5,cbS*.6);')},
    COBR={name:'cobR',onBeforeCompile:cobSh(0),customProgramCacheKey:()=>'cobR'},COBP={name:'cobP',onBeforeCompile:cobSh(1),customProgramCacheKey:()=>'cobP'};
"""

OLD_MC = "  const MC=new Map();\n"

OLD_GO = "const GK={gnd:'5'+T.season},GO=c=>c.t==='grass'||LG(c)&&(c.g0||'grass')==='grass'?GK:{};"


def new_go(v):
    if v == 1:
        cob = "cobAt=c=>!!c&&COB&&c.t==='road'"
        why = "every street cell"
    else:
        cob = ("cobAt=c=>!!c&&COB&&c.t==='road'&&(!c.av||c.dir==='i'&&[1,-1].some(b=>{const n=C[c.i]?.[c.j+b];"
               "return !!n&&n.t==='plaza'&&lgRef(n)?.lm!=='station'}))")
        why = "the cross streets and back lanes, and the main street (c.av) where a landmark's plaza fronts it"
    return ("const COB=T.pal.n==='石畳の旧市街',/* [cobble] the cobbled street cells: " + why + " */" + cob + ",pvO=c=>COB&&!winter?COBP:{},"
            "GK={gnd:'5'+T.season},GO=c=>c.t==='grass'||LG(c)&&(c.g0||'grass')==='grass'?GK:cobAt(c)?COBR:{};"
            "/* [cobble] the town's map of street cells for the shaders */if(COB){const D=new Uint8Array(N*N*4);L.all.forEach(c=>{if(c.t!=='road')return;const k=(c.j*N+c.i)*4;"
            "D[k+1]=c.dir==='j'?128:c.dir==='x'?255:0;D[k+3]=255;if(!cobAt(c))return;D[k]=255;let e=0;[[1,0,1],[-1,0,2],[0,1,4],[0,-1,8]].forEach(([a,b,m])=>{const n=C[c.i+a]?.[c.j+b];"
            "if(n&&n.t==='road'&&!cobAt(n))e+=m});D[k+2]=e*16});const tx=new THREE.DataTexture(D,N,N);tx.needsUpdate=true;COBU.uCM.value?.dispose();COBU.uCM.value=tx;COBU.uCN.value=N;COBU.uCW.value=winter?1:0}")


R_COMMON = [
    # the pavements along a street cell (and their dropped kerbs)
    ("seg=(a,b,h,col)=>{if(b-a<.004)return;const m=(a+b)/2;box(al?b-a:.13,h,al?.13:b-a,x0+(al?m:s*.435),ty,z0+(al?s*.435:m),col,{},0,false)};",
     "seg=(a,b,h,col)=>{if(b-a<.004)return;const m=(a+b)/2;box(al?b-a:.13,h,al?.13:b-a,x0+(al?m:s*.435),ty,z0+(al?s*.435:m),col,pvO(c),0,false)};"),
    # no centre line on the stone street
    ("if(!c.rail)box(al?.3:.05,.007,al?.05:.3,x0,ty-.003,z0,'#fbfaf5',{},0,false);",
     "if(!c.rail&&!cobAt(c))box(al?.3:.05,.007,al?.05:.3,x0,ty-.003,z0,'#fbfaf5',{},0,false);"),
    ("/* [xing2] a stop line (一時停止) across the entering lane on each approach to a level crossing */if(!c.rail)(al?",
     "/* [xing2] a stop line (一時停止) across the entering lane on each approach to a level crossing */if(!c.rail&&!cobAt(c))(al?"),
    # a zebra crossing over the stones is inlaid pale granite; no stop line there
    ("box(a?.17:.075,.007,a?.075:.17,x0+a*.64+(a?0:lat),ty-.003,z0+b*.64+(a?lat:0),'#fbfaf5',{},0,false)",
     "box(a?.17:.075,.007,a?.075:.17,x0+a*.64+(a?0:lat),ty-.003,z0+b*.64+(a?lat:0),cobAt(n)?'#d2cbbd':'#fbfaf5',{},0,false)"),
    ("cars stop with their front at it */box(a?.026:.34",
     "cars stop with their front at it */if(!cobAt(n))box(a?.026:.34"),
    # a crossroads' footways and corner slabs
    ("box(a?.13:FW,.035,a?FW:.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',{},0,false)",
     "box(a?.13:FW,.035,a?FW:.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',pvO(c),0,false)"),
    ("box(.13,.035,.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',{},0,false)",
     "box(.13,.035,.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',pvO(c),0,false)"),
]

R_V2 = [
    # the main street's cells (the row every town is laid along) are marked, so the patch can leave them asphalt
    ("for(let i=0;i<N;i++)road(C[i][r0],'i');",
     "for(let i=0;i<N;i++){road(C[i][r0],'i');C[i][r0].av=1/* [cobble] the main street */}"),
    ("['pal_3','石畳の道に、古い家々がならんでいます。']",
     "['pal_3','石畳の路地に、古い家々がならんでいます。']"),
]


def reps(v):
    R = [(OLD_MC, OLD_MC + SHADER), (OLD_GO, new_go(v))] + R_COMMON
    if v == 2:
        R += R_V2
    return R


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    ap.add_argument('--variant', type=int, default=1, choices=(1, 2))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf8').read()
    bad = []
    for v in ((1, 2) if a.check else (a.variant,)):
        for o, _ in reps(v):
            n = s.count(o)
            if n != 1:
                bad.append('variant %d: %dx %s' % (v, n, o[:80]))
    if bad:
        print('\n'.join(bad))
        sys.exit(1)
    if a.check:
        print('ok: every anchor found exactly once (variants 1, 2)')
        return
    if not a.out:
        sys.exit('-o DST is required')
    dst = os.path.realpath(a.out)
    if dst == MAIN_DIR or dst.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under ' + MAIN_DIR)
    for o, n in reps(a.variant):
        s = s.replace(o, n)
    open(dst, 'w', encoding='utf8').write(s)
    print('wrote', dst, 'variant', a.variant)


if __name__ == '__main__':
    main()
