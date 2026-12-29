# builds the private test page story.html from a frozen copy of the app (index_orig.html) + fix_story.py (every variant in one file,
# chosen at run time by window.__STV) + the comparison panel (src/panel.js). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/story/'
sys.path.insert(0, D)
import fix_story as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = F.apply(ORIG, F.page_edits())
CFG = {'def': 2,
  'cards': [[0, '現在', '表に町の花・名物あり、季節に誕生月の月、紹介文はひとかたまり', ''],
            [1, '町の花・名物を表から外す', '花と名物は紹介文だけに。季節は「秋（美咲の誕生月から）」', '名前の意味と表で重ならない紹介文'],
            [2, '1＋紹介文を一文ずつ改行', '文言はそのまま、「。」ごとに行を分ける', '絵本・教科書の分かち書き（一文一行）'],
            [3, '2＋表の文言を短く', '季節「秋（美咲の誕生月）」「夏（ひまわりの季節）」、時間「夜（名前の「星」）」、ふたりのシンボルは名前なし', '駅の時刻表・案内表示の1行表記'],
            [4, '2＋レイアウトだけで1行に', '文言は変えず、見出しとの間・字間・スマホの余白を少しつめる', '名刺・カードの項目表の組み方'],
            [5, '3＋4', '短い文言とレイアウトの調整をあわせる', '']],
  'towns': json.load(open(D + 'src/towns.json', encoding='utf-8'))}
P = open(D + 'src/panel.js', encoding='utf-8').read()
a = "renderSaved();setMode('one');\n}\n</script>"
assert t.count(a) == 1
t = t.replace(a, "renderSaved();setMode('one');\nwindow.__STCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
a = "<title>名前からできるまち</title>"
assert t.count(a) == 1
t = t.replace(a, "<title>まちのプロフィール 比較</title>\n<meta name=\"claude:search\" content=\"A private test page for a small town-from-your-name toy that compares versions of the town profile panel: which table rows are kept, how the season and time reasons are worded, and whether the town's introduction text breaks the line after each sentence. Cards switch the version, buttons build sample towns, and every sample town's profile is listed below at the card's own width.\">")
open(D + 'story.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
