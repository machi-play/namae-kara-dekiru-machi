#!/usr/bin/env python3
"""[stagemic] The open-air stage's microphone was a plain grey ball (radius .012, a third of the singer's head)
on a bent dark rod with a dark disc under it: it stood .043 in front of the singer's face at the height of the
middle of the head, and read as a lamp or a ball on a stick.
Now it is a hand microphone in a clip on a stand, built inside the band's block ([stageinst]) so its parts join
the band's merged meshes (one mesh per finish):
  head   a round wire-mesh ball, radius .0085, a little flattened, silver with a fine cross-hatch (a 32 px drawn
         texture, so from the crowd it is an even light silver), a bit shiny; a chrome ring round its middle
  body   a matte near-black handle .030 long tapering .0052 -> .0034, a wider collar under the head, a chrome
         plug end; tilted up at the singer's mouth (head at height .336, 5 mm clear of the singer's head)
  clip   a dark sleeve round the handle on a short neck
  stand  --variant 1: a straight silver pole in two tubes with a dark clutch, on a round weighted base (r .03)
         --variant 2: a tripod (as the drum stands) with a boom arm rising to the clip, a counterweight behind
  cable  a thin dark lead from the plug end down the pole and across the deck to the amp at the back left
Everything stands on the deck (top .18); nothing touches the singer (feet end at z -.608, the base at -.583),
the drum kit (nearest stand foot x -.176) or the amps. No light added, no random draw added, removed or moved.
Usage: fix_stagemic.py --src IN (--check | -o OUT) [--variant 1|2]"""
import argparse, os, sys
# 1. a finish for the microphone's dark parts: matte, smooth
A1 = "wood:['#c99a5b',{}]},"
B1 = "wood:['#c99a5b',{}],mic:['#25272d',{roughness:.7,flatShading:false}]/* [stagemic] the microphone's handle, clip and lead: matte near-black */},"
# 2. the microphone, built before the finishes are merged
A2 = "\n          KM.forEach((gs,k)=>add(BGU.mergeGeometries(gs),FIN[k][0],0,0,0,FIN[k][1],FIN[k][2]!==false));"
HEAD = """
          /* [stagemic] the singer's microphone: a hand microphone in a clip, its head at the singer's mouth (the singer's head is at height .35, its front at z -.588).
             Built along its own axis (the clip at the origin, the head up) and tilted back toward the singer: a wire-mesh ball (silver, cross-hatched, a bit shiny) with a chrome ring,
             a collar, a tapering matte handle, a chrome plug end, a sleeve for the clip */
          const MX=-.3,MM=mk(MX,.3233,-.5604,-.9),mq=(k,geo)=>put(k,geo.applyMatrix4(MM)),
            mesh=(()=>{const c=document.createElement('canvas');c.width=c.height=32;const x=c.getContext('2d');x.fillStyle='#dfe3e8';x.fillRect(0,0,32,32);x.strokeStyle='#767c85';x.lineWidth=1.5;
              for(let i=-32;i<64;i+=8){x.beginPath();x.moveTo(i,0);x.lineTo(i+32,32);x.moveTo(i+32,0);x.lineTo(i,32);x.stroke()}
              const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(5,3);t.anisotropy=4;return new THREE.MeshStandardMaterial({map:t,roughness:.3,metalness:.45})})();
          add(new THREE.SphereGeometry(.0085,14,10).scale(1,.92,1).translate(0,.0205,0).applyMatrix4(MM),mesh,0,0,0);mq('chrome',new THREE.TorusGeometry(.0084,.0009,4,14).rotateX(Math.PI/2).translate(0,.0205,0));
          mq('mic',new THREE.CylinderGeometry(.0066,.0052,.003,10).translate(0,.0135,0));mq('mic',new THREE.CylinderGeometry(.0052,.0034,.03,10).translate(0,-.003,0));
          mq('chrome',new THREE.CylinderGeometry(.0028,.0028,.003,8).translate(0,-.0195,0));mq('mic',new THREE.CylinderGeometry(.0058,.0058,.008,10).translate(0,-.006,0));"""
STAND = {
 1: """
          /* the stand: a straight pole in two tubes with a clutch between them, on a round weighted base lying on the deck; a short neck up to the clip */
          const ZP=-.553;put('stand',rodG([MX,F0+.005,ZP],[MX,.268,ZP],.0032,8));put('stand',rodG([MX,.268,ZP],[MX,.307,ZP],.0022,8));put('mic',new THREE.CylinderGeometry(.0046,.0046,.009,10).translate(MX,.266,ZP));
          put('mic',rodG([MX,.305,ZP],[MX,.3196,-.5557],.0026));put('mic',new THREE.CylinderGeometry(.03,.03,.003,18).translate(MX,F0+.0015,ZP));put('mic',new THREE.CylinderGeometry(.006,.02,.005,12).translate(MX,F0+.0055,ZP));""",
 2: """
          /* the stand: a tripod like the drum stands', a boom arm through a clamp at its top rising to the clip, a counterweight on the arm's back end; a short neck up to the clip */
          const ZP=-.518;tri(MX,ZP,.294,Math.PI/2,.036);put('mic',new THREE.CylinderGeometry(.0046,.0046,.008,10).translate(MX,.296,ZP));
          put('stand',rodG([MX,.2881,-.488],[MX,.306,-.556],.002));put('mic',rodG([MX,.2881,-.488],[MX,.2913,-.5],.0042,8));put('mic',rodG([MX,.306,-.556],[MX,.3196,-.5557],.0026));""",
}
CABLE = """
          /* the lead: from the plug end down beside the pole, off the stand's foot and across the deck to the amp at the back left */
          [[MX+.003,.3102,-.544],[MX+.008,.27,ZP+.006],[MX+.008,F0+.016,ZP+.007],[MX-.032,F0+.0015,ZP+.032],[-.47,F0+.0015,-.56],[-.49,F0+.0015,-.754]].forEach((p,i,a)=>{if(i)put('mic',rodG(a[i-1],p,.0013,5))});"""
# 3. the old ball on a bent rod goes
A3 = "          rod(-.3,.18,-.5,-.3,.33,-.5,.004,'#2b2e36');rod(-.3,.33,-.5,-.3,.35,-.54,.004,'#2b2e36');add(SPH(.012,10,8),'#9aa0a8',-.3,.355,-.545);CY(.03,.03,.006,10,'#2b2e36',-.3,.18,-.5);\n"
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o'); p.add_argument('--variant', type=int, choices=[1, 2], default=1)
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for x in (A1, A2, A3):
        if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:50]))
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
    t = t.replace(A1, B1).replace(A2, HEAD + STAND[a.variant] + CABLE + A2).replace(A3, '')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
