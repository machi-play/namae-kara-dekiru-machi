import sys;sys.path.insert(0,'/home/user/proposals/xing2/tools')
from sheets import sheet
W='/home/user/proposals/xing2/work/'
C3=['今のアプリ（main）','保留中の修正（main_rail_xing_fix）','今回の修正（fix_xing2 まで）']
F=lambda v,t:W+f'F_{v}/{t}.png'
sheet('xing_before_after.png','旅トンネル（「旅」2000-07-01 の旅町）：トンネルの入口すぐ前の踏切',C3,
 [('ユーザーの\n見た角度',[F(v,'t7_a') for v in ['main','f1','f3']]),('上から',[F(v,'t7_c') for v in ['main','f1','f3']])],
 note='右：線路をこの道路の手前で終わらせ（車止め）、道路はふつうの道に。トンネル入口の踏切・壁に埋まった遮断機・白い箱・天井の橙ランプはなくなる。')
sheet('crossing_walk_before_after.png','踏切の歩道：段差の歩道は遮断機の手前で終わり、踏切の中は道路と同じ高さの歩行者通路（緑のカラー舗装＋白線）',C3,
 [('道路から',[F(v,'x6_b') for v in ['main','f1','f3']]),('真上から',[F(v,'x6_c') for v in ['main','f1','f3']]),('歩道の端',[F(v,'x6_d') for v in ['main','f1','f3']])],
 note='右：踏切板はレール頭と同じ高さ、内側に護輪軌条（すき間＝フランジウェー）、線路上の中央線なし、両側の手前に停止線。')
sheet('lamp_before_after.png','警報灯：大きな黒い背板にランプ、フード（輪＋上のひさし）はレンズに当たらない、レンズは少し奥',['今のアプリ（main・保留中の修正も同じ）','今回の修正'],
 [('正面',[F('main','x6_La'),F('f3','x6_La')]),('ななめ',[F('main','x6_Lb'),F('f3','x6_Lb')]),('柱ごと',[F('main','x6_Ua'),F('f3','x6_Ua')]),('遮断機と',[F('main','x6_Ub'),F('f3','x6_Ub')])],cw=560,
 note='右：上に踏切警標（×印）、ランプの下に方向指示器（←→）。ランプは自分の踏切に列車が近づいた時だけ交互に点滅。')
sheet('xing_all_before_after.png','踏切まとめ（項目7〜9と全体）',C3,
 [('7 旅トンネル',[F(v,'t7_a') for v in ['main','f1','f3']]),('8 歩道・\n  歩行者通路',[F(v,'x6_b') for v in ['main','f1','f3']]),('9 警報灯',[F(v,'x6_Ub') for v in ['main','f1','f3']]),
  ('踏切全体',[F(v,'x6_w2') for v in ['main','f1','f3']]),('トンネル内の\n緑の帯',[F(v,'T3_b') for v in ['main','f1','f3']])],cw=520,
 note='最下段：掘っていないトンネル入口の奥の黒い壁の手前に地面の板（緑）が出ていたのを、黒い壁を1 cm手前に出して解消（全トンネルの約半分で発生していた）。')
P=lambda v,t:W+f'PF_{v}/P_{t}.png'
sheet('train_scale_before_after.png','電車の大きさ（案3・165系ふう、人とホームに合わせて1.2倍）',['今のアプリの電車','今回（fix_train165）'],
 [('ホームの横\n（人と）',[P('f2','side'),P('f3','side')]),('ホームから',[P('f2','plat'),P('f3','plat')]),('パンタグラフ\n（中間車）',[P('f2','panto'),P('f3','panto')]),('ドア',[P('f2','door'),P('f3','door')])],cw=560,
 note='屋根 2.3 m→3.76 m（レール面から）、幅 2.27 m→2.88 m、床 1.25 m。パンタは架線に接触（すき間0.0002＝約3 mm）。ホームの縁とのすき間0.004（約5 cm）。')
T='/home/user/proposals/xing2/work/tc/'
names={1:'案1 通勤形ステンレス（両開き4ドア）',2:'案2 ローカル線（両開き2ドア）',3:'案3 国鉄急行形（片開き2ドア・中間車にパンタ）',4:'案4 新しいローカル線（両開き3ドア）'}
for v in [1,2,3,4]:
  sheet(f'doors_v{v}.png',names[v]+'：ドアを見えるように（比較ページ traincar.html）',['電車の横','ドアのあたり','パンタグラフ'],[('',[T+f'v{v}_side.png',T+f'v{v}_door.png',T+f'v{v}_panto.png'])],cw=450,
        note=('ドアのまわりに黒い縁取り、ドアに窓、ドアはステンレス無塗装。両側とも同じ。' if v==3 else 'ドアのまわりに黒い縁取り、両開きの真ん中に合わせ目、ドアに窓。両側とも同じ。'))
