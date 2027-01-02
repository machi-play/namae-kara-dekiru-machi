#!/usr/bin/env python3
"""[stationbin] 駅: the recycling bin beside the platform-end vending machine, on 案3 「ホームの端に1台」 of fix_station_vend.py
(later_list 389: 「リサイクルボックスがいまいち」; the user: 「変に目立たせないでよかったから単に現在の案に穴があったらよかっただけだった」).

  python3 fix_station_bin.py [--variant N] [--src index.html] -o OUT   案3 of fix_station_vend.py with the holed bin, variant N (OUT must not be in the app's folder)
  python3 fix_station_bin.py --check [--src index.html]                only verify the anchors (案3's on the source, the bin's on 案3's output); writes nothing

案3 as it is puts a plain grey box (.032 x .066 x .034) with a lid slab beside the machine, and two flat dark discs on its front for the
inlets. Here the box stays as it is (size, colour, lid, place); only the discs become real round inlets: the front is a 3 mm panel with two
holes .0062 in radius cut through it (the box behind it has no front face), each hole lined by a dark tube that ends in a darker bottom
1.4 cm in, and ringed by a thin raised rim (1.1 mm wide, 1.5 mm proud) a shade darker than the box. The holes sit .0078 either side of the
middle, at the discs' height; they are a little smaller than the discs (.0075) so that the rims stay on the front. No coplanar faces;
never lit; no draws from the town's random stream.

  --variant 1  the holed bin as above (the default).  Ref: 駅のホームの自販機横の灰色のリサイクルボックス
  --variant 2-4  the same bin with a marking under the inlets that says what it is (later_list: 「リサイクルボックスの下にリサイクルボックスということを
               表す表示を入れる案を案２～４で作って」). Every marking is made of thin plates LT (0.8 mm) thick standing on the front below the rims, their faces
               a canvas drawn in the app's font (Zen Maru Gothic, redrawn once its glyphs are in); never lit.
  --variant 2  a white plate under each inlet, dark letters in two lines: 「かん／びん」 and 「ペット／ボトル」.
               Ref: JR東日本の駅のホームのリサイクルボックス（投入口の下の白い表示）
  --variant 3  one navy band across the front under the inlets: the three chasing arrows of the recycling mark and 「リサイクル」 in white.
               Ref: 駅や公共施設のリサイクルボックスの「リサイクル」の帯
  --variant 4  colour-coded plates, one under each inlet: blue for cans and bottles (a can and a bottle, 「かん／びん」), orange for PET
               (a PET bottle, 「ペット／ボトル」), the pictures and letters in white.  Ref: 飲料メーカーの自販機横の色分けされたリサイクルボックス
The script never writes into the app's folder; give -o.
"""
import argparse, hashlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fix_station_vend as F

APPDIR = os.path.realpath('/home/user/name-town')

# 案3's bin, as fix_station_vend.py writes it (the last helper of its block)
A_HELP = F.HELPERS[F.HELPERS.index("            /* リサイクルボックス"):]

NEW_HELP = r"""            /* リサイクルボックス: a low box with a lid and two round inlets (cans, bottles) on its front. The front is a panel FT thick with the two holes cut through it
               (the box behind it has no front face); each hole is lined by a dark tube HD deep that ends in a darker bottom, and ringed by a thin raised rim */
            svBin=(px,py,pz,ry,col)=>{const G=new THREE.Group();G.position.set(px,py,pz);G.rotation.y=ry;g.add(G);const w=.032,h=.066,d=.034,FT=.003,HR=.0062,RR=.0073,HX=.0078,HY=h-.017,HD=.014,
                bm=mat(col,{roughness:.55}),rm=mat('#59636c',{roughness:.5}),tm=mat('#23262a',{flatShading:false,side:THREE.BackSide}),em=mat('#141619'),
                hole=(s,x,y)=>{const p=new THREE.Path();p.absarc(x,y,HR,0,Math.PI*2,true);s.holes.push(p);return s},X=(s,dp)=>new THREE.ExtrudeGeometry(s,{depth:dp,bevelEnabled:false,curveSegments:20});
              const bx=new THREE.BoxGeometry(w,h,d-FT).translate(0,h/2,-FT/2);bx.clearGroups();[0,1,2,3,5].forEach(i=>bx.addGroup(i*6,6,0));
              const fr=new THREE.Shape();fr.moveTo(-w/2,0);fr.lineTo(w/2,0);fr.lineTo(w/2,h);fr.lineTo(-w/2,h);fr.closePath();
              const ps=[new THREE.Mesh(bx,[bm]),new THREE.Mesh(X(hole(hole(fr,-HX,HY),HX,HY),FT).translate(0,0,d/2-FT),bm),new THREE.Mesh(new THREE.BoxGeometry(w+.006,.006,d+.006).translate(0,h+.001,0),bm)];
              [-HX,HX].forEach(x=>{const r=new THREE.Shape();r.absarc(0,0,RR,0,Math.PI*2,false);
                ps.push(new THREE.Mesh(X(hole(r,0,0),.0015).translate(x,HY,d/2),rm),new THREE.Mesh(new THREE.CylinderGeometry(HR,HR,HD,24,1,true).rotateX(Math.PI/2).translate(x,HY,d/2-FT-HD/2),tm),
                  new THREE.Mesh(new THREE.CircleGeometry(HR,24).translate(x,HY,d/2-FT-HD),em))});
              ps.forEach(m=>{m.castShadow=true;G.add(m)})};
"""


# the bin's last line: the markings of variants 2-4 go in front of it
A_LAST = "              ps.forEach(m=>{m.castShadow=true;G.add(m)})};\n"
assert NEW_HELP.count(A_LAST) == 1

# lab(): a plate lw x lh centred at (x, y) on the front, LT proud of the front panel; its face is a canvas (24000 px a unit) painted by draw(k,W,H), txt the glyphs it needs
LAB_HELP = r"""              /* the marking under the inlets: thin plates LT thick standing on the front (below the rims), each face a canvas in the app's font, redrawn once its glyphs are in */
              const LT=.0008,LF='"Zen Maru Gothic","Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP",sans-serif',
                lab=(x,y,lw,lh,edge,draw,txt)=>{const c=document.createElement('canvas');c.width=Math.round(lw*24000);c.height=Math.round(lh*24000);const k=c.getContext('2d'),tx=new THREE.CanvasTexture(c);
                  tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const paint=()=>{k.clearRect(0,0,c.width,c.height);draw(k,c.width,c.height);tx.needsUpdate=true};paint();
                  if(document.fonts&&document.fonts.load)document.fonts.load(`900 64px "Zen Maru Gothic"`,txt).then(paint,()=>{});
                  const pe=mat(edge,{roughness:.6});ps.push(new THREE.Mesh(new THREE.BoxGeometry(lw,lh,LT).translate(x,y,d/2+LT/2),[pe,pe,pe,pe,new THREE.MeshStandardMaterial({map:tx,roughness:.6,metalness:0}),pe]))},
                /* one line of letters centred at (cx,cy), size sz, shrunk to fit mw */
                say=(k,t,cx,cy,sz,mw,col)=>{k.font=`900 ${sz}px ${LF}`;const tw=k.measureText(t).width;if(tw>mw)k.font=`900 ${sz*mw/tw}px ${LF}`;k.fillStyle=col;k.textAlign='center';k.textBaseline='middle';k.fillText(t,cx,cy)},
                plate=(k,W,H,col)=>{k.fillStyle=col;k.fillRect(0,0,W,H)};
"""
LABELS = {
    2: r"""              /* 案2: a white plate under each inlet, dark letters in two lines */
              [[-HX,'かん','びん'],[HX,'ペット','ボトル']].forEach(([x,a,b])=>lab(x,.0285,.0128,.0165,'#e9ecee',(k,W,H)=>{plate(k,W,H,'#f7f8f6');k.strokeStyle='#b9bec2';k.lineWidth=W*.03;k.strokeRect(W*.04,H*.04,W*.92,H*.92);
                say(k,a,W/2,H*.3,H*.36,W*.86,'#202326');say(k,b,W/2,H*.72,H*.36,W*.86,'#202326')},a+b));
""",
    3: r"""              /* 案3: one navy band across the front under the inlets, the three chasing arrows of the recycling mark and 「リサイクル」 in white */
              lab(0,.0235,.029,.027,'#1f3657',(k,W,H)=>{plate(k,W,H,'#24406a');const cx=W/2,cy=H*.33,R=H*.2,lw=R*.36;k.strokeStyle=k.fillStyle='#ffffff';k.lineWidth=lw;k.lineCap='round';
                for(let i=0;i<3;i++){const a0=-Math.PI/2+i*2*Math.PI/3,a1=a0+2*Math.PI/3,P=a=>[cx+R*Math.cos(a),cy+R*Math.sin(a)],[x0,y0]=P(a0+.32),[x1,y1]=P(a1-.62),[xt,yt]=P(a1-.3),
                    ux=(xt-x1)/Math.hypot(xt-x1,yt-y1),uy=(yt-y1)/Math.hypot(xt-x1,yt-y1);
                  k.beginPath();k.moveTo(x0,y0);k.lineTo(x1,y1);k.stroke();k.beginPath();k.moveTo(xt+ux*lw*.4,yt+uy*lw*.4);k.lineTo(x1-uy*lw*1.25,y1+ux*lw*1.25);k.lineTo(x1+uy*lw*1.25,y1-ux*lw*1.25);k.closePath();k.fill()}
                say(k,'リサイクル',W/2,H*.78,H*.3,W*.9,'#ffffff')},'リサイクル');
""",
    4: r"""              /* 案4: colour-coded plates, one under each inlet: blue for cans and bottles, orange for PET; a white picture over white letters */
              const can=(k,cx,cy,s,col)=>{k.fillRect(cx-s*.32,cy-s*.5,s*.64,s);k.fillStyle=col;k.fillRect(cx-s*.32,cy-s*.36,s*.64,s*.05);k.fillRect(cx-s*.32,cy+s*.31,s*.64,s*.05);k.fillStyle='#ffffff'},
                pet=(k,cx,cy,s)=>{k.beginPath();k.moveTo(cx-s*.13,cy-s*.5);k.lineTo(cx+s*.13,cy-s*.5);k.lineTo(cx+s*.13,cy-s*.36);k.lineTo(cx+s*.3,cy-s*.16);k.lineTo(cx+s*.3,cy+s*.5);
                  k.lineTo(cx-s*.3,cy+s*.5);k.lineTo(cx-s*.3,cy-s*.16);k.lineTo(cx-s*.13,cy-s*.36);k.closePath();k.fill()};
              [[-HX,'#2f6fb5','#285f9c','かん','びん',(k,W,H)=>{can(k,W*.29,H*.25,W*.5,'#2f6fb5');pet(k,W*.71,H*.25,W*.5)}],[HX,'#e8892a','#c97420','ペット','ボトル',(k,W,H)=>pet(k,W/2,H*.25,W*.6)]].forEach(([x,col,edge,a,b,pic])=>
                lab(x,.0235,.0128,.027,edge,(k,W,H)=>{plate(k,W,H,col);k.fillStyle='#ffffff';pic(k,W,H);say(k,a,W/2,H*.6,W*.36,W*.86,'#ffffff');say(k,b,W/2,H*.81,W*.36,W*.86,'#ffffff')},a+b));
""",
}
VARIANTS = (1, 2, 3, 4)


def help_for(v):
    """the bin helper of variant v (1: the holed bin as it is; 2-4 with the marking under the inlets)"""
    return NEW_HELP if v == 1 else NEW_HELP.replace(A_LAST, LAB_HELP + LABELS[v] + A_LAST)


def bin_edits(v):
    return [(A_HELP, help_for(v))]


def page_edits():
    """the comparison page: window.__SVV 0 = the app as it is, 1 = 案3 with the holed bin, 2-4 the same with a marking under the inlets"""
    marks = "".join("              if(SV===%d){\n%s              }\n" % (k, LABELS[k]) for k in VARIANTS[1:])
    blk = ("        /* [stationbin] 案3 of [stationvend] with the holed recycling bin (this page: window.__SVV; 0 = the app as it is, 1 = 案3 with the holed bin, 2-4 with a marking) */\n"
           "        {const SV=window.__SVV|0;if(SV){" + F.HELPERS.replace(A_HELP, NEW_HELP.replace(A_LAST, LAB_HELP + marks + A_LAST)) + F.RUNS[3] + F.MACH[3] + "          svPave()}}\n")
    return [(a, b) for a, b in F.edits(None, page=True) if a in (F.A_STRIP, F.A_VEND)] + [(F.A_LAMPS, blk + F.A_LAMPS)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=F.MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=1)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    anchors = {x for x, _ in F.edits(3)}
    bad = [(x[:80], t.count(x)) for x in sorted(anchors) if t.count(x) != 1]
    for x, y in F.edits(3):
        t = t.replace(x, y)
    bad += [('bin: ' + x[:74], t.count(x)) for x, _ in bin_edits(a.variant) if t.count(x) != 1]
    if bad:
        for b in bad:
            print('anchor not exactly once:', b)
        sys.exit(1)
    if a.check:
        print('check ok: %d anchors (案3) on the source, %d (bin) on 案3, each exactly once' % (len(anchors), len(bin_edits(a.variant))))
        return
    if not a.out:
        sys.exit('give -o OUT (never the app)')
    out = os.path.realpath(a.out)
    if out == APPDIR or out.startswith(APPDIR + os.sep):
        sys.exit('refusing to write into the app folder (%s): give -o with another path' % APPDIR)
    for x, y in bin_edits(a.variant):
        t = t.replace(x, y)
    open(out, 'w', encoding='utf-8').write(t)
    print('案3 + holed bin, variant', a.variant, 'wrote', out, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()
