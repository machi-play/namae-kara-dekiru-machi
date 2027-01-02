# generates ../fix_train165.py from train165.js (the patch file is self-contained)
import json,os
D=os.path.dirname(os.path.abspath(__file__))
JS=open(D+'/train165.js',encoding='utf-8').read()
P=[
 # the platform's track side brought out to 4 mm from the train's widest part (its glass, .108 from the track's centre)
 ("const PZ=-.19;B(1.36,.11,.24,'#d6d1c7',0,.03,PZ);B(1.36,.012,.03,'#f3f0e8',0,.14,PZ-.105,{},false);B(1.36,.004,.02,'#ffd43b',0,.141,PZ-.07,{},false);",
  "const PZ=-.19;/* [train165] the platform's edge 4 mm from the train's widest part (.108 off the track's centre): the deck reaches .078 further out over the four-foot side, the white edge and the tactile strip with it */B(1.36,.11,.318,'#d6d1c7',0,.03,PZ-.039);B(1.36,.012,.03,'#f3f0e8',0,.14,PZ-.183,{},false);B(1.36,.004,.02,'#ffd43b',0,.141,PZ-.148,{},false);"),
 # the ballast and the track bed on the plot stop 2 mm short of the platform wall, the sleepers too (shorter on the plot)
 ("const track=(x0,x1,y0)=>{const L=x1-x0,cx=(x0+x1)/2;B(L,.006,.3,'#8a847a',cx,y0,TZ,{},false);for(let q=0;q<Math.round(L/.075);q++)B(.025,.008,.24,'#7a6a58',x0+.0375+q*.075,y0+.006,TZ,{},false);",
  "const track=(x0,x1,y0,cut)=>{const L=x1-x0,cx=(x0+x1)/2;/* [train165] on the plot the bed and the sleepers stop short of the platform wall (at -.39) */if(cut)B(L,.006,-.39-(TZ-.15),'#8a847a',cx,y0,(TZ-.15-.39)/2,{},false);else B(L,.006,.3,'#8a847a',cx,y0,TZ,{},false);for(let q=0;q<Math.round(L/.075);q++)B(.025,.008,cut?.2:.24,'#7a6a58',x0+.0375+q*.075,y0+.006,TZ,{},false);"),
 ("B(1.92,.01,.36,'#9c968c',0,.03,TZ,{},false);track(-.96,.96,.04);",
  "B(1.92,.01,-.39-(TZ-.18),'#9c968c',0,.03,(TZ-.18-.39)/2,{},false);track(-.96,.96,.04,1);"),
 # the cars
 ("const body=TM('#f4f5f7')", "/*[train165-begin]*/"),
 ("tr.position.y=-.038;", "/*[train165-end]*/\n"+JS),
 # lights by direction
 ("anim.push(t=>{const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;",
  "anim.push(t=>{const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;TCL(t,x,xAt);"),
]
src=open(D+'/fix_train165.tpl.py',encoding='utf-8').read()
open(D+'/../fix_train165.py','w',encoding='utf-8').write(src.replace('@@P@@',json.dumps(P,ensure_ascii=False,indent=0)))
print('written',len(P))
