#!/usr/bin/env python3
"""[stationinside] the inside of the station house, seen through its glass front doors (「中がよく分からない」「中の様子がドアに写真を張り付けたみたいに見える」).

  python3 fix_stationinside.py --variant 1|2 [--src IN] -o OUT    write the patched app (never under /home/user/name-town)
  python3 fix_stationinside.py --variant 1|2 [--src IN] --check   only verify that every anchor occurs exactly once; writes nothing

Order: main, then fix_stationpoke.py --part roof,slope (approved, merge49), then this. It touches only the front doors and the house's walls, not the
back door, so fix_stationdoor.py (the back door) stacks with it in either order:
  fix_stationpoke.py --part roof,slope -o A.html ; fix_stationinside.py --src A.html --variant N -o B.html ; fix_stationdoor.py --src B.html --variant M -o C.html
It applies to main alone too (its anchors are the same there).

What was wrong: the house was one solid box, and the "inside" was a picture painted on a plane laid on the doors' glass (sfLobby): a dark grey gradient by day,
two thin dark slivers for gates, a dark board with three amber bars, and a sky reflection over it all. It had no depth and did not move with the camera, so it
read as a photo stuck on the doors. Three grey boxes meant as gates stood inside the solid walls, never seen.

Both variants: the house is hollow behind the doors: a hall (駅のコンコース) 5 m wide, 3 m deep and 2.5 m high, built of the house's own walls (a 2 cm front wall
with the door opening, side and back walls, a slab over it), lined with a pale floor, walls and ceiling that are lit by their own ceiling lights (on by day,
warm at dusk and night), so the room shows through the doors and shifts behind the frames as the camera moves. The doors' glass is clear: a faint blue-grey tint
and a faint sheen, no picture; the transom over the doors is glass too, so the departure board shows through it. Inside, after a small local station's hall
(e.g. JR東日本's rebuilt small stations): three automatic ticket gates (自動改札機) 1.3 m in, light grey with a green stripe, a dark lid with the blue IC-card
reader, a small lit display facing the doors and half-closed flaps; two ticket machines (券売機) on the left wall under a lit fare map (運賃表); the ticket
window (窓口) on the right, a counter with a wooden top under its green sign; a departure board (発車標) with amber lines hanging over the gates. All boxes
and three canvas faces; nothing in the hall casts or takes shadows (it is lit by its own lights).

  1 明るい改札   the hall as above.
  2 案1＋人      as 1, with people: one at the ticket machines, one at the gates touching a card on the reader (turning a little as they wait), and the station
                 staff (駅員, navy jacket and cap) behind the window, warmly lit by the hall.
"""
import argparse, hashlib, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')
MAIN = os.path.join(MAIN_DIR, 'index.html')

# the painted lobby picture becomes clear glass
A_GLASS = "          /* glass with a lobby behind it: the hall's back wall, ceiling lights, the ticket gates and a timetable; by day the sky's reflection lies over it, at dusk and night the hall is lit */\n          const sfLobby=(n,w,h,px,py,pz,o={})=>{const tx=sfTex(w,h,(x,W,H)=>{const day=!lit,gr=x.createLinearGradient(0,0,0,H);gr.addColorStop(0,day?'#56616b':'#f6e7c8');gr.addColorStop(.72,day?'#7d858c':'#fff3da');gr.addColorStop(.74,day?'#4a4f55':'#cfc3ad');gr.addColorStop(1,day?'#3b3f44':'#b9ad97');x.fillStyle=gr;x.fillRect(0,0,W,H);\n              x.fillStyle=day?'rgba(230,240,248,.55)':'#fffdf4';for(let q=0;q<Math.max(2,Math.round(W/H*2.2));q++){const lx=(q+.5)/Math.max(2,Math.round(W/H*2.2))*W;x.fillRect(lx-W*.05,H*.05,W*.1,H*.025)}\n              if(o.gates!==false){const n2=Math.max(2,Math.round(W/H*2.4));x.fillStyle=day?'#2d3238':'#8c8f94';for(let q=0;q<n2;q++){const gx=(q+.5)/n2*W;x.fillRect(gx-W*.022,H*.56,W*.044,H*.2);x.fillStyle=day?'#3b6d5a':'#62c49a';x.fillRect(gx-W*.012,H*.56,W*.024,H*.025);x.fillStyle=day?'#2d3238':'#8c8f94'}}\n              if(o.board!==false){x.fillStyle=day?'#2a2d31':'#3a3d42';x.fillRect(W*.62,H*.2,W*.26,H*.16);x.fillStyle=day?'#8a6a2a':'#ffb84a';for(let r=0;r<3;r++)x.fillRect(W*.64,H*(.23+r*.045),W*.18,H*.018)}\n              if(day){const rf=x.createLinearGradient(0,0,W,H);rf.addColorStop(0,'rgba(220,235,245,.55)');rf.addColorStop(.35,'rgba(200,220,235,.18)');rf.addColorStop(.36,'rgba(255,255,255,.32)');rf.addColorStop(.42,'rgba(200,220,235,.08)');rf.addColorStop(1,'rgba(160,185,205,.3)');x.fillStyle=rf;x.fillRect(0,0,W,H)}},1400);\n            const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial(Object.assign({map:tx,roughness:.12,metalness:.15,name:'lamp'},lit?{emissive:'#ffffff',emissiveMap:tx,emissiveIntensity:night?.95:.7}:{})));m.position.set(px,py,pz);m.rotation.y=o.ry||0;m.receiveShadow=true;g.add(m);return sfTag(m,n)};\n"
B_GLASS = ("          /* [stationinside] the doors' glass: clear, a faint blue-grey tint and a faint diagonal sheen (no picture), so the hall behind it (a real room) shows"
           " through and shifts behind the frames as the camera moves */\n"
           "          const sfGlass=(n,w,h,px,py,pz)=>{const tx=sfTex(w,h,(x,W,H)=>{const rf=x.createLinearGradient(0,0,W,H);rf.addColorStop(0,'rgba(255,255,255,.55)');"
           "rf.addColorStop(.3,'rgba(255,255,255,.12)');rf.addColorStop(.33,'rgba(255,255,255,.5)');rf.addColorStop(.4,'rgba(255,255,255,.08)');rf.addColorStop(1,'rgba(255,255,255,.22)');"
           "x.fillStyle=rf;x.fillRect(0,0,W,H)},512);\n"
           "            const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({color:lit?'#e8e4dc':'#d6e6ef',map:tx,transparent:true,opacity:lit?.2:.5,depthWrite:false,roughness:.1,metalness:0}));"
           "m.position.set(px,py,pz);g.add(m);return sfTag(m,n)};\n")

# the house: hollow behind the doors
A_HOUSE = "const sfHouse=(wall,plinth,roof,WT=.40)=>{B(W,WT-.03,D,wall,0,.03,SZ);"
B_HOUSE = ("/* [stationinside] the hall behind the front doors: half its width LBX, its back wall's face LBZ, its ceiling LBY; the door opening in the 2 cm front wall"
           " (LBO: its half width and its top, the doors' and transom's) */\n"
           "          const LBX=.25,LBZ=FZ-.3,LBY=.33,LBO=[.15,FL+.212];\n"
           "          const sfHouse=(wall,plinth,roof,WT=.40)=>{/* [stationinside] the walls, hollow behind the doors: the back part, the parts either side of the hall,"
           " the slab over it, the front wall beside and over the door opening */"
           "B(W,WT-.03,LBZ-(SZ-D/2),wall,0,.03,(SZ-D/2+LBZ)/2);[-1,1].forEach(s=>{B(W/2-LBX,WT-.03,FZ-LBZ,wall,s*(W/2+LBX)/2,.03,(LBZ+FZ)/2);"
           "B(LBX-LBO[0],LBY-.03,.02,wall,s*(LBX+LBO[0])/2,.03,FZ-.01)});B(2*LBX,WT-LBY,FZ-LBZ,wall,0,LBY,(LBZ+FZ)/2);B(2*LBO[0],LBY-LBO[1],.02,wall,0,LBO[1],FZ-.01);")

# the doors: the glass call, and no opaque transom pane over the doors (the glass reaches the head frame)
A_DOORS = ("sfLobby('door glass',DW,DH+TT,0,FL+(DH+TT)/2,FZ+.003);sfPane('transom',DW,TT-.008,0,FL+DH+.008+(TT-.008)/2,FZ+.0045);")
B_DOORS = ("sfGlass('door glass',DW,DH+TT,0,FL+(DH+TT)/2,FZ+.003);")

# the hall's contents, in place of the three unseen boxes inside the old solid walls
A_HALL = "          /* a ticket gate inside the door line, seen through the glass */for(let q=0;q<3;q++)B(.04,.06,.1,'#c9ced6',-.08+q*.08,.03,SZ+D/2-.06)\n"
HALL = ("          /* [stationinside] the hall (駅のコンコース) behind the doors, after a small local station's: a pale floor, walls and ceiling lit by two rows of ceiling"
        " lights (on by day, warm at dusk and night); three automatic ticket gates (自動改札機) 1.3 m in; two ticket machines (券売機) on the left wall under a lit"
        " fare map (運賃表); the ticket window (窓口) on the right; a departure board (発車標) hanging over the gates, its foot 1.45 m up, under the transom bar. Nothing here casts or takes shadows */\n"
        "          {const LI=(c,k)=>({emissive:lit?mix(c,'#ffc98a',.55):c,emissiveIntensity:k*(night?1.25:lit?.9:.3)}),"
        "L=(n,w,h,d,c,px,py,pz,k=.6,o={})=>{const m=sB(n,w,h,d,c,px,py,pz,Object.assign(LI(c,k),o),false);m.receiveShadow=false;return m},"
        "LED=c=>({emissive:c,emissiveIntensity:lit?1.2:.8,name:'lamp'}),F0=FL+.004,HZ=FZ-.02,HD=HZ-LBZ,ZC=(LBZ+HZ)/2,TXT=(w,h,bg,draw)=>sfTex(w,h,(x,W,H)=>{x.fillStyle=bg;x.fillRect(0,0,W,H);draw(x,W,H)},4096,SFG);\n"
        "            /* the room: floor (and the door opening's floor), back and side walls on it, the ceiling over them, the lights under it */\n"
        "            L('hall floor',LBX*2,.004,HD,'#d9d3c7',0,FL,ZC);L('hall floor',LBO[0]*2,.004,.018,'#d9d3c7',0,FL,HZ+.009);"
        "L('hall wall',LBX*2,LBY-.004-F0,.004,'#efe8dc',0,F0,LBZ+.002);[-1,1].forEach(s=>L('hall wall',.004,LBY-.004-F0,HD-.004,'#efe8dc',s*(LBX-.002),F0,ZC+.002));"
        "L('hall ceiling',LBX*2,.004,HD,'#f6f4ef',0,LBY-.004,ZC);"
        "[LBZ+.07,LBZ+.2].forEach(z=>sB('hall light',.36,.003,.012,'#fffaf0',0,LBY-.007,z,{emissive:'#fff2d8',emissiveIntensity:lit?(night?1.6:1.2):.7,name:'lamp'},false));\n"
        "            /* the gates: light grey bodies 1 m high, a green stripe, a dark lid with the blue IC-card reader at the entry end, a small lit display facing the doors,"
        " the flaps half closed across each lane */\n"
        "            const GZ=LBZ+.11,GL=.09,GH=.095,GX=[-.19,-.105,-.02];GX.forEach((x,i)=>{L('gate',.022,GH,GL,'#dde1e6',x,F0,GZ,.45);L('gate',.028,.012,GL-.008,'#2f9a6a',x,F0+.05,GZ,.4);"
        "L('gate',.022,.004,GL*.6,'#3a4d63',x,F0+GH,GZ+GL*.2,.4);sB('gate',.016,.002,.016,'#5cc8f0',x,F0+GH+.004,GZ+GL/2-.014,LED('#5cc8f0'),false);"
        "sB('gate',.012,.01,.002,'#7be3a3',x,F0+GH-.022,GZ+GL/2+.001,LED('#7be3a3'),false);"
        "[-1,1].forEach(s=>{if(i===0&&s<0||i===GX.length-1&&s>0)return;L('gate',.02,.028,.003,'#d9e1e8',x+s*.021,F0+.045,GZ,.5)})});\n"
        "            /* the ticket machines on the left wall, facing the room: silver, a lit screen, the coin and note slots; the fare map over them, lit from behind */\n"
        "            const MX=-LBX+.004;[.385,.425].forEach(z=>{L('ticket machine',.032,.14,.036,'#d5d9de',MX+.016,F0,z,.5);"
        "L('ticket machine',.004,.036,.026,'#2d6fb3',MX+.034,F0+.07,z,.3,LED('#6fb4f0'));L('ticket machine',.004,.012,.026,'#4a5058',MX+.034,F0+.045,z,.4)});\n"
        "            sB('fare map',.003,.06,.09,'#c9ced3',MX+.0015,F0+.155,.405,{},false);"
        "sfFace('fare map',TXT(.084,.054,'#ffffff',(x,W,H)=>{x.fillStyle='#16181c';x.font=`700 ${H*.13}px ${SFG}`;x.textAlign='center';x.textBaseline='middle';x.fillText('運賃表',W/2,H*.12);"
        "x.strokeStyle=stc;x.lineWidth=H*.05;x.beginPath();x.moveTo(W*.06,H*.55);x.lineTo(W*.94,H*.55);x.stroke();"
        "for(let q=0;q<7;q++){const px=W*(.08+q*.14);x.fillStyle=q===3?'#d8352a':'#ffffff';x.strokeStyle=q===3?'#d8352a':stc;x.lineWidth=H*.02;x.beginPath();x.arc(px,H*.55,H*.045,0,7);x.fill();x.stroke();"
        "x.fillStyle='#16181c';x.font=`700 ${H*.1}px ${SFG}`;if(q!==3)x.fillText(String(140+Math.abs(q-3)*50),px,H*.75)}}),.084,.054,MX+.0055,F0+.185,.405,Math.PI/2,lit?(night?.9:.7):.45);\n"
        "            /* the ticket window: a counter with a wooden top, the frame of its glass screen, its green sign */\n"
        "            const WX=.115,WZ=GZ+.005;L('ticket window',.17,.1,.03,'#c9cfd6',WX,F0,WZ,.4);L('ticket window',.176,.006,.036,'#b98d5e',WX,F0+.1,WZ,.4);"
        "[-1,1].forEach(s=>L('ticket window',.004,.064,.004,'#aeb4bb',WX+s*.082,F0+.106,WZ,.4));L('ticket window',.168,.004,.004,'#aeb4bb',WX,F0+.17,WZ,.4);"
        "L('ticket window',.06,.02,.004,'#2f7d5b',WX,F0+.174,WZ,.3);"
        "sfFace('ticket window',TXT(.056,.016,'#2f7d5b',(x,W,H)=>{x.fillStyle='#ffffff';x.font=`700 ${H*.7}px ${SFG}`;x.textAlign='center';x.textBaseline='middle';x.fillText('窓口',W/2,H*.54)}),"
        ".056,.016,WX,F0+.184,WZ+.0045,0,lit?(night?.9:.7):.4);\n"
        "            /* the departure board over the gates: black, two lines of amber lettering, the train's kind in its colour; on two rods from the ceiling */\n"
        "            const BW=.15,BH=.034,BY=F0+.145,BX=GX[1],BZ0=GZ;L('departure board',BW+.008,BH+.008,.012,'#1d2024',BX,BY-.004,BZ0,.1);"
        "[-1,1].forEach(s=>sRod('departure board',BX+s*.06,BY+BH+.004,BZ0,BX+s*.06,LBY-.004,BZ0,.0015,'#8a9098'));"
        "sfFace('departure board',TXT(BW,BH,'#101215',(x,W,H)=>{x.font=`700 ${H*.3}px ${SFG}`;x.textBaseline='middle';"
        "[['普通','#7be37b','上り','10:12'],['快速','#ff7a4a','下り','10:30']].forEach(([k,kc,d,tm],r)=>{const y=H*(.28+r*.45);x.textAlign='left';x.fillStyle=kc;x.fillText(k,W*.05,y);"
        "x.fillStyle='#ffb340';x.fillText(d,W*.36,y);x.textAlign='right';x.fillText(tm,W*.95,y)})}),BW,BH,BX,BY+BH/2,BZ0+.0085,0,lit?(night?1.1:.9):.7);\n")
PEOPLE = ("            /* [stationinside 2] people: one at the ticket machines, one at the gates touching a card on the reader (turning a little as they wait), the station"
          " staff (駅員, navy jacket and cap) behind the window; warmly lit by the hall */\n"
          "            const GW=lit?.12:.05;staff(g,MX+.06,F0-.028,.405,-Math.PI/2,.75,{top:'#b8504a',ra:[1.1,.2,.05],glow:GW});"
          "const gp=staff(g,(GX[1]+GX[2])/2,F0-.028,GZ+GL/2+.035,Math.PI,.75,{top:'#4f7a5a',ra:[.9,.3,0],glow:GW});anim.push(t=>{gp.rotation.y=Math.PI+.15*Math.sin(t*.0009)});"
          "staff(g,WX,F0-.028,LBZ+.05,0,.75,{top:'#24324a',hat:'cap',hc:'#24324a',ra:[.5,.9,.05],la:[.5,.9,.05],glow:GW});\n")
END = "          }\n"

VARIANTS = {'1': HALL + END, '2': HALL + PEOPLE + END}


def edits(v):
    return [(A_GLASS, B_GLASS), (A_HOUSE, B_HOUSE), (A_DOORS, B_DOORS), (A_HALL, VARIANTS[v])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--variant', required=True, choices=sorted(VARIANTS))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest(), 'variant', a.variant)
    E = edits(a.variant)
    for x, y in E:
        n = t.count(x)
        if n != 1:
            sys.exit('anchor not exactly once (x%d): %s' % (n, x[:100]))
        t = t.replace(x, y)
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(E))
        return
    if not a.out:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.out)
    if o == MAIN_DIR or o.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under %s: give -o with another path' % MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(t)
    print('wrote', o, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()
