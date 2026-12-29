#!/usr/bin/env python3
"""winterpath (later_list 44): in winter every landmark footpath (the stone paths and approaches from a landmark's way in to the street, the hospital's and the hall's
footpaths beside their driveways, and zoo2's footpath from a road-less zoo) is drawn as damp paving with the snow cleared off it, kept out of the app's snow cover
(which would whiten it flat). One helper (wayW) draws them all; zoo2's own copy of that winter drawing becomes a call to it. Each slab keeps its own height (h).

  --variant 1  掃いた小道: as the heart plaza's way in: swept down the middle (55 %), trodden patches, banks along both sides (the first proposal)
  --variant 2  中央を広く: the same, the swept band widened to 75 %, far fewer trodden patches (a park path after one pass of a walk-behind snow blower)
  --variant 3  参道の雪かき: the walking line (80 %) shovelled clean down to dark wet stone, crisp low banks pushed to both edges, no trodden snow (a shrine approach after shovelling)
  --variant 4  全幅を除雪: the whole width cleared, a thin dusting left only in the joints and a thin rim at the edges (a temple's stone paving after the morning clearing)
  --part lg|lg,zoo  (default lg,zoo: main has zoo2; lg alone for an app without zoo2)

usage:  python3 fix_winterpath.py [--check] --variant N [--part lg[,zoo]] --src IN [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be the main app. Summer, spring and autumn are unchanged (the same slabs as before).
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# sh: swept band (share of the path's width); bl: blur of its edge (px); tr: trodden patches (share of the first proposal's count, 0 none) and sp: their spread;
# wet: how much darker the wet stone is (1 = as the first proposal); ro: roughness of the stone; ed: the banks' shaded edge (alpha, extra width px); jd: snow left in the joints
VARIANTS = {
    1: dict(sh=.55, bl=6, tr=1, sp=1.25, wet=1, ro=.92, ed=(.3, 16), jd=0,
            note='swept down the middle, snow banked along both sides with trodden patches'),
    2: dict(sh=.75, bl=5, tr=.4, sp=.9, wet=1, ro=.92, ed=(.3, 14), jd=0,
            note='swept wide down the middle (three quarters of the way), a few trodden patches, snow banked along both edges'),
    3: dict(sh=.78, bl=2, tr=0, sp=0, wet=.7, ro=.55, ed=(.45, 8), jd=0,
            note='the walking line shovelled clean to dark wet stone, low snow banks pushed to both edges'),
    4: dict(sh=1.0, bl=3, tr=0, sp=0, wet=.92, ro=.8, ed=(.25, 6), jd=1,
            note='the whole width cleared, a thin dusting of snow only in the joints and a thin rim at the edges'),
}


def wayw_js(v, name='wayW'):
    P = VARIANTS[v]
    wet = '' if P['wet'] == 1 else '.multiplyScalar(%s)' % P['wet']
    joint = "tone(-.04);x.fillRect(0,0,cv.width,cv.height);x.fillStyle='rgba(232,237,244,.5)'" if P['jd'] else 'tone(-.04)'
    dust = ("\n      /* a thin dusting left on the stones near the joints */for(let i=0;i<cv.width*cv.height/240;i++){const r=1+q()*1.5;x.fillStyle='rgba(236,240,246,.25)';x.beginPath();x.ellipse(Math.round(q()*cv.width/fs)*fs+(q()-.5)*4,q()*cv.height,r,r*.7,0,0,6.2832);x.fill()}"
            if P['jd'] else '')
    tread = ("\n      /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);\n"
             "        for(let i=0;i<L/%s;i++){const t=q(),o=(q()-.5)*%s*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}"
             % (('12' if P['tr'] == 1 else '%g' % (12 / P['tr'])), '%g' % P['sp'])) if P['tr'] else ''
    what = P['note']
    return ("    /* [44] a footpath's paving in winter: damp flagstones in the path's own stone (c, darkened by the wet), " + what + ";\n"
            "       one plan texture over the whole way (RS its slabs [sx,sz,X,y,Z,h], axis-aligned, 3 mm under to h above y; CL its centre line; w its width), kept out of the app's snow cover (it would whiten them flat) */\n"
            "    const " + name + "=(RS,CL,w,c,seed)=>{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n"
            "        cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(seed),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*%g*PX,\n" % P['sh'] +
            "        dm=new THREE.Color(c).multiply(new THREE.Color('#c2b19d'))" + wet + ",tone=k=>'#'+dm.clone().offsetHSL(0,0,k).getHexString();\n"
            "      /* damp paving: flagstones in three tones of the stone, the joints " + ("white with the snow left in them" if P['jd'] else "darker") + " */\n"
            "      x.fillStyle=" + joint + ";x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=tone(t<.33?.02:t<.66?0:.035);x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}" + dust + "\n"
            "      const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n"
            "      for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n"
            "      const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n"
            "      /* " + ("cleared across the whole width" if P['sh'] >= 1 else "swept down the middle") + " */s.globalCompositeOperation='destination-out';s.filter='blur(%dpx)';s.lineWidth=SH;way();s.stroke();" % P['bl'] + tread + "\n"
            "      /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,%g)';s.lineWidth=SH+%d;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);\n" % P['ed'] +
            "      const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:%g}),sd=new THREE.MeshStandardMaterial({color:tone(0),roughness:.9});\n" % P['ro'] +
            "      RS.forEach(([sx,sz,X,y,Z,h=.012])=>{const g=new THREE.BoxGeometry(sx,h+.003,sz);g.translate(X,y+(h-.003)/2,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n"
            "        const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})};\n")


LG0 = '    const lgDraw=R=>{const a=APR.find(a=>a.R===R);if(!a||a.sp.own||a.sea!==undefined||!a.fo.d)return;const {S,W,vr,flat,sp,sp2,y}=a,'
FPDEF = ('\n        /* a footpath from v0 to v1 across u0..u1: a slab of paving stones h high in c, in winter its cleared way (wayW) */\n'
         '        FP=(u0,u1,v0,v1,h,c)=>{if(!winter){B2(u0,u1,v0,v1,h,c);return}if(u1-u0<.002||v1-v0<.002)return;const e0=W(u0,v0),e1=W(u1,v1);\n'
         '          wayW([[Math.abs(e1[0]-e0[0]),Math.abs(e1[1]-e0[1]),(e0[0]+e1[0])/2,y,(e0[1]+e1[1])/2,h]],[W((u0+u1)/2,v0),W((u0+u1)/2,v1)],u1-u0,c,hash(R.lm+R.gi*31+R.gj+u0))},')
WK = ("(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2'])=>B2(w0,w1,v0,vEnd,h,c));return}",
      "(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2'])=>FP(w0,w1,v0,vEnd,h,c));return}")
SP2 = ("B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.h||.012,sp.c||'#dedad2');return}",
       "FP(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.h||.012,sp.c||'#dedad2');return}")
ZOO_OLD = ("      else{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n          cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(0x2f0),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*.55*PX;\n        /* damp paving: flagstones in three warm greys, darkened by the wet */\n        x.fillStyle='#a89b8b';x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=t<.33?'#b9ad9d':t<.66?'#b3a696':'#bfb3a3';x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}\n        const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n        for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n        const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n        /* swept down the middle */s.globalCompositeOperation='destination-out';s.filter='blur(6px)';s.lineWidth=SH;way();s.stroke();\n        /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);\n          for(let i=0;i<L/12;i++){const t=q(),o=(q()-.5)*1.25*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}\n        /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.3)';s.lineWidth=SH+16;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);\n        const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:.92}),sd=new THREE.MeshStandardMaterial({color:'#b3a898',roughness:.9});\n        RS.forEach(([sx,sz,X,y,Z])=>{const g=new THREE.BoxGeometry(sx,.015,sz);g.translate(X,y+.0045,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n          const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})}}")
ZOO_NEW = "      else wayW(RS,CL,w,'#dedad2',0x2f0)}"
# the zoo comment in main describes the drawing that moves into wayW
ZOO_C = ("At a turn the two runs meet edge to edge, so no two tops overlap. In winter, as the heart plaza's way in: damp paving swept down the middle, snow banked along\n"
         "       both sides with trodden patches (one plan texture over the whole way), kept out of the app's snow cover */")
ZOO_CN = "At a turn the two runs meet edge to edge, so no two tops overlap. In winter its cleared way (wayW) */"


def edits(v, parts):
    E = []
    if 'lg' in parts:
        E += [(LG0, wayw_js(v) + LG0 + FPDEF), WK, SP2]
    if 'zoo' in parts:
        E += [(ZOO_C, ZOO_CN), (ZOO_OLD, ZOO_NEW)]
    return E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, required=True, choices=sorted(VARIANTS))
    ap.add_argument('--part', default='lg,zoo')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    a = ap.parse_args()
    parts = a.part.split(',')
    if any(p not in ('lg', 'zoo') for p in parts) or ('zoo' in parts and 'lg' not in parts):
        print('parts: lg or lg,zoo'); return 2
    s = open(a.src, encoding='utf-8').read()
    R = edits(a.variant, parts)
    for o, n in R:
        c = s.count(o)
        print('%d  %s' % (c, o[:70].replace(chr(10), ' ')))
        if c != 1:
            print('anchor not exact-once; nothing written'); return 1
    if a.check:
        print('ok: all anchors exact-once in', a.src, '(variant %d, parts %s)' % (a.variant, a.part)); return 0
    if not a.o:
        print('-o OUT is required'); return 2
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        print('refusing to write the main app'); return 2
    for o, n in R:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, '(variant %d, parts %s)' % (a.variant, a.part)); return 0


if __name__ == '__main__':
    sys.exit(main())
