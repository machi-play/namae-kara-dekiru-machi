#!/usr/bin/env python3
"""[stationclear] the station house's two front windows and its platform-side door are clear glass onto the real hall
(「駅の窓とホーム側のドアだけど、せっかく中を作りこんでるんだから、透明にしてみて」).

  python3 fix_stationclear.py --src IN -o OUT      write the patched app (never under /home/user/name-town)
  python3 fix_stationclear.py --src IN --check     only verify that every anchor occurs exactly once; writes nothing

What was there: the front doors were clear glass onto a built hall, but the hall was only 5 m wide (half width .25) inside a solid house:
the two front windows (at x = +-.29) were opaque panes on solid wall blocks, and the back door's leaves were opaque panes on the solid
6 cm back wall.
What the fix does:
  windows   the hall is widened to the house's side walls (half width .36, the side walls 3 cm thick), so both windows open into the hall
            itself; their openings are cut through the 2 cm front wall (the wall is built round them, so the reveals are closed), and the
            panes are the doors' clear glass. With the walls move: the ticket machines and the fare map (on the left wall, now seen
            through the left window), the gates (still 6 cm off the left wall), the ceiling lights (longer); the ticket window's counter
            is longer, so the gates and the counter still close the hall from wall to wall.
  back door an opening through the back wall and the hall's back wall (both built round it: closed reveals in the wall's colour, the
            hall's floor running through), and clear glass in the two leaves, facing the platform: from the platform one looks into the
            hall, from the forecourt through the hall to the platform.
  night     the clear glass has no light of its own: at dusk and at night it shows the lit hall. The opaque lit panes (which the night
            pass could switch off) are gone, so nothing is left to glow in an opening.
Outside, the house is unchanged but for the glass. No random draw is added, removed or moved.
"""
import argparse, hashlib, pathlib, sys

R = [
    # the hall's size, and the openings shared by the walls and the fittings
    ("const LBX=.25,LBZ=FZ-.3,LBY=.33,LBO=[.15,FL+.212];",
     "const LBX=.36,LBZ=FZ-.3,LBY=.33,LBO=[.15,FL+.212],/* [stationclear] the hall reaches the side walls (3 cm thick), so the front windows open into it: "
     "LBW a window's opening (centre x, width, foot, height), LBD the back door's (centre x, width, height above the floor) */LBW=[.29,.11,FL+.095,.11],LBD=[-.15,.17,.2];"),
    # the back wall, built round the back door's opening
    ("B(W,WT-.03,LBZ-(SZ-D/2),wall,0,.03,(SZ-D/2+LBZ)/2);[-1,1].forEach(s=>{",
     "{const bz=LBZ-(SZ-D/2),zc=(SZ-D/2+LBZ)/2,xa=LBD[0]-LBD[1]/2,xb=LBD[0]+LBD[1]/2,yt=FL+LBD[2];/* [stationclear] the back part in four pieces round the back door's opening */"
     "B(xa+W/2,WT-.03,bz,wall,(xa-W/2)/2,.03,zc);B(W/2-xb,WT-.03,bz,wall,(xb+W/2)/2,.03,zc);B(LBD[1],FL-.03,bz,wall,LBD[0],.03,zc);B(LBD[1],WT-yt,bz,wall,LBD[0],yt,zc)}[-1,1].forEach(s=>{"),
    # the front wall beside the doors, built round the window's opening
    ("B(LBX-LBO[0],LBY-.03,.02,wall,s*(LBX+LBO[0])/2,.03,FZ-.01)});",
     "/* [stationclear] the front wall beside the doors in four pieces round the window's opening */const [wx,ww,wy,wh]=LBW,xi=wx-ww/2,xo=wx+ww/2;"
     "B(xi-LBO[0],LBY-.03,.02,wall,s*(xi+LBO[0])/2,.03,FZ-.01);B(LBX-xo,LBY-.03,.02,wall,s*(LBX+xo)/2,.03,FZ-.01);B(ww,wy-.03,.02,wall,s*wx,.03,FZ-.01);B(ww,LBY-wy-wh,.02,wall,s*wx,wy+wh,FZ-.01)});"),
    # the opaque pane is no longer used
    ("/* a window pane the night pass may switch off like the app's other windows (same colour, material and draw order as the three panes it replaces) */\n"
     "          const sfPane=(n,w,h,px,py,pz,day='#9fb8c9')=>sfTag(add(new THREE.BoxGeometry(w,h,.004),lit?winLit:day,px,py,pz,lit?emis:{roughness:.15,metalness:.1},false),n);\n", ""),
    # the windows: clear glass
    ("/* windows: aluminium frames, a mullion, a sill; the panes are the app's own lit windows */\n"
     "            [-1,1].forEach(s=>{const wx=s*.29,wy=FL+.095,ww=.11,wh=.11;sfPane('window',ww,wh,wx,wy+wh/2,FZ+.002);",
     "/* windows: aluminium frames, a mullion, a sill; [stationclear] the panes are the doors' clear glass over openings into the hall */\n"
     "            [-1,1].forEach(s=>{const wx=s*LBW[0],ww=LBW[1],wy=LBW[2],wh=LBW[3];sfGlass('window',ww,wh,wx,wy+wh/2,FZ+.002);"),
    # the hall's back wall round the door, the floor through the opening
    ("L('hall wall',LBX*2,LBY-.004-F0,.004,'#efe8dc',0,F0,LBZ+.002);",
     "{const xa=LBD[0]-LBD[1]/2,xb=LBD[0]+LBD[1]/2,yt=FL+LBD[2];/* [stationclear] the back wall in three pieces round the back door's opening, the floor running on through it to the door */"
     "L('hall wall',xa+LBX,LBY-.004-F0,.004,'#efe8dc',(xa-LBX)/2,F0,LBZ+.002);L('hall wall',LBX-xb,LBY-.004-F0,.004,'#efe8dc',(xb+LBX)/2,F0,LBZ+.002);L('hall wall',LBD[1],LBY-.004-yt,.004,'#efe8dc',LBD[0],yt,LBZ+.002);"
     "L('hall floor',LBD[1],.004,LBZ-(SZ-D/2),'#d9d3c7',LBD[0],FL,(SZ-D/2+LBZ)/2)}"),
    ("sB('hall light',.36,.003,.012,", "sB('hall light',.58,.003,.012,"),
    ("GX=[-.19,-.105,-.02];", "GX=[-.30,-.215,-.13]/* [stationclear] with the left wall */;"),
    ("L('ticket window',.17,.1,.03,'#c9cfd6',WX,F0,WZ,.4);L('ticket window',.176,.006,.036,'#b98d5e',WX,F0+.1,WZ,.4);[-1,1].forEach(s=>L('ticket window',.004,.064,.004,'#aeb4bb',WX+s*.082,F0+.106,WZ,.4));L('ticket window',.168,.004,.004,'#aeb4bb',WX,F0+.17,WZ,.4);",
     "/* [stationclear] a longer counter: from the gates to 5 cm off the right wall, as before */L('ticket window',.39,.1,.03,'#c9cfd6',WX,F0,WZ,.4);L('ticket window',.396,.006,.036,'#b98d5e',WX,F0+.1,WZ,.4);[-1,1].forEach(s=>L('ticket window',.004,.064,.004,'#aeb4bb',WX+s*.192,F0+.106,WZ,.4));L('ticket window',.388,.004,.004,'#aeb4bb',WX,F0+.17,WZ,.4);"),
    # the back door's leaves: clear glass facing the platform
    ("{const DX=-.15,GL=lit?winLit:'#bcd0dc',GO=lit?Object.assign({},emis,{name:'lamp'}):{roughness:.12,metalness:.15},pane=(w,h,px,py,pz)=>sAdd('back door glass',new THREE.BoxGeometry(w,h,.002),GL,px,py+h/2,pz,GO,false);const OW=.17,OH=.2,",
     "{const DX=LBD[0],/* [stationclear] clear glass (the front doors'), turned to face the platform, over the opening into the hall */pane=(w,h,px,py,pz)=>{sfGlass('back door glass',w,h,px,py+h/2,pz).rotation.y=Math.PI};const OW=LBD[1],OH=LBD[2],"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = pathlib.Path(a.src).read_text(encoding='utf8')
    print('src', a.src, 'md5', hashlib.md5(t.encode('utf8')).hexdigest())
    bad = ['%dx %s' % (t.count(o), o[:60]) for o, _ in R if t.count(o) != 1]
    if bad:
        sys.exit('anchors not exactly once: ' + ' | '.join(bad))
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(R))
        return
    if not a.out:
        sys.exit('-o OUT needed')
    out = pathlib.Path(a.out).resolve()
    if str(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in R:
        t = t.replace(o, n)
    out.write_text(t, encoding='utf8')
    print('wrote', out)


if __name__ == '__main__':
    main()
