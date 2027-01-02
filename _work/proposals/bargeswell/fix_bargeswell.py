#!/usr/bin/env python3
"""fix_bargeswell: the open sea's swell no longer rises through the fireworks barge (台船) and the spectator boats.

Cause: the sea top is a transparent sheet (depthWrite off) whose vertex shader lifts it by the Gerstner swell (up to
~.065 above WY, plus the shore-ward run-up wave .024), while the barge's deck sits only .041 above WY and the barge and the
yakatabune only bob a few mm on the spot. At a crest the sheet stands above the deck, so the swell's surface (its pale crest
tint and ripples) is drawn over the deck. Riding the swell does not help: across a .66 hull the waves bend by up to ~.09.

Fix: each fireworks boat registers its plan footprint (the same rectangle the site search keeps clear); the sea's vertex
shader stills the swell and the run-up wave inside it and eases them back in within .3 of the hull, so the water at the hull
lies level and the deck stays dry. The rest of the sea is unchanged (no boats: no footprints; winter: no boats).

usage: fix_bargeswell.py [--check] [--src index.html] [-o out.html]
"""
import argparse, hashlib, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()

R = [
    # a shared list of the floating hulls' footprints (filled by the fireworks boats, read by the sea's shader)
    ("    yield;{const SEA=night?",
     "    /* still water under moored hulls: up to 6 plan footprints (centre x, z, cos and sin of the heading; x0, x1, half-width, on), filled by the fireworks barge and the spectator boats */\n"
     "    const SEAFP={n:0,p:[...Array(6)].map(()=>new THREE.Vector4()),e:[...Array(6)].map(()=>new THREE.Vector4())};\n"
     "    yield;{const SEA=night?"),
    ("uCrest:{value:new THREE.Color(col[1])}});if(WHU)Object.assign(sd.uniforms,WHU.sea)",
     "uCrest:{value:new THREE.Color(col[1])},uFP:{value:SEAFP.p},uFE:{value:SEAFP.e}});if(WHU)Object.assign(sd.uniforms,WHU.sea)"),
    ("sd.vertexShader=`uniform float uT,uH,uHN;uniform sampler2D uSDF;",
     "sd.vertexShader=`uniform float uT,uH,uHN;uniform sampler2D uSDF;uniform vec4 uFP[6],uFE[6];\n"
     "/* 0 inside a moored hull's footprint, back to 1 by .3 out from it */\n"
     "float flt(vec2 p){float m=1.;for(int i=0;i<6;i++){if(uFE[i].w>0.){vec2 q=p-uFP[i].xy;float u=q.x*uFP[i].z-q.y*uFP[i].w,v=q.x*uFP[i].w+q.y*uFP[i].z;"
     "m=min(m,smoothstep(.04,.3,length(max(vec2(max(uFE[i].x-u,u-uFE[i].y),abs(v)-uFE[i].z),0.))));}}return m;}\n"),
    (",am=rim*sl*${T.cv.has('calm')?'.18':'1.'};",
     ",fq=flt(position.xz),am=rim*sl*fq*${T.cv.has('calm')?'.18':'1.'};"),
    ("*(1.-smoothstep(1.4,3.2,shore))*rim;dsp.y+=sa*",
     "*(1.-smoothstep(1.4,3.2,shore))*rim*fq;dsp.y+=sa*"),
    # the boats register their footprints
    ("FWbob=(grp,base,amp,ph)=>anim.push(t=>{grp.position.y=base+Math.sin(t*.0013+ph)*amp}),",
     "FWbob=(grp,base,amp,ph)=>anim.push(t=>{grp.position.y=base+Math.sin(t*.0013+ph)*amp}),\n"
     "        /* the sea lies still under a moored hull (its footprint, in the boat's frame), so no swell crest rises through the deck */\n"
     "        FWcalm=(x,z,r,fp)=>{if(SEAFP.n>=6)return;const k=SEAFP.n++;SEAFP.p[k].set(x,z,Math.cos(r),Math.sin(r));SEAFP.e[k].set(fp.x0,fp.x1,fp.hw,1)},"),
    ("grp.position.set(P0.x,WY,P0.z);grp.rotation.y=P0.r;",
     "grp.position.set(P0.x,WY,P0.z);grp.rotation.y=P0.r;FWcalm(P0.x,P0.z,P0.r,FWbar);"),
    ("FWocc.push({x:grp.position.x,z:grp.position.z,r:grp.rotation.y,fp});",
     "FWocc.push({x:grp.position.x,z:grp.position.z,r:grp.rotation.y,fp});FWcalm(grp.position.x,grp.position.z,grp.rotation.y,fp);"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    h = pathlib.Path(a.src).read_text()
    bad = 0
    for old, new in R:
        n = h.count(old)
        if n != 1:
            print(f'anchor x{n}: {old[:80]!r}'); bad += 1
    if bad:
        sys.exit(1)
    print('md5 src', hashlib.md5(h.encode()).hexdigest(), f'{len(R)} anchors OK')
    if a.check:
        return
    for old, new in R:
        h = h.replace(old, new, 1)
    if not a.out:
        sys.exit('give -o OUT (this script never writes main)')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or out.parent == MAIN.parent:
        sys.exit('refusing to write into /home/user/name-town/')
    out.write_text(h)
    print('wrote', out)


if __name__ == '__main__':
    main()
