"""13 charts for the Raphinha profile. Run from the piece folder."""
import sys,json,datetime as dt; sys.path.insert(0,'chart-lib')
import fl_charts as F
from fl_charts import *
D=json.load(open('derived.json')); L=json.load(open('year-2026.json'))
BRA="#e8b000"; Y26='Raphinha · 2026 calendar year · competitive Barça matches and all Brazil matches he was named for · to 19 Dec'
def ax_(fig,r,xg=False,yg=True):
    a=fig.add_axes(r); a.set_facecolor(BG_A)
    for s in('top','right','left'): a.spines[s].set_visible(False)
    a.spines['bottom'].set_color(BORDER); a.tick_params(length=0,labelsize=10,colors=DIM)
    if yg: a.grid(axis='y',color=CARD_ALT,lw=.8)
    if xg: a.grid(axis='x',color=CARD_ALT,lw=.8)
    a.set_axisbelow(True); return a
def out(fig,n,data): footer(fig); save(fig,f'charts/{n}.png',data,f'chart-data/{n}.json')
short={'Real Sociedad':'Real Soc.','Albacete Balompié':'Albacete','Atlético Madrid':'Atlético','Deportivo Alavés':'Alavés','Athletic Club':'Athletic','Rayo Vallecano':'Rayo','Levante UD':'Levante','Real Racing Club':'Racing','Real Betis':'Betis','Paris Saint-Germain':'PSG','Real Madrid':'R. Madrid','Sabah FK':'Sabah','Deportivo de A Coruña':'Deportivo','Celta Vigo':'Celta','Manchester City':'Man City','Málaga CF':'Málaga','Real Zaragoza':'Zaragoza','Newcastle United':'Newcastle','Girona FC':'Girona','Real Oviedo':'Oviedo','FC København':'København','SK Slavia Praha':'Slavia'}
S=lambda x:short.get(x,x)
def opp(r):
    me='Brazil' if r['team']=='Brazil' else 'FC Barcelona'; return r['away'] if r['home']==me else r['home']
def c01():
    fig=new_fig(15,8); header(fig,'A year of stops and starts','Minutes played in every match, 2026: 43 goals for Barça, one for Brazil',Y26)
    a=ax_(fig,[.045,.16,.94,.60]); x=0;xs=[];mon=None
    for i,r in enumerate(L):
        b=r['team']=='Brazil'; c=BRA if b else BARCA_TXT
        if r['minutes']: a.bar(i,r['minutes'],color=c,width=.74)
        else: a.plot(i,3,marker='x',color=BRA if b else FAINT,ms=7,mew=2)
        if r['goals']: a.text(i,r['minutes']+2,str(r['goals']),ha='center',va='bottom',fontsize=11,fontweight='bold',color=TEXT)
        m=r['date'][5:7]
        if m!=mon:
            a.axvline(i-.5,color=BORDER,lw=.8); a.text(i-.35,-7,dt.date(2026,int(m),1).strftime('%b'),fontsize=10.5,color=DIM,ha='left',va='top'); mon=m
    a.set_ylim(0,104); a.set_xlim(-.7,len(L)-.3); a.set_xticks([]); a.set_yticks([0,30,60,90]); a.set_ylabel('minutes',fontsize=10)
    for x0,c,t,mk in((.05,BARCA_TXT,'Barça','s'),(.13,BRA,'Brazil','s'),(.215,FAINT,'did not play','x')):
        fig.text(x0,.785,'■' if mk=='s' else '×',color=c,fontsize=13,va='center'); fig.text(x0+.016,.785,t,color=DIM,fontsize=11,va='center')
    fig.text(.985,.785,'number on bar = goals in the match',ha='right',color=DIM,fontsize=10.5,va='center')
    fig.text(.045,.065,'Barça: 57 competitive matches, 41 appearances, 2,873 minutes. Brazil: 8 appearances, 497 minutes. Friendlies for Barça not shown.',fontsize=10,color=DIM)
    out(fig,'01-year-in-minutes',L)
def c02():
    s=D['seasons']; ys=list(s); fig=new_fig(11,7.4); header(fig,'Two heavy league seasons out of five','Share of available LaLiga minutes played, with his league goals','Raphinha · LaLiga, 2022/23 to 2026/27 · this season: first 18 matches, to 19 Dec')
    a=ax_(fig,[.07,.14,.9,.60])
    for i,y in enumerate(ys):
        v=s[y]['ll_avail_pct']; a.bar(i,100,color=CARD_BG,width=.62); a.bar(i,v,color=BARCA_TXT if v>75 else OPP,width=.62)
        a.text(i,v+2,hu('{:.1f}',v)+'%',ha='center',fontsize=15,fontweight='bold'); a.text(i,6,f"{s[y]['ll_goals']} goals\n{s[y]['ll_minutes']:,} min",ha='center',va='bottom',fontsize=10.5,color=TEXT,fontweight='bold')
    a.set_xticks(range(5)); a.set_xticklabels(['20'+y for y in ys],fontsize=12); a.set_ylim(0,104); a.set_yticks([]); a.grid(False)
    fig.text(.07,.06,'Available minutes = 90 x league matches played by Barça (38 a season; 18 so far in 2026/27).',fontsize=9.5,color=DIM)
    out(fig,'02-availability',s)
def c03():
    R=[('March','France',"45' v France, off at half-time",'6 matches missed','Atlético (three times), Espanyol, Celta, Getafe',6),
       ('June and July','World Cup',"90' v Morocco, 40' v Haiti",'No more World Cup minutes','Unused substitute v Norway, the exit',None),
       ('September','Australia (twice)',"90', then 45' in the second game",'2 matches missed','Getafe and Galatasaray',2),
       ('November','Japan',"71' and a red card",'0 matches missed','Next out: 90 minutes v Villarreal',0)]
    fig=new_fig(12,7.6); header(fig,'Four trips, and what Barça got back','Raphinha with Brazil in 2026 and the Barça matches that followed','Brazil matches and Barça competitive matches · 2026 · May and June warm-up friendlies not shown')
    y=.665
    for m,o,a1,a2,a3,n in R:
        fig.patches.append(FancyBboxPatch((.045,y-.03),.91,.12,boxstyle='round,pad=0.004,rounding_size=0.01',transform=fig.transFigure,fc=CARD_BG,ec=BORDER,lw=1))
        fig.text(.065,y+.045,m,fontsize=14,fontweight='bold',va='center',color=BRA); fig.text(.065,y+.006,o,fontsize=10.5,color=DIM,va='center')
        fig.text(.27,y+.028,a1,fontsize=12,va='center'); fig.text(.565,y+.028,'→',fontsize=18,color=DIM,va='center')
        c=BARCA_TXT if n else DIM
        fig.text(.62,y+.045,a2,fontsize=13,fontweight='bold',va='center',color=c if n!=0 else TEXT); fig.text(.62,y+.006,a3,fontsize=10,color=DIM,va='center'); y-=.148
    fig.text(.045,.075,'Missed = not in the Barça squad and listed as injured or unavailable.',fontsize=9.5,color=DIM)
    out(fig,'03-brazil-windows',[list(r) for r in R])
def c04():
    a_,b_=D['record']['played'],D['record']['not_played']; fig=new_fig(11,7.4); header(fig,'Barça lost five of the 16 without him','Results in 2026 when Raphinha played and when he did not','All competitive Barça matches, 1 Jan to 19 Dec 2026 · played = at least one minute')
    for x,r,t,c in((.05,a_,'He played',BARCA_TXT),(.53,b_,'He did not play',OPP)):
        fig.patches.append(FancyBboxPatch((x,.13),.42,.60,boxstyle='round,pad=0.004,rounding_size=0.012',transform=fig.transFigure,fc=CARD_BG,ec=BORDER,lw=1))
        fig.text(x+.21,.685,t,ha='center',fontsize=15,fontweight='bold',color=c,va='center'); fig.text(x+.21,.64,f"{r['n']} matches",ha='center',fontsize=11,color=DIM,va='center')
        fig.text(x+.21,.535,hu('{:.1f}',r['winpct'])+'%',ha='center',fontsize=40,fontweight='bold',va='center'); fig.text(x+.21,.455,f"of matches won ({r['w']} W, {r['d']} D, {r['l']} L)",ha='center',fontsize=12,color=DIM,va='center')
        for dx,v,l in((.11,r['gf_pg'],'goals scored a match'),(.31,r['ga_pg'],'goals conceded a match')):
            fig.text(x+dx,.32,hu('{:.2f}',v),ha='center',fontsize=24,fontweight='bold',va='center'); fig.text(x+dx,.25,l,ha='center',fontsize=9.5,color=DIM,va='center')
    fig.text(.05,.07,'Sixteen matches is a small sample, and four of them were against Atlético.',fontsize=10,color=DIM); out(fig,'04-with-without',D['record'])
def c05():
    W=[w for w in D['appearances_2627'] if w['started']]; fig=new_fig(12,10); header(fig,'Ten of his 12 exits came with Barça ahead','Minutes in each of his 19 starts, and the score when he left','Raphinha · LaLiga and Champions League 2026/27 · to 19 Dec')
    a=ax_(fig,[.135,.10,.70,.735],xg=True,yg=False)
    for i,w in enumerate(W):
        y=len(W)-i; l=w['lead_at_off']; c=OPP if l is None else (GOLD if l==0 else BARCA_TXT)
        a.barh(y,w['off'],color=c,height=.68); a.text(-1.5,y,S(w['opp']),ha='right',va='center',fontsize=10.5,color=TEXT); a.text(w['off']-1.2,y,f"{w['off']}'",ha='right',va='center',fontsize=10,fontweight='bold',color=TEXT if l!=0 else BG_A)
        a.text(92.5,y,('full match, '+w['final']) if l is None else f"{w['score_at_off']}, ended {w['final']}",va='center',fontsize=10,color=DIM if l!=0 else GOLD)
    a.set_xlim(0,90); a.set_ylim(.4,len(W)+.6); a.set_yticks([]); a.set_xticks([0,15,30,45,60,75,90])
    for x0,c,t in((.135,BARCA_TXT,'off with Barça ahead (10)'),(.375,GOLD,'off with the score level (2)'),(.625,OPP,'played to the end (7)')): fig.text(x0,.855,'■',color=c,fontsize=12,va='center'); fig.text(x0+.018,.855,t,color=DIM,fontsize=10.5,va='center')
    fig.text(.135,.045,'Scores are Barça goals first.',fontsize=9.5,color=DIM); out(fig,'06-starts-and-exits',W)
def c06():
    o=D['on_off_2627']; fig=new_fig(11,7); header(fig,'Barça still score without him','Goals for and against per 90 minutes, with Raphinha on and off the pitch','LaLiga and Champions League 2026/27 · 24 matches, 2,160 minutes · to 19 Dec')
    a=ax_(fig,[.06,.16,.9,.55]); a.grid(False)
    for i,(k,t) in enumerate((('gf90','Goals scored per 90'),('ga90','Goals conceded per 90'))):
        for j,(s,c) in enumerate((('on',BARCA_TXT),('off',OPP))):
            v=o[s][k]; x=i*2.6+j; a.bar(x,v,color=c,width=.86); a.text(x,v+.08,hu('{:.2f}',v),ha='center',fontsize=20,fontweight='bold'); 
        a.text(i*2.6+.5,-.18,t,ha='center',va='top',fontsize=12.5,color=TEXT)
    a.set_xticks([]); a.set_yticks([]); a.set_ylim(0,4.9)
    for x0,c,t in((.24,BARCA_TXT,f"on: {o['on']['minutes']:,} minutes, {o['on']['gf']} scored, {o['on']['ga']} conceded"),(.24,OPP,f"off: {o['off']['minutes']} minutes, {o['off']['gf']} scored, {o['off']['ga']} conceded")):
        y=.765 if c==BARCA_TXT else .725; fig.text(x0,y,'■',color=c,fontsize=12,va='center'); fig.text(x0+.02,y,t,color=DIM,fontsize=11,va='center')
    fig.text(.06,.055,'Off = 180 minutes in two matches he missed, 202 before he came on as a substitute, 210 after he was taken off.',fontsize=10,color=DIM); out(fig,'05-on-off',o)
def c07():
    q=[p for p in D['squad'] if p['min']>=450 and p['km90']]; fig=new_fig(11,8.4); header(fig,'Only Adeyemi sprints more often','Sprints and distance covered per 90 minutes, Barça outfield players','LaLiga 2026/27 · players with 450 minutes or more · to 19 Dec')
    a=ax_(fig,[.08,.11,.89,.69],xg=True)
    off={'Raphinha':(0,11,'center'),'Karim Adeyemi':(0,11,'center'),'Pau Cubarsí':(-8,-14,'center'),'Eric García':(8,6,'left'),'Andreas Christensen':(0,-15,'center'),'Gerard Martín':(0,10,'center'),'Dani Olmo':(9,-3,'left'),'Marc Bernal':(-2,-15,'center'),'Xavi Espart':(-8,2,'right'),'Fermín López':(9,-3,'left'),'Lamine Yamal':(0,-15,'center')}
    for p in q:
        me=p['name']=='Raphinha'; a.scatter(p['km90'],p['spr90'],s=230 if me else 90,color=BARCA_TXT if me else OPP,edgecolor=TEXT if me else BG_A,lw=1.4,zorder=3)
        dx,dy,ha=off.get(p['name'],(0,9,'center')); a.annotate(p['name'].replace('Lamine Yamal','Lamine'),(p['km90'],p['spr90']),(dx,dy),textcoords='offset points',ha=ha,fontsize=13 if me else 10,fontweight='bold' if me else 'normal',color=TEXT if me else DIM)
    a.set_xlabel('kilometres covered per 90',fontsize=11); a.set_ylabel('sprints per 90',fontsize=11); a.set_xlim(9.1,12.1); a.set_ylim(4,30.5)
    out(fig,'07-running',[{k:p[k] for k in('name','min','km90','spr90')} for p in q])
def c08():
    s=D['shares']; R=[('Goals','goals','{:.0f}'),('Expected goals (xG)','xG','{:.1f}'),('Shots on target','sot','{:.0f}'),('Shots','shots','{:.0f}'),('Big chances created','bcc','{:.0f}'),('Key passes','kp','{:.0f}'),('Assists','assists','{:.0f}'),('Expected assists (xA)','xA','{:.1f}')]
    fig=new_fig(11,7.6); header(fig,'A third of the goals, a tenth of the passes before them',"Raphinha's share of Barça's LaLiga output",'LaLiga 2026/27 · share of the total by all Barça players, own goals excluded · to 19 Dec')
    a=ax_(fig,[.23,.09,.73,.70],yg=False); a.spines['bottom'].set_visible(False)
    for i,(t,k,f) in enumerate(R):
        y=-i; v=s[k]; a.barh(y,48,color=CARD_BG,height=.6); a.barh(y,v['pct'],color=BARCA_TXT if v['pct']>=20 else OPP,height=.6); a.text(-.6,y,t,ha='right',va='center',fontsize=11.5)
        a.text(v['pct']+.6,y,hu('{:.1f}',v['pct'])+'%',va='center',fontsize=13,fontweight='bold'); a.text(47.5,y,f"{hu(f,v['player'])} of {hu(f,v['squad'])}",ha='right',va='center',fontsize=10,color=DIM)
    a.set_xlim(0,48); a.set_xticks([]); a.set_yticks([]); out(fig,'08-share-of-output',s)
def c09():
    b,z=D['shirts']['barca_2026']['per90'],D['shirts']['brazil_2026']['per90']; R=[('Goals','goals'),('Assists','goalAssist'),('Shots','totalShots'),('Shots on target','onTargetScoringAttempt'),('Key passes','keyPass'),('Dribbles completed','wonContest'),('Duels won','duelWon'),('Duels lost','duelLost'),('Possession lost','possessionLostCtrl')]
    fig=new_fig(11,8.6); header(fig,'Similar shots, a different return','Per 90 minutes for Barça and for Brazil in 2026','Barça: 41 appearances, 2,873 minutes · Brazil: 8 appearances, 497 minutes · all competitions and friendlies for Brazil',s3=10.5)
    y=.765; fig.text(.33,y+.03,'BARÇA',color=BARCA_TXT,fontsize=13,fontweight='bold',ha='center'); fig.text(.67,y+.03,'BRAZIL',color=BRA,fontsize=13,fontweight='bold',ha='center')
    a=ax_(fig,[.05,.09,.9,.69],yg=False); a.spines['bottom'].set_visible(False)
    for i,(t,k) in enumerate(R):
        m=max(b[k],z[k]); a.barh(-i,-b[k]/m,left=-.42,color=BARCA_TXT,height=.55); a.barh(-i,z[k]/m,left=.42,color=BRA,height=.55); a.text(0,-i,t,ha='center',va='center',fontsize=11)
        a.text(-.42-b[k]/m-.03,-i,hu('{:.2f}',b[k]),ha='right',va='center',fontsize=12,fontweight='bold'); a.text(.42+z[k]/m+.03,-i,hu('{:.2f}',z[k]),va='center',fontsize=12,fontweight='bold')
    a.set_xlim(-1.75,1.75); a.set_xticks([]); a.set_yticks([]); fig.text(.05,.05,'Bars are scaled to the higher figure in each row.',fontsize=9.5,color=DIM); out(fig,'10-two-shirts',D['shirts'])
def c10():
    sh=[s for s in json.load(open('raw/newcastle-15631368-shotmap.json'))['items'][0]['shotmap'] if s['isHome']]; fig=new_fig(11,9); header(fig,'Two goals, two assists, one night','Barça shots in the 7-2 win over Newcastle, with his five picked out','Champions League round of 16, second leg · 18 Mar 2026')
    a=fig.add_axes([.05,.13,.9,.66]); a.set_facecolor(BG_A); a.set_aspect('equal'); a.axis('off')
    # metres: goal at top; x = width 68, y = distance from goal
    X=lambda s:s['playerCoordinates']['y']*.68; Yy=lambda s:s['playerCoordinates']['x']*1.05
    X=lambda s:68-s['playerCoordinates']['y']*.68
    for w,h in((40.32,16.5),(18.32,5.5)): a.add_patch(Rectangle((34-w/2,-h),w,h,fill=False,ec=PITCH_LINE,lw=1.5))
    a.plot([4,64],[0,0],color=PITCH_LINE,lw=1.5); a.add_patch(Rectangle((34-3.66,0),7.32,1.6,fill=False,ec=DIM,lw=2)); a.add_patch(Circle((34,-11),.25,color=PITCH_LINE)); a.add_patch(Arc((34,-11),18.3,18.3,theta1=217,theta2=323,ec=PITCH_LINE,lw=1.5))
    dat=[]
    for s in sorted(sh,key=lambda s:s['player']['id']==831005):
        me=s['player']['id']==831005; g=s['shotType']=='goal'; c=BARCA_TXT if me else OPP
        a.scatter(X(s),-Yy(s),s=140+1500*s['xg'],color=c if g else 'none',edgecolor=c,lw=2.2,alpha=1 if me else .55,zorder=4 if me else 3); dat.append(dict(player=s['player']['name'],min=s['time'],xg=round(s['xg'],3),type=s['shotType'],x=X(s),y=Yy(s)))
        if me and g: a.text(X(s)+(2.4 if s['time']==72 else -2.2),-Yy(s)-.1,f"{s['time']}'",ha='left' if s['time']==72 else 'right',va='center',fontsize=13,fontweight='bold')
    a.set_xlim(4,64); a.set_ylim(-28,2.6)
    fig.text(.08,.10,'●',color=BARCA_TXT,fontsize=14,va='center'); fig.text(.105,.10,'Raphinha: 5 shots, all on target, 2 goals (filled)',color=DIM,fontsize=11,va='center'); fig.text(.57,.10,'●',color=OPP,fontsize=14,va='center'); fig.text(.595,.10,'rest of the team (goals filled)',color=DIM,fontsize=11,va='center'); fig.text(.08,.06,'Circle size = xG of the shot. His assists: Fermín 51\', Lewandowski 56\'.',color=DIM,fontsize=10.5,va='center')
    out(fig,'09-newcastle-shot-map',dat)
def c11():
    R=[r for r in D['rest'] if r['started']]; g=D['rest_groups']; fig=new_fig(11,8); header(fig,'Rest has not been the secret','Days since his previous appearance and match rating, starts only','Raphinha · Barça starts in LaLiga and Champions League 2026/27, Brazil matches counted as appearances · to 19 Dec',s3=10.5)
    a=ax_(fig,[.08,.15,.89,.63]); a.axvspan(4.5,8.6,color=CARD_BG,zorder=0)
    import collections; n=collections.Counter()
    seen=[]
    for r in R:
        x=r['days']; k=sum(1 for q in seen if q[0]==x and abs(q[1]-r['rating'])<.32); seen.append((x,r['rating'])); xx=x+.0
        side=1 if k%2==0 else -1; a.scatter(xx,r['rating'],s=80+90*r['goals'],color=BARCA_TXT if r['goals'] else 'none',edgecolor=BARCA_TXT,lw=1.8,zorder=3)
        a.annotate(S(r['opp']),(xx,r['rating']),(13*side,0),textcoords='offset points',ha='left' if side>0 else 'right',va='center',fontsize=9.5,color=DIM)
    a.set_xlim(2.4,8.6); a.set_ylim(5.8,11.2); a.set_yticks(range(6,11)); a.set_xticks(range(3,9)); a.set_xlabel('days since previous appearance',fontsize=11); a.set_ylabel('match rating',fontsize=11)
    a.text(3.45,10.42,f"3-4 days\n{g['3-4']['n']} starts, {g['3-4']['goals']} goals\naverage {hu('{:.2f}',g['3-4']['rating'])}",ha='center',fontsize=11,fontweight='bold'); a.text(6.55,10.42,f"5 days or more\n{g['5+']['n']} starts, {g['5+']['goals']} goals\naverage {hu('{:.2f}',g['5+']['rating'])}",ha='center',fontsize=11,fontweight='bold')
    fig.text(.08,.05,'Bigger circle = more goals; empty circle = none. The season opener at Elche is left out: no competitive match before it.',fontsize=9.5,color=DIM); out(fig,'11-rest-and-rating',dict(starts=R,groups=g))
def c12():
    N=[n for n in D['next'] if n['date']<'2027-02-03']; fig=new_fig(12,6.4); header(fig,'Nine matches in 32 days','Barça fixtures from the Espanyol derby to the Supercopa semi-final','Dates in Spain · 2 Jan to 2 Feb 2027 · dates as listed on 23 Dec 2026')
    a=ax_(fig,[.05,.15,.9,.55],yg=False); d0=dt.date(2027,1,2); a.plot([-1,32],[0,0],color=BORDER,lw=2,zorder=1); C={'LaLiga':OPP,'Copa del Rey':GOLD,'UEFA Champions League':BARCA_TXT,'Supercopa de España':'#9aa7b8'}
    for i,n in enumerate(N):
        x=(dt.date.fromisoformat(n['date'])-d0).days; n['x']=x; h=n['home']=='FC Barcelona'; o=n['away'] if h else n['home']; u=1 if i%2==0 else -1
        a.scatter(x,0,s=330,color=C[n['comp']],zorder=3,edgecolor=BG_A,lw=2); a.plot([x,x],[.1*u,.38*u],color=BORDER,lw=1.2)
        a.text(x,.48*u,S(o)+('' if 'Super' in n['comp'] else ' (H)' if h else ' (A)'),ha='center',va='center',fontsize=11,fontweight='bold'); a.text(x,.64*u,dt.date.fromisoformat(n['date']).strftime('%-d %b'),ha='center',va='center',fontsize=10,color=DIM)
        if i: p=N[i-1]['x']; a.text((x+p)/2,.11,f'{x-p}d',ha='center',fontsize=9.5,color=DIM)
    a.set_xlim(-2.5,33.5); a.set_ylim(-.8,.8); a.set_xticks([]); a.set_yticks([]); a.spines['bottom'].set_visible(False)
    for x0,k,t in((.19,'LaLiga','LaLiga'),(.32,'Copa del Rey','Copa del Rey'),(.49,'UEFA Champions League','Champions League'),(.70,'Supercopa de España','Supercopa')): fig.text(x0,.10,'●',color=C[k],fontsize=13,va='center'); fig.text(x0+.02,.10,t,color=DIM,fontsize=11,va='center')
    out(fig,'12-january',N)
def c13():
    s=D['seasons']; ys=list(s); fig=new_fig(11,7.4); header(fig,'104 goals, 84 of them under Flick',"Raphinha's Barça goals by season, competitive matches",'2022/23 to 2026/27 · this season to 19 Dec')
    a=ax_(fig,[.06,.13,.91,.60]); a.grid(False); C=[('LaLiga',BARCA_TXT),('UEFA Champions League',GOLD),('other',OPP)]
    for i,y in enumerate(ys):
        c=s[y]['comp']; v=[c.get('LaLiga',0),c.get('UEFA Champions League',0)]; v.append(s[y]['goals']-sum(v)); b=0
        for (k,col),q in zip(C,v):
            if q: a.bar(i,q,bottom=b,color=col,width=.62); a.text(i,b+q/2,str(q),ha='center',va='center',fontsize=11,fontweight='bold',color=BG_A if col==GOLD else TEXT) if q else None; b+=q
        a.text(i,b+.8,str(b),ha='center',fontsize=20,fontweight='bold'); 
    a.set_xticks(range(5)); a.set_xticklabels([f"20{y}\n{s[y]['minutes']:,} min" for y in ys],fontsize=11,color=DIM); a.set_ylim(0,39); a.set_yticks([])
    for x0,c,t in((.22,BARCA_TXT,'LaLiga'),(.36,GOLD,'Champions League'),(.58,OPP,'Copa, Supercopa, Europa League')): fig.text(x0,.765,'■',color=c,fontsize=12,va='center'); fig.text(x0+.02,.765,t,color=DIM,fontsize=11,va='center')
    out(fig,'13-goals-by-season',s)
for f in (sys.argv[1:] or [f'c{i:02d}' for i in range(1,14)]):
    try: globals()[f](); print(f,'ok')
    except Exception as e: print(f,'FAIL',type(e).__name__,str(e)[:400])
