#!/usr/bin/env python3
"""[sharetags] The share picture's tags (札): every character of the name(s) that gave the town something gets its tag.
The body already gives each character its tag, shortens long wordings (S6SHORT), leaves the month's tag out when room
is short (never in a town for two) and colours the two people's tags apart (pal.pink / pal.blue of each time of day).
What was left: the picture took its characters from the opening show's list, which stops at eight, so a ninth
character's meaning was missing; and more tags than three rows hold were shrunk until they were hard to read.
Now the picture gets all of them (the show keeps its eight), and a crowded card takes a fourth row before its tags
go under 70 % size. Ten more long wordings get a short form (染め物の旗がはためく通り → 染め物の旗, …), used as the others are:
only when the full wordings do not fit one row at full size. Other towns give the same picture as before. No draw of the town is touched.
Usage: fix_sharetags.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("hits=(T.hitsShow||T.hits).filter(h=>{if(lab(h)===null)return false;const k=h.src+'|'+lab(h);return !seen.has(k)&&seen.add(k)}).slice(0,8);/* [share6]",
      "s6h=(T.hitsShow||T.hits).filter(h=>{if(lab(h)===null)return false;const k=h.src+'|'+lab(h);return !seen.has(k)&&seen.add(k)}),hits=s6h.slice(0,8);/* [share6]"),
     ("T.s6={hits,lab,n1:v.n1,b1:v.b1};",
      "T.s6={/* [sharetags] all of them, not only the show's eight */hits:s6h,lab,n1:v.n1,b1:v.b1};"),
     ("for(let n=1;n<=3;n++)for(const k of [1,.95,.9,.85,.8])if(wrap(m(k),k).length<=n)return [n,k];let k=.75;while(k>.4&&wrap(m(k),k).length>3)k-=.05;return [3,k]};",
      "for(let n=1;n<=3;n++)for(const k of [1,.95,.9,.85,.8])if(wrap(m(k),k).length<=n)return [n,k];"
      "/* [sharetags] a crowded card: three rows down to 70 %, then a fourth row, and only then smaller still */"
      "for(const n of [3,4])for(const k of [.75,.7])if(wrap(m(k),k).length<=n)return [n,k];let k=.65;while(k>.4&&wrap(m(k),k).length>4)k-=.05;return [4,k]};"),
     ("'滝の流れ落ちるまち':'滝','雲の流れる空と鳥':'雲と鳥'};",
      "'滝の流れ落ちるまち':'滝','雲の流れる空と鳥':'雲と鳥',/* [sharetags] */'染め物の旗がはためく通り':'染め物の旗','クレーンが立つ新しい町':'新しい町','音楽フェスのステージ':'ステージ',"
      "'見晴らしのいい丘と展望台':'丘と展望台','見晴らし公園の展望台':'展望台','本がならぶ図書館':'図書館','子どもが遊ぶ公園':'公園','山にかこまれた土地':'山あい','車がたくさん走る道':'車の多い道','灯台と町のあかり':'灯台とあかり'};"),
     ("S6T+S.who+S.T.name+S.ks.map(q=>q.src+q.lab).join('')+s6More(S).join('')+'町の花'",
      "S6T+S.who+S.T.name+S.ks.map(q=>q.src+q.lab).join('')+s6More(S).join('')+'町の花'+/* [sharetags] the short forms' own characters */Object.values(S6SHORT).join('')"),
     ("One row if it fits at 80% size or more, else two or three (smaller only if three rows are not enough).",
      "One row if it fits at 80% size or more, else two or three (smaller only if three rows are not enough; [sharetags] a fourth row before going under 70%).")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
