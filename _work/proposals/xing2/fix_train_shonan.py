#!/usr/bin/env python3
"""fix_train_shonan: the 165-series train (fix_train165) in 湘南色 (緑2号 + 黄かん色) instead of red and cream.  A variant to compare, not part of the train package.

Order:  main -> main_rail_xing_fix_rebased.py -> fix_xing2.py -> fix_train165.py -> fix_train_shonan.py
usage:  fix_train_shonan.py IN.html OUT.html        write OUT  (also:  IN.html -o OUT.html)
        fix_train_shonan.py --check IN.html         check every anchor occurs exactly once, write nothing

Layout (165系, after ja.wikipedia 「湘南色」「国鉄165系電車」):
 - side: green (緑2号) on the lower body, orange (黄かん色) on the window band, green again above the windows (幕板) up to the roof edge
 - front: the lower body's green carried round onto the front in a straight line under the front windows (165系: no notch at the gangway,
   unlike 113系), and the front above it orange, the roof headlight's housing included (165系: 「上部もオレンジ」)
 - the gangway door: green below the front's band line, orange above (its split moved from .159 onto the front's line .162); the front's orange band box starts .002 higher (.164), over the cap's orange, so no faces share a plane
 - the crew door (side, by the cab) follows the side's bands: green / orange / green, as three boxes side by side on the frame layer (no overlap)
 - the car-end cap is split in two flat fans along the band line (.162): orange above, green below; the same plane, an edge shared, no overlap
No new meshes: the colours ride in the train's existing merged vertex-coloured mesh.
"""
import sys
GRN, ORG = '#25633a', '#ec7b14'
P = [
    # the two livery colours: RED (body colour 1) becomes 緑2号, CRM (body colour 2) becomes 黄かん色
    ("const RED='#b2343d',CRM='#efe3bd',",
     "/* [shonan] 湘南色: RED holds 緑2号 (lower body, 幕板, roof edge), CRM 黄かん色 (window band, the front's upper part) */const RED='%s',CRM='%s'," % (GRN, ORG)),
    # the car-end cap gets a second colour above the band line
    ("cap:RED,", "cap:RED,capTop:CRM,capY:.162,"),
    # the cap: two flat fans split along y=capY (orange above, green below) instead of one fan
    ("const c=[s.x,YB+(.17-YB)*s.h,0],r2=V3_(s.x-(s.x>cxc?1:-1),.17,0);for(let k=0;k<ring.length;k++)tri('b',c,ring[k],ring[(k+1)%ring.length],capCol,r2)",
     "const r2=V3_(s.x-(s.x>cxc?1:-1),.17,0),yS=YB+(V.capY-YB)*s.h,fan=(R,cy,col)=>{const c=[s.x,YB+(cy-YB)*s.h,0];for(let k=0;k<R.length;k++)tri('b',c,R[k],R[(k+1)%R.length],col,r2)};"
     "/* [shonan] lower and upper part of the cap, split along the band line */fan(ring.filter(p=>p[1]<=yS+1e-9),(YB+V.capY)/2,capCol);fan(ring.filter(p=>p[1]>=yS-1e-9),(V.capY+.2736)/2,V.capTop)"),
    # the crew door follows the bands
    ("bxS('b',Math.min(a,b),Math.max(a,b),.117,.236,.0825,L1,V.crewCol);",
     "/* [shonan] the crew door in the side's bands */[[.117,.162,RED],[.162,.232,CRM],[.232,.236,RED]].forEach(([y0,y1,c])=>bxS('b',Math.min(a,b),Math.max(a,b),y0,y1,.0825,L1,c));"),
    # the front's colour line is the cap's split (.162): the gangway door's split moves onto it (was .159, a visible step), and the orange
    # window-band box on the front starts .002 higher (orange over the cap's orange), so none of its faces shares the door's split plane
    ("F('b',-.004,.0025,Y(.162),Y(.232),-zw,zw,CRM);", "F('b',-.004,.0025,Y(.164),Y(.232),-zw,zw,CRM);"),
    ("F('b',-.004,.005,Y(.118),Y(.159),-.017,.017,RED);F('b',-.004,.005,Y(.159),Y(.24),-.017,.017,CRM);",
     "F('b',-.004,.005,Y(.118),Y(.162),-.017,.017,RED);F('b',-.004,.005,Y(.162),Y(.24),-.017,.017,CRM);"),
    # the roof headlight's housing is on the orange upper front
    ("cyl('b',.0105,.02,16,'x',xf-s*.007,.268,0,RED)", "cyl('b',.0105,.02,16,'x',xf-s*.007,.268,0,CRM)"),
]


def main():
    a = sys.argv[1:]
    check = '--check' in a
    a = [x for x in a if x not in ('--check', '-o')]
    if len(a) != (1 if check else 2):
        sys.exit('usage: fix_train_shonan.py IN.html [-o] OUT.html | fix_train_shonan.py --check IN.html')
    t = open(a[0], encoding='utf-8').read()
    for i, (old, new) in enumerate(P):
        n = t.count(old)
        if n != 1:
            sys.exit('anchor %d found %d times: %r' % (i, n, old[:90]))
        t = t.replace(old, new)
    if check:
        print('ok: all %d anchors occur exactly once (nothing written)' % len(P))
        return
    open(a[1], 'w', encoding='utf-8').write(t)
    print('ok', len(P), 'replacements ->', a[1])


if __name__ == '__main__':
    main()
