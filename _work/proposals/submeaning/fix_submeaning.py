#!/usr/bin/env python3
"""[submeaning] A second meaning for a few characters, used only when two characters of one person's name bring the
same thing (結 and 愛 both bring the heart plaza, so one of them showed nothing of its own). Then the character that
has a second meaning brings that instead: 結愛 keeps 愛's heart plaza and 結 (むすぶ: 縁結び) adds a torii.
The list is short and uses only things the town already builds (SUBM below). Rules: the row must be hit by two or
more characters of the same name; at least one of them keeps the main meaning (if all have a second meaning, the
first keeps the main); a second meaning the name already brings otherwise is not given again; a second meaning is
weak, like a radical's (it never takes the main landmark, and comes after the name's other landmarks for the second
one). A second landmark is built as 演奏's is: in a town for one, when there is room (a town for two builds none; an unbuilt one
leaves the character with its main meaning, as before). Names without such a pair are untouched: meanings() returns the same hits, and no random draw
is added, removed or moved anywhere (the second meaning needs none).
Usage: fix_submeaning.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("const kata=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));\nfunction meanings(n){",
      "const kata=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));\n"
      "/* [submeaning] second meanings: [characters, the wording of the MEAN row they bring instead, their own wording if it differs]. 結: 縁結び; 桃 梅: fruit trees;\n"
      "   紗 綾 絢: woven cloth; 幸: 倖 (joy); 紀 詩 文: writing; 武 将: 武将; 治 (治める) 京 (みやこ): the town hall; 拓: 開拓 */\n"
      "const SUBM=[['結','鳥居','縁結びの鳥居'],['桃梅','果樹園'],['紗綾絢','染め物の旗がはためく通り'],['幸','観覧車'],['紀詩文','本がならぶ図書館'],['武将','お城'],['治京','市役所'],['拓','クレーンが立つ新しい町']];\n"
      "function meanings(n){"),
     ("  const seen=new Set();\n  const srt=hits.sort((a,b)=>a.pos-b.pos),out=srt.filter(h=>!seen.has(h.e)&&seen.add(h.e));",
      "  /* [submeaning] a row hit by two or more characters: those with a second meaning bring it instead (one of them keeps the main one), unless the name brings that thing already.\n"
      "     Such a hit's entry is weak (e[5]) and remembers the row it left (e[6]) */\n"
      "  {const by=new Map();hits.forEach(h=>by.set(h.e,(by.get(h.e)||[]).concat(h)));\n"
      "    by.forEach(g=>{if(g.length<2)return;g.sort((a,b)=>a.pos-b.pos);let c=g.filter(h=>SUBM.some(s=>s[0].includes(h.src)));if(c.length===g.length)c=c.slice(1);\n"
      "      c.forEach(h=>{const s=SUBM.find(s=>s[0].includes(h.src)),e=MEAN.find(e=>e[3]===s[1]);if(!hits.some(q=>q.e[4]===e[4]||q.e[3]===e[3]))h.e=[h.src,'','',s[2]||s[1],e[4],true,h.e]})})}\n"
      "  const seen=new Set();\n  const srt=hits.sort((a,b)=>a.pos-b.pos),out=srt.filter(h=>!seen.has(h.e)&&seen.add(h.e));"),
     ("const lms=[...new Set(hits.map(h=>h.e[4].lm).filter(k=>k!==undefined))],lm2k=lms.find(k=>k!==lmk);",
      "const lms=[...new Set(/* [submeaning] second meanings last */[...hits.filter(h=>!h.e[6]),...hits.filter(h=>h.e[6])].map(h=>h.e[4].lm).filter(k=>k!==undefined))],lm2k=lms.find(k=>k!==lmk);"),
     ("T.A=sw(T.A);T.B=sw(T.B);if(T.lm2&&T.lm2.k==='lookout')T.lm2=T.A.lm.k==='tower'?null:TW}\n",
      "T.A=sw(T.A);T.B=sw(T.B);if(T.lm2&&T.lm2.k==='lookout')T.lm2=T.A.lm.k==='tower'?null:TW}\n"
      "  /* [submeaning] a second meaning's landmark that the town did not build (no room; a town for two builds no second landmarks; the other person's landmark does not count): the character is back to its main meaning */\n"
      "  [T.A,T.B].forEach(p=>p&&p.hits.show.forEach(h=>{const k=h.e[4].lm;if(h.e[6]&&k&&!(lms.includes(k)&&(k===p.lm.k||T.lm2&&k===T.lm2.k)))h.e=h.e[6]}));\n")]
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
