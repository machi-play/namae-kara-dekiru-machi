/* the catalog's elements: g group, n name as the app calls it, c what brings it (a character of the name, or a condition), q the name the town is made from (m its birth month), o overrides, f the focus (lm: a landmark; cell: a predicate on a layout cell; obj: a predicate on a 3D object; none: the app's own starting view) */
const CAT_SECS=[{k:'lm',n:'名所'},{k:'house',n:'家と建物'},{k:'lot',n:'空き地の使い道'},{k:'tree',n:'木'},{k:'flower',n:'花'},{k:'land',n:'田畑・林・花の里'},{k:'water',n:'水辺'},{k:'car',n:'乗り物'},{k:'sky',n:'空'},{k:'st',n:'季節と時間'},{k:'pal',n:'街並みの色'},{k:'town',n:'まちの形'},{k:'ppl',n:'人'}];
const LMF=(k,o={})=>({lm:k,...o});
const CAT_ITEMS=[
/* 名所: LM (the app's eight) and LMX; the character that brings each, from the app's meaning table */
{g:'lm',n:'白い灯台',c:'光・輝・灯（海辺のまち）',q:'灯',f:LMF('light',{d:8,dy:1.15,el:16})},
{g:'lm',n:'時計台',c:'時・永・悠',q:'時',f:LMF('clock',{d:5,dy:.6,el:24})},
{g:'lm',n:'風車',c:'風・颯・涼',q:'風',f:LMF('mill',{d:5,dy:.6,el:24})},
{g:'lm',n:'観覧車',c:'遊・笑・喜',q:'遊',f:LMF('wheel',{d:6.5,dy:1,el:20})},
{g:'lm',n:'鳥居',c:'神・祈・和',q:'神',f:LMF('torii',{d:4.5,dy:.4,el:24})},
{g:'lm',n:'市役所',c:'央・都・律',q:'都',f:LMF('hall')},
{g:'lm',n:'学校',c:'知・智・学',q:'学',f:LMF('school')},
{g:'lm',n:'病院',c:'健・医・仁',q:'医',f:LMF('hospital')},
{g:'lm',n:'公園',c:'子・友・朋',q:'友',f:LMF('park')},
{g:'lm',n:'野外ステージ',c:'音・歌・奏',q:'歌',f:LMF('stage')},
{g:'lm',n:'スタジアム',c:'勝・競・勇',q:'勝',f:LMF('stadium')},
{g:'lm',n:'展望タワー',c:'塔・観・立',q:'塔',f:LMF('tower')},
{g:'lm',n:'噴水広場',c:'珠・瑠・玉',q:'珠',f:LMF('fountain')},
{g:'lm',n:'図書館',c:'読・書・栞',q:'書',f:LMF('library')},
{g:'lm',n:'新しいビルの工事',c:'新・創・建',q:'建',f:LMF('newtown')},
{g:'lm',n:'ハートの広場',c:'愛・心・結',q:'愛',f:LMF('heart')},
{g:'lm',n:'お城',c:'城・姫・君',q:'城',f:LMF('castle',{d:6.5})},
{g:'lm',n:'動物園',c:'虎・熊・象',q:'象',f:LMF('zoo')},
{g:'lm',n:'ふれあい牧場',c:'動物の字＋小・里（小さな村の動物園）',q:'小兎',f:LMF('zoo')},
{g:'lm',n:'お寺と五重塔',c:'禅・寺・仏',q:'寺',f:LMF('temple')},
{g:'lm',n:'駅',c:'駅・旅・路',q:'駅',f:LMF('station')},
{g:'lm',n:'商店街',c:'市・商・店',q:'商',f:LMF('arcade',{d:6,el:45})},
{g:'lm',n:'温泉街',c:'泉・温・湯',q:'温',f:LMF('onsen')},
{g:'lm',n:'見晴らし公園',c:'丘・岡・台（丘の上のまち）',q:'丘',f:LMF('lookout')},
{g:'lm',n:'名所がふたつ',c:'名所の字がふたつ（演奏 → 観覧車と野外ステージ）',q:'演奏',f:null},
/* 家と建物 */
{g:'house',n:'平屋の家',c:'どのまちにも',q:'の',f:{cell:"c.o&&c.o.k==='b'&&!c.o.apt&&c.o.fl===1",street:1,d:3.4,el:34}},
{g:'house',n:'2階建ての家',c:'どのまちにも',q:'の',f:{cell:"c.o&&c.o.k==='b'&&!c.o.apt&&c.o.fl===2",street:1,d:3.4,el:34}},
{g:'house',n:'えんとつのある家',c:'山あいか冬のまちに、ときどき',q:'雪',m:1,f:{cell:"c.o&&c.o.k==='b'&&c.o.chim",street:1,d:3.4,el:34}},
{g:'house',n:'アパート',c:'大通りぞい',q:'の',f:{cell:"c.o&&c.o.k==='b'&&c.o.apt&&!c.o.shop",street:1,d:3.4,el:34}},
{g:'house',n:'1階がお店のアパート',c:'大通りぞい',q:'の',f:{cell:"c.o&&c.o.k==='b'&&c.o.shop",street:1,d:3.4,el:34}},
/* 空き地の使い道 */
{g:'lot',n:'児童公園',c:'空き地に',q:'の',f:{cell:"c.use&&c.use.k==='park'",street:1,d:3.4,el:34}},
{g:'lot',n:'運動場',c:'空き地（2×2）に',q:'の',m:4,f:{cell:"c.use&&c.use.k==='gnd'",group:1,d:5,el:38}},
{g:'lot',n:'祠',c:'空き地や山の上に',q:'の',f:{cell:"c.use&&c.use.k==='hok'",street:1,d:3.4,el:34}},
{g:'lot',n:'月極駐車場',c:'通りぞいの空き地に',q:'の',f:{cell:"c.use&&c.use.k==='pk'",street:1,d:3.4,el:34}},
{g:'lot',n:'自転車置き場',c:'アパートの横に',q:'の',m:7,f:{cell:"c.use&&c.use.k==='bike'",street:1,d:3.4,el:34}},
{g:'lot',n:'バス停',c:'通りぞいの空き地に',q:'ん',m:4,f:{cell:"c.use&&c.use.k==='bus'",street:1,d:3.4,el:34}},
{g:'lot',n:'物干しのある庭',c:'家の横に（冬は洗濯物なし）',q:'の',f:{cell:"c.use&&c.use.k==='shed'",street:1,d:3.4,el:34}},
/* 木 */
{g:'tree',n:'春の木',c:'春',q:'の',m:4,f:{cell:"c.o&&c.o.k==='t'&&c.o.tr.some(t=>!t.con)&&c.e<=1",d:3.6,el:36}},
{g:'tree',n:'夏の木',c:'夏',q:'の',m:7,f:{cell:"c.o&&c.o.k==='t'&&c.o.tr.some(t=>!t.con)&&c.e<=1",d:3.6,el:36}},
{g:'tree',n:'秋の紅葉',c:'秋・紅・楓',q:'楓',f:{cell:"c.o&&c.o.k==='t'&&c.o.tr.some(t=>!t.con)&&c.e<=1",d:4,el:55}},
{g:'tree',n:'冬の木（はだかの木と常緑樹）',c:'冬',q:'の',m:1,f:{cell:"c.o&&c.o.k==='t'&&c.o.tr.some(t=>!t.con)&&c.e<=1",d:3.6,el:36}},
{g:'tree',n:'針葉樹',c:'どのまちにも',q:'の',f:{cell:"c.o&&c.o.k==='t'&&c.o.tr.some(t=>t.con)&&c.e<=1",d:3.6,el:36}},
{g:'tree',n:'深い森',c:'森・林・樹',q:'森',f:{cell:"c.o&&c.o.k==='t'&&c.e<=1",d:6,el:40}},
{g:'tree',n:'竹林',c:'竹・笹・節',q:'竹',f:{cell:"c.o&&c.o.k==='bam'",d:6,el:61,az:200}},
/* 花: a flower the name names (its own season); 花 alone: the season's flowers */
...[['ひまわり','向日葵・陽葵','向日葵'],['あじさい','紫陽花','紫陽花'],['バラ','薔薇','薔薇'],['スズラン','鈴蘭','鈴蘭'],['アヤメ','菖蒲・菖','菖蒲'],['キキョウ','桔梗・梗','桔梗'],['ボタン','牡丹・牡','牡丹'],['フヨウ','芙蓉','芙蓉'],['ナデシコ','撫','撫子'],['スミレ','菫','菫'],['ツバキ','椿','椿'],['ラン','蘭','蘭'],['菜の花','菜','菜'],['ジャスミン','茉','茉'],['ウメ','梅','梅'],['タチアオイ','葵','葵'],['デイジー','daisy','daisy'],['コスモス','秋桜','秋桜']]
  .map(([n,c,q])=>({g:'flower',n,c,q,f:{cell:'c.fld',group:1,d:7,el:36}})),
{g:'flower',n:'白い花畑',c:'百合・ゆり',q:'百合',f:{cell:'c.fld',group:1,d:7,el:36}},
{g:'flower',n:'春の花畑',c:'花・咲・香（春）',q:'花',m:4,f:{cell:'c.fld',group:1,d:7,el:36}},
{g:'flower',n:'夏の花畑',c:'花・咲・香（夏）',q:'花',m:7,f:{cell:'c.fld',group:1,d:7,el:36}},
{g:'flower',n:'秋の花畑',c:'花・咲・香（秋）',q:'花',m:10,f:{cell:'c.fld',group:1,d:7,el:36}},
{g:'flower',n:'スイセンの花畑',c:'花・咲・香（冬）',q:'花',m:1,f:{cell:'c.fld',group:1,d:7,el:36}},
/* 田畑・林・花の里 */
{g:'land',n:'水を張った田んぼ',c:'田・稲・穂（春）',q:'田',m:4,f:{cell:"c.t==='field'",d:6,el:40}},
{g:'land',n:'青々とした田んぼ',c:'田・稲・穂（夏）',q:'田',m:7,f:{cell:"c.t==='field'",d:6,el:40}},
{g:'land',n:'黄金の田んぼ',c:'田・稲・穂（秋）',q:'田',m:10,f:{cell:"c.t==='field'",d:6,el:40}},
{g:'land',n:'雪の田んぼ',c:'田・稲・穂（冬）',q:'田',m:1,f:{cell:"c.t==='field'",d:6,el:40}},
{g:'land',n:'果樹園',c:'柚・梨・杏',q:'梨',f:{cell:"c.o&&c.o.k==='orc'",group:1,d:6,el:40}},
{g:'land',n:'りんご園',c:'檎（りんごの字の町に）',q:'檎',f:{cell:"c.o&&c.o.k==='orc'&&c.o.fc==='#e03131'",group:1,d:6,el:40}},
{g:'land',n:'花桃の里',c:'桃・もも',q:'桃',f:{cell:'c.fld',group:1,d:7,el:36}},
{g:'land',n:'藤棚',c:'藤',q:'藤',f:{cell:'c.fld',group:1,d:6,el:36}},
/* 水辺 */
{g:'water',n:'海と砂浜',c:'海・浜・港',q:'海',f:{cell:"c.t==='sand'",d:6,el:34}},
{g:'water',n:'帆船のうかぶ海',c:'帆・航・舟',q:'帆',f:{cell:"c.o&&c.o.k==='boat'",d:5,el:30}},
{g:'water',n:'凪の海',c:'凪',q:'凪',f:{cell:"c.t==='sea'",d:6,el:24}},
{g:'water',n:'鯨',c:'鯨',q:'鯨',f:{sky:1,el:24,dy:0,k:.7}},
{g:'water',n:'町をながれる川',c:'川・河・流',q:'川',f:{cell:"c.t==='river'",d:6,el:40}},
{g:'water',n:'川の橋',c:'川沿いのまち',q:'川',f:{cell:"c.t==='bridge'",d:2.6}},
{g:'water',n:'湖',c:'湖',q:'湖',f:{cell:'c.pond',group:1,d:6}},
{g:'water',n:'池',c:'池・沼',q:'池',f:{cell:'c.pond',group:1,d:3.6}},
{g:'water',n:'ハスの咲く池',c:'蓮',q:'蓮',f:{cell:'c.pond',group:1,d:4.5,el:55}},
{g:'water',n:'滝',c:'滝（丘の上のまち）',q:'滝',f:{cell:'c.fallc',group:1,d:5}},
/* 乗り物 */
{g:'car',n:'セダン',c:'通りを走る',q:'の',f:{obj:"o.userData.km==='car_sedan'",d:1.6,el:24}},
{g:'car',n:'ハッチバック',c:'通りを走る',q:'の',f:{obj:"o.userData.km==='car_hatchback'",d:1.6,el:24}},
{g:'car',n:'ステーションワゴン',c:'通りを走る',q:'の',f:{obj:"o.userData.km==='car_stationwagon'",d:1.6,el:24}},
{g:'car',n:'タクシー',c:'通りを走る',q:'の',f:{obj:"o.userData.km==='car_taxi'",d:1.6,el:24}},
{g:'car',n:'パトカー',c:'車の多いまち（車・道・大）',q:'大道',f:{obj:"o.userData.km==='car_police'",d:2.2,el:50,az:0,abs:1}},
{g:'car',n:'救急車',c:'病院に',q:'医',f:LMF('hospital',{az:-60})},
{g:'car',n:'電車',c:'駅のあるまち',q:'駅',f:LMF('station',{az:-30})},
{g:'car',n:'屋形船と花火の台船',c:'火・炎（夏の夜）',q:'火海',f:null},
/* 空 */
{g:'sky',n:'雲ひとつない青空',c:'陽・晴・日',q:'晴',f:{sky:1}},
{g:'sky',n:'空をわたる鳥',c:'翔・翼・鳥',q:'翔',f:{sky:1}},
{g:'sky',n:'広い空と鳥',c:'空・天・青',q:'空',f:{sky:1}},
{g:'sky',n:'空にかかる虹',c:'虹・雫・七・雨',q:'虹',f:{sky:1}},
{g:'sky',n:'朝の光',c:'朝・旭・暁',q:'朝',f:{sky:1}},
{g:'sky',n:'夕やけ',c:'夕・茜・暮',q:'茜',f:{sky:1}},
{g:'sky',n:'夕やけと一番星',c:'一・壱',q:'一',f:{sky:1}},
{g:'sky',n:'月の夜',c:'月・夜・宵',q:'月',f:{sky:1}},
{g:'sky',n:'三日月の夜',c:'三',q:'三',f:{sky:1}},
{g:'sky',n:'月のない新月の星空',c:'朔',q:'朔',f:{sky:1}},
{g:'sky',n:'満天の星',c:'星・昴・宙',q:'星',f:{sky:1}},
{g:'sky',n:'北斗七星の夜空',c:'斗',q:'斗',f:{sky:1}},
{g:'sky',n:'ほうき星の夜空',c:'彗',q:'彗',f:{sky:1}},
{g:'sky',n:'夏祭りの花火',c:'火・炎・烈',q:'火',f:{sky:1}},
{g:'sky',n:'雪のふる冬',c:'冬・雪・氷',q:'雪',f:{sky:1}},
/* 季節と時間: one plain name, each season and time */
...['春','夏','秋','冬'].flatMap((s,si)=>['朝','昼','夕方','夜'].map(t=>({g:'st',n:s+'の'+t,c:'誕生月・季節や時間の字',q:'の',m:[4,7,10,1][si],o:{season:s,time:t},f:null}))),
/* 街並みの色 (the 13 palettes) */
...[['れんが通り','匠・巧・作','匠'],['港の白壁','真・誠・白','誠'],['パステル横丁','美・彩・絵','彩'],['石畳の旧市街','石・岩・鉄','石'],['藍染めの町','藍・紺','藍'],['朱塗りの町','朱・赤・丹','朱'],['黄色の町','黄','黄'],['緑の町','翠','翠'],['紫の町','紫','紫'],['黒壁の町','黒・玄・墨','墨'],['茶色の町','茶','茶'],['オレンジの町','橙','橙'],['ピンクの町','ぴんく','ぴんく']]
  .map(([n,c,q])=>({g:'pal',n,c,q,f:{cell:"c.o&&c.o.k==='b'&&!c.o.apt",street:1,d:5,el:38}})),
/* まちの形 */
{g:'town',n:'海辺のまち',c:'海・浜・港',q:'港',f:null},
{g:'town',n:'山あいのまち',c:'山・岳・峰',q:'山',f:null},
{g:'town',n:'川沿いのまち',c:'川・河・流',q:'河',f:null},
{g:'town',n:'丘の上のまち',c:'陸・野・原',q:'野',f:null},
{g:'town',n:'大きな町',c:'大・太・広',q:'大',f:null},
{g:'town',n:'小さな村',c:'小・里・静',q:'静',f:null},
{g:'town',n:'車がたくさん走る道',c:'車・道・十',q:'道',f:null},
{g:'town',n:'染め物の旗がはためく通り',c:'衣・織・紬',q:'織',f:null},
{g:'town',n:'灯台と町のあかり',c:'光・輝・灯',q:'光',f:null},
{g:'town',n:'ふたりのまち',c:'ふたりの名前（川をはさんで橋でつながる）',q:'陽翔',q2:'七海',f:null},
/* 人 */
{g:'ppl',n:'名所にいる人',c:'名所のまわりに（通りを歩く人はまだいない）',q:'歌',f:LMF('stage',{d:3.4,el:20,az:20})},
];

/* ---- added 12/29: the elements that came after the first list, and the taps ---- */
CAT_SECS.splice(CAT_SECS.findIndex(s=>s.k==='ppl'),1,{k:'road',n:'道と線路・船'},{k:'ppl',n:'人と動物'});
{const I=n=>CAT_ITEMS.find(i=>i.n===n),after=(n,...its)=>CAT_ITEMS.splice(CAT_ITEMS.indexOf(I(n))+1,0,...its);
 I('黒壁の町').n='黒壁通り';I('名所にいる人').c='名所のまわりに';
 after('見晴らし公園',{g:'lm',n:'タワークレーンとできたばかりのビル',c:'新・創・建',q:'新',f:LMF('newtown',{d:4.5,dy:.8,el:18,az:120})},{g:'lm',n:'市役所前の噴水',c:'央・都・律',q:'都',f:LMF('hall',{d:2.6,el:30})});
 after('物干しのある庭',{g:'lot',n:'家庭菜園',c:'空き地に',q:'の',f:{cell:"c.use&&c.use.k==='veg'&&!c.useOff",street:1,d:3.4,el:34}});
 CAT_ITEMS.push(
 {g:'ppl',n:'通りを歩く人',c:'どのまちにも（家から出てきて、歩道を歩く）',q:'の',f:{cell:"c.t==='road'&&c.dir==='x'",d:3.2,el:30}},
 {g:'ppl',n:'海水浴の人',c:'海・浜・港（夏の朝と昼）',q:'海',m:7,o:{time:'昼'},f:{obj:"o.userData.swim",d:1.8,el:36}},
 {g:'ppl',n:'ビーチパラソル',c:'海辺のまち（夏の昼）',q:'海',m:7,o:{time:'昼'},f:{cell:"c.o&&c.o.k==='umb'",d:2.2,el:34}},
 {g:'ppl',n:'温泉の人',c:'泉・温・湯',q:'泉',f:LMF('onsen',{d:2.6,el:34})},
 {g:'ppl',n:'動物園の動物',c:'ゾウ・キリン・ライオン・ペンギン',q:'象',f:LMF('zoo',{d:3,el:36})},
 {g:'ppl',n:'牧場のアヒル',c:'ふれあい牧場の池に',q:'小兎',f:{obj:"o.userData.duck",d:1.4,el:30}},
 {g:'ppl',n:'牧場のヒツジ',c:'ふれあい牧場に',q:'小兎',f:{obj:"o.userData.sheep",d:1.4,el:30}},
 {g:'road',n:'道路と街灯',c:'どのまちにも',q:'の',f:{cell:"c.o&&c.o.k==='lamp'",d:2.4,el:30}},
 {g:'road',n:'信号機と横断歩道',c:'交差点に',q:'道',f:{obj:"o.userData.signal",d:2,el:34}},
 {g:'road',n:'橋',c:'川沿いのまち',q:'川',f:{cell:"c.t==='bridge'",d:3,el:28}},
 {g:'road',n:'トンネル',c:'山あいのまち（道が山に入るところ）',q:'山',f:{cell:"c.t==='road'&&[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>{const r=T.lay.C[c.i+a]&&T.lay.C[c.i+a][c.j+b];return r&&r.t!=='road'&&!r.rail&&r.e>=c.e+2})",d:3,el:22}},
 {g:'road',n:'階段',c:'段のあるまち（丘の上のまち）',q:'丘',f:{cell:"c.o&&c.o.k==='b'&&c.e>=1",street:1,d:3,el:30}},
 {g:'road',n:'踏切',c:'駅のあるまち',q:'駅',f:{cell:"c.rail&&c.t==='road'",d:2.4,el:30}},
 {g:'road',n:'線路',c:'駅のあるまち',q:'駅',f:{cell:"c.rail&&c.t!=='road'",d:3,el:30}},
 {g:'road',n:'特急電車',c:'駅のあるまち（ときどき通る）',q:'駅',f:{obj:"o.userData.train&&o.userData.ck==='train_ltd'",d:3,el:26}},
 {g:'road',n:'通勤電車',c:'駅のあるまち（ときどき通る）',q:'駅',f:{obj:"o.userData.train&&o.userData.ck==='train_com'",d:3,el:26}},
 {g:'road',n:'屋形船',c:'火・炎（夏の夜の海）',q:'火海',f:{obj:"o.userData.yakata",d:2.4,el:24}},
 {g:'road',n:'花火の台船',c:'火・炎（夏の夜の海）',q:'火海',f:{obj:"o.userData.barge",d:2.4,el:24}})}
/* what a tap does, by card (from the app's poke() and rxLm(), read 1/2): shown on the card and under the 3D view. Only what is seen (the app makes no sound) */
const CAT_TAP={'観覧車':'タップしたゴンドラの窓から、中の人が手をふります','風車':'羽根が速くなって3回まわります','白い灯台':'朝と昼は、てっぺんの灯室が2回光ります。夕方と夜は、光の筋が出て、ぐるっと回ります',
 '時計台':'文字盤のあたりをタップすると、針がぐるっと1周して1時間進み、光の輪が広がります。つづけて押すと、さらに1時間ずつ進みます。押すのをやめて少しすると、短い針だけがそっと今の時刻に戻ります',
 'お寺と五重塔':'鐘か、鐘つきのお坊さんをタップすると、お坊さんが鐘をつきます。鐘が少しゆれて、まわりに光の輪が広がります','市役所':'国旗をタップすると、旗が風にはためきます。前の噴水をタップすると、水が高く上がります（冬は噴水が止まっていて、動きません）',
 'お城':'てっぺんの旗のあたりをタップすると、旗がはためきます','野外ステージ':'お客さんのあたりをタップすると、お客さんが波のように2回ジャンプします','名所にいる人':'野外ステージのお客さんは、波のように2回ジャンプします。お寺のお坊さんは、鐘をつきます',
 '温泉街':'お湯をタップすると、湯けむりが上がります','温泉の人':'お湯をタップすると、湯けむりが上がります',
 '噴水広場':'噴水の水が高く上がります（冬の止まった噴水は動きません）','市役所前の噴水':'噴水の水が高く上がります（冬は止まっていて、動きません）','図書館':'前の大きな本をタップすると、ページがぱらぱらとめくれて、小さな紙がふわっと舞います',
 '公園':'ブランコをタップすると、その席が大きくゆれます','児童公園':'ブランコをタップすると、その席が大きくゆれます。子どもがのっている席は、押すたびに高くなります（夜と、雪のふる冬は、子どもがいません）',
 '動物園':'動物がゆっくりこたえます（ゾウは耳と鼻、ライオンは顔としっぽ、キリンは首、ペンギンは見上げる）','動物園の動物':'動物がゆっくりこたえます（ゾウは耳と鼻、ライオンは顔としっぽ、キリンは首、ペンギンは見上げる）',
 'ふれあい牧場':'ウマやヒツジが顔を上げてこちらを見ます。アヒルは逃げて、また戻ります','牧場のアヒル':'アヒルが逃げて、また戻ります','牧場のヒツジ':'顔を上げてこちらを見ます',
 '駅':'電車をタップすると、先頭のライトが2回光ります','電車':'ライトが2回光ります','特急電車':'ライトが2回光ります','通勤電車':'ライトが2回光ります','帆船のうかぶ海':'船がゆれます','屋形船':'船がゆれて、提灯がゆれます','花火の台船':'船がゆれます。夜は花火が1発上がります','屋形船と花火の台船':'船がゆれます。屋形船は提灯がゆれ、台船は夜に花火が上がります',
 '夏祭りの花火':'空をタップすると、花火が1発上がります','空をわたる鳥':'鳥がぱっと散って、また戻ります','広い空と鳥':'鳥がぱっと散って、また戻ります','鯨':'しおを吹きます','滝':'水しぶきが上がります','池':'鯉がよってきて、水の輪が広がります','ハスの咲く池':'鯉がよってきて、水の輪が広がります',
 '竹林':'風がふいて、笹の葉がとびます','冬の木（はだかの木と常緑樹）':'木の雪が落ちます','雪のふる冬':'木をタップすると、雪が落ちます','針葉樹':'冬は、雪が落ちます','深い森':'冬は、木の雪が落ちます',
 '平屋の家':'夕方と夜は、窓のあかりがぽっと光ります','2階建ての家':'夕方と夜は、窓のあかりがぽっと光ります','えんとつのある家':'夕方と夜は、窓のあかりがぽっと光ります','アパート':'夕方と夜は、窓のあかりがぽっと光ります','1階がお店のアパート':'夕方と夜は、窓のあかりがぽっと光ります',
 '花桃の里':'花びらと綿毛がふわっと舞います','藤棚':'花びらと綿毛がふわっと舞います'};
/* every flower card that grows as a field: petals lift (not in winter). Not the flowers that grow as garden plants (the app gives them no field: ひまわり あじさい バラ ボタン フヨウ ラン ウメ), nor those that bloom only in a winter town (ツバキ ウメ スイセン), which have no reaction */
{const NOTAP=new Set(['ひまわり','あじさい','バラ','ボタン','フヨウ','ラン','ウメ','ツバキ','スイセンの花畑']);CAT_ITEMS.forEach(i=>{if(i.g==='flower'&&!CAT_TAP[i.n]&&!NOTAP.has(i.n))CAT_TAP[i.n]='花びらと綿毛がふわっと舞います（冬はなし）'})}
/* the app's card (its key in the app's card table) that goes with a catalog card that is not a landmark's (a landmark's is its own key): for 「カードの文が変わるもの」 under the view */
const CAT_CARD={'海と砂浜':'sea','海辺のまち':'sea','凪の海':'calm','鯨':'whale','町をながれる川':'river','川沿いのまち':'river','湖':'lake','池':'pond','ハスの咲く池':'pond','滝':'fall','帆船のうかぶ海':'boats','深い森':'forest','竹林':'bamboo','果樹園':'orchard','りんご園':'apple',
 '空をわたる鳥':'birds','広い空と鳥':'birds','空にかかる虹':'rainbow','雪のふる冬':'snow','満天の星':'stars','夕やけと一番星':'estar','月の夜':'moon','三日月の夜':'crescent','月のない新月の星空':'nomoon','北斗七星の夜空':'dipper','ほうき星の夜空':'comet','雲ひとつない青空':'clear','夏祭りの花火':'fireworks',
 '灯台と町のあかり':'lights','車がたくさん走る道':'traffic','染め物の旗がはためく通り':'banners','平屋の家':'b_house','2階建ての家':'b_house','えんとつのある家':'b_house','アパート':'b_apt','1階がお店のアパート':'b_shop','通りを歩く人':'person','海水浴の人':'person_swim','ビーチパラソル':'umb',
 '道路と街灯':'lamp','信号機と横断歩道':'signal','橋':'bridge','川の橋':'bridge','トンネル':'tunnel','階段':'stairs','踏切':'xing','線路':'track','電車':'train','特急電車':'train_ltd','通勤電車':'train_com','屋形船':'yakata','花火の台船':'barge','屋形船と花火の台船':'yakata',
 'セダン':'car_sedan','ハッチバック':'car_hatchback','ステーションワゴン':'car_stationwagon','タクシー':'car_taxi','パトカー':'car_police','救急車':'car_ambulance','児童公園':'lot_park','運動場':'lot_gnd','祠':'lot_hok','月極駐車場':'lot_pk','自転車置き場':'lot_bike','バス停':'lot_bus','家庭菜園':'lot_veg',
 '山あいのまち':'mountain','丘の上のまち':'hill','タワークレーンとできたばかりのビル':'crane','市役所前の噴水':'hall_fountain','牧場のアヒル':'an_duck','牧場のヒツジ':'an_sheep','ふれあい牧場':'farm','動物園の動物':'zoo','温泉の人':'onsen',
 'ひまわり':'fl_sun','あじさい':'fl_hydr','バラ':'fl_rose','スズラン':'fl_suzu','アヤメ':'fl_iris','キキョウ':'fl_kikyo','ボタン':'fl_peony','フヨウ':'fl_fuyo','ナデシコ':'fl_nade','スミレ':'fl_violet','ツバキ':'fl_tsubaki','ラン':'fl_orchid','菜の花':'fl_nano','ジャスミン':'fl_jas','ウメ':'fl_ume','タチアオイ':'fl_aoi','デイジー':'fl_daisy','コスモス':'fl_cosmos',
 '白い花畑':'fl_white','スイセンの花畑':'fl_suisen','春の花畑':'flowers','夏の花畑':'flowers','秋の花畑':'flowers','花桃の里':'fl_momo','藤棚':'fl_fuji','春の木':'tree','夏の木':'tree','秋の紅葉':'tree','冬の木（はだかの木と常緑樹）':'tree','針葉樹':'tree',
 '水を張った田んぼ':'fields','青々とした田んぼ':'fields','黄金の田んぼ':'fields','雪の田んぼ':'fields'};
