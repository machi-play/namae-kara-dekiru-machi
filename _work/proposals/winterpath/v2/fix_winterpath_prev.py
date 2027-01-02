#!/usr/bin/env python3
"""winterpath (later_list 44): in winter every landmark footpath (the stone paths and approaches from a landmark's way in to the street, the hospital's footpaths between
its driveways, and zoo2's footpath from a road-less zoo) is drawn as the heart plaza's way in is: damp flagstones in the path's own stone, swept down the middle,
snow banked along both sides with trodden patches, kept out of the app's snow cover. Before, these slabs took the snow cover and went flat white.
One helper (wayW) draws them all; zoo2's own copy of that winter drawing becomes a call to it.

  --part lg    the helper + the landmark footpaths in lgDraw (works on the app with or without zoo2)
  --part zoo   zoo2's footpath calls the helper (needs lg, and zoo2 applied before: /home/user/proposals/zoo2/fix_zoo.py)
  --part is required: lg for the app as it is, lg,zoo for the app with zoo2

usage:  python3 fix_winterpath.py [--check] --part lg[,zoo] --src IN [-o OUT]
Every anchor must occur exactly once in IN or nothing is written. Summer, spring and autumn are unchanged (the same slabs as before).
"""
import argparse, sys
HELP = "    /* [44] a footpath's paving in winter, as the heart plaza's way in: damp flagstones in the path's own stone (c, darkened by the wet), swept down the middle, snow banked\n       along both sides with trodden patches, one plan texture over the whole way (RS its slabs [sx,sz,X,y,Z], axis-aligned, 3 mm under to 12 mm above y; CL its centre line;\n       w its width), kept out of the app's snow cover (it would whiten them flat) */\n    const wayW=(RS,CL,w,c,seed)=>{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n        cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(seed),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*.55*PX,\n        dm=new THREE.Color(c).multiply(new THREE.Color('#c2b19d')),tone=k=>'#'+dm.clone().offsetHSL(0,0,k).getHexString();\n      /* damp paving: flagstones in three tones of the stone, the joints darker */\n      x.fillStyle=tone(-.04);x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=tone(t<.33?.02:t<.66?0:.035);x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}\n      const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n      for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n      const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n      /* swept down the middle */s.globalCompositeOperation='destination-out';s.filter='blur(6px)';s.lineWidth=SH;way();s.stroke();\n      /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);\n        for(let i=0;i<L/12;i++){const t=q(),o=(q()-.5)*1.25*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}\n      /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.3)';s.lineWidth=SH+16;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);\n      const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:.92}),sd=new THREE.MeshStandardMaterial({color:tone(0),roughness:.9});\n      RS.forEach(([sx,sz,X,y,Z])=>{const g=new THREE.BoxGeometry(sx,.015,sz);g.translate(X,y+.0045,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n        const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})};\n"
EDITS = {
    'lg': [('    const lgDraw=R=>{const a=APR.find(a=>a.R===R);if(!a||a.sp.own||a.sea!==undefined||!a.fo.d)return;const {S,W,vr,flat,sp,sp2,y}=a,', HELP + '    const lgDraw=R=>{const a=APR.find(a=>a.R===R);if(!a||a.sp.own||a.sea!==undefined||!a.fo.d)return;const {S,W,vr,flat,sp,sp2,y}=a,\n        /* a footpath from v0 to v1 across u0..u1: a slab of paving stones in c, in winter its swept way (wayW) */\n        FP=(u0,u1,v0,v1,c)=>{if(!winter){B2(u0,u1,v0,v1,.012,c);return}const e0=W(u0,v0),e1=W(u1,v1);\n          wayW([[Math.abs(e1[0]-e0[0]),Math.abs(e1[1]-e0[1]),(e0[0]+e1[0])/2,y,(e0[1]+e1[1])/2]],[W((u0+u1)/2,v0),W((u0+u1)/2,v1)],u1-u0,c,hash(R.lm+R.gi*31+R.gj+u0))},'), ("(sp.wk||[]).forEach(([w0,w1])=>B2(w0,w1,S/2-.06,vEnd,.012,'#dedad2'));return}", "(sp.wk||[]).forEach(([w0,w1])=>FP(w0,w1,S/2-.06,vEnd,'#dedad2'));return}"), ("B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,.012,sp.c||'#dedad2');return}", "FP(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.c||'#dedad2');return}")],
    'zoo': [("      else{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n          cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(0x2f0),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*.55*PX;\n        /* damp paving: flagstones in three warm greys, darkened by the wet */\n        x.fillStyle='#a89b8b';x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=t<.33?'#b9ad9d':t<.66?'#b3a696':'#bfb3a3';x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}\n        const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n        for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n        const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n        /* swept down the middle */s.globalCompositeOperation='destination-out';s.filter='blur(6px)';s.lineWidth=SH;way();s.stroke();\n        /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);\n          for(let i=0;i<L/12;i++){const t=q(),o=(q()-.5)*1.25*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}\n        /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.3)';s.lineWidth=SH+16;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);\n        const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:.92}),sd=new THREE.MeshStandardMaterial({color:'#b3a898',roughness:.9});\n        RS.forEach(([sx,sz,X,y,Z])=>{const g=new THREE.BoxGeometry(sx,.015,sz);g.translate(X,y+.0045,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n          const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})}}", "      else wayW(RS,CL,w,'#dedad2',0x2f0)}")],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    a = ap.parse_args()
    parts = a.part.split(',')
    if any(p not in EDITS for p in parts) or ('zoo' in parts and 'lg' not in parts):
        print('parts: lg or lg,zoo'); return 2
    s = open(a.src, encoding='utf-8').read()
    R = [e for p in parts for e in EDITS[p]]
    for o, n in R:
        c = s.count(o)
        print('%d  %s' % (c, o[:70].replace(chr(10), ' ')))
        if c != 1:
            print('anchor not exact-once; nothing written'); return 1
    if a.check:
        print('ok: all anchors exact-once in', a.src); return 0
    if not a.o:
        print('-o OUT is required'); return 2
    for o, n in R:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, '(parts %s)' % a.part); return 0


if __name__ == '__main__':
    sys.exit(main())
