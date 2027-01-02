import json,sys,subprocess
S='/tmp/claude-0/s/639608065090/scratchpad'
def mk(name,title,search,vs,ts,first=1):
    json.dump({"title":title+"：比べる","search":search,"src":S+"/build/bm.html","first":first,"variants":vs,"towns":ts},open(S+'/oldpages/spec_%s.json'%name,'w'),ensure_ascii=False)
    r=subprocess.run(['python3','../tools/mkpage.py',S+'/oldpages/spec_%s.json'%name,S+'/oldpages/'+name],cwd='/home/user/namae-kara-dekiru-machi/_work/proposals',capture_output=True,text=True)
    print(name,(r.stdout+r.stderr).strip()[-200:])
D='2000-05-01'
W=sys.argv[1:]
def on(n): return not W or n in W
if on('shore'): mk('shore','波打ちぎわ','Shoreline fixes: the seam and step in the foam line, the band left on the sand, the sand shelf under the sea, and optionally faster waves.',
 [["0 今","今の波打ちぎわ",[]],
  ["1 波打ちぎわの直し","白い波の線がずれる所と、砂の上に残る線を直す。砂浜の水ぎわを見る",[["swashlinger/fix_swashlinger.py","--variant","1"],["shorestep/fix_shorestep.py"]]],
  ["2 ＋海の中の砂をなだらかに","1に加えて、海の中の砂の段（まっすぐな線）をなだらかにする",[["swashlinger/fix_swashlinger.py","--variant","1"],["shorestep/fix_shorestep.py"],["seaslab/fix_seaslab.py","--variant","2"]]],
  ["3 ＋波を少し速く","2に加えて、波が来る間を少し短く（約8秒→約6秒）",[["swashlinger/fix_swashlinger.py","--variant","1"],["shorestep/fix_shorestep.py"],["seaslab/fix_seaslab.py","--variant","2"],["shorestep/fix_wavepace.py","--variant","1"]]],
  ["4 ＋波を速く","2に加えて、波が来る間をもっと短く（約5秒）",[["swashlinger/fix_swashlinger.py","--variant","1"],["shorestep/fix_shorestep.py"],["seaslab/fix_seaslab.py","--variant","2"],["shorestep/fix_wavepace.py","--variant","2"]]]],
 [["夏海（夏の昼）","夏海","2000-08-01"],["港（港町）","港","2000-08-01"],["夕凪（夕方・おだやかな海）","夕凪",D]])
if on('fountain'): mk('fountain','夜の噴水の光','Fountain water glow at night. Compare the current bright sparkle, a dimmer glow, and no glow.',
 [["0 今","噴水の上のほうが青白く強く光る",[]],["1 ひかえめ","水の光を3分の1に。下から照らされたくらい",[["fountainglow/fix_fountainglow.py","--variant","1"]]],["2 光らない","水は光らない。広場の明かりだけで見える",[["fountainglow/fix_fountainglow.py","--variant","2"]]]],
 [["瑠夜（夜）","瑠夜",D],["星珠（星の夜）","星珠",D],["夕瑠（夕方）","夕瑠",D]])
if on('moon'): mk('moon','満月','Full moon on nights that are not crescent or new moon. Compare the current fat crescent, a full moon, and a full moon with a wider halo.',
 [["0 今","太めの三日月",[]],["1 満月","まるい月。うすい模様つき",[["fullmoon/fix_fullmoon.py","--variant","1"]]],["2 満月＋大きめの光の輪","1と同じ月で、まわりの光の輪が少し広い",[["fullmoon/fix_fullmoon.py","--variant","2"]]]],
 [["月子","月子",D],["星夜（海辺）","星夜","2000-08-01"],["夜央","夜央",D],["三灯（三日月のまま）","三灯","2000-01-15"]])
F=lambda n:[["forest/fix_forest.py","--variant",str(n)],["forest2/fix_forest2.py"],]
if on('forest'): mk('forest','深い森','Deep forest towns drawn as real woods. Compare coppice, cedar plantation and shrine grove.',
 [["0 今","木が1〜2本ずつ、島じゅうにまばらに立つ",[]],["1 雑木林","高さのちがう広葉樹がかさなり、下にササや低い木",F(1)],["2 杉の林","まっすぐな杉が列にならぶ",F(2)],["3 鎮守の森","大きな古い木のまわりに常緑の木",F(3)]],
 [["森","森",D],["深緑","深緑",D],["楓（秋）","楓","2000-11-01"],["桜木（春）","桜木","2000-04-01"]])
H=lambda n:[["houseroad/fix_houseroad.py","--variant",str(n)]]
if on('house'): mk('house','家の前（外構）','House frontage: paths from doors to the street, parking pads, block walls or open gate posts.',
 [["0 今","家が芝生の上にそのまま立つ",[]],["1 自然な小道","玄関から道まで、飛び石や土の小道でつなぐ",H(5)],["2 駐車場＋ブロック塀","しき石の道、となりに駐車場と車、家の前にひくい塀と門柱",H(3)],["3 駐車場＋門柱だけ","しき石の道と駐車場。塀はなく、玄関わきにポストつきの柱",H(4)]],
 [["山田","山田",D],["美咲（パステル）","美咲",D],["真（白壁）","真",D]])
if on('field'): mk('field','花畑の形','Flower field shape kept clear of buildings and streets. Compare trimmed compact field and rectangular field away from streets.',
 [["0 今","花畑が家のすぐわきまで入りこむ",[]],["1 家のまわりをあける","家や建物のとなりは芝生にして、花畑をまとまった形に",[["sunflower/fix_fieldtrim.py","--variant","1"]]],["2 四角い花畑","花畑を四角にして、道と玄関の前をあける",[["sunflower/fix_fieldtrim.py","--variant","2"]]]],
 [["花","花",D],["菜々","菜々",D],["葵（夏）","葵","2000-08-01"],["桜","桜","2000-04-01"]])
if on('bike'): mk('bike','商店街の自転車','Remove the parked bicycle in the shopping arcade lane.',
 [["0 今","商店街の通りに自転車が1台とまっている",[]],["1 自転車なし","自転車をなくす",[["arcadebike/fix_arcadebike.py"]]]],
 [["商","商",D],["栄","栄",D],["市夜（夜）","市夜",D]])
if on('hill'): mk('hill','丘のまちのカード','Card text for plain grass and open lots at the foot of a hill town: no longer all labelled hill.',
 [["0 今","丘のまちで、ふもとの芝生や公園をタップすると全部「丘」と出る",[]],["1 直す","ふもとの芝生は「空き地」、公園などはその名前が出る。高い段の芝生だけ「丘」",[["hillcard/fix_hillcard.py"]]]],
 [["陸","陸",D],["野原","野原",D],["丘","丘",D]])
St=lambda n:[["story/fix_story.py","--variant",str(n)]]
if on('story'): mk('story','まちのプロフィールの表','Town profile panel rows and story layout. Compare fewer rows, line breaks per sentence, and shorter wording with tighter layout.',
 [["0 今","今のプロフィール",[]],["1 行をへらす","町の花・名物の行をなくし、季節の理由を短く",St(1)],["2 ＋物語を一文ずつ改行","1に加えて、物語を「。」ごとに改行",St(2)],["3 ＋短い言葉とつめた配置","2に加えて、言葉を短くし、スマホで1行におさまるよう幅をつめる",St(5)]],
 [["美咲","美咲","2000-10-01"],["星夏","星夏","2000-08-01"],["雪花","雪花","2000-01-15"]])
Lp=lambda n:[["busstopsign/lamp/fix_shelterlamp.py","--variant",str(n)]]
if on('lamp'): mk('lamp','バス停・自転車置き場の屋根のあかり','Light under the bus shelter and the cycle port at dusk and night. Compare under-roof light, low footway lamp, and small solar light.',
 [["0 今","屋根の下にあかりはない",[]],["1 屋根うらの照明","屋根のうらに細い照明。屋根の下の地面が明るい",Lp(1)],["2 ひくい街灯","屋根のはしにひくい街灯が1本立つ",Lp(2)],["3 ソーラーの小さなあかり","屋根の上に小さなパネル、屋根の下に小さなあかり",Lp(3)]],
 [["翔斗（夜）","翔斗","2000-11-01"],["和希（冬の夜）","和希","2000-01-01"],["一斗（夕方）","一斗","2000-11-01"]])
Bn=lambda n:[["backnet/fix_backnet.py","--variant",str(n)]]
if on('ground'): mk('ground','運動場の種類','Sports ground made one kind: baseball ground, multi-purpose ground with track and goals, or tennis court.',
 [["0 今","すみにネット、地面はコートの線。何の運動場かわかりにくい",[]],["1 野球","すみのネットをホームにして、白い線と土の内野、ベース",Bn(1)],["2 多目的グラウンド","ネットなし。白いトラックの線と、両はしに小さなサッカーゴール",Bn(2)],["3 テニスコート","ネットなし。テニスの線とネット、まわりに高い緑のフェンス",Bn(3)]],
 [["山田","山田",D],["美咲","美咲",D],["陸（丘のまち）","陸",D]])
