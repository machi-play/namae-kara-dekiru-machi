#!/usr/bin/env python3
"""[lightbeam] the lighthouse's beams with no lines in them.

Review: 「回った最後に止まる時だけ線が見える。どんだけ細かくしても変わらなそう」
The beam was twelve 24-sided cones one inside the other. At rest it points at the viewer, so every side's edge lies fanned out on the screen, and more sides are only more edges.
Now it is one shape whose brightness is worked out at each pixel: how near the line of sight comes to the beam's axis (0 on it, 1 at the edge), with the same brightness
in the middle, toward the edge and along the length as the twelve cones added up to.
  python3 fix_beam.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("""          const ac=document.createElement('canvas');ac.width=4;ac.height=256;const ag=ac.getContext('2d'),gr=ag.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#ffffff');gr.addColorStop(.25,'#9a9a9a');gr.addColorStop(.7,'#262626');gr.addColorStop(1,'#000000');ag.fillStyle=gr;ag.fillRect(0,0,4,256);const am=new THREE.CanvasTexture(ac);
""", """          /* [lightbeam] a beam is one shape, its brightness worked out at each pixel, so no edge of a side shows in it however it points: along the line of sight, the place where it comes nearest the beam's axis
             (q: 0 on the axis, 1 at the edge), brighter toward the middle, clear at the edge, fading out along the length. Its faces toward the eye are drawn, from inside it those at the back */
          const bm=()=>{const u={uO:{value:0},uC:{value:new THREE.Color('#ffd95e')/* a warm yellow streak */},uE:{value:new THREE.Vector3()},uI:{value:0}},s=new THREE.ShaderMaterial({uniforms:u,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,
              vertexShader:'varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
              fragmentShader:'varying vec3 vP;uniform vec3 uE,uC;uniform float uO,uI;const vec2 K=vec2(1.0/.036,1.0/.06);float Q(vec3 p){return length(p.yz*K)/max(p.x,1e-4);}\\n'+
                'void main(){if(gl_FrontFacing==(uI>.5))discard;vec3 d=normalize(vP-uE),o=uE;vec2 O=o.yz*K,D=d.yz*K;float a=dot(D,D),b=dot(O,D),c=dot(O,O),den=a*o.x-b*d.x;\\n'+
                /* the part of the line of sight in front of the eye and within the beam's length */
                'float t0=0.0,t1=1e3;if(abs(d.x)>1e-5){float m=(.01-o.x)/d.x,n=(7.0-o.x)/d.x;t0=max(t0,min(m,n));t1=min(t1,max(m,n));}if(t1<=t0)discard;\\n'+
                'float t=abs(den)>1e-9?(c*d.x-b*o.x)/den:t0;if(t<t0||t>t1)t=Q(o+d*t0)<Q(o+d*t1)?t0:t1;vec3 p=o+d*t;float q=Q(p),s=p.x/7.0;if(q>=1.0)discard;\\n'+
                'float l=s<.25?mix(1.0,.604,s/.25):s<.7?mix(.604,.149,(s-.25)/.45):mix(.149,0.0,min(1.0,(s-.7)/.3));\\n'+
                'gl_FragColor=vec4(uC*uO*l*(6.0+18.0*(1.0-q))*(1.0-smoothstep(.95,1.0,q)),1.0);\\n#include <tonemapping_fragment>\\n#include <colorspace_fragment>\\n}'});return s};
""")
r("""const m=new THREE.Mesh(new THREE.ConeGeometry(.42,7,24,1,true),new THREE.MeshBasicMaterial({color:'#ffd95e'/* [lightbeam] a warm yellow streak */,alphaMap:am,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));""",
  """const m=new THREE.Mesh(new THREE.ConeGeometry(.42*1.03,7,32),bm());""")
r("m.geometry.rotateZ(Math.PI/2);m.geometry.rotateZ(.012);m.rotation.y=a0;", "m.geometry.rotateZ(Math.PI/2);m.rotation.set(0,a0,.012);")
r("""/* [lightbeam] brighter toward its middle, with no line inside it: copies of it nested inside, each a little narrower and faint, of the beam's own material (two more at full size keep its outer edge clear) */[1,1,.9,.8,.7,.6,.5,.4,.3,.2,.1].forEach(k=>m.add(new THREE.Mesh(m.geometry.clone().scale(1,k,k),m.material)));""",
  """m.onBeforeRender=(_,s,cam)=>{const u=m.material.uniforms,e=m.worldToLocal(u.uE.value.setFromMatrixPosition(cam.matrixWorld));u.uO.value=m.material.opacity;u.uI.value=+(e.x>0&&e.x<7&&Math.hypot(e.y/.036,e.z/.06)<e.x*1.0275)};""")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
