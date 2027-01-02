# 来週やること（作業を始めたらまずここを見る）
決め方：今週はテストページを見て、直しや決定を記録するだけ。サブエージェントは動かさない（使用量のため）。
使用量を減らす決まり（来週も）：新しい会話で始める／点検は本番に入れる前にまとめて1回／動画は動きを見るものだけ／案は1〜2こ／決まった作業は軽いモデルに／ユーザーの指摘はまとめて受ける
同じ内容のページ：https://claude.ai/artifact/2vmfjd3zaPHSVyAFxJvLcQ （slug 0f9b1604-7b48-4050-a1c8-bb8d53eb3969）。記録は next_week.md にだけ書き、ページの更新はその日の最後に1回だけ（python3 /home/user/review/nw_build.py で作り、artifact を更新）。

## A. 決まったこと（記録だけ。来週まとめて作る・入れる）
1. 駅舎の中：案1 明るい改札（fix_stationinside.py --variant 1。stationpoke roof,slope のあと。裏口の扉とはどちらの順でもよい）
2. 駅の裏口の扉：案2 自動ドア（展望タワーの自動ドアとは別。駅舎の中と同じく stationpoke のあと）
3. 電車の走り方：案1 ふつうの電車らしく（/home/user/proposals/trainrun/fix_trainrun.py --variant 1。traintypes→cabglow→trainrun の順、どの順でも同じ結果）
4. 温泉の人：案1 肩まで（parasolsteam のあと。足湯の人はそのまま）
5. 海水浴の人：クロール（案1）。ただしターンの仕方がおかしい → 来週ターンを直してから入れる（どうおかしいかは来週、動画で確かめる）
6. 鳥居のカード：「丘の鳥居」→「鳥居」にする（丘でない町もあるため。本番に「丘の鳥居」が2か所）
7. 傘と行き止まり（walkers）：傘の大きさはこれでよい。ただし海の行き止まりで引き返すとき、少し止まる時間があるのが気に入らない → 止まらずにそのまま向きを変えて引き返すように直してから入れる
8. 展望タワーの土台：案1 天井の高い1階建て（towerbase --variant 1）。このあと展望タワーの自動ドア（QPZmnYkxeNhiG31MkfUULa）を土台に合わせて見せ直す（前に「土台が変わった後にまとめてみる」と決めた件）
9. お店の中の昼の明るさ：案1 昼もあかりをつける（/home/user/proposals/shopfront/fix_shopday.py --variant 1、shopside 2 のあと）
10. 新しいビルの1階：直し「1階も上とおなじ」（towerbottom。石の台と大きなガラスをなくし、白い柱と青いガラスを地面まで。1階の上に横の線1本）
11. 工事中のビルのてっぺん：案2 箱をなくす（coretop --variant 2。いちばん上の床から何も出ないようにする）
13. ばら園のふちとアーチ：案2 ぐるりと囲う＋アーチのトンネル（roseedge+arch。ふちどりは案1と同じ、丸いアーチ3つで短いトンネル）。前からの「通りからの入り口がない町がある」（あとでやること8番）も一緒に確かめる
14. 丘の見晴らし公園：入れる（hilllookout、emptyblock のあと）。丘の町には、いつも見晴らし公園を入れる（ほかの名所で場所がうまっても必ず1つ）。入れる前に直す：見晴らし台の木の階段が台につながっていない（いちばん上の段と台の床のあいだにすき間・段差。画像 next_week_img/522_lookout_steps.png）→ 上の段を台のふちにぴったりつけ、段の高さを台の高さに合わせる。見晴らし台の望遠鏡（緑の柱に筒、黄色い箱）が雑（画像 next_week_img/523_lookout_scope.png）→ 本物の観光地の有料望遠鏡のように作り直す（台座・柱・双眼の頭、のぞき口、コイン口、手すり側を向く）。望遠鏡のお手本の画像あり（next_week_img/528_scope_ref.webp）：銀色、丸い台座をボルトで床にとめる、太い柱、コイン口のついた箱、横にうでのついた双眼の頭。この画像でも階段は台につながっていないので、階段はお手本にしない
15. 土手の角の段差：段差をなくす（islandcorner。芝のふちをなくす）でよい
16. 児童公園：案1 ブランコの前にベンチ（/home/user/proposals/lotscale/park/fix_park.py --variant 1、ベンチを入口の敷石のとなり）。入れる前に、あとでやること23番（すべり台を入口側へ、子の走り方）と24番（ブランコを押す）をやる
17. クレーンの影のちらつき：直し（craneshadow。見た目はそのまま、柱とうでは一つながりの影、細い棒・ロープ・つり具は影を落とさない）
18. ベランダの影のぎざぎざ：案2 少しやわらか（shadowjag --variant 2。近づくと影がこまかく、ふちを少しぼかす。近くで重くなるので、スマホで重ければ細かさを落とす＝あとでやること12番）
19. ペンギンのタップ：案1 ゆっくり見上げる（penguintap --variant 1）。タップしないときの大きいひなの羽ばたきは今のまま（あとでやること6番は終わり）
20. 杉の雪：案1 枝先からすべり落ちる（conifersnow --variant 1）。入れる前に、あとでやること34番（木がはじめから出ている）を直す
21. タップしたときの説明のカード：案1 説明文まで出す＋カードを効果からよける（tapcard --variant 1。ものと動きにかからない横・上・下に置き、しっぽでさす。置いたら動かさない）
22. 梨：案4かるく（nashi --variant 6）。つり下がりを0.6倍にする件（あとでやること26番）も合わせる
12. 街並みの色：案C「今の色の気になる所だけ直す」（palettes2 vC）。白壁の町は「真野（港の白壁）」の色：屋根 緑青・壁 白・窓わく 白（街並みの色を選ぶページの色。ピンクの壁とオレンジの屋根はやめる）。黒壁の町だけは案A「一本の通りだけ」（大通りに面した家だけ黒壁、ほかはふつうの町の色）。その黒壁の通りにはお店を置かない。パステルの町も案C（屋根を壁と同じ色の濃い色に）。れんがの町は「一本の通り」ではなく町ぜんぶ：屋根 赤茶・壁 赤れんが・窓わく クリーム（街並みの色を選ぶページ RxKrQMHQi6brRacQe1oMoT の「匠町（れんが通り）」の色）。黒壁の通りにはお店を置かない。一本の通りの町（黒壁）では、通りに面した家のドア（玄関）を通りの方へ向ける。カードの名前も「黒壁の街並み」→「黒壁通り」（本番に3か所。カードの文も一本の通りに合わせる）。れんがは町ぜんぶなので「れんがの街並み」のまま

## B. 「あとでやる」と言ったこと
1. 月のツアーが止まる不具合の直し（作成・点検済み、/home/user/proposals/tournull/fix_tournull.py）→ 入れるか返事待ち
2. 月の位置：地平線より上に出す直しで、高い視点では月が少し上に見える → 返事待ち
3. 花火（菊と冠菊）と街灯・車の向きのある光は、点検せずに本番に入れた → 点検する
4. 電車の運転席のあかり（cabglow）：比べる画像が撮れていない → 撮り直して見せる
5. 地面と滝の模様も、Macでは波打ちぎわと同じ切れ目が出るかも → 直す
6. （済）ペンギンの大きいひなの羽ばたき → 今のままと決定
7. 灯台の光の筋が島の外までのびる → 切るか聞く
8. ばら園：通りからの入り口がない町がある（野薔薇など、fix_rose v3 由来）
9. トンネルの名前の番号がずれる町がある（陽峰）
10. 家の玄関のノブが下の板に少し重なる
11. 線路の切り口の色（黒すぎたら明るく）
12. ベランダの影：スマホで重ければ細かさを落とす
13. 共有の絵：名所が1つしかない町は札が2枚だけ
14. wallcap は capflicker と重なるので、使うなら最初の直しを飛ばす
15. まだ見ていないページ：人のカード、名所の人
16. 前からの返事待ち：テストページを新しい本番で作り直すか、雪の虹、hillcard、カード11「少し違う」、名所を高くする件、監査のB/D項目
17. 【新】夜駅台（夜・駅）：駅前広場の植えこみに、上の段へのぼる階段がかぶっている（画像 next_week_img/510_stair_station.webp）→ 直す
18. 【新】川をわたる線路の橋：橋脚の土台が水の上の白い板に見え、下へのびる土台（川底からの柱）が見えない（画像 next_week_img/511_rail_bridge.png）→ 直す
19. 【新】同じ画像：駅の近くで線路と枕木の色が変わる（橋の上は濃い茶色、駅の手前は薄い色）→ そろえる。あわせて、レールが橋から駅へ一本につながっていない（とぎれる・ずれる）→ つなげる
20. 【新】踏切のお手本の画像（next_week_img/512_crossing_ref.webp）：黄と黒のしま模様の柱、×の形の踏切の標識、赤い2つのランプ、矢印の板、しまの遮断機。今の踏切をこれに近づける（踏切のテストページ xingpad と一緒に見る）。町の踏切の3Dの形のお手本。もう1枚の画像（next_week_img/513_crossing_sheet.webp）に正面・斜め・側面・背面と部品ごと（警報機・赤色灯・支柱・遮断機）がある。こんな感じでよい。ただし遮断機の箱の上からのびる高いしまの柱（赤丸）はおかしいので、つけない
21. 【新】段差の上り下り（stepwalk）の直し：(1) すれ違いで少し歩道から押し出されただけで、足をのばす動きをしてしまう → 本当に段を降りる（上る）ときだけ、その動きをする。(2) 段を上り下りするとき、足が段の中にくいこむ → 足を段の上にのせる。直してから案1・2を選んでもらう
22. 【新】トンネルを歩く人（tunnelwalk）：人はトンネルの中を歩いて、反対側へ抜けていくようにする（入口で消えたり引き返したりしない）。案1 歩道つき／案2 人のトンネルのどちらにするかは来週聞く
23. 【新】児童公園（park）：すべり台を、子どもが行きやすいように、もう少し入口側へ動かす（画像 next_week_img/514_slide.png）。同じ画像で、子どもがすべり台の台の下（柱の中）に入りこんで見える → あわせて確かめる。公園で遊ぶ子ども（kidsplay）も動かした位置に合わせる。あわせて、すべり台の子（すべり終わってはしごへもどる子）の走り方が少し不自然 → 子どもらしい自然な走り方に直す
24. 【新】ブランコ（児童公園だけでなく、ブランコのあるほかの公園も全部）：タップする（押す）とゆれる。押すたびにゆれがだんだん大きくなる（上限あり、押さなければ少しずつ止まる）。音・吹き出し・画面の説明はなし
25. 【新】ベンチにすわる人：腰（おしり）から太もも、ひざ、すねへのつながりがうまくいっていない。ひざのところで足が折れずに、まっすぐ下へのびて見える（画像 next_week_img/515_bench_sit.png）→ 太ももを座面にのせ、ひざで曲げてすねを下ろす。あわせて、足先が地面にくいこんでいる（画像 next_week_img/516_bench_feet.png）→ 座面の高さに合わせてすねの長さ・角度を決め、足の裏がちょうど地面にのるようにする
26. 【新】りんごと梨の実のつり下がり：枝から実までの長さ（軸）が長すぎる → 今の0.6倍くらいにする（画像 next_week_img/517_apple_stem.png）。りんごをつむ人の手の位置、梨（案4かるく）も合わせる
27. 【新】りんごをつむ人（pickarm）：腕を上げたとき、腕が肩（胴体）とつながっていない。肩のところにすき間・段ができる（画像 next_week_img/518_arm_shoulder.png）→ 腕のつけ根を肩の中におさめ、どの角度でもすき間が出ないようにする。直してから案1・2を選んでもらう
28. 【新】花畑（むらさきの花畑など）：花畑の区画だけ地面が明るい黄緑で、まわりの草地と色がちがう（画像 next_week_img/519_flowerfield_ground.webp）→ 色を変えるのをやめ、まわりと同じ地面の色にする（季節で変わるならまわりに合わせて変わる）。ほかの花畑も同じか確かめる
29. 【新】お店の黄色いしまの日よけ（となりのビルとのあいだ、柱つき）：日よけのふちの黄色い板のところがちらつく（画像 next_week_img/520_awning_flicker.png）→ 重なっている面を離す（ほかのお店の日よけも同じか確かめる）
30. 【新】共有の画像の札（タグ）（画像 next_week_img/521_share_tags.webp、結翔川町＝結愛＆陽翔）：今は「結愛 ハートの広場」「陽 雲ひとつない青空」「7月 夏」で、翔の意味が出ていない → 翔の意味（空をわたる鳥）も札に入れる。そのために、陽の札は短く「青空」でよい、季節の札ははずしてよい。2人のまちでは、札の色を1人目と2人目で変える（1人目の漢字の札と2人目の漢字の札が別の色）。鳥は未定：来週、立体の鳥（案B）を入れたカード（縦長の画像）を作って見てから決める
31. 【新】家庭菜園（kitchengarden）：人は要らない。案1（畝と支柱）は物をふやしただけで、家庭菜園に見えない → 作り直す。本物の家庭菜園の写真を見て、何が家庭菜園らしさになっているか（区切られた畝、葉物の列、トマトの支柱、ネット、じょうろ・道具小屋など）を考えて案を出し直す
32. 【新】踊り場の案6のテストページを作り直す：案6のあとに階段の幅を変えるなど、いろいろな変更を入れたので、それをふまえた今の本番の上で作り直して見せる。玄関の段の横（sidestep）とどちらにするかは、その後で決める
33. 【新】アニメーションが少し固まる：固まるのは町の3Dではなく、はじめの画面（「名前からできる、世界に一つのまち」の家なみ・太陽・鳥、画像 next_week_img/524_intro.webp）と、「まちをつくっています」の画面（色の棒と漢字・名所の名前、画像 next_week_img/525_loading.webp）のアニメーション。待ち時間が1秒くらい長くなってもよい。原因の見当：うしろで町を作る重い計算（形づくり・シェーダーの準備）が同じ流れで動き、そのあいだ画面の動きが止まる。対策：(1) この2つの画面の動きを、計算が重くても止まらない動かし方（CSSの transform・opacity だけのアニメーション）にする。(2) 町づくりを小さく分けて、合間に画面を描く時間を入れる。(3) シェーダーの準備を非同期（compileAsync）にする。(4) 固まる場面を記録して、どこで止まっているか測ってから直す。(5) はじめの説明画面で使う3Dを作るのが重さの原因なら、その最初の3Dでは影を鳥の影だけにする（ほかの影は出さない）
34. 【新】杉の雪のテストページの町（冬・山）：町ができていく途中、まだ生えてくる前のはずの木（雪のない緑の小さな杉）が、はじめから出ている（画像 next_week_img/526_tree_early.webp、右奥の段の上）→ その木も、ほかの木と同じく地面から育って出るようにする（杉の雪の直しで足した物が、町の現れ方のしくみに入っていないかも）
35. 【新】噴の里（噴象、夏・山あり）：低い目線で、アパートをタップしたのに「山」のカードが出て、ピンもアパートをさしている（画像 next_week_img/527_mountain_card.webp）→ タップした場所でいちばん手前にある物のカードを出す。山の当たり判定（見えない広い範囲など）が建物の前に来ていないか確かめる
36. 【新】お坊さんの手（monkhand）のお手本（画像 next_week_img/529_monk_ref.png）：黒い衣に黄色の袈裟、両手で鐘をつく綱を持ち、手首に茶色の数珠（黄色のふさつき）をかける。手は袖から出て、綱をにぎる形。もう1枚のお手本（next_week_img/530_monk_ref2.png）：立っているとき、片手に短い木の棒、もう片手に数珠（黄色のふさつき）を下げて持つ。→ 決め：お坊さんの姿は2枚目（黒い衣・黄色の袈裟・数珠）にして、手は1枚目のように鐘の綱（ひも）を持たせる（木の棒の代わりに綱、数珠は手首にかける）。これに合わせて作り直す（案1 合掌と数珠／案2 ほうき の代わり）
37. 【新】来週、決まったもの（Aの一覧）を全部入れたあとで、全部の要素（名所・季節・時間・天気・人・乗り物など）を確かめられるページを更新する
38. 【新】アプリのアイコンを考える。出発点の画像（next_week_img/531_icon_ideas.webp）：角の丸い四角に、大きな1文字（ま・町・人・市・家など）と、その下に小さな家なみ・木・山・水・太陽・雲。やさしい色。字の形はデザインなので、くずれていてよい（正しい形に直さない）。紫の背景は使わない（青・紫のUIを使わない決まり）。小さくしても読めるか確かめる。いくつか案を出して比べる
39. 【新】石畳の道（cobble）：道がトンネルに入るときは、トンネルの中も石畳にする（今はトンネルの中だけふつうの道になる）

## C. 選んでもらう案（テストページ）
1. 【決定 案1】駅舎の中：https://claude.ai/artifact/PBzFpq9pDPmwMMdg6xG8GL
2. 【決定 案2】駅の裏口：https://claude.ai/artifact/3kKRVF7kfjgf2yKFFS1QaR
3. 【直す：あとでやること18・19番の橋の土台・レールと一緒に】線路の橋：https://claude.ai/artifact/Ac1h41g4PaSg57mR2XDGpP
4. 【決定 案1】電車の走り方：https://claude.ai/artifact/Pm6tTAb8b5enPmYLnN7V4h
5. 【直す：あとでやること20番の踏切の形と一緒に】踏切：https://claude.ai/artifact/VJ9RYdcYmiwGfN9nErzLzg
6. 【決定 案1】温泉の人：https://claude.ai/artifact/4GNJ7ipJvT6d5z3KvQU1WV
7. 【決定 クロール・ターン直す】海水浴の人：https://claude.ai/artifact/NJskLZdVoJa8xm5CrBCjPF
8. 【作り直す：お手本の画像（綱と数珠）】お坊さん：https://claude.ai/artifact/FiF67A5SEWeu1tu5i9MqCp
9. 【直してから選ぶ】りんごをつむ人：https://claude.ai/artifact/SnZxgFD5w5CQKESq8kUmXa
10. 【直してから選ぶ】段差の上り下り：https://claude.ai/artifact/V6T5twk5mE3EYTM4e6i4LT
11. 【直す：歩いて抜ける】トンネルを歩く人：https://claude.ai/artifact/VaB58vQx2p7oqNuiqmSjKB
12. 【決定 傘OK・引き返しを直す】傘と行き止まり：https://claude.ai/artifact/43yaKmScXSpnttkzrfD7YJ
13. 【直してから選ぶ：23番と一緒に】公園で遊ぶ子ども：https://claude.ai/artifact/SMcoTbs1K2qQkC1wtL4H9n
14. 【決定 案1】展望タワーの土台：https://claude.ai/artifact/BWavGnivCCEyM92d4HfwVG
15. 【直してから選ぶ：土台 案1に合わせる（天井の高いホールに合う大きさ・位置に）】展望タワーの自動ドア：https://claude.ai/artifact/QPZmnYkxeNhiG31MkfUULa
16. 【決定 案1】お店の中：https://claude.ai/artifact/Bixtzkg4cNNZkJRYGXxfUf
17. 【決定】新しいビルの1階：https://claude.ai/artifact/GYaUZNX9KaQnTYTaGT1FyU
18. 【決定 案2】工事中のビル：https://claude.ai/artifact/8tn9fYYdKHH5aZgN6AcoCw
19. ドアのちらつき：画像だけ（ページなし）
20. 【決定 案C、白壁はこれ】街並みの色（比べる）：https://claude.ai/artifact/KQg1DngGjNYpsb9grHf6gY
21. 【決定：12番のとおり選んだ】街並みの色（選ぶ）：https://claude.ai/artifact/RxKrQMHQi6brRacQe1oMoT
22. 【作り直す・人はなし】家庭菜園：https://claude.ai/artifact/AJM8pceNLEWZpaaM3E9MWq
23. 【決定 案2】ばら園：https://claude.ai/artifact/NR5ww1XJBeRmSfrKetAPeU
24. 【決定・丘の町にいつも入れる】丘の見晴らし公園：https://claude.ai/artifact/QAtyStDxNMV5UizN6KeJGh
25. 【決定 案1】児童公園：https://claude.ai/artifact/3KhqqK8JTTVM8aDkxUZRdt
26. 【決定 案4かるく】梨：https://claude.ai/artifact/PgqQBzZdZ6x1iKh3TqMrQe
27. 【決定 段差をなくす】土手の段差：https://claude.ai/artifact/XxX9u3epkLU64RoEjt1DhV
28. 玄関の段の横：画像だけ（ページなし）
29. 【来週作り直して見る】踊り場の案6：https://claude.ai/artifact/EgPmy1kE4KAS8t9VLPzuDZ
30. 波打ちぎわと波の速さ：https://claude.ai/artifact/3yQCyLtRNkGk9U4YpYtxjc
31. 【決定 案2】ベランダの影：https://claude.ai/artifact/Txojkk3yi6GNiLcbX9D9Lm
32. 【決定】クレーンの影：https://claude.ai/artifact/PG1g8NSehacaYbwLbHubua
33. 【決定 案1】ペンギン：https://claude.ai/artifact/8LJefV21WcsMdjFjrZsb99
34. 【決定 案1・34番を直してから】杉の雪：https://claude.ai/artifact/SKTE3iHs2b5Mx8rG7wnSg4
35. 【決定 案1】タップのカード：https://claude.ai/artifact/XyoPoSgJaoDRwoZCPV1aQN
36. タップの効果を島の外に出さない：画像だけ（ページなし）
37. 【来週：立体の鳥を入れたカードを見て決める】共有の鳥：画像だけ（ページなし）


## 2027-01-01 追記
- 共有の絵の鳥：絵でかいた鳥に決定ずみ（--birds draw、本体とmainに入っている）。
- 段を歩く人：今のままに決定（案は取り下げ）。プロフィールの表：閉じた。
- 古いテストページ8つ（運転席のあかり・波打ちぎわ・バス停のあかり・深い森・運動場・満月・家の前・花畑の形）を今の本体で作り直した（まちボタンでまちが変わる・最初のアニメなし）。
- 共有の絵の札（タグ）：テストページ作成中。重なる漢字（結愛など）にサブの意味を登録し、まちの要素も増やしてよい（ユーザー了承）。
- テストページの決まり：まちボタンでまちが変わること／オープニング以外は最初のアニメなし／共有ものは送られる絵を横にならべる。
- バス停・自転車置き場の屋根のあかり：いらないので閉じた（今のまま）。運転席うすあかり・お寺3×2・波打ちぎわ3・公園の子ども（走り方2）は本体とmainに入った。
- 家の前（外構）：全部いらないので閉じた（今のまま）。
- 運動場の種類：今のままでよいので閉じた。

## 2027-01-01 (later)
- Decided and in the body: swing (push → higher, still at night) + park card sentence, stage mic (straight stand, no cable, no amps), square flower field, capped globe lamps (park, library, city hall), keyboard stand posts outside, nobody walks into the park at night.
- Decided, in check: lookout path timber edging removed (pathedge --variant 2).
- People look: round + shoe in the leg's colour; children's shoes stay white in summer only (user: OK). Not yet approved for the body.
- Wanted by the user, in work: no walkers into temple / castle / fountain square / zoo at night; comet (彗) in the share picture; day share title easier to read (blue family and yellow marks stay).
- Closed: the temple's monk and the heart square's bench sitters stay at night (user: as they are).
- In the body, not yet on main: lookout path edging removed, lone raised empty plot lowered, raised ground cut off by a street lowered (houses too).
- Sub meanings: the 20 added characters accepted; 博 → library as main (in work); lookout as a sub makes the town a hill town unless the name's main meanings fix another terrain (in work).

- サブの意味のための小さな新しい要素（風鈴、つるしたあかり、ハートの花だんなど）は作らない（ユーザー決定）
- 夜のまちを明るく：2 明るく（ユーザー決定、検査後に本体へ）
- 雪の結晶：2 大小2つずつ（ユーザー決定）
- 夜の図書館と工事中のビル：1 歩く人だけ（本体・mainに入った）
