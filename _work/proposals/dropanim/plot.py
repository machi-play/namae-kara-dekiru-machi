import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
FP='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
fm.fontManager.addfont(FP); plt.rcParams['font.family']=fm.FontProperties(fname=FP).get_name()
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#9a8a7a','axes.labelcolor':'#3a2a1a','xtick.color':'#6a5a4a','ytick.color':'#6a5a4a','axes.grid':True,'grid.color':'#eee4d8','grid.linewidth':.6,'font.size':10})
D='/home/user/proposals/dropanim/'
R=json.load(open(D+'m/res.json'))
COL=['#257de0','#f47230','#00b894','#f2a600','#ee7fac','#008a17']
P=R['t0']['poses']; VV=P['V']; NAMES=[f"{i} {v['n']}" for i,v in enumerate(VV)]; LN=list(NAMES); LN[1]='1 なめらか（＝4 と同じ線）'; LN[4]='4 波のように（点線）'
fig,ax=plt.subplots(2,3,figsize=(16,9.2),dpi=110); ax=ax.ravel()
def lab_end(a,x,y,i,dy=0):
    a.annotate(NAMES[i],(x[-1],y[-1]),xytext=(4,dy),textcoords='offset points',fontsize=8.5,color='#3a2a1a',va='center')
off=[0,7,-7,14,-14,0]
for i in range(6):
    s=np.array(P['o'][str(i)]); Dv=VV[i]['D']; t=np.linspace(0,Dv,len(s))
    y,sx,sy=s[:,0],s[:,1],s[:,2]
    # visible height of a 1-tall object's top: foot lift + its scaled height
    ls='--' if i==4 else '-'
    ax[0].plot(t,y,color=COL[i],lw=2,ls=ls)
    v=np.gradient(y,t); ax[1].plot(t,v,color=COL[i],lw=2,ls=ls)
    ax[2].plot(t,sy,color=COL[i],lw=2,ls=ls)
    ax[3].plot(t,np.gradient(sy,t),color=COL[i],lw=2,ls=ls)
ax[0].set_title('A　足もとの高さ（1つの建物、落ち始めから）',loc='left'); ax[0].set_xlabel('秒'); ax[0].set_ylabel('地面からの高さ')
ax[1].set_title('B　上下の速さ（縦線のような段差＝カクッとする所）',loc='left'); ax[1].set_xlabel('秒'); ax[1].set_ylabel('速さ（/秒）')
ax[2].set_title('C　縦の大きさ（1＝建ったときの大きさ）',loc='left'); ax[2].set_ylabel('倍'); ax[2].set_xlabel('秒')
ax[3].set_title('D　縦の大きさの変わる速さ（段差＝急に始まる/止まる）',loc='left'); ax[3].set_xlabel('秒')
ax[3].set_ylim(-3,6); ax[1].set_ylim(-4,2.2)
for a in ax[:4]: a.set_xlim(0,1.15)
ax[0].legend([plt.Line2D([],[],color=c,lw=2,ls='--' if i==4 else '-') for i,c in enumerate(COL)],LN,fontsize=8.5,loc='upper right',frameon=False)
ax[1].legend([plt.Line2D([],[],color=c,lw=2,ls='--' if i==4 else '-') for i,c in enumerate(COL)],NAMES,fontsize=8,loc='lower right',ncol=2,frameon=False)
ax[3].legend([plt.Line2D([],[],color=c,lw=2,ls='--' if i==4 else '-') for i,c in enumerate(COL)],NAMES,fontsize=8,loc='upper right',ncol=2,frameon=False)
ax[3].annotate('0 現在：つぶれが急に始まり急に止まる',(0.505,-.56),xytext=(0.55,-2.3),fontsize=8.5,color='#3a2a1a',arrowprops=dict(arrowstyle='->',color='#8a7a6a'))
ax[1].annotate('0 現在：出た瞬間から速い（ポン）',(0.005,-2.85),xytext=(0.12,-3.6),fontsize=8.5,color='#3a2a1a',arrowprops=dict(arrowstyle='->',color='#8a7a6a'))
ax[1].annotate('3 ぽよん：着地と小さな跳ね（わざと）',(0.4,-3.9),xytext=(0.45,1.5),fontsize=8.5,color='#3a2a1a')
# E: time law under hitches (simulated 60 fps with a 250 ms build frame and a 120 ms hitch)
dts=[.25]+[1/60]*36+[.12]+[1/60]*40+[.05]*6+[1/60]*60
def orig(dts):
    t=0;o=[];w=0
    for d in dts: w+=d;t+=min(.1,d);o.append((w,t))
    return np.array(o)
def smooth(dts):
    t=0;o=[];w=0;sd=1/60;first=True
    for d in dts:
        w+=d
        if first: first=False
        else: sd+=(min(d,1/20)-sd)*.35;t+=sd
        o.append((w,t))
    return np.array(o)
a=ax[4]
for f,i,nm in [(orig,0,'0 現在（1フレーム最大0.1秒）'),(smooth,1,'1〜5（1フレーム最大1/20秒・ならす）')]:
    o=f(dts); a.step(o[:,0],o[:,1],where='post',color=COL[i],lw=2,label=nm)
a.plot([0,2.2],[0,2.2],color='#b8a898',lw=1,ls='--',label='理想（実時間どおり）')
a.set_title('E　重いフレームがある時の時間の進み（模擬）',loc='left',fontsize=9.5)
a.set_xlabel('実際の経過（秒）'); a.set_ylabel('演出の時間（秒）'); a.legend(fontsize=8,frameon=False,loc='upper left'); a.set_xlim(0,2.2); a.set_ylim(0,2.1)
# F: measured CPU ms per frame during the reveal (swiftshader), mean over the measured towns
a=ax[5]; S=json.load(open(D+'m/summary.json')); towns=list(S['towns']); mv=[r[1] for r in S['rows']]; rj=[r[3] for r in S['rows']]
x=np.arange(6); a.bar(x,rj,color='#c9b8a6',width=.6,label='描画の準備（three.js の render）')
a.bar(x,mv,bottom=rj,color=COL[1],width=.6,label='動かす計算（move）')
for i in range(6): a.text(i,rj[i]+mv[i]+.3,f"{rj[i]+mv[i]:.1f}",ha='center',fontsize=9,color='#3a2a1a')
a.set_xticks(x,[n.replace(' ','\n') for n in NAMES],fontsize=8.5); a.set_ylabel('ms / フレーム（CPU側）')
a.set_title(f'F　演出中の CPU 時間（{len(towns)}つのまちの中央値）',loc='left'); a.legend(fontsize=8,frameon=False,loc='upper center',ncol=2); a.set_ylim(0,10)
fig.suptitle('落とす演出の動きのグラフ：段差のない線ほどなめらか',fontsize=14,x=.01,ha='left',color='#5a2f0a')
fig.tight_layout(rect=(0,0,1,.96)); fig.savefig(D+'curves.png'); print('ok',towns)
