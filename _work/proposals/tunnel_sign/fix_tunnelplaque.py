#!/usr/bin/env python3
"""fix_tunnelplaque.py - designs for the tunnel portal's name plate (扁額).

First applies every edit of fix_tunnelsign.py (no glow over the plate; the lettering drawn at the plate's own
aspect, a long name widening the plate), then gives the plate one of four designs:

  --variant 1  石の扁額: a grey granite slab, its rim standing a little proud, the name cut into it in a Mincho face
  --variant 2  青銅の銘板: a dark bronze plate, raised gold letters, a thin brass rim, a bolt at each corner
  --variant 3  木の看板: a natural wood board with its grain, black Mincho letters, a plain wooden frame
  --variant 4  昔の扁額: a weathered stone plate in a heavier frame, the name in Mincho written right to left

The plate keeps its place, height and widening rule; its frame is never wider than .008 round the plate
(so at most .416 across on the .96 headwall, and still clear of the arch trim and the coping). At night the
face stays lit by its own texture (as before), so it reads in the blue night light; no glow sprite is added.

Usage:
  python3 fix_tunnelplaque.py --variant N --check --src IN     verify every anchor occurs exactly once
  python3 fix_tunnelplaque.py --variant N --src IN -o OUT      write the file
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fix_tunnelsign as FS  # noqa: E402

TEX_OLD = FS.EDITS[0][1]
MESH_OLD = FS.EDITS[1][1] + """if(parent===world)put(b,'#8a8378');else parent.add(new THREE.Mesh(b,mat('#8a8378')))})};"""
EMIT_OLD = """/* the 扁額 on its backing board: .2 wide, wider for a long name, its board at most .416 across (the headwall is .96) */"""
EMIT_NEW = """/* the 扁額 in its frame: .2 wide, wider for a long name, its frame at most .416 across (the headwall is .96) */"""
EMIT2_OLD = """its board (.016 taller) clear of both by at least 4 mm */"""
EMIT2_NEW = """its frame (at most .016 taller) clear of both by at least 4 mm */"""

MINCHO = '"Hiragino Mincho ProN","Yu Mincho","YuMincho","Noto Serif JP","Noto Serif CJK JP","IPAMincho",serif'

# the canvas: H px tall, at the plate's own aspect; @TW@ is the name's width at the current size
HEAD = """    const plaqueTex=(txt,w0,h,wMax)=>{const H=192,F=fs=>`bold ${fs}px """ + MINCHO + """`,pad=H*.3,c=document.createElement('canvas');let t=c.getContext('2d'),fs=Math.round(H*.62);t.font=F(fs);@PRE@
      const W=Math.round(Math.min(H*wMax/h,Math.max(H*w0/h,@TW@+2*pad)));c.width=W;c.height=H;t=c.getContext('2d');t.font=F(fs);while(fs>10&&@TW@>W-2*pad){fs--;t.font=F(fs)}
"""
TAIL = """      const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;x.anisotropy=Math.min(16,renderer.capabilities.getMaxAnisotropy());x.minFilter=THREE.LinearMipmapLinearFilter;return {x,w:h*W/H}};"""
STONE = """      let r=@SEED@;const rn=()=>(r=r*16807%2147483647)/2147483647;t.fillStyle='@BASE@';t.fillRect(0,0,W,H);
      {const d=t.getImageData(0,0,W,H),p=d.data;for(let i=0;i<p.length;i+=4){const v=rn(),k=v<@DK@?-38:v>.97?24:(rn()-.5)*@GR@;p[i]+=k;p[i+1]+=k;p[i+2]+=k*.9}t.putImageData(d,0,0)}
"""
# letters cut into stone: a pale lip along their lower right edge, the cut itself dark
CARVE = """t.fillStyle='@LIP@';@DRAW(o*.6,o)@t.fillStyle='@INK@';@DRAW(0,0)@"""

V = {}

V[1] = dict(
    comment="""    /* the 扁額's face, a grey granite slab: a canvas at the plate's own aspect (h tall, at least w0 wide), 192 px for its height, mipmapped and anisotropic, so the letters keep their shape and stay sharp;
       a long name widens the plate (up to wMax) rather than squeezing the glyphs, and only past that is the type set smaller. The grain is a fixed speckle (no random stream),
       the rim's shadow falls on the face's upper and left edge, and the name is cut into it in a Mincho face. Returns the texture and the plate's width */
""",
    pre='', tw='t.measureText(txt).width',
    body=STONE.replace('@SEED@', '9').replace('@BASE@', '#a3a09a').replace('@DK@', '.04').replace('@GR@', '16') +
    """      const u=Math.max(2,Math.round(H*.02));t.fillStyle='rgba(40,38,34,.35)';t.fillRect(0,0,W,u);t.fillRect(0,0,u,H);t.fillStyle='rgba(255,255,250,.2)';t.fillRect(0,H-u,W,u);t.fillRect(W-u,0,u,H);
      t.textAlign='center';t.textBaseline='middle';const X=W/2,Y=H*.53,o=Math.max(1,H*.012);""" +
    CARVE.replace('@LIP@', '#dcd9d1').replace('@INK@', '#36342f') + '\n',
    frame=dict(m='.008', d='.006', c='#97948d'),
    mat='roughness:.9', emi='.8',
)

V[2] = dict(
    comment="""    /* the 扁額's face, a cast bronze plate: a canvas at the plate's own aspect (h tall, at least w0 wide), 192 px for its height, mipmapped and anisotropic, so the letters keep their shape and stay sharp;
       a long name widens the plate (up to wMax) rather than squeezing the glyphs, and only past that is the type set smaller. A dark green-black ground brushed along its length (a fixed pattern),
       darker toward its edges, a thin brass line inside the rim, the name raised in gold in a Mincho face. Returns the texture and the plate's width */
""",
    pre='', tw='t.measureText(txt).width',
    body="""      let r=3;const rn=()=>(r=r*16807%2147483647)/2147483647;t.fillStyle='#2e382f';t.fillRect(0,0,W,H);
      {const d=t.getImageData(0,0,W,H),p=d.data,row=[];for(let y=0;y<H;y++)row.push((rn()-.5)*10);for(let i=0;i<p.length;i+=4){const k=row[(i/4/W)|0]+(rn()-.5)*6;p[i]+=k;p[i+1]+=k;p[i+2]+=k}t.putImageData(d,0,0)}
      {const g=t.createRadialGradient(W/2,H/2,H*.3,W/2,H/2,W*.62);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.4)');t.fillStyle=g;t.fillRect(0,0,W,H)}
      t.strokeStyle='#b8913f';t.lineWidth=H*.022;t.strokeRect(H*.05,H*.05,W-H*.1,H-H*.1);
      t.textAlign='center';t.textBaseline='middle';const X=W/2,Y=H*.53,o=Math.max(1,H*.012),g=t.createLinearGradient(0,Y-fs*.5,0,Y+fs*.5);g.addColorStop(0,'#f2d681');g.addColorStop(1,'#b0862f');
      t.fillStyle='#f6e6b0';t.fillText(txt,X-o*.5,Y-o*.5);t.fillStyle='#0d110d';t.fillText(txt,X+o,Y+o*1.4);t.fillStyle=g;t.fillText(txt,X,Y);
""",
    frame=dict(m='.004', d='.0045', c='#a8843e'),
    bolts=True,
    mat='roughness:.45', emi='.85',
)

V[3] = dict(
    comment="""    /* the 扁額's face, a wooden board: a canvas at the plate's own aspect (h tall, at least w0 wide), 192 px for its height, mipmapped and anisotropic, so the letters keep their shape and stay sharp;
       a long name widens the plate (up to wMax) rather than squeezing the glyphs, and only past that is the type set smaller. The grain is long wavy lines from a fixed seed (no random stream),
       the board a little darker at its top and bottom edge, the name in black in a Mincho face. Returns the texture and the plate's width */
""",
    pre='', tw='t.measureText(txt).width',
    body="""      let r=5;const rn=()=>(r=r*16807%2147483647)/2147483647;t.fillStyle='#c39a63';t.fillRect(0,0,W,H);
      for(let i=0;i<40;i++){const y0=rn()*H,a=1+rn()*4,f=(2+rn()*5)*Math.PI/W,ph=rn()*6.3;t.strokeStyle=rn()<.7?`rgba(105,64,30,${.16+rn()*.3})`:`rgba(240,210,160,${.14+rn()*.2})`;t.lineWidth=.8+rn()*2.6;
        t.beginPath();for(let x=0;x<=W+8;x+=8){const y=y0+a*Math.sin(x*f+ph)+a*.5*Math.sin(x*f*2.7+ph*1.3);x?t.lineTo(x,y):t.moveTo(x,y)}t.stroke()}
      {const g=t.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(70,40,15,.28)');g.addColorStop(.18,'rgba(70,40,15,0)');g.addColorStop(.82,'rgba(70,40,15,0)');g.addColorStop(1,'rgba(70,40,15,.32)');t.fillStyle=g;t.fillRect(0,0,W,H)}
      t.textAlign='center';t.textBaseline='middle';t.fillStyle='#1b130c';t.fillText(txt,W/2,H*.53);
""",
    frame=dict(m='.008', d='.006', c='#6a4527'),
    mat='roughness:.8', emi='.85',
)

V[4] = dict(
    comment="""    /* the 扁額's face, an old stone plate as on a Meiji or Taishō portal: a canvas at the plate's own aspect (h tall, at least w0 wide), 192 px for its height, mipmapped and anisotropic;
       a long name widens the plate (up to wMax) rather than squeezing the glyphs, and only past that is the type set smaller. Weathered stone (a fixed speckle and a few darker stains, no random stream),
       a groove just inside the frame, the name cut in a Mincho face and read from right to left, its characters set a little apart. Returns the texture and the plate's width */
""",
    pre='const s=[...txt].reverse(),tw=()=>s.reduce((a,ch)=>a+t.measureText(ch).width,0)+t.measureText(\'一\').width*.14*(s.length-1);',
    tw='tw()',
    body=STONE.replace('@SEED@', '11').replace('@BASE@', '#a1998b').replace('@DK@', '.06').replace('@GR@', '22') +
    """      for(let i=0;i<12;i++){const x=rn()*W,y=rn()*H,R=H*(.2+rn()*.5),g=t.createRadialGradient(x,y,0,x,y,R);g.addColorStop(0,'rgba(70,62,50,.16)');g.addColorStop(1,'rgba(70,62,50,0)');t.fillStyle=g;t.fillRect(x-R,y-R,2*R,2*R)}
      {const e=H*.08,l=H*.022;t.lineWidth=l;t.strokeStyle='rgba(235,230,220,.4)';t.strokeRect(e+l*.6,e+l*.6,W-2*e,H-2*e);t.strokeStyle='rgba(45,40,34,.6)';t.strokeRect(e,e,W-2*e,H-2*e)}
      t.textAlign='center';t.textBaseline='middle';const Y=H*.53,o=Math.max(1,H*.012),gap=t.measureText('一').width*.14,line=(dx,dy)=>{let X=(W-tw())/2;s.forEach(ch=>{const cw=t.measureText(ch).width;t.fillText(ch,X+cw/2+dx,Y+dy);X+=cw+gap})};
      t.fillStyle='#d9d3c6';line(o*.6,o);t.fillStyle='#2b2723';line(0,0);
""",
    frame=dict(m='.008', d='.010', c='#726b60'),
    mat='roughness:.95', emi='.8',
)


def tex_code(v):
    body = v['body'].replace('@DRAW(o*.6,o)@', 't.fillText(txt,X+o*.6,Y+o);').replace('@DRAW(0,0)@', 't.fillText(txt,X,Y);')
    return v['comment'] + HEAD.replace('@PRE@', v['pre']).replace('@TW@', v['tw']) + body + TAIL


def mesh_code(v):
    f = v['frame']
    head = (
        """      parts.filter(p=>p[0]==='plaque').forEach(([,q])=>{const {x:tx,w}=plaqueTex(tunName(k),q.w,q.h,q.wMax),pm=new THREE.MeshStandardMaterial({map:tx,""" + v['mat'] +
        """,emissive:night?'#ffffff':'#000000',emissiveMap:night?tx:null,emissiveIntensity:night?""" + v['emi'] + """:0});
        const m=new THREE.Mesh(F(new THREE.PlaneGeometry(w,q.h).translate(0,q.y,q.o+.003)),pm);m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;parent.add(m);
        /* the frame: four bars round the plate (no board behind it), from .012 inside the headwall's face to """ + f['d'] + """ in front of it, so the face (at .003) sits in it; the bars meet the face's edges, overlap no face */
        /* at night the frame is lit a little by its own colour, as the face is, so plate and frame read as one piece in the blue light */
        const fo=c=>night?{emissive:c,emissiveIntensity:.45}:{},M=""" + f['m'] + """,y0=q.y-q.h/2,y1=q.y+q.h/2,gs=[[-w/2-M,w/2+M,y1,y1+M],[-w/2-M,w/2+M,y0-M,y0],[-w/2-M,-w/2,y0,y1],[w/2,w/2+M,y0,y1]].map(([u0,u1,a,b])=>F(bx(u0,u1,a,b,q.o-.012,q.o+""" + f['d'] + """)));
""")
    if v.get('bolts'):
        head += """        /* a brass bolt at each corner of the face, its head just in front of it */
        const bo=[-1,1].flatMap(sx=>[-1,1].map(sy=>F(new THREE.CylinderGeometry(.0024,.0024,.002,12).rotateX(Math.PI/2).translate(sx*(w/2-.0055),q.y+sy*(q.h/2-.0055),q.o+.0041))));
        if(parent===world){gs.forEach(b=>put(b,'""" + f['c'] + """',fo('""" + f['c'] + """')));bo.forEach(b=>put(b,'#c9a55a',fo('#c9a55a')))}else{parent.add(new THREE.Mesh(BGU.mergeGeometries(gs,false),mat('""" + f['c'] + """',fo('""" + f['c'] + """'))));parent.add(new THREE.Mesh(BGU.mergeGeometries(bo,false),mat('#c9a55a',fo('#c9a55a'))))}})};"""
    else:
        head += """        if(parent===world)gs.forEach(b=>put(b,'""" + f['c'] + """',fo('""" + f['c'] + """')));else parent.add(new THREE.Mesh(BGU.mergeGeometries(gs,false),mat('""" + f['c'] + """',fo('""" + f['c'] + """'))))})};"""
    return head


def edits(n):
    v = V[n]
    return [(TEX_OLD, tex_code(v)), (MESH_OLD, mesh_code(v)), (EMIT_OLD, EMIT_NEW), (EMIT2_OLD, EMIT2_NEW)]


def apply(src, n):
    src = FS.apply(src)
    for i, (old, new) in enumerate(edits(n)):
        c = src.count(old)
        if c != 1:
            sys.exit(f'variant {n} edit {i}: anchor found {c} times (need 1): {old[:80]!r}')
        src = src.replace(old, new)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, choices=sorted(V), required=True)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    out = apply(src, a.variant)
    if a.check:
        print(f'ok: variant {a.variant}: {len(FS.EDITS)} + {len(edits(a.variant))} edits, every anchor found once')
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
