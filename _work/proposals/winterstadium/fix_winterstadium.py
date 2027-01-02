#!/usr/bin/env python3
"""[winterstadium] the stadium in winter (the other seasons are unchanged): today its grass stays bright green and the stands keep no snow.
  --variant 1  冬だけドーム: an air-supported membrane roof (after the Tokyo Dome) closes the bowl; the light towers and the scoreboard taken down, a lit ring of windows at night
  --variant 2  開閉式の屋根: a retractable metal roof, its two halves closed and meeting in the middle (after the Oita and Toyota stadiums)
  --variant 3  雪のスタジアム: no roof; snow over the pitch (its lines faint), the stands and the track
  --variant 4  冬芝の手入れ: the turf dormant, a dull green-brown; a thin snow on the stands
usage: fix_winterstadium.py --variant N --src IN -o OUT | --check [--src IN]   (default src: /home/user/name-town/index.html)"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

# ---- shared by the roofed variants (1, 2) ----
FLD = ("const FLD=lit,FLW=",
       "const FLD=lit&&!winter/* [winterstadium] under the winter roof no floodlight is on */,FLW=")
FIN = ("for(let q=0;q<18;q++){const a=(q+.5)/18",
       "if(!winter)/* [winterstadium] in winter the roof's edge takes the fins' place on the rim */for(let q=0;q<18;q++){const a=(q+.5)/18")
BANK_OLD = ("          /* [pitch] in snow the pitch is cleared for play (no snow on the turf); what was pushed off lies in a low bank round it on the track, clear of the goals' nets */\n"
            "          if(winter){pm.userData.nosnow=1;const sb=(w,d,h,x,z)=>B(w,h,d,'#f3f6f9',x,FY,z,{},false);[-1,1].forEach(s=>{sb(.88,.012,.012,0,CZ+s*.264);sb(.012,.5,.01,s*.44,CZ)})}\n")
BANK_ROOF = (BANK_OLD, "")  # under the closed roof no snow falls on the pitch: no bank to push aside
LAMP = ("face=new THREE.MeshBasicMaterial({color:lit?'#fff6d8':'#fffdf2',toneMapped:false})",
        "face=lit&&winter?mat('#aab1ba')/* [winterstadium] off in winter */:new THREE.MeshBasicMaterial({color:lit?'#fff6d8':'#fffdf2',toneMapped:false})")
GLOW = ("if(lit){/* the lamps' glow", "if(lit&&!winter){/* the lamps' glow")
ROOF_AT = "        /* floodlights (after real stadium light towers)"
# the ring of windows on the rim under either roof: lit from inside at dusk and at night
RING = ("const RB=.99,WY=TOP+.001,WH=.024,skin=(w,h,base,f,o)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const t=c.getContext('2d');t.fillStyle=base;t.fillRect(0,0,w,h);f(t);const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=THREE.RepeatWrapping;tx.anisotropy=8;return new THREE.MeshStandardMaterial(Object.assign({map:tx,roughness:.75,flatShading:true},o&&o(tx)))};\n"
        "          oval(new THREE.CylinderGeometry(RB,RB,WH,SG,1,true),skin(512,16,lit?winLit:'#86a2bd',t=>{t.fillStyle=lit?'#6b6258':'#eef0f3';for(let q=0;q<64;q++)t.fillRect(q*8,0,2,16)},tx=>Object.assign({roughness:.3},lit?{...emis,emissiveMap:tx}:{})),WY+WH/2);\n")
DOME = ("        /* [winterstadium] in winter the bowl is closed by an air-supported roof (after the Tokyo Dome): on the rim a ring of windows (lit from inside at dusk and at night), then a low pillow of pale fabric\n"
        "           held down by a diamond net of cables; snow lies on its crown (the snow pass), the pitch is out of sight below it */\n"
        "        if(winter){" + RING +
        "          const H=.19,NP=6,fab=skin(512,128,'#dfe3e8',t=>{t.strokeStyle='#b9c0c9';t.lineWidth=2;for(let q=-2;q<16;q++){t.beginPath();t.moveTo(q*32,0);t.lineTo(q*32+64,128);t.moveTo(q*32+64,0);t.lineTo(q*32,128);t.stroke()}});\n"
        "          oval(new THREE.LatheGeometry(Array.from({length:NP+1},(_,i)=>{const a=i/NP*Math.PI/2;return new THREE.Vector2(RB*Math.cos(a),WY+WH+H*Math.pow(Math.sin(a),.75))}),SG),fab,0)}\n")
SLIDE = ("        /* [winterstadium] in winter the retractable roof is closed (after the Oita and Toyota stadiums): on the rim a ring of windows (lit from inside at dusk and at night), then two halves of grey metal panels\n"
         "           slid together: a steep ribbed skirt the snow slides off, a low crown with snow on it (the snow pass), and the two dark edge beams meeting across the middle; the pitch is out of sight below */\n"
         "        if(winter){" + RING +
         "          const H=.21,NP=8,pts=Array.from({length:NP+1},(_,i)=>{const r=RB*(1-i/NP);return new THREE.Vector2(r,WY+WH+H*Math.sqrt(1-(r/RB)**4))}),pan=skin(512,64,'#aeb6c0',t=>{t.fillStyle='#7d8792';for(let q=0;q<32;q++)t.fillRect(q*16,0,2,64);t.fillRect(0,31,512,2)});\n"
         "          [0,Math.PI].forEach(p0=>oval(new THREE.LatheGeometry(pts,SG/2,p0,Math.PI),pan,0));\n"
         "          /* the halves' edge beams, one each side of the seam, along the panels' meridian (its points sunk a little so the beams sit in the roof) */const sp=i=>{const q=pts[NP-Math.abs(i)];return [q.y-.003,CZ+Math.sign(i)*q.x*RZ]};\n"
         "          [-1,1].forEach(s=>{for(let i=-NP;i<NP;i++){const [ya,za]=sp(i),[yb,zb]=sp(i+1);rod(s*.014,ya,za,s*.014,yb,zb,.011,'#5b6470')}})}\n")
CARD_OLD = "stadium:{t:'スタジアム',l:['赤いトラックに芝のピッチ、町じまんのスタジアムです。',"


def card(w):
    return (CARD_OLD, "stadium:{t:'スタジアム',l:[['!冬','赤いトラックに芝のピッチ、町じまんのスタジアムです。'],['冬','" + w + "'],['冬&lit','夜は屋根のふちの窓から、中の明かりがもれています。'],")

# variant 1: the winter card the user wrote, and no scoreboard in winter (under the dome it faces nothing)
CARD1 = ("stadium:{t:'スタジアム',l:['赤いトラックに芝のピッチ、町じまんのスタジアムです。',['!lit','スコアボードのボールのマークが、次の試合を待っています。'],['lit','試合のあとのスタジアム。照明が消えるまで、もう少しだけ明るいままです。']]},",
         "stadium:{t:'スタジアム',l:[['!冬','赤いトラックに芝のピッチ、町じまんのスタジアムです。'],['冬','冬の季節は、大きな白いドームに早変わり。'],['冬&!night','雪にまけず、今日も試合がひらかれます。'],['冬&night','夜になると、ドームのすそにぐるりと明かりがともります。'],['!lit&!冬','スコアボードのボールのマークが、次の試合を待っています。'],['lit&!冬','試合のあとのスタジアム。照明が消えるまで、もう少しだけ明るいままです。']]},")
NOSB = ("        /* scoreboard behind the far stand, on two posts, a ball icon on its dark face */\n        {const sb=",
        "        /* scoreboard behind the far stand, on two posts, a ball icon on its dark face ([winterstadium] taken down in winter, when the dome closes the bowl) */\n        if(!winter){const sb=")

NOFL = ("        [[-.9,.28],[-.3,-.92],[.92,-.02]].forEach(([px,pz])=>{const ay=Math.atan2(-px,CZ-pz)",
        "        if(!winter)/* [winterstadium] the light towers are taken down in winter, when the dome closes the bowl */[[-.9,.28],[-.3,-.92],[.92,-.02]].forEach(([px,pz])=>{const ay=Math.atan2(-px,CZ-pz)")


# ---- the open variants (3, 4) ----
SEAT_EM = ("if(em&&!lit)", "if(em&&!lit&&!winter)/* [winterstadium] snow on the seats takes no glow */")

V = {
    1: [FLD, FIN, BANK_ROOF, (ROOF_AT, DOME + ROOF_AT), CARD1, NOSB, NOFL],
    2: [FLD, FIN, BANK_ROOF, LAMP, GLOW, (ROOF_AT, SLIDE + ROOF_AT), card('冬は開く屋根を閉じて、雪の日も試合ができます。')],
    3: [SEAT_EM,
        ("t.fillStyle=c;t.fillRect(0,0,1024,64);t.fillStyle=mix(c,'#ffffff',.45);t.globalAlpha=.6;for(let r2=1;r2<rows;r2++)t.fillRect(0,Math.round(r2*64/rows)-1,1024,2);t.globalAlpha=1;t.fillStyle=mix(c,'#ffffff',.55);for(let q=0;q<14;q++)t.fillRect(Math.round(q*1024/14)+30,0,6,64);",
         "t.fillStyle=winter?'#eef2f6':c;t.fillRect(0,0,1024,64);if(winter){/* [winterstadium] snow on the steps: only the seat backs show, a thin line of their colour along each row */t.fillStyle=mix(c,'#eef2f6',.1);for(let r2=0;r2<rows;r2++)t.fillRect(0,Math.round(r2*64/rows)+3,1024,3)}else{t.fillStyle=mix(c,'#ffffff',.45);t.globalAlpha=.6;for(let r2=1;r2<rows;r2++)t.fillRect(0,Math.round(r2*64/rows)-1,1024,2);t.globalAlpha=1;t.fillStyle=mix(c,'#ffffff',.55);for(let q=0;q<14;q++)t.fillRect(Math.round(q*1024/14)+30,0,6,64)}"),
        ("t.fillStyle=q%2?SC.pitA:SC.pitB;", "t.fillStyle=winter?'#eef2f6':q%2?SC.pitA:SC.pitB;"),
        ("t.strokeStyle='#ffffff';t.lineWidth=4;", "t.strokeStyle=winter?'#d0d9e3'/* [winterstadium] under the snow the lines show faintly */:'#ffffff';t.lineWidth=4;"),
        (BANK_OLD, "          /* [winterstadium] in snow the pitch's own picture is the snow (a glowing surface keeps none), its lines faint under it; the track and the stands take it too */\n"
                   "          if(winter)pm.userData.nosnow=1;\n")],
    4: [SEAT_EM,
        ("t.fillStyle=c;t.fillRect(0,0,1024,64);t.fillStyle=mix(c,'#ffffff',.45);",
         "t.fillStyle=winter?mix(c,'#eef2f6',.42)/* [winterstadium] a thin snow on the seats */:c;t.fillRect(0,0,1024,64);t.fillStyle=mix(c,'#ffffff',.45);"),
        ("pitA:'#54b333',pitB:'#4dad2e'", "pitA:winter?'#8a9150':'#54b333',pitB:winter?'#828a4b':'#4dad2e'/* [winterstadium] in winter the turf is dormant, a dull green-brown */")],
}


def apply(t, n):
    for old, new in V[n]:
        c = t.count(old)
        if c != 1:
            sys.exit('variant %d: anchor x%d: %s' % (n, c, old[:80]))
        t = t.replace(old, new)
    return t


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=sorted(V))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for n in sorted(V):
        apply(t, n)
    print('check ok: variants', ', '.join(map(str, sorted(V))))
    sys.exit()
if not a.variant:
    sys.exit('give --variant N')
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', o)
