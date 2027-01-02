#!/usr/bin/env python3
"""[lhcard] The lighthouse card no longer tells of two beams of light: the town's lighthouse has none (lhbeam was left out: 「やっぱりなしでいい」).
Its two sentences about the light now say what the town shows: the lantern at the top is lit at dusk and at night.
The winter sentence (no snow on the lantern's roof) is dropped: it explains how the app works, which the cards do not do (later_list 164).
Also the clock tower's sentence about its lit dial and windows shows at night only (it said 「夜には」 but showed at dusk as well),
and its sentence about the hands showing the town's birth time shows at midday only.
The Ferris wheel's sentence about level gondolas gives way to one about chatting on the slow ride, shown except at dusk and at night.
The torii's sentence about nobody knowing how long it has stood there shows in towns without sea only.
The hospital's night sentence about the ambulance's blinking lamp is dropped.
The city hall keeps one sentence on its forecourt fountain; the flag and night-letters sentences are dropped.
The school's playground sentence loses its 「きっと」, the park's its 「黄色い」.
The stage's second sentence is new (cheers under the big screen and the spotlights), shown except at night; its night sentence no longer repeats 「ライブ」.
The stadium's dusk-and-night sentence says the floodlights are lit (they are), not that they will be; its scoreboard sentence shows except at dusk and at night.
The observation tower's spring sentence (cherry blossom at its foot) is dropped, and its deck sentence shows except at dusk and at night; its red-light sentence loses 「夜は」.
The fountain plaza's first sentence is shorter; the library's statue sentence is told as hearsay; the building works' crane sentence loses 「最上階へ」.
The heart plaza's bench sentence is dropped and its flower-bed sentence reworded and shown in every season (the winter one dropped).
The castle's 「見物の人」 becomes 「見物人」; the zoo's second sentence no longer names the animals again; the farm's first sentence is new and shown in every season (the winter one dropped).
usage: fix_lhcard.py --src IN -o OUT  |  --check [--src IN]   (never writes into /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
EDITS = [
    ("['lit','日が暮れると灯りがともり、2本の光の帯で、船の行く海をぐるりと照らしつづけています。']",
     "['lit','日が暮れると、てっぺんのランタンに灯りがともり、海を行く船の目じるしになります。']"),
    ("['!lit','夕方になると灯りがともり、2本の光の帯が海の上を回りはじめます。']",
     "['!lit','夕方になると、てっぺんのランタンに灯りがともります。']"),
    # the winter sentence explains how the app keeps snow off the lantern (later_list 164: no sentences about how things are made)
    (",['冬','雪の日でも、灯りのぬくもりで、ランタンの屋根にだけは雪が積もりません。']", ""),
    # the clock tower's night sentence shows at night only, not at dusk too (the user: 「夜だけ」)
    ("['lit','夜には文字盤と窓にあかりがともって、帰り道の目じるしになります。']",
     "['night','夜には文字盤と窓にあかりがともって、帰り道の目じるしになります。']"),
    # the clock tower's sentence about its hands showing the town's birth time shows at midday only (the user: 「昼だけ」)
    ("['!tw','じつはこの針、あなたの町が生まれたときの時刻をさしたまま、ずっと町を見守っているのです。']",
     "['noon','じつはこの針、あなたの町が生まれたときの時刻をさしたまま、ずっと町を見守っているのです。']"),
    # the Ferris wheel: the sentence about the gondolas staying level explains how it works; in its place a new one, shown except at dusk and at night (the user: 案3, 「夕方、夜以外」)
    ("'ゴンドラはいつも水平のまま、ゆっくりと空をひとめぐりします。'",
     "['!lit','ゆっくり回るので、ひとめぐりするあいだに、おしゃべりもはずみます。']"),
    # the torii on the hill: its sentence about nobody knowing how long it has stood there shows in towns without sea only (the user: 「海辺の町以外」)
    ("'いつからそこにあるのか、町の人もよく知らないのだとか。'",
     "['!sea','いつからそこにあるのか、町の人もよく知らないのだとか。']"),
    # the hospital: the night sentence about the ambulance's blinking red lamp is dropped (the user: 「これ消去」)
    (",['lit','夜も、救急車の赤いランプが静かに点滅しています。']", ""),
    # the city hall: one sentence on its forecourt fountain in place of the fountain, flag and night-letters sentences (the user: 「これだけでいい」「消去」)
    ("'前庭では噴水がぽこぽこと吹き上がって、訪れる人をむかえています。',['!night','議会棟の屋上では、町の旗が風にはためいています。'],['night','夜は旗をおろして、ブロンズの「市役所」の文字だけがふんわり光ります。']",
     "'前庭の噴水のまわりでは、待ち合わせの人がひと休みしています。'"),
    # the school: 「きっと」 dropped (the user)
    ("'校庭にはゴールと鉄棒があって、休み時間はきっと大にぎわい。'", "'校庭にはゴールと鉄棒があって、休み時間は大にぎわい。'"),
    # the park: 「黄色い」 dropped (the user)
    ("'ブランコに黄色いすべり台、砂場もある、子どもたちのお気に入りの公園です。'", "'ブランコにすべり台、砂場もある、子どもたちのお気に入りの公園です。'"),
    # the open-air stage: a new second sentence, shown except at night (the user: 案C, 「夜以外」)
    ("'大画面の色がくるくる変わり、スポットライトがゆれるたびに、観客がぴょんぴょん跳ねています。'",
     "['!night','色とりどりの大画面と、ゆらめくスポットライトの下で、歓声がやむことはありません。']"),
    # its night sentence without a second 「ライブ」 (the user: 案2)
    ("['night','夜のライブでは、スポットライトがいっそう明るくかがやきます。']",
     "['night','日が暮れると、スポットライトがいっそう明るくかがやきます。']"),
    # the stadium: its floodlights are already on at dusk and at night, so the sentence says they are lit, not that they will be (the user)
    ("['lit','照明塔に灯りがともったら、いよいよナイターのはじまりです。']",
     "['lit','照明塔に灯りがともって、いよいよナイターのはじまりです。']"),
    # the stadium's scoreboard sentence shows except at dusk and at night (the user: 「夕方、夜以外」)
    ("'スコアボードのボールのマークが、次の試合を待っています。'",
     "['!lit','スコアボードのボールのマークが、次の試合を待っています。']"),
    # the observation tower: the spring sentence about cherry blossom at its foot is dropped (the user: 「消去」); the card in use is the later one, whose deck sentence is 「町じゅうがぐるりと」
    ("'てっぺんの丸い展望デッキからは、町じゅうがぐるりと見わたせます。',['春','春には足もとの広場で、桜が満開になります。']",
     "['!lit','てっぺんの丸い展望デッキからは、町じゅうがぐるりと見わたせます。']"),
    # its dusk-and-night sentence without 「夜は」, as it shows at dusk too (the user)
    ("見わたせます。'],['lit','夜はてっぺんの赤いライトが、空の上でまたたいています。']",
     "見わたせます。'],['lit','てっぺんの赤いライトが、空の上でまたたいています。']"),
    # the fountain plaza: a shorter first sentence (the user)
    ("'2段の噴水から水が吹き上がっては、きらきらと流れ落ちる広場です。'", "'2段の噴水が、きらきら水を落とす広場です。'"),
    # the library: the statue sentence as hearsay (the user: 案1)
    ("'前庭の「開いた本」の像が、本好きの人たちの目じるしになっています。'", "'前庭の「開いた本」の像は、本好きの人たちの目じるしなのだとか。'"),
    # the new building's works: 「最上階へ」 dropped (the user)
    ("'タワークレーンが資材をつり上げては最上階へそっと下ろし、休まず工事をつづけています。'", "'タワークレーンが資材をつり上げてはそっと下ろし、休まず工事をつづけています。'"),
    # the heart plaza: the bench sentence is dropped (the user: 「消去」)
    (",'ベンチでひと休みする人のすがたも見えます。'", ""),
    # its flower-bed sentence reworded (the user: 案3) and shown in every season; the winter 葉ボタン sentence is dropped (the user)
    ("['!冬','まん中の花壇も季節の花でハートがえがかれていて、ハートの中にハートが入れ子になっているのです。'],['冬','冬の花壇には、葉ボタンでハートがえがかれています。']",
     "'よく見ると、まん中の花壇にも季節の花で小さなハートがかくれています。'"),
    # the castle: 「見物の人」 → 「見物人」 (the user)
    ("'塔のてっぺんの旗が風にはためき、門の前では見物の人が見上げています。'", "'塔のてっぺんの旗が風にはためき、門の前では見物人が見上げています。'"),
    # the zoo: the second sentence no longer names the animals again (the user)
    ("'ゾウは耳をぱたぱた、ライオンは岩の上でごろり、ペンギンの親子は今日もなかよしです。'",
     "'耳をぱたぱたさせたり、岩の上でごろんとしたり、みんな思い思いに過ごしています。'"),
    # the farm: a new first sentence for every season, the winter one dropped (the user: 案3, 「冬とかの制限をなくして」)
    ("['!冬','ウマやヒツジが頭を下げて、のんびり草を食べている牧場です。'],['冬','雪の牧場で、ウマやヒツジがのんびり過ごしています。']",
     "'ウマやヒツジに会える、町はずれの牧場です。'"),
    ("ゆっくり流れているよう。',['lit','夜には、五重塔がライトに照らしだされます。']",
     "ゆっくり流れているよう。'"),
    ("'上へいくほど小さくなる5つの屋根が美しい、五重塔のあるお寺です。'",
     "'五重塔のある、静かなお寺です。'"),
    ("'鐘つき堂と石灯籠もあって、ここだけ時間がゆっくり流れているよう。'",
     "'鐘つき堂と石灯籠のある境内は、ここだけ時間がゆっくり流れているよう。'"),
]
ap = argparse.ArgumentParser()
ap.add_argument('--src', default=MAIN)
ap.add_argument('-o')
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    n = t.count(old)
    if n != 1:
        sys.exit(f'anchor found {n} times: {old[:40]}')
    t = t.replace(old, new)   # in order, as when writing, so --check sees what each edit will meet
if a.check:
    print('check ok'); sys.exit(0)
if not a.o:
    sys.exit('give -o OUT')
out = os.path.realpath(a.o)
if out.startswith(os.path.realpath('/home/user/name-town') + os.sep):
    sys.exit('refusing to write into the app folder')
open(out, 'w', encoding='utf-8').write(t)
print('wrote', out)
