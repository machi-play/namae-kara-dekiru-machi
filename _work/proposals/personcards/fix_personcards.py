#!/usr/bin/env python3
"""[personcards] a tap on a person opens a card for who that person is: each figure gets a tag where it is made (pkTag(p,'zoo')), a tap that resolves to a person
reads the tag and opens CARD['person_'+tag]. A person with no tag (one added by another patch, e.g. lmpeople's park children, school children and hospital
visitors) gets the visitor's card of the landmark lot it stands in (PKL); anyone else keeps the card 「まちの人」 (key 'person', its text unchanged).
The temple visitor's second line follows what the tapped person is doing (userData.pray, set by lmpeople while praying).
usage: fix_personcards.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)"""
import sys, os, argparse, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--src', default='/home/user/name-town/index.html')
ap.add_argument('-o', '--out', default=os.path.join(HERE, 'out.html'))
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
s = open(a.src, encoding='utf-8').read()

CARDS = r'''
      /* [personcards] who a tapped person is, by where they are (the tag given where the figure is made, or the landmark lot they stand in): 'person_'+tag */
      person_kid:{t:'公園で遊ぶ子ども',l:['ブランコやすべり台で遊んでいます。']},
      person_pupil:{t:'小学生',l:['休み時間の小学生です。','校庭で遊んでいます。']},
      person_patient:{t:'患者さん',l:['診察を受けに来た人です。','ゆっくり歩いています。']},
      person_zoo:{t:'来園者',l:['動物園に遊びに来た人です。','動物をながめています。']},
      person_farm:{t:'来場者',l:['牧場に遊びに来た人です。','馬やひつじを見ています。']},
      person_temple:{t:'参拝客',l:['お参りに来た人です。',['pray','手を合わせています。'],['!pray','本堂へ向かっています。']]},
      person_monk:{t:'お坊さん',l:['このお寺のお坊さんです。','ときどき鐘をつきます。']},
      person_platform:{t:'電車を待つ人',l:['電車に乗る人です。','ホームで電車を待っています。']},
      person_station:{t:'駅前の人',l:['駅に来た人です。','駅前の広場にいます。']},
      person_shopper:{t:'買い物客',l:['買い物に来た人です。','お店の品物を見ています。']},
      person_shopkeeper:{t:'店員さん',l:['商店街のお店の人です。','店先でお客さんを待っています。']},
      person_bath:{t:'温泉客',l:['温泉に来た人です。','露天風呂に入っています。']},
      person_footbath:{t:'温泉街の客',l:['足湯に入っている人です。','足をあたためています。']},
      person_onsen:{t:'温泉街の客',l:['温泉街に来た人です。','通りを歩いています。']},
      person_fan:{t:'観客',l:['ライブを見に来た人です。','音楽に合わせて体をゆらしています。']},
      person_band:{t:'バンドマン',l:['ライブのバンドマンです。','ステージで演奏しています。']},
      person_stall:{t:'屋台の人',l:['屋台の人です。','ホットドッグを焼いています。']},
      person_castle:{t:'観光客',l:['お城を見に来た人です。','天守を見上げています。']},
      person_tower:{t:'観光客',l:['タワーを見に来た人です。','広場で景色をながめています。']},
      person_lookout:{t:'近所の人',l:['散歩に来た人です。','見晴らし台で休んでいます。']},
      person_reader:{t:'図書館の利用者',l:['図書館に来た人です。','ベンチで本を読んでいます。']},
      person_library:{t:'図書館の利用者',l:['図書館に来た人です。','前の広場を歩いています。']},
      person_worker:{t:'建設作業員',l:['工事をする人です。','新しいビルをつくっています。']},
      person_rower:{t:'湖に来た人',l:['ボートで遊んでいる人です。','湖をゆっくりこいでいます。']},
      person_fountain:{t:'近所の人',l:['噴水を見に来た人です。','広場で休んでいます。']},
      person_bench:{t:'近所の人',l:['ハートの広場に来た人です。','ベンチで休んでいます。']},
      person_heart:{t:'近所の人',l:['散歩に来た人です。','花を見ながら歩いています。']},
      person_hall:{t:'来庁者',l:['市役所に来た人です。','前庭を歩いています。']},
      person_resident:{t:'住民',l:['新しい町に住む人です。','家の近くで立ち話をしています。']},'''

RESOLVE = r'''    /* [personcards] the card of a person: its tag, else the visitor's card of the landmark lot it stands in (PKL: people another patch adds there untagged),
       else まちの人. PKW is the person the last one was read for: a line may follow what that person is doing ('pray') */
    const PKL={park:'kid',school:'pupil',hospital:'patient',zoo:'zoo',farm:'farm',temple:'temple',station:'station',arcade:'shopper',onsen:'onsen',stage:'fan',castle:'castle',
      tower:'tower',lookout:'lookout',library:'library',newtown:'resident',fountain:'fountain',heart:'heart',hall:'hall'};
    let PKW=null;function pkey(T,o){PKW=o;let k=o.userData.pk;
      if(!k){const c=lmCellAt(T,world.worldToLocal(o.getWorldPosition(new THREE.Vector3()))),m=c&&c.o.ref.lm;k=m&&PKL[m==='zoo'&&T.fx.has('small')?'farm':m]}
      return k&&CARD['person_'+k]?'person_'+k:'person'}
'''

EDITS = [
 # the tag, set where a figure is made (module scope: the lake's rowers, the landmarks' people, the hall's people)
 ("const pick=(r,a)=>a[Math.floor(r()*a.length)];",
  "const pick=(r,a)=>a[Math.floor(r()*a.length)];\n/* [personcards] who a person is (its card: CARD['person_'+k]), set where the figure is made */\nconst pkTag=(p,k)=>(p.userData.pk=k,p);"),
 ("seat=(g,x,y,z,col,sc,ry,fy)=>{const p=new THREE.Group();p.userData.person=1;",
  "seat=(g,x,y,z,col,sc,ry,fy)=>{const p=pkTag(new THREE.Group(),'rower');p.userData.person=1;"),
 # stage: the band (the only people on the stage's group so far), the crowd, the food stall's keeper
 ("        /* instruments that read as a band, not furniture",
  "        g.children.forEach(o=>{if(o.userData.person)pkTag(o,'band')});\n        /* instruments that read as a band, not furniture"),
 ("g.userData.crowd=crowd.map(c=>c[0]);", "g.userData.crowd=crowd.map(c=>pkTag(c[0],'fan'));"),
 (",hu=k.userData.hand,wr=k.userData.wrist,", ",hu=pkTag(k,'stall').userData.hand,wr=k.userData.wrist,"),
 ("[person(.2,.5,'#e07a5f',.8),person(-.25,.75,'#3d78b0',.8)].forEach(p=>p.position.y=.036)",
  "[person(.2,.5,'#e07a5f',.8),person(-.25,.75,'#3d78b0',.8)].forEach(p=>pkTag(p,'tower').position.y=.036)"),
 ("person(gu*.6,.45,'#e07a5f',.8).position.y=-.008", "pkTag(person(gu*.6,.45,'#e07a5f',.8),'lookout').position.y=-.008"),
 ("person(.55,.2,'#2b86c5',1,up);person(-.5,-.3,'#ff8fab',1,up);person(.1,.62,'#ffb400',.8,up)",
  "[person(.55,.2,'#2b86c5',1,up),person(-.5,-.3,'#ff8fab',1,up),person(.1,.62,'#ffb400',.8,up)].forEach(p=>pkTag(p,'fountain'))"),
 ("b.add(sitter(e*.055,H,-.008,e<0?'#d9534f':'#3d78b0',sc,0))", "b.add(pkTag(sitter(e*.055,H,-.008,e<0?'#d9534f':'#3d78b0',sc,0),'bench'))"),
 (".forEach(([px,pz,c,sc])=>person(px,pz,c,sc,up))", ".forEach(([px,pz,c,sc])=>pkTag(person(px,pz,c,sc,up),'heart'))"),
 ("const p=person(x,z,c,.85);p.position.y=GY", "const p=pkTag(person(x,z,c,.85),'castle');p.position.y=GY"),
 ("person(-.06,.3,'#ff922b');person(.08,-.1,'#4dabf7',.8);person(.14,.62,'#e86f9a')",
  "[person(-.06,.3,'#ff922b'),person(.08,-.1,'#4dabf7',.8),person(.14,.62,'#e86f9a')].forEach(p=>pkTag(p,'farm'))"),
 (".forEach(([x,z,c,s])=>person(x,z,c,s));", ".forEach(([x,z,c,s])=>pkTag(person(x,z,c,s),'zoo'));"),
 ("sk.userData.ringer=rg;", "sk.userData.ringer=pkTag(rg,'monk');"),
 (".forEach(p=>{p.position.y=T6-.028});", ".forEach(p=>{pkTag(p,'temple').position.y=T6-.028});"),
 ("wait=(px,pz,yp,c)=>{const p=person(px,pz,c,.75);", "wait=(px,pz,yp,c)=>{const p=pkTag(person(px,pz,c,.75),'station');"),
 (".forEach(([x,z,c])=>{const p=person(x,z,c,.75);if(p)p.position.y+=.11});person(.1,.72,'#e86f9a',.8);person(-.12,.82,'#69db7c',.75)}",
  ".forEach(([x,z,c])=>{const p=pkTag(person(x,z,c,.75),'platform');if(p)p.position.y+=.11});pkTag(person(.1,.72,'#e86f9a',.8),'station');pkTag(person(-.12,.82,'#69db7c',.75),'station')}"),
 ("const p=staff(f,w.x,.005,w.z,0,.75,Object.assign(w.o(),{glow:lit?(night?.12:.07):0})),",
  "const p=pkTag(staff(f,w.x,.005,w.z,0,.75,Object.assign(w.o(),{glow:lit?(night?.12:.07):0})),'shopkeeper'),"),
 ("person((pq()-.5)*.26,-.8+q*.26+pq()*.05,pick(pq,['#ff922b','#4dabf7','#e86f9a','#69db7c','#9775fa','#ffd43b']),.72);",
  "pkTag(person((pq()-.5)*.26,-.8+q*.26+pq()*.05,pick(pq,['#ff922b','#4dabf7','#e86f9a','#69db7c','#9775fa','#ffd43b']),.72),'shopper');"),
 ("const p=sitter(bx+e*.12,.06,bz-.06,'#f1c9a5',.8,e*.8);", "const p=pkTag(sitter(bx+e*.12,.06,bz-.06,'#f1c9a5',.8,e*.8),'bath');"),
 ("sitter(-.5+e*.08,RT,.29,e<0?'#2b4a7a':'#c0504d',.8,0,FL)", "pkTag(sitter(-.5+e*.08,RT,.29,e<0?'#2b4a7a':'#c0504d',.8,0,FL),'footbath')"),
 ("person(.05,.7,'#2b4a7a').position.y=.0105;person(-.06,.4,'#e86f9a',.9).position.y=.0105",
  "pkTag(person(.05,.7,'#2b4a7a'),'onsen').position.y=.0105;pkTag(person(-.06,.4,'#e86f9a',.9),'onsen').position.y=.0105"),
 ("sitter(PX+.02,ST,PZ+.171,'#e2683c',.8,0,.047)}", "pkTag(sitter(PX+.02,ST,PZ+.171,'#e2683c',.8,0,.047),'reader')}"),
 ("person(.06,.6,'#ffb400',.8).position.y=.018;person(.2,.16,'#5ab0ff',.8).position.y=.018;",
  "pkTag(person(.06,.6,'#ffb400',.8),'library').position.y=.018;pkTag(person(.2,.16,'#5ab0ff',.8),'library').position.y=.018;"),
 ("CV.men.forEach(([px,pz,top])=>{const w=person(px,pz,'#ff922b',.75);", "CV.men.forEach(([px,pz,top])=>{const w=pkTag(person(px,pz,'#ff922b',.75),'worker');"),
 ("[[bx-.2,bz+.3],[bx-.08,bz+.33]].forEach(([px,pz])=>{const w=person(px,pz,'#ff922b',.75);",
  "[[bx-.2,bz+.3],[bx-.08,bz+.33]].forEach(([px,pz])=>{const w=pkTag(person(px,pz,'#ff922b',.75),'worker');"),
 ("const person=(px,pz,col,sc=.8,ry=0,py=.02)=>{const p=new THREE.Group();p.userData.person=1;",
  "const person=(px,pz,col,sc=.8,ry=0,py=.02)=>{const p=pkTag(new THREE.Group(),'hall');p.userData.person=1;"),
 # the cards, just before まちの人 (which stays as it is)
 ("      person:{t:'まちの人',", CARDS[1:] + "\n      person:{t:'まちの人',"),
 # the lookup, and the card line that reads the person's state
 ("    const tcond=(T,w)=>{if(w.includes('&'))", RESOLVE + "    const tcond=(T,w)=>{if(w.includes('&'))"),
 ("return w==='lit'?", "return w==='pray'?!!(PKW&&PKW.userData.pray):w==='lit'?"),
 # a tap on a person, or near one on a street or a lawn: its card
 ("{const pp=up.find(q=>q.userData.person);if(pp){fol(pp);return 'person'}}", "{const pp=up.find(q=>q.userData.person);if(pp){fol(pp);return pkey(T,pp)}}"),
 ("if(fo){k=fo.userData.person?'person':carKey(fo);at=new THREE.Vector3()}}", "if(fo){k=fo.userData.person?pkey(T,fo):carKey(fo);at=new THREE.Vector3()}}"),
]
for old, new in EDITS:
    n = s.count(old)
    assert n == 1, ('anchor count %d: %s' % (n, old[:80]))
    s = s.replace(old, new)
if a.check:
    print('ok: all %d anchors found once in %s (md5 %s)' % (len(EDITS), a.src, hashlib.md5(open(a.src, 'rb').read()).hexdigest()))
    sys.exit(0)
out = os.path.abspath(a.out)
if out.startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(s)
print('wrote', out)
