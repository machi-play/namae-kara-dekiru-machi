#!/usr/bin/env python3
"""Station platform fix for 名前からできるまち (駅のホーム: 駅名標 案1 / 客が看板に隠れている / 時計の時刻がない).

Apply order:  main  ->  /home/user/proposals/station_access/fix_station.py --variant A  ->  this script.

Usage:
  python3 fix_platform.py <app.html> [--check] [-o OUT] [--no-gable]
    --check     only verify that every anchor occurs exactly once (nothing is written)
    -o OUT      write the result to OUT (default: in place)
    --no-gable  leave the station house's gable clock alone (P4), e.g. if the station-front patch already redid it

Edits (every `old` must occur exactly once, otherwise nothing is written):
  P1 the platform name board: 案1 of the station-name comparison page (ホームの駅名標: ひらがな・漢字・ローマ字と、となりの駅の帯。
     二本柱、夜は内照), ported from /home/user/proposals/stationname/src/sn.js (snJR, variant 1: cx -.14, y0 .24, w .34, h .145).
     Readings: the page's own table SNR (first character -> hiragana; a kana name reads as itself), romaji by snRoma (Hepburn, macrons).
     Neighbours: the page's SNNB list, two picked by rng(T.seed^0x5a17) (its own stream: the town's random stream is untouched);
     a side shows a neighbour only where the line built in the plot runs on (open end), not where it ends at a buffer stop.
     Text on a 1024 px canvas, anisotropy 8, shrunk to fit; the faces glow at dusk and night (material 'lamp', userData.allLit,
     so the landmark night pass that darkens windows leaves them alone).
  P2 the platform clock: hour marks and hour/minute hands on both faces, showing the town's time (clockNow(T.time), as the
     clock tower and the school clock); marks 2.5 mm, hour hand 4.5 mm, minute hand 7.5 mm proud of the face; the face glows softly at night.
  P3 the travellers on the platform: the orange one stands beside the name board (right of its right post), clear of the posts,
     benches, canopy posts, the tactile strip and the steps/ramp head.
  P4 the gable clock over the entrance: its fixed 3 o'clock hands (0.5 mm off the face) replaced by hour marks and hands
     showing the town's time, as P2 (front face only).
"""
import sys, hashlib

# ---------------------------------------------------------------- P1 the name board (案1)
P1_OLD = ("const nm=(T.A.first&&T.A.first!=='駅'?T.A.first:'中央');[-1,1].forEach(s=>CY(.006,.006,.24,6,stl,-.12+s*.13,.14,PZ-.02));"
          "B(.3,.1,.012,'#ffffff',-.12,.29,PZ-.02);[0,Math.PI].forEach(r=>sign(nm,'#ffffff','#1d1d22',.28,.06,-.12,.33,PZ-.02+Math.cos(r)*.011,r));"
          "B(.304,.018,.016,stc,-.12,.29,PZ-.02);")
P1_NEW = r"""const nm=(T.A.first&&T.A.first!=='駅'?T.A.first:'中央');
          /* [platform] the station-name board (駅名標, after JR's free-standing platform boards; 案1 of the station-name comparison): white, the name's hiragana over it, the name large, its romaji,
             and a band in the line's colour with the stations either side (an arrow and the name toward each one, none where the line ends at a buffer stop); both faces, each with its own left and right;
             two posts; lit from inside at dusk and night */
          {const SNF='"Zen Maru Gothic","Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP","Yu Gothic",Meiryo,sans-serif';
            /* readings for a station named after the town's first character (a kana name reads as itself) */
            const SNR=(()=>{const o={};'旅たび,駅えき,路みち,道みち,通とおり,進しん,連れん,途と,軌き,山やま,川かわ,田た,中なか,本もと,木き,林はやし,森もり,花はな,桜さくら,春はる,夏なつ,秋あき,冬ふゆ,空そら,海うみ,星ほし,月つき,日ひ,雪ゆき,雲くも,風かぜ,光ひかり,大おお,小こ,高たか,美み,愛あい,結ゆい,優ゆう,心こころ,健けん,翔しょう,太た,一いち,東ひがし,西にし,南みなみ,北きた,金かね,石いし,竹たけ,松まつ,梅うめ,藤ふじ,菊きく,葉は,草くさ,野の,原はら,岡おか,丘おか,島しま,浜はま,港みなと,橋はし,池いけ,湖みずうみ,滝たき,谷たに,坂さか,宮みや,城しろ,寺てら,村むら,町まち,京きょう,和わ,平ひら,安やす,吉よし,幸さち,福ふく,宝たから,玉たま,千ち,百もも,翼つばさ,蓮はす,葵あおい,凛りん,陸りく,湊みなと,蒼あお,青あお,赤あか,白しろ,緑みどり,紅べに,朝あさ,夕ゆう,夜よる,虹にじ,鳥とり,鶴つる,亀かめ,鹿しか,熊くま,犬いぬ,馬うま,龍たつ,竜たつ,虎とら,鷹たか,泉いずみ,清きよ,新しん,古ふる,若わか,正まさ,真ま,直なお,智とも,明あけ,晴はる,里さと,恵めぐみ,奈な,菜な,佐さ,伊い,加か,鈴すず,井い,上うえ,下しも,前まえ,長なが,永なが,久ひさ,浅あさ,深ふか,広ひろ,拓たく,実みのり,豊ゆたか,穂ほ,稲いな,麦むぎ,茶ちゃ,椿つばき,楓かえで,柚ゆず,桃もも,栗くり,灯あかり,火ひ,水みず,波なみ,潮しお,汐しお,渚なぎさ,岬みさき,舟ふね,船ふね,帆ほ,音おと,歌うた,夢ゆめ,希のぞみ,望のぞみ,誠まこと,勇いさむ,文ふみ,玲れい,華はな,香か,咲さき,彩あや,悠はるか,遥はるか,翠みどり,碧みどり,瑞みず,樹いつき,杉すぎ,秀ひで,栄さかえ,雅みやび,良よし,中央ちゅうおう'.split(',').forEach(s=>{const m=s.match(/^([^ぁ-ゖ]+)(.+)$/);if(m)o[m[1]]=m[2]});return o})();
            const snKana=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96)),snRead=n=>/^[ぁ-ゖァ-ヺー]+$/.test(n)?snKana(n):SNR[n]||'';
            /* kana to Hepburn romaji, long o and u with a macron, as the station boards write them */
            const snRoma=k=>{if(!k)return'';const Y={きゃ:'kya',きゅ:'kyu',きょ:'kyo',しゃ:'sha',しゅ:'shu',しょ:'sho',ちゃ:'cha',ちゅ:'chu',ちょ:'cho',にゃ:'nya',にゅ:'nyu',にょ:'nyo',ひゃ:'hya',ひゅ:'hyu',ひょ:'hyo',みゃ:'mya',みゅ:'myu',みょ:'myo',りゃ:'rya',りゅ:'ryu',りょ:'ryo',ぎゃ:'gya',ぎゅ:'gyu',ぎょ:'gyo',じゃ:'ja',じゅ:'ju',じょ:'jo',びゃ:'bya',びゅ:'byu',びょ:'byo',ぴゃ:'pya',ぴゅ:'pyu',ぴょ:'pyo'};
              const S='あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ',R='a i u e o ka ki ku ke ko sa shi su se so ta chi tsu te to na ni nu ne no ha hi fu he ho ma mi mu me mo ya yu yo ra ri ru re ro wa o n ga gi gu ge go za ji zu ze zo da ji zu de do ba bi bu be bo pa pi pu pe po'.split(' ');
              let o='';for(let i=0;i<k.length;i++){const two=k.slice(i,i+2);if(Y[two]){o+=Y[two];i++;continue}if(k[i]==='っ'){const nx=k[i+1]&&(Y[k.slice(i+1,i+3)]||R[S.indexOf(k[i+1])]);if(nx)o+=nx[0]==='c'?'t':nx[0];continue}if(k[i]==='ー'){o+='-';continue}const j=S.indexOf(k[i]);o+=j>=0?R[j]:''}
              o=o.replace(/n(?=[bmp])/g,'m').replace(/ou|oo/g,'ō').replace(/uu/g,'ū').replace(/o-/g,'ō').replace(/u-/g,'ū').replace(/-/g,'');return o.charAt(0).toUpperCase()+o.slice(1)};
            /* the stations either side: local names picked by the town's seed on a stream of their own */
            const SNNB=[['本町','ほんまち'],['東町','ひがしまち'],['西が丘','にしがおか'],['北野','きたの'],['南台','みなみだい'],['新町','しんまち'],['宮前','みやまえ'],['桜木','さくらぎ'],['大橋','おおはし'],['松原','まつばら'],['川口','かわぐち'],['森下','もりした'],['上野原','うえのはら'],['青葉台','あおばだい'],['中島','なかじま'],['山下','やました']];
            const rd=snRead(nm),ro=snRoma(rd),NR=rng((T.seed^0x5a17)>>>0),na=Math.floor(NR()*SNNB.length),nb2=(na+1+Math.floor(NR()*(SNNB.length-1)))%SNNB.length,nbr=n=>({k:n[0],r:snRoma(n[1])}),
              /* a neighbour only toward an open end of the line built here (it runs on, into a tunnel or off the island); none toward a buffer stop */
              neg=ext&&ext.neg.open?nbr(SNNB[na]):null,pos=ext&&ext.pos.open?nbr(SNNB[nb2]):null,
              col=(()=>{const h=hex(stc),L=(.299*h[0]+.587*h[1]+.114*h[2])/255;return L>.42?mix(stc,'#10141a',Math.min(.75,(L-.42)*1.6+.18)):stc})(),glyphs=nm+rd+'駅'+SNNB.map(s=>s[0]).join('');
            /* text on a board: a canvas 1024 px across (crisp at the closest view), redrawn once the app's font has its glyphs */
            const snTex=(w,h,draw,px=1024)=>{const c=document.createElement('canvas');c.width=px;c.height=Math.max(32,Math.round(px*h/w));const x=c.getContext('2d'),tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
              const paint=()=>{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);draw(x,c.width,c.height);tx.needsUpdate=true};paint();
              if(document.fonts&&document.fonts.load)Promise.all(['900','700'].map(wt=>document.fonts.load(`${wt} 64px "Zen Maru Gothic"`,'あ駅'+glyphs))).then(paint,()=>{});return tx};
            /* one line of text fitted into maxW at size sz (shrinks, never stretches) */
            const snT=(x,t,cx,cy,sz,maxW,col,wt='900',al='center')=>{if(!t)return;let s=sz;x.font=`${wt} ${s}px ${SNF}`;while(s>6&&x.measureText(t).width>maxW){s-=2;x.font=`${wt} ${s}px ${SNF}`}x.fillStyle=col;x.textAlign=al;x.textBaseline='middle';x.fillText(t,cx,cy);return s};
            const cx=-.14,y0=.24,z0=PZ-.02,w=.34,h=.145,t=.014,post='#5d646e',glow=!lit?0:night?.62:.42;
            B(w,h,t,'#f4f5f2',cx,y0,z0);/* a frame 4 mm wide standing 3.5 mm proud of both faces, so each text face (2.5 mm off the board) sits inside it */{const fw=.004,d=t+.007;B(w+fw*2,fw,d,post,cx,y0-fw,z0);B(w+fw*2,fw,d,post,cx,y0+h,z0);[-1,1].forEach(s=>B(fw,h,d,post,cx+s*(w/2+fw/2),y0,z0))}
            [-1,1].forEach(s=>CY(.006,.006,y0+h+.004-.14,8,post,cx+s*(w/2+.0105),.14,z0));
            [1,-1].forEach(sd=>{const RN=sd>0?pos:neg,LN=sd>0?neg:pos,tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#ffffff';x.fillRect(0,0,W,H);const bh=H*.27;
                if(rd){snT(x,rd,W/2,H*.14,H*.13,W*.8,'#1d1f24','700');snT(x,nm,W/2,H*.44,H*.34,W*.9,'#14161a');snT(x,ro,W/2,H*.665,H*.08,W*.7,'#33373e','700')}
                else snT(x,nm,W/2,H*.4,H*.5,W*.9,'#14161a');
                x.fillStyle=col;x.fillRect(0,H-bh,W,bh);x.fillStyle='#ffffff';if(neg||pos)x.fillRect(W*.5-2,H-bh+bh*.18,4,bh*.64);/* the divider only where a neighbour is named (a line with buffer stops at both ends has none) */
                const nb=(n,right)=>{if(!n)return;const X=right?W*.96:W*.04,ar=bh*.36;x.beginPath();if(right){x.moveTo(X,H-bh/2);x.lineTo(X-ar,H-bh/2-ar*.7);x.lineTo(X-ar,H-bh/2+ar*.7)}else{x.moveTo(X,H-bh/2);x.lineTo(X+ar,H-bh/2-ar*.7);x.lineTo(X+ar,H-bh/2+ar*.7)}x.fillStyle='#ffffff';x.fill();
                  const tx0=right?X-ar*1.4:X+ar*1.4;snT(x,n.k,tx0,H-bh*.6,bh*.46,W*.3,'#ffffff','900',right?'right':'left');snT(x,n.r,tx0,H-bh*.2,bh*.2,W*.3,'#ffffff','700',right?'right':'left')};
                nb(LN,false);nb(RN,true)});
              const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial(Object.assign({map:tx,roughness:.55,metalness:0},glow>0?{emissive:'#ffffff',emissiveMap:tx,emissiveIntensity:glow,name:'lamp'}:{})));
              m.position.set(cx,y0+h/2,z0+sd*(t/2+.0025));m.rotation.y=sd>0?0:Math.PI;m.receiveShadow=true;m.userData.allLit=1;/* a lit sign, not a window: the night pass leaves it on */g.add(m)})}
          """

# ---------------------------------------------------------------- P2 the platform clock: marks and hands on both faces
P2_OLD = ("const ck=add(new THREE.CylinderGeometry(.035,.035,.012,20).rotateX(Math.PI/2),'#ffffff',.3,.38,PZ-.08,{flatShading:false});"
          "add(new THREE.TorusGeometry(.035,.005,6,20),'#2b2e36',.3,.38,PZ-.08,{},false);rod(.3,.41,PZ-.08,.3,.44,PZ-.08,.003,stl)}")
P2_NEW = r"""const ck=add(new THREE.CylinderGeometry(.035,.035,.012,20).rotateX(Math.PI/2),'#ffffff',.3,.38,PZ-.08,night?{flatShading:false,emissive:'#fff6e0',emissiveIntensity:.3}:{flatShading:false});add(new THREE.TorusGeometry(.035,.005,6,20),'#2b2e36',.3,.38,PZ-.08,{},false);rod(.3,.41,PZ-.08,.3,.44,PZ-.08,.003,stl);
          /* [platform] its face on both sides: twelve hour marks and the hands at the town's time (as the clock tower's), each standing clear of the face (marks 2.5 mm, hour hand 4.5 mm, minute hand 7.5 mm) */
          clockHands(.3,.38,PZ-.08,.035,.006,[0,Math.PI])}"""

# the shared helper (marks and hands on a round face), defined once at the top of the station's branch with the others
H_OLD = "/* the platform */{const PZ=-.19;"
H_NEW = (r"""/* [platform] a clock's face: twelve hour marks (the quarters longer) and hour and minute hands at the town's time, on each face turned ry (0 faces +z) of a disc of radius r centred at (px,py,pz) with its faces f off the centre;
           each part stands 0.3 mm off the face (nothing sunk into it): marks 2.5 mm proud, the hour hand 4.5 mm, the minute hand from 4.8 to 7.5 mm, so no two faces lie flat on each other */
        const clockHands=(px,py,pz,r,f,rys)=>{const [hh,mm]=clockNow(T.time),ink=mat('#24262c'),ah=((hh%12)+mm/60)/12*Math.PI*2,am=mm/60*Math.PI*2;
          rys.forEach(ry=>{const q=new THREE.Group();q.position.set(px,py,pz);q.rotation.y=ry;g.add(q);
            const pc=(wd,ln,z0,z1,a,r0)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(wd,ln,z1-z0).translate(0,r0+ln/2,(z0+z1)/2),ink);m.rotation.z=-a;q.add(m)};
            for(let k=0;k<12;k++)pc(k%3?r*.06:r*.09,k%3?r*.13:r*.22,f+.0003,f+.0025,k/12*Math.PI*2,r*.82-(k%3?r*.13:r*.22));
            pc(r*.13,r*.62,f+.0003,f+.0045,ah,-r*.12);pc(r*.085,r*.92,f+.0048,f+.0075,am,-r*.16)})};
        """ + H_OLD)

# ---------------------------------------------------------------- P3 the travellers: the orange one beside the board
P3_OLD = "[[-.6,-.2,'#ff922b'],[.4,-.21,'#4dabf7']]"
P3_NEW = ("[[.12,-.21,'#ff922b'],[.4,-.21,'#4dabf7']]/* [platform] the orange traveller stands beside the name board, right of its right post (5.5 cm clear), in the board's own line, "
          "so neither side's view puts the board in front of them; clear of the benches behind, the canopy post and the tactile strip in front */")

# ---------------------------------------------------------------- P4 the gable clock over the entrance
P4_OLD = ("{const cz=SZ+D/2+.02;add(new THREE.CylinderGeometry(.04,.04,.012,24).rotateX(Math.PI/2),'#ffffff',0,.43,cz-.01,{flatShading:false});"
          "add(new THREE.TorusGeometry(.04,.006,6,24),'#2b2e36',0,.43,cz-.01,{},false);[[0,.025],[.018,0]].forEach(([a,b])=>{const h=add(new THREE.BoxGeometry(.004,Math.hypot(a,b)||.02,.003),'#2b2e36',a/2,.43+b/2,cz-.002,{},false);h.rotation.z=-Math.atan2(a,b)})}")
P4_NEW = ("{const cz=SZ+D/2+.02;add(new THREE.CylinderGeometry(.04,.04,.012,24).rotateX(Math.PI/2),'#ffffff',0,.43,cz-.01,{flatShading:false});"
          "add(new THREE.TorusGeometry(.04,.006,6,24),'#2b2e36',0,.43,cz-.01,{},false);"
          "/* [platform] hour marks and hands at the town's time (they stood at three o'clock, half a millimetre off the face) */clockHands(0,.43,cz-.01,.04,.006,[0])}")

def edits(gable=True):
    e = [('H  clock-face helper', H_OLD, H_NEW), ('P1 name board (案1)', P1_OLD, P1_NEW), ('P2 platform clock hands', P2_OLD, P2_NEW),
         ('P3 traveller beside the board', P3_OLD, P3_NEW)]
    if gable: e.append(('P4 gable clock hands', P4_OLD, P4_NEW))
    return e

def main():
    a = sys.argv[1:]
    if not a or a[0].startswith('-'): print(__doc__); sys.exit(1)
    path = a[0]; check = '--check' in a; out = path; gable = '--no-gable' not in a
    if '-o' in a: out = a[a.index('-o') + 1]
    t = open(path, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    if "[[-.6,-.2,'#ff922b']" not in t:
        print('note: this file does not look like main + fix_station.py --variant A')
    bad = 0
    for name, old, new in edits(gable):
        n = t.count(old)
        print(('ok   ' if n == 1 else 'FAIL ') + name + ('' if n == 1 else '  (found %d)' % n))
        bad += n != 1
    if bad: print('aborted: %d anchor(s) not found exactly once; nothing written' % bad); sys.exit(2)
    if check: print('check only: all anchors found once'); return
    for name, old, new in edits(gable): t = t.replace(old, new, 1)
    for name, old, new in edits(gable): assert t.count(new) == 1, name
    open(out, 'w', encoding='utf-8').write(t)
    print('written', out, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())

if __name__ == '__main__': main()
