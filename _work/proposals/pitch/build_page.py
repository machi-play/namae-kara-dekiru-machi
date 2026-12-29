# builds the private test page pitch.html from a frozen copy of the app (index_orig.html, md5 checked) + the proposal (fix_pitch.py, every variant in one file,
# chosen by window.__PTV; 0 = the app as it is) + page hooks + panel (src/panel.js). The app itself is never touched.
#   #v0 = the app unchanged, #v1 goals, #v2 goals + junior pitch lines, #v3 goals + pitch + running track (all three: the scoreboard's plain back)
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_pitch as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == 'e91d013545beee4825ced71c3ab54d8a', md5
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
GOAL = F.SRCJS('goal.js')
rep(F.A_GOAL, "        if(window.__PTV){\n" + GOAL + "        }else{\n" + F.A_GOAL + "        }\n")
LN = F.SRCJS('lines.js').replace('__TRACK__', 'window.__PTV===3').replace('__TRACKDOC__', ', round a two-lane running track in #v3')
rep(F.A_LINES, "        if(window.__PTV>=2){\n" + LN + "        }else{\n" + F.A_LINES + "        }\n")
assert F.A_SCORE.endswith('}\n') and F.B_SCORE.endswith('}\n')
rep(F.A_SCORE, "          if(window.__PTV){\n" + F.B_SCORE[:-2] + "\n          }else{\n" + F.A_SCORE[:-2] + "\n          }}\n")
rep(F.A_LIGHTS, F.B_LIGHTS.replace("if(lit)g.userData.allLit=1;", "if(lit&&window.__PTV)g.userData.allLit=1;").replace("const FLD=lit,", "const FLD=lit&&!!window.__PTV,"))
for a, b in F.FLOOD:
    rep(a, b.replace("if(winter){pm.userData.nosnow=1;", "if(winter&&window.__PTV){pm.userData.nosnow=1;"))
rep(F.A_WPITCH, "t.fillStyle=window.__PTV||!winter?(q%2?SC.pitA:SC.pitB):(q%2?'#f2f5f7':'#eaeff3');")
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [pitch] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
    "(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c)-(LFL[o.ref.lm]||0),z:WX(o.ref.gj-1)+S/2,face:(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)).r,S});lgDraw(o.ref);")
CFG = {
  'title': '校庭のサッカーゴールと白線',
  'def': 2,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'ゴールは白い棒だけで、うしろに板が一枚はなれて立っている。白線はだ円と線一本。スタジアムの得点板は裏にも同じ表示。夕方と夜は窓の明かりが半分ほど消え、照明塔がついても中は暗いまま', ''],
            [1, 'ゴールを本物らしく', '白い鉄のゴールに、うしろの支えと白い網のネット。倒れないように砂袋をのせる。白線は今のまま。得点板の裏は無地の鉄板。夕方と夜はスタジアムの明かりが全部つき、照明でグラウンドと客席が明るくなる。冬はグラウンドの雪がどけてあり、芝と白線が見える', '学校の校庭にある鉄のサッカーゴールと、転倒防止の砂袋'],
            [2, 'ゴールとコートの白線', '1のゴールに、石灰の白線で少年サッカーのコートを引く（まん中の円、ゴール前の四角）。得点板の裏は無地の鉄板。夕方と夜はスタジアムの明かりが全部つき、照明でグラウンドと客席が明るくなる。冬はグラウンドの雪がどけてあり、芝と白線が見える', '少年サッカーのコートの白線'],
            [3, 'ゴールとコートとトラック', '2のコートのまわりに、運動会で走るトラックの線。得点板の裏は無地の鉄板。夕方と夜はスタジアムの明かりが全部つき、照明でグラウンドと客席が明るくなる。冬はグラウンドの雪がどけてあり、芝と白線が見える', '小学校の校庭のトラックとサッカーコート']],
  # [name, birthday, label]
  'towns': json.load(open(D + 'work/page_towns.json', encoding='utf-8')),
  'cams': [['goal', 'ゴールに寄る'], ['yard', '校庭'], ['score', '得点板の裏'], ['scoref', '得点板の表'], ['stad', 'スタジアム'], ['all', '全体']],
  # cameras in the landmark's frame: lm = the landmark shown, t = target (x right, y up, z toward the street), az from the street side, el, d
  'camDef': {'goal': {'lm': 'school', 't': [.64, .08, .42], 'az': -.6, 'el': 1.0, 'd': .55},
             'yard': {'lm': 'school', 't': [0, .1, .35], 'az': .25, 'el': .75, 'd': 2.6},
             'score': {'lm': 'stadium', 't': [.45, .45, -.86], 'az': 2.94, 'el': .15, 'd': .9},
             'scoref': {'lm': 'stadium', 't': [.45, .45, -.86], 'az': .3, 'el': .35, 'd': 1.2},
             'stad': {'lm': 'stadium', 't': [0, .15, -.08], 'az': .35, 'el': .6, 'd': 2.4},
             'all': {'lm': 'school'}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__PTCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares versions of the school yard's football goals and lines: today plain white bars with a loose see-through slab, then white steel goals with a mesh net and sandbags, a junior pitch drawn in lime lines, and the pitch inside a running track; also the stadium scoreboard with a plain steel back. Also called 校庭のサッカーゴール.\">")
open(D + 'pitch.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
