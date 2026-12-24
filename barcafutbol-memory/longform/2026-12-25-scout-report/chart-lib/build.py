"""Charts for the 25 Dec 2026 scout report (Youri Baas). Run from the piece folder. Numbers come from data.json, itself built from raw/ by derive_prep.py."""
import json,sys,statistics as st
sys.path.insert(0,'chart-lib')
import sr_charts as s
from sr_charts import *
D=json.load(open('data.json')); BID=1000228
ERE=D['pool_eredivisie']; ALL=ERE+D['pool_ger_fra']+D['pool_other_feeders']
S={x['name']:x for x in D['shortlist']}; B=S['Youri Baas']; G=S['Gerard Martín']; C=S['Pau Cubarsí']
P=lambda n:(f'charts/{n}.png',)
dp=lambda n:f'chart-data/{n}.json'
RL=D['baas_league_role_log']; CAR=D['baas_career']; SP=D['baas_role_split']
GR='#8a97a6'
ERESUB='Youri Baas · Ajax · Eredivisie 2026/27 · 15 appearances, 1,255 minutes'
raw=json.load(open('raw/team-2817-playerStatistics-matches.json'))['items'][0]['playerStatistics']
sq={p.get('player',p)['id']:p.get('player',p) for p in json.load(open('raw/team-2817-squad.json'))['items'][0]['squad']}
def c1():
    ids=[1402913,1094827,876214,186795]; rows=[]
    for i in ids:
        t=next(p for p in raw if p['player']['id']==i)['statistics']
        rows.append((sq[i]['name'],sq[i]['preferredFoot'],t['minutesPlayed'],t['matchesStarted']))
    rows.sort(key=lambda r:-r[2])
    s.SUB='First-team players listed at centre-back with league minutes · LaLiga 2026/27, to 19 December 2026'
    fig=new_fig(11,5.6); top=header(fig,'ONE LEFT FOOT','Barça centre-backs by LaLiga minutes, all positions')
    ax=fig.add_axes([.22,.13,.70,top-.18]); style_ax(ax)
    for k,(n,f,m,ss) in enumerate(rows):
        y=len(rows)-1-k; ax.barh(y,m,height=.58,color=BARCA if f=='Left' else '#3b4a60')
        ax.text(m+15,y,f'{m:,}',va='center',fontsize=12,fontweight='bold',color=TEXT)
        ax.text(-18,y+.02,n,ha='right',va='bottom',fontsize=11.5,fontweight='bold'); ax.text(-18,y-.05,f'{ss} starts',ha='right',va='top',fontsize=9,color=DIM)
    ax.set_yticks([]); ax.set_xlim(0,1420); ax.set_xlabel('League minutes',color=DIM)
    legend(ax,[('Left-footed',BARCA),('Right-footed','#3b4a60')],loc='lower right'); footer(fig)
    save(fig,'charts/01-one-left-foot.png',rows,dp('01-one-left-foot'))
def c2():
    s.SUB='Centre-backs with 600+ league minutes · eight European top flights · 2026/27'
    funnel([(309,'centre-backs with at least 600 league minutes'),(42,'left- or two-footed and under 25'),(6,'on the shortlist'),(1,'pick: Youri Baas, Ajax')],'charts/02-the-screen.png','FROM 309 CENTRE-BACKS TO ONE','Looking for a left foot under 25',data={'pool':len(ALL),'left':len(D['leftFootedU25']),'shortlist':6},data_path=dp('02-the-screen'),note='Netherlands, Germany, France, Portugal, Belgium, Austria, Switzerland, Denmark')
def c3():
    s.SUB='309 centre-backs, 600+ league minutes · eight European top flights · 2026/27'
    X,Y='oppHalfPasses_p90','recoveries_p90'
    names={1000228:'Baas','Tomás Araújo':'Araújo (Benfica)','Jonathan Tah':'Tah (Bayern)','Dayot Upamecano':'Upamecano (Bayern)','Marco Kana':'Kana (Anderlecht)','Clément Lenglet':'Lenglet (Benfica)'}
    hi=[(p[X],p[Y],names.get(p['id'],names.get(p['name'])),BARCA if p['id']==BID else '#cfd6de') for p in ALL if p['id']==BID or p['name'] in names]
    bg=[(p[X],p[Y]) for p in ALL if not(p['id']==BID or p['name'] in names)]
    scatter_pool(bg,[],hi,'charts/03-ball-and-recoveries.png','HE PLAYS IN THE OTHER HALF AND WINS IT BACK','Completed passes in the opposition half and ball recoveries, per 90','Completed passes in the opposition half per 90','Ball recoveries per 90',medians=(st.median(p[X] for p in ALL),st.median(p[Y] for p in ALL)),xlim=(0,52),ylim=(0,8.4),note='Dashed lines: medians of the 309',data=[{k:p[k] for k in('id','name','team','minutes',X,Y)} for p in ALL],data_path=dp('03-ball-and-recoveries'))
def c4():
    s.SUB='43 Eredivisie centre-backs with 600+ minutes · 2026/27 · every minute he has played, whatever the position'
    q=D['baas_percentiles_eredivisie']
    M=[('Passes\nattempted','passes_p90','{:.1f}'),('Pass\naccuracy %','passPct','{:.1f}'),('Opp. half\npasses','oppHalfPasses_p90','{:.1f}'),('Final-third\npasses','finalThirdPasses_p90','{:.1f}'),('Key\npasses','keyPasses_p90','{:.2f}'),('Long balls\ncompleted','longBalls_p90','{:.2f}'),('Recoveries','recoveries_p90','{:.2f}'),('Interceptions','interceptions_p90','{:.2f}'),('Clearances','clearances_p90','{:.2f}'),('Ground\nduels %','groundDuelPct','{:.1f}'),('Aerial\nduels %','aerialPct','{:.1f}'),('Tackles','tackles_p90','{:.2f}')]
    m=[(a,hu(f,B[k]),q[k]) for a,k,f in M]
    pizza(m,'charts/04-percentiles.png','THE PASSER AND THE DEFENDER','Youri Baas against the league\'s other centre-backs',centre='Baas',note='Per 90 minutes unless marked %. Slice length = percentile, number = his value',data=m,data_path=dp('04-percentiles'))
def c5():
    s.SUB='Youri Baas · Ajax · Eredivisie · 2,041, 2,760 and 1,255 minutes'
    r=[next(c for c in CAR if c['season']==y and c['team']=='AFC Ajax' and 'Eredivisie' in c['comp']) for y in('24/25','25/26','26/27')]
    ks=[('Final-third passes per 90','finalThirdPasses_p90','{:.2f}'),('Opposition-half passes per 90','oppHalfPasses_p90','{:.2f}'),('Key passes per 90','keyPasses_p90','{:.2f}')]
    fig=new_fig(12,6.2); top=header(fig,'MORE PASSES FURTHER UP','Completed passes and chances created, last three league seasons')
    for i,(t,k,f) in enumerate(ks):
        ax=fig.add_axes([.05+i*.32,.13,.27,top-.27]); style_ax(ax,None); v=[c[k] for c in r]
        for j,x in enumerate(v): ax.bar(j,x,width=.62,color=BARCA if j==2 else '#3b4a60'); ax.text(j,x+max(v)*.025,hu(f,x),ha='center',va='bottom',fontsize=13,fontweight='bold')
        ax.set_xticks(range(3)); ax.set_xticklabels(['2024/25','2025/26','2026/27'],fontsize=10,color=DIM); ax.set_yticks([]); ax.set_ylim(0,max(v)*1.14); ax.set_title(t,fontsize=11.5,color=TEXT,fontweight='bold',pad=10)
    footer(fig); save(fig,'charts/05-three-seasons.png',[{k:c[k] for k in('season','minutes','finalThirdPasses_p90','oppHalfPasses_p90','keyPasses_p90')} for c in r],dp('05-three-seasons'))
RC={'LCB':BARCA,'LB':GOLD,'MF':'#5aa0e0','sub':'#55606e'}; RN={'LCB':'Left centre-back','LB':'Left-back','MF':'Midfield','sub':'Substitute'}
AB={'PEC Zwolle':'Zwolle','SC Heerenveen':'Heeren-\nveen','SC Telstar':'Telstar','PSV Eindhoven':'PSV','Fortuna Sittard':'Fortuna','Willem II Tilburg':'Willem II','NEC Nijmegen':'NEC','Sparta Rotterdam':'Sparta','AZ Alkmaar':'AZ','FC Twente':'Twente','ADO Den Haag':'ADO','FC Utrecht':'Utrecht','SC Cambuur':'Cambuur'}
def tick(m): return AB.get(m['opponent'],m['opponent'])+'\n'+('H' if m['venue']=='home' else 'A')
def c6():
    s.SUB=ERESUB; fig=new_fig(13,6.4); top=header(fig,'WHERE HE PLAYED, AND HOW IT WENT','Match rating in each league appearance, by position')
    ax=fig.add_axes([.05,.17,.93,top-.24]); style_ax(ax,'y')
    for i,m in enumerate(RL):
        v=m['stats']['rating']; ax.bar(i,v-5,bottom=5,width=.68,color=RC[m['role']]); ax.text(i,v+.05,f'{v:.1f}',ha='center',va='bottom',fontsize=11,fontweight='bold')
    ax.set_xticks(range(15)); ax.set_xticklabels([tick(m) for m in RL],fontsize=9,color=DIM); ax.set_ylim(5,9.6); ax.set_xlim(-.6,14.6); ax.set_ylabel('Match rating',color=DIM)
    legend(ax,[(RN[k],RC[k]) for k in RC],loc='upper left',ncol=4,fontsize=9); fig.text(.5,.035,'The axis starts at 5.0',ha='center',fontsize=9,color=DIM); footer(fig)
    save(fig,'charts/06-positions.png',[{'date':m['date'],'opponent':m['opponent'],'venue':m['venue'],'score':m['score'],'role':m['role'],'minutes':m['stats']['minutesPlayed'],'rating':m['stats']['rating'],'eventId':m['eventId']} for m in RL],dp('06-positions'))
def c7():
    L=[m for m in RL if m['role']=='LCB']; L.sort(key=lambda m:-m['stats']['accurateOppositionHalfPasses'])
    s.SUB='Youri Baas · Ajax · Eredivisie 2026/27 · his 11 starts at left centre-back, 90 minutes each'
    fig=new_fig(12,7.2); top=header(fig,'HIS PASSING DEPENDS ON THE OPPONENT','Completed passes in the opposition half, match by match')
    ax=fig.add_axes([.22,.09,.72,top-.13]); style_ax(ax)
    for i,m in enumerate(L):
        v=m['stats']['accurateOppositionHalfPasses']; y=10-i; ax.barh(y,v,height=.66,color=BARCA if v>=70 else '#3b4a60'); ax.text(v+1,y,str(v),va='center',fontsize=11.5,fontweight='bold')
        h,a=m['score'].split('-'); mine,th=(h,a) if m['venue']=='home' else (a,h); r='W' if int(mine)>int(th) else('D' if mine==th else 'L')
        ax.text(-1.2,y,f"{m['opponent']} ({'H' if m['venue']=='home' else 'A'})  {r} {mine}-{th}",ha='right',va='center',fontsize=10.5)
    ax.set_yticks([]); ax.set_xlim(0,86); footer(fig)
    save(fig,'charts/07-by-opponent.png',[{'opponent':m['opponent'],'date':m['date'],'eventId':m['eventId'],'value':m['stats']['accurateOppositionHalfPasses']} for m in L],dp('07-by-opponent'))
def c8():
    pts=lambda i:json.load(open(f'raw/player-{i}-seasonHeatmap.json'))['items'][0]['seasonHeatmap']['points']
    a,b=pts(1000228),pts(1094827); s.SUB='Season heatmap points in the league · Eredivisie and LaLiga 2026/27'
    heatmap_pair([('Youri Baas · Ajax · 1,255 min',a,BARCA),('Gerard Martín · Barça · 1,175 min',b,'#4a7fb5')],'charts/08-heatmaps.png','TWO LEFT-SIDED DEFENDERS','Baas and Gerard Martín, season heatmaps',note='Each map is scaled to its own busiest zone',data={'baas':a,'martin':b},data_path=dp('08-heatmaps'))
def c9():
    s.SUB='Per 90 or % · Eredivisie (Baas) and LaLiga (Martín, Cubarsí) 2026/27 · 1,255, 1,175 and 1,232 minutes'
    K=[('Pass accuracy %','passPct','{:.1f}'),('Opposition-half passes','oppHalfPasses_p90','{:.1f}'),('Final-third passes','finalThirdPasses_p90','{:.1f}'),('Key passes','keyPasses_p90','{:.2f}'),('Completed long balls','longBalls_p90','{:.2f}'),('Ball recoveries','recoveries_p90','{:.2f}'),('Interceptions','interceptions_p90','{:.2f}'),('Clearances','clearances_p90','{:.2f}'),('Ground duels won %','groundDuelPct','{:.1f}'),('Aerial duels won %','aerialPct','{:.1f}')]
    r=[(l,[x[k] for x in(B,G,C)],f) for l,k,f in K]
    triple_bars(r,['Youri Baas','Gerard Martín','Pau Cubarsí'],[BARCA,'#4a7fb5','#E8B000'],'charts/09-vs-barca.png','NEXT TO THE TWO WHO PLAY','Baas, Gerard Martín and Pau Cubarsí in their own leagues',note='Each row is scaled to its highest value. The two leagues are not equal in strength',data=r,data_path=dp('09-vs-barca'))
def c10():
    s.SUB='Youri Baas · Ajax · average match rating by competition and season'
    T=[('2024/25','24/25','UEFA Europa League','Europa League'),('2025/26','25/26','UEFA Champions League','Champions League'),('2026/27','26/27','UEFA Conference League','Conference League')]
    fig=new_fig(12,6.4); top=header(fig,'LOWER MARKS IN EUROPE','League rating against European rating, three seasons'); ax=fig.add_axes([.06,.17,.9,top-.25]); style_ax(ax,'y'); out=[]
    for i,(l,y,cn,sh) in enumerate(T):
        a=next(c for c in CAR if c['season']==y and c['team']=='AFC Ajax' and 'Eredivisie' in c['comp']); b=next(c for c in CAR if c['season']==y and c['comp']==cn); out.append([a,b])
        for dx,c,col,nm in((-.2,a,'#3b4a60','Eredivisie'),(.2,b,BARCA,sh)):
            ax.bar(i+dx,c['rating']-6,bottom=6,width=.36,color=col); ax.text(i+dx,c['rating']+.02,hu('{:.2f}',c['rating']),ha='center',va='bottom',fontsize=13,fontweight='bold'); ax.text(i+dx,5.98,f"{nm}\n{c['minutes']:,} min",ha='center',va='top',fontsize=9,color=DIM)
        ax.text(i,7.62,l,ha='center',fontsize=12.5,fontweight='bold')
    ax.set_xticks([]); ax.set_ylim(6,7.75); ax.set_xlim(-.5,2.5); fig.text(.5,.055,'The axis starts at 6.0',ha='center',fontsize=9,color=DIM); footer(fig)
    save(fig,'charts/10-europe.png',[[{k:c[k] for k in('season','comp','minutes','rating')} for c in o] for o in out],dp('10-europe'))
def c11():
    s.SUB='43 Eredivisie centre-backs with 600+ minutes · 2026/27'; q=D['baas_percentiles_eredivisie']
    r=[('Completed long balls',f"{hu('{:.2f}',B['longBalls_p90'])} per 90",q['longBalls_p90']),('Clearances',f"{hu('{:.2f}',B['clearances_p90'])} per 90",q['clearances_p90']),('Interceptions',f"{hu('{:.2f}',B['interceptions_p90'])} per 90",q['interceptions_p90']),('Times dribbled past',f"{hu('{:.2f}',B['dribbledPast_p90'])} per 90",q['dribbledPast_p90']),('Aerial duels won',f"{B['aerialPct']:.1f}%",q['aerialPct']),('Ground duels won',f"{B['groundDuelPct']:.1f}%",q['groundDuelPct']),('Fouls',f"{hu('{:.2f}',B['fouls_p90'])} per 90",q['fouls_p90'])]
    pct_bars(r,'charts/11-defending.png','THE OTHER HALF OF THE JOB','Youri Baas, the defensive side of the sheet',data=r,data_path=dp('11-defending'),note='For fouls and times dribbled past, fewer is better')
def c12():
    o=['Youri Baas','Ruud Nijstad','Ahmetcan Kaplan','Valentin Zabransky','Isaak Touré','Castello Lukeba']; age={n:(2026-int(S[n]['dateOfBirth'][:4])) for n in o}
    for n in o:
        if S[n]['dateOfBirth'][5:]>'12-25': age[n]-=1
    lg={'Youri Baas':'Ajax','Isaak Touré':'Lorient','Valentin Zabransky':'RB Salzburg','Ruud Nijstad':'FC Twente','Ahmetcan Kaplan':'NEC','Castello Lukeba':'RB Leipzig'}
    K=[('minutes','{:,.0f}'),('oppHalfPasses_p90','{:.1f}'),('keyPasses_p90','{:.2f}'),('recoveries_p90','{:.2f}'),('groundDuelPct','{:.1f}'),('aerialPct','{:.1f}')]
    vals=[[None]+[S[n][k] for k,_ in K]+[None] for n in o]
    disp=[[str(age[n])]+[(f'{S[n][k]:,.0f}' if k=='minutes' else hu(f,S[n][k])) for k,f in K]+[f"€{S[n]['marketValueEUR']/1e6:.1f}m"] for n in o]
    s.SUB='Per 90 or % · each player\'s own league, 2026/27'
    matrix([f'{n}\n{lg[n]}' for n in o],['Age','League\nminutes','Opp. half\npasses','Key\npasses','Recoveries','Ground\nduels %','Aerial\nduels %','Estimated\nvalue'],vals,disp,'charts/12-shortlist.png','THE SIX ON THE SHORTLIST','Left- and two-footed centre-backs side by side',data=disp,data_path=dp('12-shortlist'),note='Brighter red = higher in that column. Zabransky is listed as two-footed')
NM={'Billy van Duijl':'Van Duijl','Finn van Breemen':'Van Breemen'}
def c13():
    mv={}
    for f in('feeder-cb-profiles-89.json','ger-fra-cb-profiles-93.json','pool-cb-profiles-142.json'):
        for x in json.load(open('raw/'+f))['items']: mv[x['id']]=x['marketValue']
    s.SUB='42 left- or two-footed centre-backs under 25 · eight European top flights · 2026/27'
    pts=[(mv[x['id']]/1e6,S.get(x['name'],x)['oppHalfPasses_p90'],NM.get(x['name'],x['name'].split()[-1]),BARCA if x['id']==BID else '#cfd6de',x) for x in D['leftFootedU25'] if mv.get(x['id'])]
    print('mv',[(p[2],p[0]) for p in pts],[x['name'] for x in D['leftFootedU25'] if not mv.get(x['id'])])
    LB={'Baas','Nijstad','Kaplan','Zabransky','Touré','Lukeba','Jeltsch','Coulibaly','Otávio','Willemsen'}
    lab=lambda p:p[2] in LB and p[4]['name']!='Habib Anas Coulibaly'
    scatter_pool([(p[0],p[1]) for p in pts if not lab(p)],[],[p[:4] for p in pts if lab(p)],'charts/13-value.png','PRICE AND PASSING','Estimated market value and completed opposition-half passes per 90','Estimated market value, € million (log scale)','Completed passes in the opposition half per 90',xlog=True,xlim=(.15,110),ylim=(3,44),data=[{'name':p[4]['name'],'team':p[4]['team'],'mv_m':p[0],'y':p[1],'minutes':S.get(p[4]['name'],p[4])['minutes']} for p in pts],data_path=dp('13-value'))
if __name__=='__main__':
    for n in(sys.argv[1:] or range(1,14)):
        globals()[f'c{n}'](); print('ok',n)
