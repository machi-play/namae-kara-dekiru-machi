# 名前からできるまち — inventory of every element (main md5 78449b22, 2026-12-15)

Taken from main's code: `LM`/`LMX` (landmarks), `MEAN` (meaning table: character → effect), `makeTown` (cv list: 一 壱 三 朔 斗 彗 凪 鯨 滝 湖), the collection list `CFX` (line ~7071),
`FLK`/`FLN`/`SFL` (flowers), `PAL` (13 palettes), `layout` (cell kinds and lot uses), the renderer's model registry (cars, trees) and drawing code.
"Kanji" is a character in the name that brings the element (from the app's own tables); several are listed, the page uses the first.
Page column: the catalog page card that shows it (✓), or why not.

## 名所 (LM + LMX, 23 + ふれあい牧場 + two landmarks)
| element (app name) | key | kanji | page |
|---|---|---|---|
| 白い灯台 | light | 光 輝 晃 煌 灯 明 (sea towns; inland names get another landmark) | ✓ |
| 時計台 | clock | 時 刻 永 久 悠 遥 | ✓ |
| 風車 | mill | 風 颯 嵐 涼 吹 | ✓ |
| 観覧車 | wheel | 遊 笑 喜 歓 | ✓ |
| 丘の鳥居 | torii | 神 宮 祐 祈 和 叶 | ✓ |
| 市役所 | hall | 央 都 律 吏 司 | ✓ |
| 学校 | school | 士 知 智 学 賢 | ✓ |
| 病院 | hospital | 健 康 医 療 仁 | ✓ |
| 公園 | park | 子 児 友 朋 | ✓ |
| 野外ステージ | stage | 音 歌 奏 響 楽 | ✓ |
| スタジアム | stadium | 勝 克 競 勇 | ✓ |
| 展望タワー | tower | 塔 観 丈 立 二 | ✓ |
| 噴水広場 | fountain | 珠 瑠 璃 玉 | ✓ |
| 図書館 | library | 想 読 書 栞 | ✓ |
| 新しいビルの工事 | newtown | 新 創 建 築 | ✓ |
| ハートの広場 | heart | 愛 心 恋 絆 結 | ✓ |
| お城 | castle | 姫 城 君 | ✓ |
| 動物園 | zoo | 虎 熊 象 兎 鹿 | ✓ |
| ふれあい牧場 | zoo + small | an animal character + 小 里 静 (小さな村) | ✓ |
| お寺と五重塔 | temple | 禅 寺 仏 | ✓ |
| 駅 (線路と駅) | station | 軌 駅 旅 路 | ✓ |
| 商店街 | arcade | 市 商 栄 店 | ✓ (shops inside: 本屋 book, パン屋 bread, カフェ cafe, 電気屋 denki, 薬局 drug, 魚屋 fish, 花屋 flower, 八百屋 veg, お茶屋 tea, 和菓子屋 wagashi, 雑貨屋 zakka — one card for the street) |
| 温泉街 | onsen | 泉 温 湯 湧 | ✓ |
| 見晴らし公園 (展望台) | lookout | 眺 望 景 見; 丘 岡 台 also bring the hill | ✓ |
| 名所がふたつ | lm2 | two landmark characters in one name (演奏) | ✓ |
No landmark character: a random one of the eight LM.

## 家と建物
平屋の家, 2階建ての家, えんとつのある家 (山あい or 冬 towns, 8%), アパート (2–4 floors, on main streets; more in 大きな町), 1階がお店のアパート (60% of flats), 街灯. All ✓.

## 空き地の使い道 (layout `use`)
児童公園 park, 運動場 gnd (2×2), 祠 hok (also on the mountain), 月極駐車場 pk, 自転車置き場 bike, バス停 bus, 物干しのある庭 shed (no washing in winter). All ✓ (each is drawn by chance; the page uses a name whose town has it).

## 木
Models: oak / fat (broadleaf, leaves in the season's colours: 春 cherry pinks, 夏 greens, 秋 reds and yellows), autumn, pineA / pineB (conifers), bush / bushL; winter: bare zelkova (D), cherry with banded bark (S), evergreen camphor (E).
深い森 (森 林 樹 木 …), 竹林 (竹 笹 節 篠). ✓ (春・夏・秋・冬 trees, conifer, forest, bamboo).

## 花 (FLK → FLN; each blooms in its own season unless a season character overrides)
ひまわり 向日葵/陽葵, あじさい 紫陽花, バラ 薔薇, スズラン 鈴蘭, アヤメ 菖蒲/菖, キキョウ 桔梗/梗, ボタン 牡丹/牡, フヨウ 芙蓉, ナデシコ 撫, スミレ 菫, ツバキ 椿, フジ 藤 (藤棚), ラン 蘭, ハス 蓮 (ハスの咲く池), 菜の花 菜, ジャスミン 茉, ウメ 梅, モモ 桃 (花桃の里), タチアオイ 葵, デイジー daisy, コスモス 秋桜.
百合・ゆり: a field of white flowers. 花 咲 香 … with no named flower: the season's flowers (SFL: 春 菜の花 スミレ デイジー スズラン; 夏 あじさい ひまわり タチアオイ; 秋 コスモス キキョウ; 冬 ツバキ ウメ); a winter field rests as スイセンの花畑. 季: the season's flower.
Not reachable by any name: キク, ハギ, ユリ (they have names in FLN but no entry in FLK) — not on the page.
町の花 (FLOWERS, by birth month) is text in the profile only, not drawn — not on the page.

## 田畑・林・花の里
田んぼ (田 稲 穂 …): 水を張った (春) / 青々とした (夏) / 黄金 (秋) / 雪 (冬); 棚田: in the code but switched off in main (layout PV=1 gives the terraces back to the slope) — not on the page; 果樹園 (柚 梨 杏 果 …); 花桃の里 (桃); 藤棚 (藤). ✓

## 水辺
海と砂浜 (海 浜 港 …), 帆船のうかぶ海 (帆 航 舟 船), 凪の海 (凪), 鯨 (鯨), 町をながれる川 (川 河 流 …), 川の橋, 湖 (湖), 池 (池 沼), ハスの咲く池 (蓮), 滝 (滝; brings the hill). ✓

## 乗り物
Cars on the streets: セダン, ハッチバック, ステーションワゴン, タクシー, パトカー (every sixth car: towns with many cars). 救急車 (at the hospital), タクシー at the station, 電車 (165-series 3-car train at the station), 帆船, 屋形船と花火の台船 (fireworks nights). No buses, bicycles or trucks are drawn (only the バス停 and the bike shelter). ✓

## 空
雲ひとつない青空 (陽 晴 日), 空をわたる鳥 (翔 翼 鳥), 広い空と鳥 (空 天 青), 虹 (虹 雫 七 雨; daytime only), 朝の光 (朝 旭), 夕やけ (夕 茜), 夕やけと一番星 (一 壱), 月の夜 (月 夜 宵), 三日月 (三), 新月の星空 (朔), 満天の星 (星 昴 宙), 北斗七星 (斗), ほうき星 (彗), 夏祭りの花火 (火 炎), 雪 (冬 雪 氷). Sun and moon are part of 昼 and 夜. ✓

## 季節と時間
春 夏 秋 冬 (from the birth month, or 春 夏 秋 冬 桜 紅 雪 …) × 朝 昼 夕方 夜 (朝 旭 / 昼 default / 夕 茜 / 夜 月 星). 16 cards. ✓

## 街並みの色 (PAL)
れんが通り 匠, 港の白壁 真 誠, パステル横丁 美 彩, 石畳の旧市街 石 岩, 藍染めの町 藍 紺, 朱塗りの町 朱 赤, 黄色の町 黄, 緑の町 翠, 紫の町 紫, 黒壁の町 黒 墨, 茶色の町 茶, オレンジの町 橙, ピンクの町 ぴんく. ✓

## まちの形
海辺 / 山あい / 川沿い / 丘の上, 大きな町 (大 太 広), 小さな村 (小 里 静), 車がたくさん走る道 (車 道 十), 染め物の旗 (衣 織 紬), 灯台と町のあかり (光 輝 灯), ふたりのまち (two names: a river between, joined by a bridge named after them). ✓

## 人
Walkers are NOT in main yet: there is no code for people walking the streets. The people main has stand or sit at landmarks (userData.person: the park, the stage crowd, the castle gate, the station, the zoo …). The page shows those as 名所にいる人 ✓
