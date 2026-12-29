# Tap check: every person card

How: the test page (autogo snippet) builds the town by the real flow. For each kind of person in it (its `userData.pk` tag, or "untagged"), the camera is aimed at one of them, the
person is projected to the screen and tapped with the mouse (the app's own pointerdown/pointerup). The card that opens is read (`.coN` title, `.coP` text).
"2 taps" means the first tap gave a reaction label (the crowd jumps 「野外ステージ」, the boat rocks) and the second opened the card, as the app does for any reaction.
v1 = main + fix_personcards.py; v2 = main + fix_lmpeople.py + fix_personcards.py. Script: /tmp/claude-0/s/053378638906/scratchpad/pc/tapcheck.js.

Main changed during the work (md5 8109f9c4… → 3486402f…: street walkers added, まちの人 text changed, the モデル line removed). The patch was re-anchored; rows marked * were re-run on
the new main, the others ran on the earlier main with the same patch logic.

| Card key | Town (birth 2000-05-01) | Page | Title shown | Text shown | Note |
|---|---|---|---|---|---|
| person_kid | 子学 | v2 | 公園で遊ぶ子ども | ブランコやすべり台で遊んでいます。 | untagged lmpeople child, park lot |
| person_pupil | 子学, 学健 | v2 | 小学生 | 休み時間の小学生です。校庭で遊んでいます。 | untagged lmpeople child, school lot |
| person_patient | 学健 | v2 | 患者さん | 診察を受けに来た人です。ゆっくり歩いています。 | untagged lmpeople visitor, hospital lot |
| person_zoo | 虎市* | v1, v2 | 来園者 | 動物園に遊びに来た人です。動物をながめています。 | |
| person_farm | 虎村 | v1 | 来場者 | 牧場に遊びに来た人です。馬やひつじを見ています。 | |
| person_temple (walking) | 寺泉* | v1, v2 | 参拝客 | お参りに来た人です。本堂へ向かっています。 | |
| person_temple (praying) | 寺泉 | v2 | 参拝客 | お参りに来た人です。手を合わせています。 | tapped while `userData.pray` was set by lmpeople |
| person_monk | 寺泉* | v1, v2 | お坊さん | このお寺のお坊さんです。ときどき鐘をつきます。 | v2: lmpeople's monk figure |
| person_platform | 健駅* | v1 | 電車を待つ人 | 電車に乗る人です。ホームで電車を待っています。 | |
| person_station | 健駅* | v1 | 駅前の人 | 駅に来た人です。駅前の広場にいます。 | 2 taps |
| person_shopper | 虎市* | v1, v2 | 買い物客 | 買い物に来た人です。お店の品物を見ています。 | |
| person_shopkeeper | 虎市* | v1 | 店員さん | 商店街のお店の人です。店先でお客さんを待っています。 | only from a low view into the shop; from above the shop front covers them (the tap gives 商店街) |
| person_bath | 寺泉* | v1, v2 | 温泉客 | 温泉に来た人です。露天風呂に入っています。 | |
| person_footbath | 寺泉* | v1, v2 | 温泉街の客 | 足湯に入っている人です。足をあたためています。 | |
| person_onsen | 寺泉* | v1, v2 | 温泉街の客 | 温泉街に来た人です。通りを歩いています。 | |
| person_fan | 音城* | v1 | 観客 | ライブを見に来た人です。音楽に合わせて体をゆらしています。 | 2 taps: first the crowd jumps (「野外ステージ」), then the card |
| person_band | 音城* | v1 | バンドマン | ライブのバンドマンです。ステージで演奏しています。 | |
| person_stall | 音城* | v1 | 屋台の人 | 屋台の人です。ホットドッグを焼いています。 | |
| person_castle | 音城* | v1 | 観光客 | お城を見に来た人です。天守を見上げています。 | |
| person_tower | 塔望 | v1 | 観光客 | タワーを見に来た人です。広場で景色をながめています。 | |
| person_lookout | 丘望 | v1 | 近所の人 | 散歩に来た人です。見晴らし台で休んでいます。 | 2 taps. 眺景 gives the tower (no hill): the lookout needs 丘 |
| person_reader | 珠読 | v1 | 図書館の利用者 | 図書館に来た人です。ベンチで本を読んでいます。 | |
| person_library | 珠読 | v1 | 図書館の利用者 | 図書館に来た人です。前の広場を歩いています。 | |
| person_worker | 新愛 | v1 | 建設作業員 | 工事をする人です。新しいビルをつくっています。 | |
| person_rower | 央湖 | v1 | 湖に来た人 | ボートで遊んでいる人です。湖をゆっくりこいでいます。 | 2 taps (the boat rocks first) |
| person_fountain | 珠読 | v1 | 近所の人 | 噴水を見に来た人です。広場で休んでいます。 | |
| person_bench | 新愛 | v1 | 近所の人 | ハートの広場に来た人です。ベンチで休んでいます。 | |
| person_heart | 新愛 | v1 | 近所の人 | 散歩に来た人です。花を見ながら歩いています。 | |
| person_hall | 央湖 | v1 | 来庁者 | 市役所に来た人です。前庭を歩いています。 | |
| person_resident | — | — | — | — | **not reachable**: nobody stands on the new district's plaza in main or in lmpeople (its only people are the helmeted workers → 建設作業員). The card is the newtown lot's default, so a person another patch puts there untagged gets it |
| person (まちの人) | 虎市*, 寺泉*, 音城*, 健駅* | v1 | まちの人 | この町でくらしている人です。どこへ行くところなのでしょう。… (main's text, unchanged) | the new street walkers (untagged, not in a landmark lot) |

Page errors in all runs: 0.
