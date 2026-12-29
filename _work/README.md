# 作業ファイル（来週の続き用）

元の場所：
- `review/` = /home/user/review
- `proposals/` = /home/user/proposals（パッチと説明だけ。生成した HTML・動画・画像は入れていない）
- `tools/` = 点検の道具（scratchpad の lg33/q/tools、dm/dkchk.js、autogo.html、テストページのひな形）

いちばん大事なのは `review/next_week.md`（「来週やること」の元）。

## パッチの共通の使い方
`python3 fix_X.py --src IN.html -o OUT.html [--variant N]`
- `--check` で当てられるかだけ確かめる。
- 本番の index.html には直接書かない。
- 入れる順番は `proposals/merge49/chain.txt` と `run_chain.sh` を見る（今の本番 = merge49 の 54 手）。

## 「決まったこと」(A) → スクリプト
| A | 内容 | スクリプト | 決まりと順番 |
|---|---|---|---|
| 1 | 駅舎の中 案1 | proposals/stationinside/fix_stationinside.py | --variant 1。stationpoke（roof,slope）のあと |
| 2 | 駅の裏口 案2 自動ドア | proposals/stationdoor/fix_stationdoor.py | 案2。stationpoke のあと |
| 3 | 電車の走り方 案1 | proposals/trainrun/fix_trainrun.py | --variant 1。traintypes → cabglow → trainrun の順 |
| 4 | 温泉の人 案1 肩まで | proposals/onsendeep/fix_onsendeep.py | 案1。parasolsteam のあと |
| 5 | 海水浴 クロール | proposals/swimmers/fix_swimmers.py | 案1。ターンを直してから |
| 6 | 鳥居のカード | （スクリプトなし） | 本番の「丘の鳥居」2か所 →「鳥居」 |
| 7 | 傘と行き止まり | proposals/walkers/fix_walkers.py | 海の行き止まりで止まらずに引き返すよう直す |
| 8 | 展望タワーの土台 案1 | proposals/towerbase/fix_towerbase.py | --variant 1。そのあと towerdoor（fix_towerdoor2.py）を高い1階に合わせる |
| 9 | お店の昼 案1 | proposals/shopfront/fix_shopday.py | --variant 1。shopside 2 のあと |
| 10 | 新しいビルの1階 | proposals/towerbottom/fix_towerbottom.py | 直し「1階も上とおなじ」 |
| 11 | 工事中のビル 案2 | proposals/coretop/fix_coretop.py | --variant 2 |
| 12 | 街並みの色 案C | proposals/palettes2/fix_palettes2.py | vC。白壁・れんが・黒壁の細かい決まりは next_week.md A12 |
| 13 | ばら園 案2 | proposals/sunflower/roseedge/fix_roseedge.py + fix_rosearch.py | ふち＋アーチのトンネル |
| 14 | 丘の見晴らし公園 | proposals/hilllookout/fix_hilllookout.py | emptyblock のあと。階段と望遠鏡を直す（画像 528） |
| 15 | 土手の角 | proposals/islandcorner/fix_islandcorner.py | 段差をなくす |
| 16 | 児童公園 案1 | proposals/lotscale/park/fix_park.py | --variant 1。B23・B24 を先に |
| 17 | クレーンの影 | proposals/craneshadow/fix_craneshadow.py | 直し |
| 18 | ベランダの影 案2 | proposals/shadowjag/fix_shadowjag.py | --variant 2 |
| 19 | ペンギン 案1 | proposals/penguintap/fix_penguintap.py | --variant 1 |
| 20 | 杉の雪 案1 | proposals/conifersnow/fix_conifersnow.py | --variant 1。B34（木がはじめから出ている）を先に |
| 21 | タップのカード 案1 | proposals/tapcard/fix_tapcard.py | --variant 1 |
| 22 | 梨 案4かるく | proposals/nashi/fix_nashi.py | --variant 6。つり下がり 0.6 倍（B26）も |

ほか：月のツアーが止まる直し = proposals/tournull/fix_tournull.py（入れるかはユーザー待ち）。

## 点検（本番に入れる前にまとめて1回）
- gate: `NODE_PATH=$(npm root -g) node tools/lg33_tools/gate.js /絶対パス 30 7` → fail 0 / errors 0 / bad 0
- dkchk: `node tools/dm/dkchk.js /絶対パス` → `err []`
- テストページ：tools/page/template_index.html をひな形にし、各 v*.html の `</body>` の前に tools/autogo.html を入れる
