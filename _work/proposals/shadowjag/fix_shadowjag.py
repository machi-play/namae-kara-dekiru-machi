#!/usr/bin/env python3
"""[shadowjag] shadow edges seen close up no longer break into steps (影のぎざぎざ: ベランダの下の壁).

Cause (measured, work/cap.js): the sun's shadow map (2048 x 2048, PCF soft: a box 3 texels wide) always covers the whole island,
whatever the zoom: 2 x 0.9 N across (N = 13: 23.4 m, 1.14 cm a texel; N = 16: 1.41 cm). Zoomed in on a building a texel is
7-8 px on the screen, more where the sun grazes a wall, so the edge of a balcony slab's shadow on the wall below shows as a row of
steps with light and dark stripes between them. sun.shadow.radius (2.5) does nothing with PCF soft.
A single map fitted to the view does not help: a close view that shows the sky (as the user's does) still sees the far side of
the island, so the map would have to cover all of it again.

Fix: a second shadow map for the part near the eye (two cascades). An unlit sun (sunN, intensity 0, same direction) casts a 2048
map over a square round the target, as wide as the eye is far from it (in steps of 1.41, wider at once, narrower only when well
clear; its middle moves a whole texel at a time, so nothing crawls while the view turns or slides). The sun's own shadow takes
that map inside the square (blended into the whole-island map over its outer 5%) and the whole-island map outside it, which is
unchanged. From afar (the square as wide as the island) the near map lies off the island: the picture is as before.
bias and normalBias keep their size in texels. Zoomed in, one more shadow pass is drawn (its square holds only what is near).
  --variant 1  くっきりなめらか: the map's own soft edge (a box 3 texels wide), on the finer texels
  --variant 2  少しやわらか: the near map is averaged over a box 5 texels wide (36 reads instead of 16)

usage: fix_shadowjag.py [--variant 1|2] [--check] [--src IN] [-o OUT]
"""
import argparse, os

MAIN = '/home/user/name-town/index.html'
VARIANTS = (1, 2)

A_TYPE = "renderer.shadowMap.type=THREE.PCFSoftShadowMap;"
A_SUN = "sun.shadow.radius=2.5;scene.add(sun,sun.target);"
A_NIGHT = "sun.castShadow=!night;"
A_SK = "sc.left=sc.bottom=-sk;sc.right=sc.top=sk;sc.near=.5;sc.far=N*6;sc.updateProjectionMatrix();"
A_DRAWFN = "  function draw(t){\n"
A_NEAR = "camera.far=d*4+N*3;camera.updateProjectionMatrix()}"

# the sun's shadow (directional shadow 0) from the near map (directional shadow 1) inside its square, blended into the whole-island map over the square's outer 5%
SUNSH = ("\\n#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 1\\nfloat getSunShadow(){DirectionalLightShadow a=directionalLightShadows[0],b=directionalLightShadows[1];"
         "vec3 q=vDirectionalShadowCoord[1].xyz/vDirectionalShadowCoord[1].w;float e=q.z>1.?-1.:min(min(q.x,q.y),min(1.-q.x,1.-q.y))/.05;"
         "if(e>=1.)return getShadow(directionalShadowMap[1],b.shadowMapSize,b.shadowBias,b.shadowRadius,vDirectionalShadowCoord[1]);"
         "float c=getShadow(directionalShadowMap[0],a.shadowMapSize,a.shadowBias,a.shadowRadius,vDirectionalShadowCoord[0]);"
         "return e<=0.?c:mix(c,getShadow(directionalShadowMap[1],b.shadowMapSize,b.shadowBias,b.shadowRadius,vDirectionalShadowCoord[1]),e);}\\n#endif\\n")
# variant 2: a map whose radius is 5 is averaged over a box 5 texels wide (reads at -2 .. 3 texels, the end ones weighted by the fraction; three.js's own PCF soft is the same with 3)
WIDE = ("if(shadowRadius==5.){vec2 ts=vec2(1.)/shadowMapSize,f=fract(shadowCoord.xy*shadowMapSize+.5),u0=shadowCoord.xy-f*ts;float s=0.;"
        "for(int i=-2;i<=3;i++){float wx=i==-2?1.-f.x:i==3?f.x:1.;for(int j=-2;j<=3;j++){float wy=j==-2?1.-f.y:j==3?f.y:1.;"
        "s+=wx*wy*texture2DCompare(shadowMap,u0+vec2(float(i),float(j))*ts,shadowCoord.z);}}shadow=s/25.;}else{")


def edits(v):
    wide = (";const a='#elif defined( SHADOWMAP_TYPE_PCF_SOFT )',i=P.indexOf(a)+a.length,j=P.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )',i);if(i<a.length||j<i)return false;"
            "P=P.slice(0,i)+'\\n" + WIDE + "'+P.slice(i,j)+'}\\n'+P.slice(j)") if v == 2 else ''
    return [
        (A_TYPE, A_TYPE + "\n  /* [shadowjag] the sun's shadow is taken from two maps: near the eye from the near sun's (sunN, unlit) finer map, elsewhere from the whole-island map;"
                 " the near sun itself adds no light and no second shadow. shOK: the shaders took the change (else sunN casts nothing) */\n"
                 "  const shOK=(()=>{const C=THREE.ShaderChunk,L0=C.lights_fragment_begin,M0=C.shadowmask_pars_fragment,"
                 "l='directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;',"
                 "m='shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;',"
                 "o='\\n#if NUM_DIR_LIGHT_SHADOWS > 1 && UNROLLED_LOOP_INDEX == 0\\n',n='\\n#elif NUM_DIR_LIGHT_SHADOWS > 1 && UNROLLED_LOOP_INDEX == 1\\n',x='\\n#else\\n',z='\\n#endif\\n';\n"
                 "    if(L0.split(l).length!==2||M0.split(m).length!==2)return false;let P=C.shadowmap_pars_fragment" + wide + ";\n"
                 "    C.lights_fragment_begin=L0.replace(l,o+'directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow() : 1.0;'+n+'directLight.color = vec3( 0.0 );'+x+l+z);\n"
                 "    C.shadowmask_pars_fragment=M0.replace(m,o+'shadow *= receiveShadow ? getSunShadow() : 1.0;'+n+x+m+z);C.shadowmap_pars_fragment=P+'" + SUNSH + "';return true})();"),
        (A_SUN, A_SUN + "/* [shadowjag] the near sun: unlit, its map (2048) over the part near the eye, fitted by shFit */const sunN=new THREE.DirectionalLight(0xffffff,0);sunN.shadow.mapSize.set(2048,2048);"
                + ("sunN.shadow.radius=5;" if v == 2 else "") + "scene.add(sunN,sunN.target);"),
        (A_NIGHT, A_NIGHT + "sunN.castShadow=shOK&&!night;"),
        (A_SK, A_SK + "sunN.shadow.camera.near=.5;sunN.shadow.camera.far=N*6;sun.userData.sk=sk;sun.userData.k=0;/* [shadowjag] the whole island's half-width; shFit fits the near map within it */"),
        (A_DRAWFN, "  /* [shadowjag] the near map: a square round the target as wide as the eye is far from it, in steps of 1.41 down from the whole island (k steps, at most 16 times narrower;\n"
                   "     narrower only when well clear, wider at once), its middle a whole texel at a time, so it holds still while the view turns or slides. k 0 (seen from afar): the square lies\n"
                   "     far off the island and the whole-island map is used everywhere, as before. bias and normalBias keep their size in texels. Not at night (no sun shadow) */\n"
                   "  const shM=new THREE.Matrix4(),shA=new THREE.Vector3(),shB=new THREE.Vector3();\n"
                   "  const shFit=()=>{const S=sun.userData.sk,nc=sunN.shadow.camera;if(!S||!sunN.castShadow)return;sunN.position.copy(sun.position);sunN.target.position.copy(sun.target.position);\n"
                   "    const kf=2*Math.log2(S/camera.position.distanceTo(controls.target));let k=sun.userData.k;if(!(kf>=k))k=Math.max(0,Math.floor(kf));else if(kf>=k+1.3)k=Math.min(8,Math.floor(kf));sun.userData.k=k;\n"
                   "    let s=S,cx=4*S,cy=4*S;if(k){s=S*Math.pow(2,-k/2);const tx=2*s/sunN.shadow.mapSize.x;shM.lookAt(sun.position,sun.target.position,nc.up);const D=shA.copy(controls.target).sub(sun.position);\n"
                   "      cx=Math.round(D.dot(shB.setFromMatrixColumn(shM,0))/tx)*tx;cy=Math.round(D.dot(shB.setFromMatrixColumn(shM,1))/tx)*tx}\n"
                   "    if(nc.left!==cx-s||nc.right!==cx+s||nc.bottom!==cy-s||nc.top!==cy+s){nc.left=cx-s;nc.right=cx+s;nc.bottom=cy-s;nc.top=cy+s;nc.updateProjectionMatrix()}\n"
                   "    sunN.shadow.bias=sun.shadow.bias*s/S;sunN.shadow.normalBias=sun.shadow.normalBias*s/S};\n"
                   + A_DRAWFN),
        (A_NEAR, A_NEAR + "shFit();"),
    ]


def apply(t, v):
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (must be 1): %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    for v in VARIANTS:
        apply(t, v)
    if a.check:
        print('check ok: %d edits apply exactly once to %s (variants %s)' % (len(edits(1)), a.src, ', '.join(map(str, VARIANTS))))
        return
    out = a.out or (os.path.splitext(a.src)[0] + '_shadowjag_v%d.html' % a.variant)
    o = os.path.realpath(out)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
