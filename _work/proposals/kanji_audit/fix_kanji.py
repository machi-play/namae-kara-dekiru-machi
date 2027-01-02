#!/usr/bin/env python3
"""[kanji_audit] 漢字を意味で選んだ行へ移す（ユーザー決定 12/11「全て移して」＋ ユーザーが選んだ字）。
  - 監査 /home/user/review/kanji_audit.md の移動案 270字（旧字を新字の行にそろえる 48字、勤→れんが を含む）と、ユーザーが足した字（MOVES の下の方：串・伐・位、user_picks_1211.md の 145字、user_picks_1211b.md の 61字、user_picks_1211c.md の 8字（第3・4弾）、user_picks_1211d.md の第5〜8弾。見・視は展望台の行の担当が入れるので、ここには入れない）
  - 入力は NFKC 正規化されるので一度も当たらない CJK 互換漢字（U+F900–FAFF）を表から消す。標準の字がどの行にもないときは、標準の字を同じ行へ（禍）
  - 二重の 厚 を後の行（大きな町）から消す。字のない部首の行（かぜ）と、どこからも使われない KNONE・KANJI_N を消す。空だった 果樹園 の行に果物の字を入れる
  - 増增（kanji_zou/fix_zou.py）：先に当てても当てなくてもよい。当てていなければ、このスクリプトが 増增 を 大きな町（意味の行）へ移すので、fix_zou.py は要らなくなる（後から当てると置き換え元が見つからず止まる）
字を足すには USER の最後に (行の名前, 字) を加えるだけ（同じ字は先の指定が勝つ。監査の AUDIT よりは USER が勝つ）。すでに目当ての名前の行（部首の行でない）にある字はそのまま。移す字は今ある行（名前の辞典・意味・部首）からすべて消え、その名前の最初の「意味」の行へ入る
（BESIDE の字は、指定した字のいる名前の辞典の行へ入る（斜→丘岡台の行）。展望タワーと、意味の行がない名前は、果樹園の行の前に新しい意味の行を作る。効果は同じ名前の行からそのまま写す）。
usage: fix_kanji.py [--check] --src SRC [-o OUT]     (never writes the main file; every row it edits must occur exactly once)"""
import argparse, sys, os, re, unicodedata
MAIN = os.path.realpath('/home/user/name-town/index.html')
AUDIT = [  # (target row label, kanji): the audit's own moves (kanji_audit.md); any user pick overrides these
    ('町をながれる川', '鮎鱒堰堀葦芦荻'),
    ('池のあるまち', '鯉'),
    ('海辺のまち', '崎埼礁砂藻'),
    ('帆船のうかぶ海', '漕浬網'),
    ('温泉街', '浴溫沸'),
    ('山にかこまれた土地', '険險洞窟鉱坑'),
    ('見晴らしのいい丘', '茅萱'),
    ('黄金の田んぼ', '墾芋茄蕎蕪藁鍬俵收穗穰鎌箕沃畜乳旨'),
    ('果樹園', '柿檎枇萄葡橘栗菓瓜'),
    ('深い森', '茸栃狩蔦蕨葛柾斧巣猪'),
    ('竹林', '竺竿笠簾籠筒'),
    ('一面の花畑', '園苑薗庭'),
    ('動物園', '犀獣獸羚丑申犬豚狼'),
    ('お城', '王后媛陛侍鎧剣劍刀砦璽甲兵盾楯守侯藩帝殿'),
    ('お寺と五重塔', '佛德禪刹薩菩庵坊陀鐘'),
    ('鳥居', '霊壽欽奉崇'),
    ('時計台', '傳恆閏昨曜継'),
    ('音楽フェスのステージ', '琵樂聽謠演劇譜唱幕座伶声拍詞'),
    ('観覧車', '圓嬉莞'),
    ('子どもが遊ぶ公園', '兒讓童幼兄父姉妹孫鞠毬'),
    ('スタジアム', '勳將壘球走捷褒賞戦的'),
    ('ハートの広場', '縁緣慕寵婚逢'),
    ('染め物の旗がはためく通り', '染綿縫繡縞絹糸布緖旗幡繭錦衿襟袴裳袖帯帶装裝服巾綸繊纖績紐翻'),
    ('茶色の街並み', '褐'),
    ('黄色の街並み', '黃'),
    ('黒壁の街並み', '黑'),
    ('白壁の街並み', '愼素'),
    ('れんがの街並み', '勤鍛錬鍊磁塑彫室邸'),
    ('石畳の街並み', '鑄'),
    ('小さな村', '靜郷庄郊細寂'),
    ('大きな町', '彌集'),
    ('商店街', '繁榮亭'),
    ('市役所', '廳郵'),
    ('病院', '藥衞賴'),
    ('学校', '專机椅驗硯録才範寮'),
    ('本がならぶ図書館', '敍頁帖撰俳'),
    ('展望タワー', '覽階'),
    ('灯台と町のあかり', '顯'),
    ('町のあかり', '電蠟'),
    ('丘の風車', '氣凉扇'),
    ('朝の光', '露肇黎醒'),
    ('月の夜', '曖睡眠冥'),
    ('空にかかる虹', '傘濡'),
    ('夏祭りの花火', '盆'),
    ('車がたくさん走る道', '步駐辻速駕'),
    ('線路と駅', '帰線汽'),
    ('噴水広場', '噴'),
]
USER = [  # the user's picks, earliest first: when two batches name the same kanji, the EARLIER pick wins
    # ユーザーが行なしの一覧から選んだ字（12/11）
    ('商店街', '串'),   # 串焼き・串カツの店
    ('深い森', '伐'),   # 木を伐る・伐採
    ('お城', '位'),     # 位・王位
    # ユーザー指定の追加 user_picks_1211.md（12/11）。見・視は保留（展望台の行の担当と調整中）
    ('海辺のまち', '辺螺'),
    ('帆船のうかぶ海', '亘亙丸隻'),
    ('町をながれる川', '遡州梁'),
    ('池のあるまち', '窪'),
    ('黄金の田んぼ', '種肥瓢'),
    ('春の季節', '融'),
    ('雲ひとつない青空', '瞭'),
    ('月の夜', '影'),
    ('満天の星', '憬'),
    ('月のない新月の星空', '晦'),   # 指定の名前は「新月の星空」
    ('一面の花畑', '四'),
    ('深い森', '株'),
    ('空をわたる鳥', '啄'),
    ('丘の風車', '疾凧'),
    ('灯台と町のあかり', '窓'),
    ('お寺と五重塔', '五僧尼'),
    ('時計台', '秒週嗣胤'),
    ('観覧車', '旋巡'),
    ('音楽フェスのステージ', '弾彈管踏頌'),
    ('子どもが遊ぶ公園', '振揺搖伸育親休共協団團誼悌'),
    ('スタジアム', '打射覇拳'),
    ('展望タワー', '眼喬尖'),
    ('本がならぶ図書館', '記誌語句刊版稿註訳偲'),
    ('クレーンが立つ新しい町', '竣改'),
    ('学校', '科試験解答算講課儒孜'),
    ('市役所', '議委部務票要'),
    ('病院', '診救援扶看'),
    ('ハートの広場', '感惚惹恕憐伴侶契誓姻嫁婿'),
    ('お城', '爵扉'),
    ('線路と駅', '列乗乘発着停待往訪搭券鞄'),
    ('商店街', '品巷儲価貨'),
    ('動物園', '仔鞍蹄厩牙亥巳'),
    ('車がたくさん走る道', '交運搬送亨辿'),
    ('大きな町', '層億住'),
    ('白壁の街並み', '允倉醸'),
    ('パステルの街並み', '飾粧'),
    ('染め物の旗がはためく通り', '機摺'),
    # ユーザー指定の追加 第2弾 user_picks_1211b.md（12/11）。「商店街（旧字）」の價は 商店街 へ
    ('海辺のまち', '干'),
    ('帆船のうかぶ海', '曳'),
    ('山にかこまれた土地', '宕'),
    ('町をながれる川', '跨'),
    ('見晴らしのいい丘', '斜'),
    ('黄金の田んぼ', '刈臼'),
    ('朝の光', '始'),
    ('雲ひとつない青空', '巽'),
    ('月の夜', '半'),
    ('満天の星', '仰'),
    ('雪のふる冬', '極'),
    ('空にかかる虹', '弧'),
    ('空をわたる鳥', '卵'),
    ('時計台', '計跡'),
    ('音楽フェスのステージ', '符催'),
    ('スタジアム', '体足稽'),
    ('展望タワー', '弐眸'),
    ('本がならぶ図書館', '言辞諺刷題蒐'),
    ('学校', '卒授問励'),
    ('市役所', '警'),
    ('お寺と五重塔', '迦釈'),
    ('ハートの広場', '妻婦'),
    ('線路と駅', '迎行'),
    ('商店街', '喫料値卸靴厨肴饗'),
    ('温泉街', '呂'),
    ('動物園', '飼角'),
    ('クレーンが立つ新しい町', '械'),
    ('白壁の街並み', '酒釀'),
    ('れんがの街並み', '器皿盃矩'),
    ('染め物の旗がはためく通り', '革'),
    ('商店街', '價'),
    # ユーザー指定の追加 第3弾 user_picks_1211c.md（12/11）
    ('子どもが遊ぶ公園', '径'),
    ('果樹園', '採'),
    ('れんがの街並み', '欧'),
    ('お寺と五重塔', '撞毘'),
    ('音楽フェスのステージ', '騒'),
    # 第4弾（user_picks_1211c.md の batch 4）
    ('本がならぶ図書館', '訂評'),
    # 第5弾 user_picks_1211d.md（部首の行の字を意味の行へ。増增は fix_zou.py と同じ行：zou を当てた後なら何もしない）
    ('染め物の旗がはためく通り', '緩級給繰系経継絞綱細索纂縞終縦縮紹績繊繕素総続締纏縄納繁紐紛縫繭綿約絡累練緻縱纖繡繫襖褐衿襟袴裁襲裳製装袖袋表複褒裏裡裝翻蚕'),
    ('竹林', '箇竿笈筋筒箔箱箸筈箕籠'),
    ('動物園', '騰馴'),
    ('果樹園', '柿橘栗檎枇柘萄葡'),
    ('黄金の田んぼ', '芋茄蕎蕪藁蓑鍬鎌墾沃棚桑'),
    ('深い森', '茸蔭'),
    ('町をながれる川', '鮎鯉鱒葦芦荻菅茅萱堰'),
    ('海辺のまち', '網砂礁崎浬'),
    ('帆船のうかぶ海', '桟漕'),
    ('温泉街', '溫浴硫沸'),
    ('お寺と五重塔', '袈裟禪鐘庵'),
    ('お城', '王璽堀壕守'),
    ('ハートの広場', '縁緣'),
    ('線路と駅', '線汽'),
    ('車がたくさん走る道', '駐'),
    ('学校', '驗'),
    ('スタジアム', '球'),
    ('音楽フェスのステージ', '琵宴'),
    ('商店街', '珈'),
    ('本がならぶ図書館', '閲録硯'),
    ('時計台', '閏針碑'),
    ('月の夜', '曖'),
    ('丘の風車', '凉'),
    ('夏の季節', '蟬'),
    ('子どもが遊ぶ公園', '集庭'),
    ('大きな町', '増增'),
    # 第6・7弾（user_picks_1211d.md）
    ('れんがの街並み', '戸'),
    ('市役所', '所'),
    # 第8弾（user_picks_1211d.md の batch 8）
    ('音楽フェスのステージ', '騷'),
]
BESIDE = {'斜': '丘'}   # put these in the name-dictionary row that holds the given kanji, whatever that row is called (斜 goes with 丘岡台, so the lookout's hill-row rule gives it the 展望台; the user's choice 12/11)
NO_EXTEND = {'展望タワー'}   # the lookout agent edits the tower rows: new kanji for it get a row of their own
a = argparse.ArgumentParser(); a.add_argument('--check', action='store_true'); a.add_argument('--src', required=True); a.add_argument('-o')
o = a.parse_args(); s = open(o.src, encoding='utf-8').read()
def die(m): sys.exit('fix_kanji: ' + m)
moves, byuser = {}, set()
for t, ks in AUDIT:
    for c in ks:
        if c in moves: die('listed twice in AUDIT: ' + c)
        moves[c] = t
for t, ks in USER:
    for c in ks:
        if c in byuser:
            if moves[c] != t: print('note: %s — earlier user pick %s kept over %s' % (c, moves[c], t))
            continue
        if c in moves and moves[c] != t: print('note: %s — user pick %s over the audit\'s %s' % (c, t, moves[c]))
        moves[c] = t; byuser.add(c)
if s.count('const MEAN=') != 1 or s.count('const KM=') != 1: die('tables not found')
m0, k0, e0 = s.index('const MEAN='), s.index('const KM='), s.index("const KNONE='") if "const KNONE='" in s else s.index('const SFRD=')
MR = re.compile(r"\['([^']*)','([^']*)','([^']*)','([^']*)',(\{[^{}]*\})\]")
KR = re.compile(r"\['([^']*)','([^']*)','([^']*)',(\{[^{}]*\})\]")
rows = [dict(k='M', txt=m.group(0), ch=m.group(1), src='', lab=m.group(4), eff=m.group(5)) for m in MR.finditer(s, m0, k0)]
rows += [dict(k='K', txt=m.group(0), ch=m.group(1), src=m.group(2), lab=m.group(3), eff=m.group(4)) for m in KR.finditer(s, k0, e0)]
for r in rows: r['new'] = list(r['ch'])
home = {}
for c, a in BESIDE.items():
    h = [r for r in rows if r['k'] == 'M' and a in r['ch']]
    if len(h) != 1: die('no single name-dictionary row holds ' + a)
    home[c] = h[0]
labels = {r['lab'] for r in rows}
for c, t in moves.items():
    if t not in labels: die('no row named ' + t)
    if c not in s[m0:e0] and not any(unicodedata.normalize('NFKC', x) == c for x in s[m0:e0]): pass   # a kanji with no row yet is fine
comp = lambda c: 0xF900 <= ord(c) <= 0xFAFF
for r in rows:                                   # 1. take the moved kanji out of every row
    r['new'] = [c for c in r['new'] if c not in moves or (home[c] is r if c in home else r['lab'] == moves[c] and (r['k'] == 'M' or r['src'] == '意味'))]
for r in rows:                                   # 2. drop compatibility ideographs (the input is NFKC-normalised, so they never match)
    for c in [x for x in r['new'] if comp(x)]:
        n = unicodedata.normalize('NFKC', c); r['new'].remove(c)
        if n not in moves and not any(n in q['new'] for q in rows):
            r['new'].append(n); print('note: %s U+%04X was the only entry; standard %s U+%04X put in the same row (%s %s)' % (c, ord(c), n, ord(n), r['lab'], r['src']))
dup = [r for r in rows if r['k'] == 'K' and '厚' in r['new']]   # 3. 厚 stays only in its first row
for r in dup[1:]: r['new'].remove('厚')
eff = {}
for r in rows: eff.setdefault(r['lab'], r['eff'])
extra = {}
orchard = [r for r in rows if r['k'] == 'K' and r['lab'] == '果樹園' and r['src'] == '意味']
if len(orchard) != 1: die('orchard row not found once')
for c, t in moves.items():                       # 4. put the moved kanji in the first 意味 row of the target (or a new row)
    if c in home:
        if c not in home[c]['new']: home[c]['new'].append(c)
        continue
    if any(c in r['new'] and r['lab'] == t and (r['k'] == 'M' or r['src'] == '意味') for r in rows): continue   # already there
    tg = next((r for r in rows if r['k'] == 'K' and r['src'] == '意味' and r['lab'] == t), None) if t not in NO_EXTEND else None
    (tg['new'].append(c) if tg else extra.setdefault(t, []).append(c))
edits = []
for r in rows:
    nc = ''.join(r['new'])
    if r['k'] == 'K' and not nc and r['lab'] != '果樹園': edits.append((r['txt'] + ',\n ', ''))      # 5. rows left with no kanji go
    elif nc != r['ch']: edits.append((r['txt'], r['txt'].replace("['" + r['ch'] + "'", "['" + nc + "'", 1)))
ins = ''.join("['%s','意味','%s',%s],\n " % (''.join(cs), t, eff[t]) for t, cs in extra.items())
if ins:
    i = [j for j, e in enumerate(edits) if e[0] == orchard[0]['txt']]
    if i: edits[i[0]] = (edits[i[0]][0], ins + edits[i[0]][1])
    else: edits.append((orchard[0]['txt'], ins + orchard[0]['txt']))
for old, new in edits:
    if s.count(old) != 1: die('row found %d times: %s' % (s.count(old), old[:50]))
kn = re.search(r"const KNONE='[^']*';\n", s)     # 6. the unused KNONE list
if kn and s.count('KNONE') != 1: die('KNONE is referenced somewhere: not removing it')
kj = re.search(r"const KANJI_N=\d+;\n", s)       # 7. the unused KANJI_N
if kj and s.count('KANJI_N') != 1: die('KANJI_N is referenced somewhere: not removing it')
if o.check: print('ok: %d rows to edit, each found exactly once; %d kanji to move; KNONE %s; KANJI_N %s' % (len(edits), len(moves), 'found, unreferenced' if kn else 'already gone', 'found, unreferenced' if kj else 'already gone')); sys.exit(0)
if not o.o: die('-o OUT required')
if os.path.realpath(o.o) == MAIN: die('refusing to write the main file')
if kn: s = s.replace(kn.group(0), '', 1)
if kj: s = s.replace(kj.group(0), '', 1)
for old, new in edits: s = s.replace(old, new, 1)
blk = s[s.index('const MEAN='):s.index('const SFRD=')]          # every kanji in at most one row, no compatibility ideographs
assert not any(comp(c) for c in blk), 'compatibility ideograph left'
seen = set()
for m in re.finditer(r"\['([^']*)','[^']*',", blk):
    for c in m.group(1):
        if '㐀' <= c <= '鿿' or c > '￿':
            assert c not in seen, 'kanji in two rows: ' + c
            seen.add(c)
open(o.o, 'w', encoding='utf-8').write(s); print('wrote %s (%d rows edited, %d new rows)' % (o.o, len(edits), len(extra)))
