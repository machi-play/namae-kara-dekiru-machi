import json, statistics as st
D='/home/user/proposals/dropanim/'
P=json.load(open(D+'m/perf2.json'))
NAMES=['現在','なめらか','ふわっと','ぽよん','波のように','地面から']
towns=[k for k in P if k.startswith('t')]
avg=lambda a:sum(a)/len(a)
def agg(v,key,f=avg):
    return st.median([f(r[key][2:] if key=='frames' else r[key]) for t in towns for r in P[t]['v'][str(v)]])
rows=[]
for v in range(6):
    mv=agg(v,'move'); mx=st.median([max(r['move']) for t in towns for r in P[t]['v'][str(v)]])
    rj=agg(v,'renderJs'); calls=agg(v,'calls'); fr=agg(v,'frames')
    fly=st.median([avg(r['fly']) for t in towns for r in P[t]['v'][str(v)]])
    rows.append((v,mv,mx,rj,calls,fr,fly))
base={t:{k:st.median([b[k] for b in P[t]['base']]) for k in P[t]['base'][0]} for t in towns}
lift={t:st.median([r['liftMs'] for v in range(6) for r in P[t]['v'][str(v)]]) for t in towns}
info={t:P[t]['v']['0'][0] for t in towns}
summary={'rows':rows,'base':base,'lift':lift,'towns':{t:[P[t]['town']['name'],P[t]['town']['ter'],info[t]['units'],info[t]['inst'],info[t]['patches']] for t in towns},'badge':{t:P[t]['badge'] for t in towns},'errs':P.get('errs')}
json.dump(summary,open(D+'m/summary.json','w'),ensure_ascii=False,indent=1)
b0=base[towns[0]]; fl=[t for t in towns if 'flowers' in P[t]['town']['fx']]
fi=info[fl[0]] if fl else info[towns[0]]
r0,r1=rows[0],rows[1]
tab='<table><tr><th>案</th><th>動かす計算<br>平均/最大 ms</th><th>描画準備 ms</th><th>描画呼び出し</th><th>1フレーム ms<br>(ソフト描画)</th></tr>'+''.join(
    f'<tr><td>{v} {NAMES[v]}</td><td>{mv:.2f} / {mx:.1f}</td><td>{rj:.1f}</td><td>{calls:.0f}</td><td>{fr:.0f}</td></tr>' for v,mv,mx,rj,calls,fr,fly in rows)+'</table>'
html=f'''<ul>
<li><b>出る瞬間に「ポン」</b>：いまは出た瞬間にもう 75% の大きさで、すでに 秒速2.9 で落ちています（グラフB・Dの左端の段差）。</li>
<li><b>2つの動きが別々に終わる</b>：大きくなるのは 0.35 秒で止まり、落ちるのは 0.56 秒で止まります。つぶれは 0.5 秒目に<b>急に始まり、急に止まる</b>（グラフDの縦の段差）ので、着地の最後に「カクッ」と見えます。</li>
<li><b>時間がとぶ</b>：1フレームで最大 0.1 秒まで進みます。まちを作った直後のフレームは重く（分け直しの処理だけで {min(lift.values()):.0f}〜{max(lift.values()):.0f} ms・ソフト描画）、そこで演出が一気に 0.1 秒（1つの動きの14%）進みます（グラフE）。</li>
<li><b>毎フレームの仕事</b>：物を動かす計算（move）は思ったより軽く、平均 0.1〜0.8 ms（花畑のまち {fi['inst']} 本でも最大数 ms）。重いのは<b>描画の数</b>で、演出中は合わせてあった形を1つずつに分けるため、建物の多いまちで描画呼び出しが {P[towns[0]]['base'][0]['callsLive']:.0f} → 約 {st.median([avg(r['calls']) for r in P[towns[0]]['v']['0']]):.0f} 回に増えます。影の描き直しは毎フレームですが、止めても描画準備が 2 割ほど減る程度。ふつうのGPUならどの案も 60fps に収まる見込みで、<b>「なめらかでない」の主な原因は動きの線と時間のとび</b>です。</li>
<li><b>ばらばらにポンポン</b>：真ん中からの距離で1つずつずれるので、小さな木や花が別々に出ます。花畑は「ひとまとまりずつ」に（本番の変更に合わせ、全部の案で）。</li>
</ul>
<p><b>計測</b>（4つのまち×3回の中央値。ソフトウェア描画・共有マシンなので「1フレーム ms」はぶれが大きく、CPU側の数字を見てください）</p>{tab}
<p>1〜5 は「動いている物だけ更新」「1フレーム最大1/20秒・ならす」。1と4は着地まで影を止めます（ほぼ見分けがつきません）。</p>
<p><a href="curves.png" target="_blank">動きのグラフ</a>・<a href="preview.png" target="_blank">0.2秒ごとのコマ</a>・<a href="strip_t0.png" target="_blank">0.1秒ごと（建物のまち）</a>・<a href="strip_t1.png" target="_blank">0.1秒ごと（花畑）</a></p>
<img src="curves.png" alt="動きのグラフ"><img src="preview.png" alt="0.2秒ごとのコマ">
<p>動画：'''+'・'.join(f'<a href="anim_v{v}.webp" target="_blank">{v} {NAMES[v]}</a>' for v in range(6))+'</p>'
open(D+'findings.html','w').write(html); print(json.dumps(summary,ensure_ascii=False)[:1500])
