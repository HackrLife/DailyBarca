"""Charts for Pedri vs Vitinha. Run from the piece folder: python3 chart-lib/build.py. Numbers: derived.json (build/derive.py) and data.json."""
import json,sys,datetime as dt
sys.path.insert(0,'chart-lib')
import pv_charts as c
from pv_charts import *
from fl_charts import place_labels
O=json.load(open('derived.json'));D=json.load(open('data.json'))
PL,VL,PU,VU=O['Pedri_league'],O['Vitinha_league'],O['Pedri_ucl'],O['Vitinha_ucl']
GOLD='#e8b000'; POOL='#3b4656'
LG='Pedri: LaLiga, 1,168 minutes, to 19 December · Vitinha: Ligue 1, 905 minutes, to 12 December · 2026/27'
UC='Champions League league phase 2026/27, six matchdays · Pedri 310 minutes, Vitinha 524'
f=lambda n:(f'charts/{n}.png',); dp=lambda n:f'chart-data/{n}.json'
def rows(a,b,spec): return [(l,a[k],b[k],fm) for l,k,fm in spec]
def c01():
    A=[('LaLiga',r) for r in O['laliga_central']]+[('Ligue 1',r) for r in O['ligue1_central']]
    nm={992587:('Pedri',PEDRI),902029:('Vitinha',VITI),827606:('Rodri',GOLD)}
    ot={'Koke':'Koke','Maxime López':'Maxime López','Fabián Ruiz':'Fabián Ruiz','Arda Güler':'Güler','Dani Olmo':'Olmo'}
    fig=new_fig(11.5,9);top=header(fig,'VOLUME ON ONE AXIS, INVENTION ON THE OTHER','Completed passes and key passes per 90, central midfielders',sub='89 in LaLiga and 71 in Ligue 1 with 450+ league minutes · 2026/27, to 19 December')
    ax=fig.add_axes([.10,.155,.86,top-.215]);style_ax(ax,'both');ax.spines['left'].set_visible(True);ax.spines['left'].set_color(BORDER)
    bg=[r for _,r in A if r['id'] not in nm and r['name'] not in ot]
    ax.scatter([r['accPass'] for r in bg],[r['key'] for r in bg],s=34,color=POOL,zorder=2,lw=0)
    it=[]
    for _,r in A:
        if r['name'] in ot: ax.scatter(r['accPass'],r['key'],s=60,color='#8a97a6',zorder=4,lw=0);it.append((r['accPass'],r['key']+(-.12 if r['name']=='Maxime López' else 0),ot[r['name']],DIM))
        if r['id'] in nm: ax.scatter(r['accPass'],r['key'],s=190,color=nm[r['id']][1],edgecolor='white',lw=1.3,zorder=6);it.append((r['accPass'],r['key'],nm[r['id']][0],TEXT))
    m=O['medians']['all'];ax.axvline(m['accPass'],color=FAINT,ls='--',lw=1);ax.axhline(m['key'],color=FAINT,ls='--',lw=1)
    ax.set_xlim(0,122);ax.set_ylim(-.1,5.4)
    place_labels(ax,it,fontsize=10,avoid_pts=[(x,y) for x,y,*_ in it],offsets=[(2.6,.0),(-2.6,0),(0,.16),(0,-.16)])
    ax.set_xlabel('Completed passes per 90',fontsize=11,color=DIM);ax.set_ylabel('Key passes per 90',fontsize=11,color=DIM)
    fig.text(.5,.045,'Dashed lines: medians of the 160 players',ha='center',fontsize=8.8,color=DIM);footer(fig)
    save(fig,'charts/01-volume-and-invention.png',[dict(league=l,**{k:r[k] for k in('id','name','team','min','accPass','key')}) for l,r in A],dp('01-volume-and-invention'))
def c02():
    b=O['trios']['barca'];p=O['trios']['psg']
    fig=new_fig(13,7);top=header(fig,'ONE HUB EACH, AND PEDRI IS NOT IT','Completed passes per 90 by each club\'s central midfielders',sub='LaLiga and Ligue 1 2026/27 · players with 450+ league minutes')
    for i,(t,R,col) in enumerate((('Barcelona',b,PEDRI),('Paris Saint-Germain',p,VITI))):
        ax=fig.add_axes([.135+i*.49,.12,.33,top-.25]);style_ax(ax,None);ax.spines['bottom'].set_visible(False)
        for k,r in enumerate(R):
            y=5-k;on=r['id'] in(992587,902029)
            ax.barh(y,r['accPass'],height=.6,color=col if on else (GOLD if r['id']==827606 else '#3b4a60'))
            ax.text(r['accPass']+2,y,hu('{:.1f}',r['accPass']),va='center',fontsize=12,fontweight='bold',color=TEXT)
            ax.text(-3,y,r['name'],ha='right',va='center',fontsize=11,fontweight='bold' if on else 'normal',color=TEXT)
        ax.set_xlim(0,130);ax.set_ylim(.4,5.6);ax.set_yticks([]);ax.set_xticks([])
        fig.text(.135+i*.49+.13,top-.02,t,ha='center',va='top',fontsize=13,fontweight='bold',color=PEDRI_TXT if i==0 else VITI_TXT)
    footer(fig);save(fig,'charts/02-one-hub-each.png',{'barca':b,'psg':p},dp('02-one-hub-each'))
def c03():
    ph=json.load(open('raw/pedri-lastmatches-heatmap.json'))['items'];vh=json.load(open('raw/vitinha-ligue1-2627-heatmap-full.json'))['items']
    pp=next(i for i in ph if i['id']==992587)['seasonHeatmap']['points'];vp=next(i for i in vh if i['id']==902029)['seasonHeatmap']['points']
    def z(h): return [('Depth',None),('Own third',h['own_third_pct (x<33.3)']),('Middle third',h['middle_third_pct']),('Final third',h['final_third_pct (x>=66.7)']),('',None),('Width',None),('Left lane',h['left_lane_pct (y>66.7)']),('Central lane',h['central_lane_pct (33.3<=y<=66.7)']),('Right lane',h['right_lane_pct (y<33.3)'])]
    a,b=z(D['players']['Pedri']['heatmap_league_2627_zones']),z(D['players']['Vitinha']['heatmap_league_2627_zones'])
    twin_heatmaps([('Pedri',pp,a),('Vitinha',vp,b)],'charts/03-where-they-play.png','LEFT OF CENTRE, AND EVERYWHERE IN THE MIDDLE','Where their actions were recorded in the league',LG,data={'Pedri':{'zones':a,'points':pp},'Vitinha':{'zones':b,'points':vp}},data_path=dp('03-where-they-play'),note='Share of recorded action points, not a count of touches. Each map is scaled to its own peak')
def pb(n,l1,l2,sub,spec,a=PL,b=VL,note='',size=(12,8.2)):
    r=rows(a,b,spec);paired_bars(r,f'charts/{n}.png',l1,l2,sub,data=r,data_path=dp(n),note=note,size=size)
def c04(): pb('04-build-up','THE LONG PASS IS THE BIG DIFFERENCE','Moving the ball, per 90',LG,[('Touches','touches','{:.1f}'),('Completed passes','accuratePasses','{:.1f}'),('… in own half','accurateOwnHalfPasses','{:.1f}'),('… in opposition half','accurateOppositionHalfPasses','{:.1f}'),('… in final third','accurateFinalThirdPasses','{:.1f}'),('Completed long balls','accurateLongBalls','{:.2f}'),('Pass accuracy %','acc','{:.1f}'),('Possession lost per 100 touches','lost100','{:.1f}')])
def c05(): pb('05-creation','PEDRI MAKES MORE OF EACH PASS','Creating and shooting, per 90 unless stated',LG,[('Key passes','keyPasses','{:.2f}'),('Key passes per 100 passes','keyPer100','{:.2f}'),('Expected assists','expectedAssists','{:.2f}'),('Big chances created','bigChancesCreated','{:.2f}'),('Completed dribbles','successfulDribbles','{:.2f}'),('Shots','totalShots','{:.2f}'),('Expected goals','expectedGoals','{:.2f}')],note='Big chances created: two for Pedri, four for Vitinha')
def c06(): pb('06-without-the-ball','TWO WAYS TO WIN IT BACK','Defending, per 90',LG,[('Ball recoveries','ballRecovery','{:.2f}'),('Tackles','tackles','{:.2f}'),('Interceptions','interceptions','{:.2f}'),('Possession won in attacking third','possessionWonAttThird','{:.2f}'),('Duels contested','duels','{:.2f}'),('Duels won %','duelPct','{:.1f}'),('Times dribbled past','dribbledPast','{:.2f}')])
def c07():
    a=D['percentiles']['Pedri']['central_midfielders']['metrics'];b=D['percentiles']['Vitinha']['central_midfielders']['metrics']
    S=[('Completed\npasses','accuratePasses','{:.1f}'),('Final-third\npasses','accurateFinalThirdPasses','{:.1f}'),('Long\nballs','accurateLongBalls','{:.2f}'),('Key\npasses','keyPasses','{:.2f}'),('Expected\nassists','expectedAssists','{:.2f}'),('Shots','totalShots','{:.2f}'),('Dribbles','successfulDribbles','{:.2f}'),('Recoveries','ballRecovery','{:.2f}'),('Won in att.\nthird','possessionWonAttThird','{:.2f}'),('Tackles','tackles','{:.2f}'),('Inter-\nceptions','interceptions','{:.2f}'),('Duels\nwon','totalDuelsWon','{:.2f}')]
    m=[(l,hu(fm,PL[k]),a[k]['percentile'],hu(fm,VL[k]),b[k]['percentile']) for l,k,fm in S]
    pizza_pair(m,'charts/07-percentiles.png','EACH AGAINST HIS OWN LEAGUE','Percentile rank among central midfielders, per 90','Pedri v 88 others in LaLiga · Vitinha v 70 others in Ligue 1 · 450+ league minutes, 2026/27',data=m,data_path=dp('07-percentiles'),note='Slice length = percentile. Top number: his value per 90; bottom: percentile. The two leagues are separate pools')
def c08():
    w,o=O['rodri_split']['with'],O['rodri_split']['without']
    S=[('Touches','touches','{:.1f}'),('Completed passes','accuratePass','{:.1f}'),('Completed in opposition half','accurateOppositionHalfPasses','{:.1f}'),('Completed long balls','accurateLongBalls','{:.2f}'),('Key passes','keyPass','{:.2f}'),('Ball recoveries','ballRecovery','{:.2f}'),('Possession lost','possessionLostCtrl','{:.2f}'),('Duels won','duelWon','{:.2f}')]
    fig=new_fig(12,8.4);top=header(fig,'THE SAME PASSING VOLUME, RODRI OR NOT','Per 90 in the 18 matches Pedri started',sub='LaLiga and Champions League 2026/27, to 19 December')
    ax=fig.add_axes([.30,.12,.64,top-.20]);style_ax(ax,None);ax.spines['bottom'].set_visible(False)
    for i,(l,k,fm) in enumerate(S):
        y=8-i;m=max(w[k],o[k])
        for v,off,col,tc in((w[k],.19,GOLD,GOLD),(o[k],-.19,PEDRI,PEDRI_TXT)):
            ax.barh(y+off,v/m*100,height=.34,color=col);ax.text(v/m*100+1.5,y+off,hu(fm,v),va='center',fontsize=11,fontweight='bold',color=tc)
        ax.text(-2.5,y,l,ha='right',va='center',fontsize=10.5,color=TEXT)
    ax.set_xlim(0,122);ax.set_ylim(.4,9.5);ax.set_xticks([]);ax.set_yticks([])
    legend(ax,[('Rodri also started: 11 matches, 814 minutes',GOLD),('Rodri did not start: 7 matches, 537 minutes',PEDRI)],loc='upper right')
    fig.text(.5,.06,'Bar length: share of the higher of the two values in each row',ha='center',fontsize=8.8,color=FAINT);footer(fig)
    save(fig,'charts/08-with-and-without-rodri.png',{'with':w,'without':o,'log':[{k:x[k] for k in('date','comp','match','status','rodri_started','rodri_min')} for x in O['pedri_log']]},dp('08-with-and-without-rodri'))
def c09(): pb('09-champions-league','IN EUROPE THE GAP NARROWS','The one competition they share, per 90',UC,[('Touches','touches','{:.1f}'),('Completed passes','accuratePasses','{:.1f}'),('… in opposition half','accurateOppositionHalfPasses','{:.1f}'),('… in final third','accurateFinalThirdPasses','{:.1f}'),('Completed long balls','accurateLongBalls','{:.2f}'),('Key passes','keyPasses','{:.2f}'),('Ball recoveries','ballRecovery','{:.2f}'),('Possession lost per 100 touches','lost100','{:.1f}')],PU,VU)
def c10():
    Q=[]
    for k,t in(('2025-10-01','Barça 1-2 PSG\n1 October 2025'),('2026-10-20','PSG 4-2 Barça\n20 October 2026')):
        m=D['direct_matches'][k]['players'];Q.append((t,m['Pedri']['stats'],m['Vitinha']['stats']))
    S=[('Minutes','minutesPlayed','{:.0f}'),('Touches','touches','{:.0f}'),('Completed passes','accuratePass','{:.0f}'),('Completed long balls','accurateLongBalls','{:.0f}'),('Key passes','keyPass','{:.0f}'),('Ball recoveries','ballRecovery','{:.0f}'),('Possession lost','possessionLostCtrl','{:.0f}'),('Duels won','duelWon','{:.0f}'),('Goals','goals','{:.0f}')]
    fig=new_fig(12.5,8.6);top=header(fig,'TWO NIGHTS, TWO WINS FOR VITINHA','Match totals in their Champions League meetings since 2025',sub='Champions League 2025/26, matchday 2 · Champions League 2026/27, matchday 3')
    ax=fig.add_axes([.04,.06,.92,top-.09]);ax.axis('off');ax.set_xlim(0,100);ax.set_ylim(0,12)
    X=[(42,54),(76,88)];out=[]
    for (a,b),(t,p,v) in zip(X,Q):
        ax.text((a+b)/2,11.75,t,ha='center',va='top',fontsize=12.5,fontweight='bold')
        ax.text(a,10,'Pedri',ha='center',fontsize=11.5,fontweight='bold',color=PEDRI_TXT);ax.text(b,10,'Vitinha',ha='center',fontsize=11.5,fontweight='bold',color=VITI_TXT)
    for i,(l,k,fm) in enumerate(S):
        y=8.9-i*1.02
        if i%2==0: ax.add_patch(Rectangle((0,y-.5),100,1.0,fc=CARD_BG,ec='none',zorder=0))
        ax.text(2,y,l,va='center',fontsize=12,color=TEXT)
        for (a,b),(t,p,v) in zip(X,Q):
            for x,s,tc in((a,p,PEDRI_TXT),(b,v,VITI_TXT)): ax.text(x,y,hu('{:.1f}',s.get(k,0))[:-2],ha='center',va='center',fontsize=14,fontweight='bold',color=tc)
        out.append({'label':l,'oct2025':[Q[0][1].get(k,0),Q[0][2].get(k,0)],'oct2026':[Q[1][1].get(k,0),Q[1][2].get(k,0)]})
    footer(fig);save(fig,'charts/10-two-meetings.png',out,dp('10-two-meetings'))
def c11():
    fig=new_fig(14,7.4);top=header(fig,'VITINHA HAS NOT DROPPED BELOW SEVEN','Match rating in every league and Champions League appearance',sub='2026/27 · Pedri 22 appearances, to 19 December · Vitinha 18, to 12 December')
    ax=fig.add_axes([.06,.13,.91,top-.19]);style_ax(ax,'y');ax.spines['left'].set_visible(True);ax.spines['left'].set_color(BORDER);out={}
    for n,col in(('Pedri',PEDRI),('Vitinha',VITI)):
        p=D['players'][n];r=sorted([(x['date'],x['rating'],'L',x['opponent']) for x in p['match_ratings_league_2627']]+[(x['date'],x['rating'],'U',x['opponent']) for x in p['match_ratings_ucl_2627']]);out[n]=r
        xs=[dt.date.fromisoformat(x[0]) for x in r];ax.plot(xs,[x[1] for x in r],color=col,lw=1.8,alpha=.8,zorder=3)
        for x,q in zip(xs,r): ax.scatter(x,q[1],s=75 if q[2]=='L' else 65,marker='o' if q[2]=='L' else 'D',color=col,edgecolor='white',lw=.9,zorder=5)
    import matplotlib.dates as md
    ax.xaxis.set_major_locator(md.MonthLocator());ax.xaxis.set_major_formatter(md.DateFormatter('%B'));ax.tick_params(axis='x',labelsize=10,colors=DIM)
    ax.set_xlim(dt.date(2026,8,18),dt.date(2026,12,24));ax.set_ylim(6,9.4);ax.set_ylabel('Match rating',color=DIM)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([0],[0],color=PEDRI,lw=3,label='Pedri'),Line2D([0],[0],color=VITI,lw=3,label='Vitinha'),Line2D([0],[0],marker='o',ls='',color='#bbbbbb',label='League'),Line2D([0],[0],marker='D',ls='',color='#bbbbbb',label='Champions League')],loc='upper right',ncol=4,fontsize=9.5,facecolor=CARD_BG,edgecolor=BORDER,labelcolor=TEXT)
    footer(fig);save(fig,'charts/11-match-ratings.png',out,dp('11-match-ratings'))
def c12():
    S=[('Completed passes','accuratePasses','{:.1f}'),('Completed long balls','accurateLongBalls','{:.2f}'),('Key passes','keyPasses','{:.2f}'),('Shots','totalShots','{:.2f}'),('Completed dribbles','successfulDribbles','{:.2f}'),('Ball recoveries','ballRecovery','{:.2f}'),('Interceptions','interceptions','{:.2f}')]
    pan=[]
    for n,o,w,t in(('Pedri','LaLiga 25/26','LaLiga 26/27','Pedri, LaLiga'),('Vitinha','Ligue 1 25/26','Ligue 1 26/27','Vitinha, Ligue 1')):
        s=D['players'][n]['seasons'];a,b=s[o],s[w];pan.append((n,t,'2025/26','2026/27',[(l,a['totals'][k]*90/a['minutes'],b['totals'][k]*90/b['minutes'],fm) for l,k,fm in S]))
    yoy_panels(pan,'charts/12-year-on-year.png','PEDRI RECOVERS MORE, VITINHA SHOOTS MORE','League numbers per 90, last season against this one','Pedri 2,107 and 1,168 minutes · Vitinha 2,121 and 905 minutes',data=pan,data_path=dp('12-year-on-year'),note='Each row is scaled to the higher of the two seasons')
for g in sys.argv[1:] or [f'c{i:02d}' for i in range(1,13)]:
    try: globals()[g]();print(g,'ok')
    except Exception as e: print(g,'FAIL',type(e).__name__,str(e)[:300])
import json as J
for n in('Pedri','Vitinha'):
    s=D['players'][n]['seasons']
    for k in s: 
        if '25/26' in k: t,m=s[k]['totals'],s[k]['minutes'];print(n,k,m,{q:round(t.get(q,0)*90/m,2) for q in('accuratePasses','accurateLongBalls','keyPasses','totalShots','successfulDribbles','ballRecovery','interceptions')})
