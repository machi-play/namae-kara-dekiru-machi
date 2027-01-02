#!/usr/bin/env python3
"""[submeaning] A second meaning for a few characters, used only when two characters of one person's name bring the
same thing (結 and 愛 both bring the heart plaza, so one of them showed nothing of its own). Then the character that
has a second meaning brings that instead: 結愛 keeps 愛's heart plaza and 結 (むすぶ: 縁結び) adds a torii.
The pair may be two characters of one MEAN row or a MEAN and a KM character with the same wording (幸福).
The list is short and uses only things the town already builds (SUBM below). Rules: the row must be hit by two or
more characters of the same name; at least one of them keeps the main meaning (if all have a second meaning, the
last keeps the main); a second meaning the name already brings otherwise is not given again; a second meaning is
weak, like a radical's (it never takes the main landmark, and comes after the name's other landmarks for the second
one). A second landmark is built as 演奏's is: in a town for one, when there is room (a town for two builds none; an unbuilt one
leaves the character with its main meaning, as before). Names without such a pair are untouched: meanings() returns the same hits, and no random draw
is added, removed or moved anywhere (the second meaning needs none).
Usage: fix_submeaning.py --src IN (--check | -o OUT) [--haku main-library|as-is] [--lookhill on|off]"""
import argparse, os, sys
E = [("const kata=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));\nfunction meanings(n){",
      "const kata=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));\n"
      "/* [submeaning] second meanings: [characters, the wording of the MEAN row they bring instead]. 結: 縁結び; 杜: 鎮守の杜; 祭: a shrine's festival; 紗 綾 絢 綺 麻: cloth;\n"
      "   幸: 倖 (joy); 楽: 楽しい; 紀 詩 詠 文 博: writing and learning; 武 将 士: 武将, 武士; 治 (治める) 京 (みやこ): the town hall; 拓: 開拓; 港 湊: a harbour's boats; 水 泉 湧: a fountain;\n"
      "   碧 瑛: a gem (the jewels' row); 実: fruit; 都: a big town; 来: coming by train (as 行 迎 帰); 和: 仲よく (as 睦);\n"
      "   彩: いろどり; 歌: 和歌; 矢 弓: a warrior's; 市: the city; 晶: 水晶; 浩 洋: ひろい; 蒼: 草木がしげる; 史: 歴史, 世: 時代; 爽 薫: さわやかな風, 薫風; 恵: めぐみ (the harvest); 祐: たすける (as 佑);\n"
      "   昌: 繁昌; 律: 旋律, 雅: 雅楽; 仁 優: 思いやり, やさしさ; 理: 理科 */\n"      "const SUBM=[['結杜祭','鳥居'],['紗綾絢綺麻彩','染め物の旗がはためく通り'],['幸楽','観覧車'],['紀詩詠文博歌','本がならぶ図書館'],['武将士矢弓','お城'],['治京市','市役所'],['拓','クレーンが立つ新しい町'],\n"
      "  ['港湊','帆船のうかぶ海'],['水泉湧碧瑛晶','噴水広場'],['実','果樹園'],['都浩洋','大きな町'],['来來','線路と駅'],['和','子どもが遊ぶ公園'],['蒼','深い森'],['史世','時計台'],\n"
      "  ['爽薫','丘の風車'],['恵','黄金の田んぼ'],['祐','病院'],['昌','商店街'],['律雅','音楽フェスのステージ'],['仁優','ハートの広場'],['理','学校']];\n"
      "function meanings(n){"),
     ("  const seen=new Set();\n  const srt=hits.sort((a,b)=>a.pos-b.pos),out=srt.filter(h=>!seen.has(h.e)&&seen.add(h.e));",
      "  /* [submeaning] a thing brought by two or more characters (the same wording): those with a second meaning bring it instead (one keeps the main one: the last, if all have one), unless the name brings that thing already.\n"
      "     Such a hit's entry is weak (e[5]) and remembers the row it left (e[6]) */\n"
      "  {const by=new Map();hits.forEach(h=>by.set(h.e[3],(by.get(h.e[3])||[]).concat(h)));\n"
      "    by.forEach(g=>{if(g.length<2)return;g.sort((a,b)=>a.pos-b.pos);let c=g.filter(h=>SUBM.some(s=>s[0].includes(h.src)));if(c.length===g.length)c=c.slice(0,-1);\n"
      "      c.forEach(h=>{const s=SUBM.find(s=>s[0].includes(h.src)),e=MEAN.find(e=>e[3]===s[1]);if(!hits.some(q=>q.e[4]===e[4]||q.e[3]===e[3]))h.e=[h.src,'','',s[1],e[4],true,h.e]})})}\n"
      "  const seen=new Set();\n  const srt=hits.sort((a,b)=>a.pos-b.pos),out=srt.filter(h=>!seen.has(h.e)&&seen.add(h.e));"),
     ("const lms=[...new Set(hits.map(h=>h.e[4].lm).filter(k=>k!==undefined))],lm2k=lms.find(k=>k!==lmk);",
      "const lms=[...new Set(/* [submeaning] second meanings last */[...hits.filter(h=>!h.e[6]),...hits.filter(h=>h.e[6])].map(h=>h.e[4].lm).filter(k=>k!==undefined))],lm2k=lms.find(k=>k!==lmk);"),
     ("T.A=sw(T.A);T.B=sw(T.B);if(T.lm2&&T.lm2.k==='lookout')T.lm2=T.A.lm.k==='tower'?null:TW}\n",
      "T.A=sw(T.A);T.B=sw(T.B);if(T.lm2&&T.lm2.k==='lookout')T.lm2=T.A.lm.k==='tower'?null:TW}\n"
      "  /* [submeaning] a second meaning's landmark that the town did not build (no room; a town for two builds no second landmarks; the other person's landmark does not count): the character is back to its main meaning */\n"
      "  [T.A,T.B].forEach(p=>p&&p.hits.show.forEach(h=>{const k=h.e[4].lm;if(h.e[6]&&k&&!(lms.includes(k)&&(k===p.lm.k||T.lm2&&k===T.lm2.k)))h.e=h.e[6]}));\n")]
# --haku main-library (default): 博 means the library first (博識, 博物) and a big town only as its second meaning. This one changes
# every town with 博 in the name, not only those with a pair; --haku as-is leaves 博 as it is (a big town; the library as the second meaning).
HAKU = [("['想思憶読書典籍栞尋惟史図','しおり','','本がならぶ図書館',{lm:'library'}],", "['想思憶読書典籍栞尋惟史図博','しおり','','本がならぶ図書館',{lm:'library'}],"),
        ("['大太広博寛宏富巨人千世多弥泰裕壮隆偉充紘弘京八万惣増增',", "['大太広寛宏富巨人千世多弥泰裕壮隆偉充紘弘京八万惣増增',"),
        ("['紀詩詠文博歌','本がならぶ図書館']", "['紀詩詠文歌','本がならぶ図書館']"), ("['都浩洋','大きな町']", "['都浩洋博','大きな町']"),
        ("紀 詩 詠 文 博: writing and learning;", "紀 詩 詠 文: writing and learning;"), ("都: a big town;", "都 博 (博 is the library first): a big town;")]
# --lookhill on (default): 希 遥 遙 遠 遼 (looking far) bring the 見晴らし公園の展望台 as their second meaning, and the town stands on a hill for it (丘の上).
# Only in a town for one, and only when the name fixes no other terrain (and no lighthouse, which brings the sea): else the character keeps its main meaning.
# The terrain's own random draw is still taken in person(); only its result is replaced. --lookhill off leaves these characters out.
LOOK = [("['理','学校']];", "['理','学校'],['希遥遙遠遼','見晴らし公園の展望台']];"),
        ("理: 理科 */", "理: 理科; 希 遥 遙 遠 遼: looking far (the lookout, with its hill: see makeTown) */"),
        ("function meanings(n){", "function meanings(n,solo){"),
        ("if(!hits.some(q=>q.e[4]===e[4]||q.e[3]===e[3]))h.e=", "if(!hits.some(q=>q.e[4]===e[4]||q.e[3]===e[3])&&(e[4].lm!=='lookout'||solo&&!hits.some(q=>q.e[4].ter&&q.e[4].ter!=='丘の上'||q.e[4].lm==='light')))h.e="),
        ("function person(n,b){", "function person(n,b,solo){"),
        ("const hits=meanings(n),lmk=first(hits,'lm'),rl=pick(r,LM);", "const hits=meanings(n,solo),lmk=first(hits,'lm'),rl=pick(r,LM);"),
        ("let A=person(n1,b1),B=two?person(n2,b2):null;", "let A=person(n1,b1,!two),B=two?person(n2,b2):null;"),
        ("  if(ter!=='丘の上'&&[A,B].some(p=>p&&p.lm.k==='lookout')){if(LKOPT.fb==='hill'",
         "  /* [submeaning] a lookout that is a second meaning (a town for one, no terrain from the name) brings its hill */if(A.hits.some(h=>h.e[6]&&h.e[4].lm==='lookout')&&!first(all,'ter'))ter='丘の上';\n"
         "  if(ter!=='丘の上'&&[A,B].some(p=>p&&p.lm.k==='lookout')){if(LKOPT.fb==='hill'")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    p.add_argument('--haku', choices=['main-library', 'as-is'], default='main-library'); p.add_argument('--lookhill', choices=['on', 'off'], default='on')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    for o, n in (HAKU if a.haku == 'main-library' else []) + (LOOK if a.lookhill == 'on' else []):
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
