import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
import sr_charts as c
D=json.load(open('datapoints.json'))
# 01 defence split
b,s=D['per_match_before_14'],D['per_match_since_4']
P=[('Goals conceded','ga','{:.2f}'),('Expected goals against','expectedGoals','{:.2f}'),('Big chances against','bigChanceCreated','{:.1f}'),('Shots against','totalShotsOnGoal','{:.1f}')]
fig=c.new_fig(12,6.6)
c.header(fig,'THE GOALS FELL FASTER THAN THE CHANCES','What Barça allow per league match, before and since 2 December','LaLiga 2026-27 · first 14 matches v last 4 matches (Atlético, Celta, Málaga, Real Sociedad)')
rows=[]
for i,(n,k,f) in enumerate(P):
    ax=fig.add_axes([0.05+i*0.237,0.17,0.195,0.50]); ax.set_facecolor(c.BG_A)
    v=[b[k],s[k]]; m=max(v)
    ax.bar([0,1],v,width=.62,color=[c.FAINT,c.BARCA])
    for x,y,col in((0,v[0],c.TEXT),(1,v[1],c.BARCA_TXT)): ax.text(x,y+m*.03,c.hu(f,y),ha='center',va='bottom',fontsize=15,fontweight='bold',color=col)
    ax.set_xlim(-.55,1.55); ax.set_ylim(0,m*1.2); ax.set_yticks([]); ax.set_xticks([0,1]); ax.set_xticklabels(['First 14','Last 4'],fontsize=10.5,color=c.DIM)
    for q in('top','right','left'): ax.spines[q].set_visible(False)
    ch=(v[1]/v[0]-1)*100
    fig.text(0.05+i*0.237+.0975,.715,n,ha='center',va='bottom',fontsize=12,fontweight='bold',color=c.TEXT)
    fig.text(0.05+i*0.237+.0975,.085,c.hu('{:+.0f}',ch).replace('+-','-').replace('-','−')+'%',ha='center',va='center',fontsize=12.5,fontweight='bold',color=c.GOLD)
    rows.append(dict(metric=n,before=v[0],since=v[1],change_pct=round(ch,1)))
c.footer(fig); c.save(fig,'charts/01-goals-and-chances-against.png',rows,'chart-data/01-goals-and-chances-against.json')
# 02 goal chase
cu=[0]+D['cumulative']; fig=c.new_fig(12,7)
c.header(fig,'BARÇA CAN SLOW DOWN AND STILL PASS 121',"Cumulative league goals, and three ways the second half could go",'LaLiga 2026-27 · 18 of 38 matches played · 121 = record credited to Real Madrid 2011-12 by El Periódico')
ax=fig.add_axes([0.07,0.13,0.76,0.66]); c.style_ax(ax,'y')
ax.plot(range(19),cu,color=c.BARCA,lw=3.5,solid_capstyle='round'); ax.fill_between(range(19),cu,color=c.BARCA_FILL)
ax.axhline(121,color=c.GOLD,lw=1.4,ls=(0,(5,4)))
ends=[('Same scoring rate',71+20*71/18,c.BARCA_TXT,'3.94'),('Rate of the chances',D['total_if_rest_at_xg_rate'],c.OPP,'3.30'),('Just enough',122,c.TEXT,'2.55')]
for n,e,col,r in ends:
    ax.plot([18,38],[71,e],color=col,lw=2,ls=(0,(2,2))); 
    ax.plot([38],[e],'o',color=col,ms=7,clip_on=False)
    fig.text(.845,.13+.66*(e/160),f'{n}\n{r} a match: {round(e)}',va='center',ha='left',fontsize=9.8,color=col,fontweight='bold')
ax.plot([18],[71],'o',color=c.BARCA,mec='white',ms=10); ax.text(17.3,75,'71 after 18',ha='right',va='bottom',fontsize=13,fontweight='bold',color=c.TEXT)
ax.text(.4,123,'121',ha='left',va='bottom',fontsize=12,fontweight='bold',color=c.GOLD)
ax.set_xlim(0,38); ax.set_ylim(0,160); ax.set_xticks([1,5,10,15,18,20,25,30,35,38]); ax.set_xlabel('League matches played',fontsize=10.5)
c.footer(fig); c.save(fig,'charts/02-goal-chase.png',dict(cumulative=cu,ends=[dict(label=n,total=round(e,1),per_match=r) for n,e,_,r in ends]),'chart-data/02-goal-chase.json')
