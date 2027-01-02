exec(open('/home/user/proposals/trainrun/tools/prof.py').read())
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf');plt.rcParams['font.family']='IPAGothic'
fr=to=-2.35;D=10;m=np.arange(0,PER+D,D)
xc=x_cur(m,fr,to);xn=x_new(m,fr,to)
vc=np.abs(np.gradient(xc,m))*1000;vn=np.abs(np.gradient(xn,m))*1000
# 案2 pitch, as in the JS: a spring pulled toward .015 x acc / max|acc|
acc=acc_new(m,fr,to);am=np.abs(acc).max();om=2*np.pi*.0009;q=w=0;Q=[]
for a in acc:
    w+=(om*om*(.015*a/am-q)-1.1*om*w)*D;q+=w*D;Q.append(q)
Q=np.array(Q);nose=Q*.648*np.sign(-fr)   # the leading (+x when coming from -x) nose's rise, mesh units; per run direction
# leading nose: arriving it moves toward 0 from fr<0, so its nose is +x; leaving it heads back to -x, nose -x
lead=np.where(m<W0+RI+DW,1,-1)*np.sign(-fr);nose=Q*.648*lead
t=(m-W0)/1000;sel=(t>-.5)&(t<(RI+DW+RO)/1000)
C1,C2,G='#257de0','#f47230','#6b6b6b'
fig,ax=plt.subplots(2,1,figsize=(11,6.4),sharex=True,gridspec_kw={'height_ratios':[3,2]})
for a in ax:
    for s0,s1,lb in ((0,RI/1000,'入ってくる'),(RI/1000,(RI+DW)/1000,'ホームで止まる'),((RI+DW)/1000,(RI+DW+RO)/1000,'出ていく')):
        a.axvspan(s0,s1,color=['#f3f3f3','#ffffff','#f3f3f3'][[0,RI/1000,(RI+DW)/1000].index(s0)],zorder=0)
    a.grid(axis='y',color='#e2e2e2',lw=.8);[a.spines[k].set_visible(False) for k in ('top','right')]
for s0,s1,lb in ((0,RI/1000,'入ってくる'),(RI/1000,(RI+DW)/1000,'ホームで止まる'),((RI+DW)/1000,(RI+DW+RO)/1000,'出ていく')):
    ax[0].text((s0+s1)/2,1.0,lb,ha='center',va='top',transform=ax[0].get_xaxis_transform(),color=G,fontsize=12)
ax[0].plot(t[sel],vc[sel],color=C1,lw=2,label='現在')
ax[0].plot(t[sel],vn[sel],color=C2,lw=2,label='案1・案2（同じ速さ）')
ax[0].set_ylabel('電車の速さ',fontsize=12);ax[0].set_yticklabels([]);ax[0].set_ylim(0,vn.max()*1.3)
ax[0].legend(loc='upper center',bbox_to_anchor=(.5,.8),frameon=False,ncol=1,fontsize=11)
ax[0].annotate('止まる直前にブレーキがいちばん強い\n（ガクンと止まる）',xy=(4.55,vc[np.searchsorted(t,4.55)]),xytext=(5.6,.5),textcoords=ax[0].get_xaxis_transform(),fontsize=10,color='#1b64be',arrowprops=dict(arrowstyle='-',color=C1,lw=.8))
ax[0].annotate('止まる前にブレーキをゆるめる\n（そっと止まる）',xy=(4.3,vn[np.searchsorted(t,4.3)]),xytext=(5.6,.28),textcoords=ax[0].get_xaxis_transform(),fontsize=10,color='#b04a12',arrowprops=dict(arrowstyle='-',color=C2,lw=.8))
ax[0].text(1.05,vn.max()*1.02,'しばらく同じ速さ',fontsize=10,color='#b04a12',va='bottom')
ax[0].annotate('ゆっくり動き出して、\nだんだん同じ速さに',xy=(17.0,vn[np.searchsorted(t,17.0)]),xytext=(13.0,.75),textcoords=ax[0].get_xaxis_transform(),fontsize=10,color='#b04a12',arrowprops=dict(arrowstyle='-',color=C2,lw=.8))
ax[1].axhline(0,color='#9a9a9a',lw=.8)
ax[1].plot(t[sel],nose[sel]*1000,color=C2,lw=2)
ax[1].set_ylabel('案2 先頭の上がり下がり',fontsize=11);ax[1].set_yticklabels([])
lo,hi=nose[sel].min()*1000,nose[sel].max()*1000
ax[1].text(1.5,lo*1.05,'ブレーキで先頭が少し沈む',fontsize=10,color='#b04a12',va='top')
ax[1].text(5.3,hi*.5,'止まると元にもどる',fontsize=10,color='#b04a12')
ax[1].text(13.6,hi*1.05,'動き出しで少しのけぞる',fontsize=10,color='#b04a12',va='bottom')
ax[1].set_ylim(lo*1.45,hi*1.6)
ax[1].set_xlabel('入ってきはじめてからの時間（秒）',fontsize=12)
fig.suptitle('電車の速さのうつりかわり（行き止まりの駅に入ってきて、同じ道をもどっていく町）',fontsize=13)
fig.tight_layout();fig.savefig('/home/user/proposals/trainrun/speed.png',dpi=110)
print(nose.min()*1000,nose.max()*1000)
