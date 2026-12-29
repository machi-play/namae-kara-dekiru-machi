#!/usr/bin/env python3
"""fix_tunnelsign.py - the tunnel portal's name plate (扁額).

1. The warm glow sprite that sat over the plate at dusk and night ("a lamp over the plaque") is gone;
   the lamps inside the bore and their glows are kept.
2. The plate's lettering is no longer squashed: the canvas is drawn at the plate's own aspect
   (it was a 4:1 canvas stretched onto a plate about 5:1, so the glyphs came out flattened),
   at about 4,400 px per unit of plate height, mipmapped and anisotropic. A long name
   (第二 + four characters + トンネル) widens the plate (up to .40, well inside the headwall)
   instead of squeezing the glyphs; only past that does the font get smaller.

Usage:
  python3 fix_tunnelsign.py --check --src IN          verify every anchor occurs exactly once
  python3 fix_tunnelsign.py --src IN -o OUT           write the fixed file
"""
import argparse, os, sys

EDITS = [
    # the plate's texture: drawn at the plate's aspect; returns the texture and the plate's width
    (
        """    const plaqueTex=txt=>{const c=document.createElement('canvas');c.width=320;c.height=80;const t=c.getContext('2d');t.fillStyle='#59616b';t.fillRect(0,0,320,80);t.fillStyle='#f2ede0';t.fillRect(6,6,308,68);t.fillStyle='#26303a';let fs=50;t.font=`bold ${fs}px "Noto Sans JP","IPAGothic","IPAPGothic",sans-serif`;while(fs>10&&t.measureText(txt).width>290){fs--;t.font=`bold ${fs}px "Noto Sans JP","IPAGothic","IPAPGothic",sans-serif`}t.textAlign='center';t.textBaseline='middle';t.fillText(txt,160,43);
      const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;x.anisotropy=4;return x};""",
        """    /* the 扁額's face: a canvas at the plate's own aspect (h tall, at least w0 wide), 192 px for its height, mipmapped and anisotropic, so the letters keep their shape and stay sharp;
       a long name widens the plate (up to wMax) rather than squeezing the glyphs, and only past that is the type set smaller. Returns the texture and the plate's width */
    const plaqueTex=(txt,w0,h,wMax)=>{const H=192,F=fs=>`bold ${fs}px "Noto Sans JP","IPAGothic","IPAPGothic",sans-serif`,pad=H*.3,c=document.createElement('canvas');let t=c.getContext('2d'),fs=Math.round(H*.62);t.font=F(fs);
      const W=Math.round(Math.min(H*wMax/h,Math.max(H*w0/h,t.measureText(txt).width+2*pad)));c.width=W;c.height=H;t=c.getContext('2d');t.font=F(fs);while(fs>10&&t.measureText(txt).width>W-2*pad){fs--;t.font=F(fs)}
      const e=Math.round(H*.075);t.fillStyle='#59616b';t.fillRect(0,0,W,H);t.fillStyle='#f2ede0';t.fillRect(e,e,W-2*e,H-2*e);t.fillStyle='#26303a';t.textAlign='center';t.textBaseline='middle';t.fillText(txt,W/2,H*.53);
      const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;x.anisotropy=Math.min(16,renderer.capabilities.getMaxAnisotropy());x.minFilter=THREE.LinearMipmapLinearFilter;return {x,w:h*W/H}};""",
    ),
    # the plate's width comes from its texture
    (
        """      parts.filter(p=>p[0]==='plaque').forEach(([,q])=>{const tx=plaqueTex(tunName(k)),pm=new THREE.MeshStandardMaterial({map:tx,roughness:.6,emissive:night?'#ffffff':'#000000',emissiveMap:night?tx:null,emissiveIntensity:night?.9:0});
        const m=new THREE.Mesh(F(new THREE.PlaneGeometry(q.w,q.h).translate(0,q.y,q.o+.003)),pm);m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;parent.add(m);
        const b=F(bx(-q.w/2-.008,q.w/2+.008,q.y-q.h/2-.008,q.y+q.h/2+.008,q.o-.012,q.o));""",
        """      parts.filter(p=>p[0]==='plaque').forEach(([,q])=>{const {x:tx,w}=plaqueTex(tunName(k),q.w,q.h,q.wMax),pm=new THREE.MeshStandardMaterial({map:tx,roughness:.6,emissive:night?'#ffffff':'#000000',emissiveMap:night?tx:null,emissiveIntensity:night?.9:0});
        const m=new THREE.Mesh(F(new THREE.PlaneGeometry(w,q.h).translate(0,q.y,q.o+.003)),pm);m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;parent.add(m);
        const b=F(bx(-w/2-.008,w/2+.008,q.y-q.h/2-.008,q.y+q.h/2+.008,q.o-.012,q.o));""",
    ),
    # the plate's least and greatest width
    (
        """/* the 扁額 on its backing board */emit('plaque',{w:.2,""",
        """/* the 扁額 on its backing board: .2 wide, wider for a long name, its board at most .416 across (the headwall is .96) */emit('plaque',{w:.2,wMax:.4,""",
    ),
    # no glow over the plate at night
    (
        """    /* the lights at night: a glow at each of the first three lamps, a warm pool on the road at the mouth and under the crown, a lamp over the plaque */""",
        """    /* the lights at night: a glow at each of the first three lamps, a warm pool on the road at the mouth and under the crown */""",
    ),
    (
        """pool(q.x,p.y-.02,q.z,.38);const L=toW(0,info.Hw,info.D+.03);glow(L.x,L.y,L.z,.16)};""",
        """pool(q.x,p.y-.02,q.z,.38)};""",
    ),
]


def apply(src):
    for i, (old, new) in enumerate(EDITS):
        n = src.count(old)
        if n != 1:
            sys.exit(f'edit {i}: anchor found {n} times (need 1): {old[:80]!r}')
        src = src.replace(old, new)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    out = apply(src)
    if a.check:
        print(f'ok: {len(EDITS)} edits, every anchor found once')
        return
    if not a.out:
        sys.exit('need -o OUT (or --check)')
    dst = os.path.realpath(a.out)
    if dst == '/home/user/name-town' or dst.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    open(dst, 'w', encoding='utf-8').write(out)
    print('wrote', dst)


if __name__ == '__main__':
    main()
