#!/usr/bin/env python3
"""[personcards] The people who stand, sit or work inside a landmark or a lot get cards of their own (user: 「名所の中にいる人はそれ用のカードが欲しい」).
Before, a tap on any of them opened the townsperson's card (person: まちの人); only the monk and the bathers at the beach had their own.
Each such figure is marked where it is built (userData.pk: its kind) and a tap on it opens CARD['person_'+pk]; the card names the character of the
landmark it belongs to, as an animal's names the zoo's. The walkers of the streets (also one on a landmark's footpath) keep まちの人.
Nothing drawn changes and no random draw is added or moved.
Usage: fix_personcards.py --src IN (--check | -o OUT)"""
import argparse, os, sys
CARDS = [
 ("band", "ステージのバンド", "['野外ステージで演奏している、3人組のバンドです。','歌う人、ドラムをたたく人、キーボードをひく人。','お客さんがはねるリズムに合わせて、休まず演奏をつづけています。']"),
 ("crowd", "ライブのお客さん", "['野外ステージのライブを見にきた、お客さんです。','ステージの前にあつまって、みんなでリズムに合わせてはねています。']"),
 ("stall", "売店の人", "['野外ステージの売店で、ホットドッグやポップコーンを売っている人です。',['!lit','カウンターのうしろに立って、ライブのお客さんを待っています。'],['lit','暗くなっても、電球のあかりの下でお店をつづけています。']]"),
 ("wait", "電車を待つ人", "['駅のホームで、次の電車を待っている人です。','これから、どこへ出かけるのでしょう。それとも、だれかをむかえに来たのでしょうか。']"),
 ("bus", "バスを待つ人", "['駅前のバス停で、バスを待っている人です。','バス停の看板には、この町の駅の名前が書いてあります。','となりにベンチがあっても、立ったまま待っています。']"),
 ("shop", "お店の人", "['商店街の店先に立つ、エプロンすがたのお店の人です。','ゆっくり右へ左へ体を向けて、通りを見わたしています。',['冬','寒い冬も、あたたかい上着を着てお店に立っています。'],['!冬','今日のおすすめは何でしょう。']]"),
 ("work", "工事の人", "['新しいビルの工事をしている人です。','オレンジ色の作業服に、黄色いヘルメットをかぶっています。','タワークレーンが資材をはこぶそばで、工事を見まもっています。']"),
 ("bench", "ベンチでひと休みする人", "['ハートの広場のベンチに、すわっている人です。','花壇のそばで、ひと休みしています。','ふたりならんですわっているベンチもあります。']"),
 ("bath", "温泉に入る人", "['温泉街で、お湯につかっている人です。','岩にかこまれた露天風呂では肩まで、屋根のある足湯では足だけ。','どちらも、ゆっくりあたたまっています。']"),
 ("read", "読書する人", "['図書館の前庭で、木をぐるりとかこむベンチにすわっている人です。','借りたばかりの本を、さっそくひらいているのでしょうか。']"),
 ("play", "公園で遊ぶ子ども", "['公園で遊んでいる子どもです。','ひとりはブランコを大きくこいで、もうひとりはすべり台をのぼっては、すべりおりています。',['冬','冬は、コートにぼうし、マフラーとてぶくろで、元気に遊んでいます。']]"),
 ("parent", "見まもる人", "['公園のベンチにすわって、子どもたちを見まもっている人です。','すべり台で遊ぶ子のほうへ、ときどき体を向けています。']"),
 ("pick", "りんご園のお客さん", "['りんご園に来た、お客さんです。',['秋','かごを持って、りんご狩りをしています。手をのばしてりんごをもぎ、かごにそっと入れます。'],['春','木を見上げて、咲いたりんごの花をながめています。'],['夏','まだ青い実を見上げながら、木から木へゆっくり歩いています。']]"),
 ("row", "ボートをこぐ人", "['湖で、手こぎのボートに乗っている人です。','2本のオールをゆっくり動かして、岸にそって湖をひとまわりしています。','もう1そうのボートも、はなれたところを同じようにこいでいます。']"),
 ("rose", "バラ園を歩く人", "['バラ園の小道を、さんぽしている人です。','はしまで歩くと立ち止まってバラをながめ、また歩いてもどります。']"),
]
T = lambda k: "/* [personcards] */%s.userData.pk='%s';" % k
E = [
 # the lot park's children and the parent on its bench
 ("kid=col=>{const K=new THREE.Group();K.userData.person=1;", "kid=col=>{const K=new THREE.Group();K.userData.person=1;" + T(("K", "play"))),
 ("sc=.8,p=new THREE.Group(),r0=b.rotation.y;p.userData.person=1;p.userData.sit=1;", "sc=.8,p=new THREE.Group(),r0=b.rotation.y;p.userData.person=1;p.userData.sit=1;" + T(("p", "parent"))),
 # the apple orchard's visitors, the lake's rowers, the rose garden's stroller
 ("g.userData.person=1;g.position.set(x,y0,z);g.rotation.y=ry;world.add(g);const lg=", "g.userData.person=1;" + T(("g", "pick")) + "g.position.set(x,y0,z);g.rotation.y=ry;world.add(g);const lg="),
 ("seat=(g,x,y,z,col,sc,ry,fy)=>{const p=new THREE.Group();p.userData.person=1;", "seat=(g,x,y,z,col,sc,ry,fy)=>{const p=new THREE.Group();p.userData.person=1;" + T(("p", "row"))),
 ("const p=new THREE.Group();p.userData.person=1;o.add(p);", "const p=new THREE.Group();p.userData.person=1;" + T(("p", "rose")) + "o.add(p);"),
 # the landmarks' own figures: by the landmark (LPK), then the stage's band, a shop's or the stall's keeper, the one at the station's bus stop
 ("function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();",
  "function landmark2(k,x,y,z,face,S=2){/* [personcards] the kind of the people this landmark is built with (their card: person_ and the kind) */const LPK={stage:'crowd',station:'wait',newtown:'work',heart:'bench',onsen:'bath',library:'read'}[k],g=new THREE.Group();"),
 ("sitter=(px,py,pz,col,sc=1,ry=0,fy=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;", "sitter=(px,py,pz,col,sc=1,ry=0,fy=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;if(LPK)p.userData.pk=LPK;"),
 ("const person=(px,pz,col,sc=1,par=g)=>{const p=new THREE.Group();p.userData.person=1;", "const person=(px,pz,col,sc=1,par=g)=>{const p=new THREE.Group();p.userData.person=1;if(LPK)p.userData.pk=LPK;"),
 ("p.position.y=py;p.rotation.y=ry;p.userData.staff=1;", "p.position.y=py;p.rotation.y=ry;p.userData.staff=1;p.userData.pk=k==='stage'?'stall':'shop';"),
 ("person(.3,-.62,'#2b86c5').position.y=.152;", "person(.3,-.62,'#2b86c5').position.y=.152;/* [personcards] the three made so far are the band */g.children.forEach(o=>{if(o.userData.person)o.userData.pk='band'});"),
 ("wait=(px,pz,yp,c)=>{const p=person(px,pz,c,.75);if(p)p.position.y+=yp-.03};", "wait=(px,pz,yp,c)=>{const p=person(px,pz,c,.75);if(p){p.position.y+=yp-.03;p.userData.pk='bus'}};"),
 # the tap: the card's kind; a child on its swing is pushed as before; the card names the landmark's character
 ("'person_monk':'person'}}", "'person_monk':/* [personcards] */pp.userData.pk?'person_'+pp.userData.pk:'person'}}"),
 ("f.bb=()=>new THREE.Box3().setFromObject(fo);return {k,pt:f}}", "f.bb=()=>new THREE.Box3().setFromObject(fo);return {k:/* [personcards] (one found near a tap on a street or a lawn) */k==='person'&&fo.userData.pk?'person_'+fo.userData.pk:k,pt:f}}"),
 ("ws.userData.kick();if(k!=='person')return {bb:rxBB([ws])}", "ws.userData.kick();if(!/^person/.test(k))return {bb:rxBB([ws])}"),
 ("const srcOf=k=>HL.get(k)||HL.get(/^an_/.test(k)", "const PKL={band:'stage',crowd:'stage',stall:'stage',wait:'station',bus:'station',shop:'arcade',work:'newtown',bench:'heart',bath:'onsen',read:'library',pick:'apple',row:'lake',rose:'flowers'},srcOf=k=>HL.get(k)||HL.get(/^person_/.test(k)?PKL[k.slice(7)]:/^an_/.test(k)"),
 ("      person:{t:'まちの人',", "".join("      person_%s:{t:'%s',l:%s},\n" % c for c in CARDS) + "      person:{t:'まちの人',"),
]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
