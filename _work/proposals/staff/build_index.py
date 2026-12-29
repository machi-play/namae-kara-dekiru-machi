#!/usr/bin/env python3
"""Writes the switchers page_stall/index.html and page_arcade/index.html (after the food-stall test page's switcher)."""
import pathlib, re
D = pathlib.Path('/home/user/proposals/staff')
tpl = pathlib.Path('/home/user/proposals/foodstall/page/index.html').read_text()


def mk(path, title, search, V, P, dflt):
    h = tpl.replace('<title>野外ステージの屋台：比べる</title>', '<title>%s</title>' % title)
    h = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="%s">' % search, h)
    h = h.replace('<iframe id="f" title="野外ステージ"></iframe>', '<iframe id="f" title="%s"></iframe>' % title.split('：')[0])
    a = h[h.index('const V=['):h.index('const n=document')]
    h = h.replace(a, 'const V=%s;\nconst P=%s;\n' % (V, P))
    h = h.replace("P.some(q=>q[0]===b)?b:'day-far'", "P.some(q=>q[0]===b)?b:'%s'" % dflt)
    (D / path).parent.mkdir(exist_ok=True)
    (D / path).write_text(h)


mk('page_stall/index.html', '野外ステージの屋台の店主：比べる',
   '3Dのまちの野外ステージにある FOOD の屋台に、店主をひとり立たせる案を切り替えて見比べるテストページ。焼きそば・ホットドッグ・かき氷の屋台ごとに、季節に合わせた服と手に持つ道具を、春・夏・冬、昼と夜、いつもの距離と近くで見る。',
   "[['v0','0 現在','店主はいない'],['v1','案1 焼きそば・たこ焼き','縁日や夏祭りの屋台の店主：鉄板の前でヘラを返す'],['v2','案2 ホットドッグ・ポップコーン','球場や公園の売店の店員：帽子とエプロン、トングを持つ'],['v3','案3 かき氷・ラムネ','海の家や縁日のかき氷屋：かき氷を手渡す']]",
   "[['春-昼-far','春・昼','いつもの距離'],['春-昼-near','春・昼','近くで'],['夏-昼-near','夏・昼','近くで'],['夏-夜-near','夏・夜','近くで'],['冬-昼-near','冬・昼','近くで']]", '春-昼-far')
mk('page_arcade/index.html', '商店街の店員：比べる',
   '3Dのまちの商店街で、店先が通りに開いたお店に店員を立たせる案を切り替えて見比べるテストページ。八百屋・魚屋・花屋の店先に立つ店員を、春・夏・冬、昼と夜、いつもの距離と通りから見る。',
   "[['v0','0 現在','店員はいない'],['v1','案1 八百屋と魚屋','砂町銀座・戸越銀座の店先：緑の前掛けの八百屋、ゴム前掛けと長靴の魚屋'],['v2','案2 八百屋・魚屋・花屋','案1に、帆布のエプロンの花屋を足す']]",
   "[['春-昼-far','春・昼','いつもの距離'],['春-昼-near','春・昼','通りから'],['夏-昼-near','夏・昼','通りから'],['冬-昼-near','冬・昼','通りから'],['春-夜-near','春・夜','通りから']]", '春-昼-far')
print('ok')
