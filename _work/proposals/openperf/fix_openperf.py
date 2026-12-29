#!/usr/bin/env python3
"""[openperf] a smoother start for the opening (「なまえがふってくる」) on phones: the same frames, drawn on time.

  python3 fix_openperf.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_openperf.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  分けて建てる: the demo town under the opening is built a slice at a time (the app's own slices, as R3.make does) while the opening
               moves, and the rest at once as soon as it stands still or is gone; it is not drawn while the opening moves above it, drawn once
               when the opening stands still (last scene), and then not again until the opening is gone
  --variant 2  1 + シェーダーも小分け: before that first draw its shaders are compiled a few at a time (in the background where the browser can:
               KHR_parallel_shader_compile, as three.js compileAsync), so the first draw no longer compiles them all in one go
  --variant 3  2 + 先読み: three.js and the add-ons it imports are fetched (modulepreload) while the page is still being read,
               instead of one after another once the 1 MB script has run
  --variant 4  3 + 3D準備も小分け: the 3D set-up (WebGL context, then the small models) gives the opening a frame between its steps

Nothing the opening draws changes (no CSS, no timing, no canvas code is touched); only when the 3D work runs.
Every replacement is exact-once.
"""
import argparse, sys

# the app's slicer: about 12 ms a slice
A_SLICE = "    slices=(g,on,done)=>{const step=()=>{if(!on())return;const t=performance.now();let r;do r=g.next();while(!r.done&&performance.now()-t<12);if(r.done)done(r.value);else setTimeout(step)};step()};"
N_SLICE = "    slices=(g,on,done,ms=()=>12)=>{const step=()=>{if(!on())return;const t=performance.now(),b=ms();let r;do r=g.next();while(!r.done&&performance.now()-t<b);if(r.done)done(r.value);else setTimeout(step)};step()};"

# the demo town (opening's demo picture) is built in one go
A_BUILD = "  R3.build=T=>{R3.busy=null;runAll(R3.buildGen(T))};"
N_BUILD1 = """  /* [openperf] the demo town under the opening is built a slice at a time while the opening moves (the rest at once when it stands still or is gone),
     so the opening keeps its frames; R3.busy keeps it from being drawn half made */
  const opMoves=()=>{const o=$('op');return !!o&&o.isConnected&&!o.classList.contains('end')};
  R3.build=T=>{const g=R3.buildGen(T),own=()=>R3.busy===g;R3.busy=g;slices(g,own,()=>{R3.busy=null},()=>opMoves()?12:1e9)};"""
N_BUILD2 = """  /* [openperf] the demo town under the opening is built a slice at a time while the opening moves (the rest at once when it stands still or is gone),
     then its shaders are compiled a few at a time (in the background where the browser can), so the opening keeps its frames; R3.busy keeps it from being drawn half made */
  const opMoves=()=>{const o=$('op');return !!o&&o.isConnected&&!o.classList.contains('end')},
    warmGen=function*(){const par=renderer.extensions.has('KHR_parallel_shader_compile'),seen=new Set(),objs=[],known=new Set(renderer.info.programs);
      scene.traverse(o=>{const ms=[].concat(o.material||[]);if(!ms.length||ms.every(m=>seen.has(m)))return;ms.forEach(m=>seen.add(m));objs.push(o)});
      for(let i=0;i<objs.length;i+=4){const part=objs.slice(i,i+4);renderer.compile({traverse:f=>part.forEach(f),traverseVisible:()=>{}},camera,scene);yield;
        for(const p of renderer.info.programs)if(!known.has(p)){known.add(p);if(par)while(!p.isReady())yield;p.getUniforms();yield}}};
  R3.build=T=>{const g=R3.buildGen(T),own=()=>R3.busy===g,ms=()=>opMoves()?12:1e9;R3.busy=g;slices(g,own,()=>slices(warmGen(),own,()=>{R3.busy=null},ms),ms)};"""

# draw(): every frame (and at once on a resize) the 3D town is drawn, then the demo picture's still stand-in is hidden, also while the opening covers it
A_DRAW = ("    (bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI();\n"
          "    /* the demo picture's still image (another island) is only a stand-in until the live town has been drawn */{const im=host.parentNode.querySelector(':scope>img');if(im&&!im.hidden)im.style.visibility='hidden'}}")
N_DRAW = ("    /* [openperf] while the opening covers the page the town is not drawn as long as the opening moves; it is drawn once when the opening stands still\n"
          "       (its uploads and shadows done behind the last scene), and from then on only once the opening is gone; everything else in the frame still runs.\n"
          "       The demo picture's still image (another island) is only a stand-in until the live town has been drawn */\n"
          "    if(!$('opw')?.isConnected||!world.userData.seen&&!opMoves()){world.userData.seen=1;(bloom.enabled?composer.render():renderer.render(scene,camera));\n"
          "      const im=host.parentNode.querySelector(':scope>img');if(im&&!im.hidden)im.style.visibility='hidden'}camera.position.copy(keep);syncUI()}")

# the import map; three.js is only asked for after the whole inline script has run, and each add-on only after the one before it
A_MAP = '<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}</script>\n'
_J = 'https://cdn.jsdelivr.net/npm/three@0.160.0/'
_PRE = ['build/three.module.js', 'examples/jsm/controls/OrbitControls.js', 'examples/jsm/utils/BufferGeometryUtils.js',
        'examples/jsm/postprocessing/EffectComposer.js', 'examples/jsm/postprocessing/RenderPass.js', 'examples/jsm/postprocessing/UnrealBloomPass.js',
        'examples/jsm/postprocessing/OutputPass.js', 'examples/jsm/postprocessing/ShaderPass.js', 'examples/jsm/postprocessing/MaskPass.js',
        'examples/jsm/postprocessing/Pass.js', 'examples/jsm/shaders/CopyShader.js', 'examples/jsm/shaders/LuminosityHighPassShader.js',
        'examples/jsm/shaders/OutputShader.js']
N_MAP = A_MAP + '<!-- [openperf] fetched while the page is read, not one by one after the script has run -->' + ''.join(
    f'<link rel="modulepreload" href="{_J}{p}">' for p in _PRE) + '\n'

# the 3D set-up: context and renderer, then the small models, in one go
A_INIT1 = "  host.appendChild(cvs);$('load').hidden=true;\n"
N_INIT1 = "  host.appendChild(cvs);$('load').hidden=true;\n  /* [openperf] a frame for the opening between the 3D set-up's steps */const breath=()=>new Promise(r=>setTimeout(r));await breath();\n"
A_INIT2 = "  /* small models drawn in the style of the free CC0 kits"
N_INIT2 = "  await breath();\n  /* small models drawn in the style of the free CC0 kits"

VARIANTS = [0, 1, 2, 3, 4]


def edits(variant):
    out = []
    if variant >= 1:
        out += [(A_SLICE, N_SLICE), (A_BUILD, N_BUILD2 if variant >= 2 else N_BUILD1), (A_DRAW, N_DRAW)]
    if variant >= 3:
        out += [(A_MAP, N_MAP)]
    if variant >= 4:
        out += [(A_INIT1, N_INIT1), (A_INIT2, N_INIT2)]
    return out


ALL = [A_SLICE, A_BUILD, A_DRAW, A_MAP, A_INIT1, A_INIT2]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (want 1): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [(x[:70], src.count(x)) for x in ALL if src.count(x) != 1]
        for v in VARIANTS:
            apply(src, edits(v))
        print('check: all anchors exactly once' if not bad else f'check FAILED: {bad}')
        sys.exit(1 if bad else 0)
    if a.variant is None:
        ap.error('--variant N or --check')
    out = apply(src, edits(a.variant))
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print(f'variant {a.variant}: {len(edits(a.variant))} edits -> {a.out or a.src}')


if __name__ == '__main__':
    main()
