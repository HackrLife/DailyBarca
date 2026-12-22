"""derived.json: every computed number, from raw files. Run from the piece folder."""
import sys; sys.path.insert(0,'build')
import json,glob,datetime as dt
import log2026
L=json.load(open('year-2026.json'))
M='../../matches/2026-27/'
inc={}
for f in sorted(glob.glob('raw/incidents/*.json')):
    for i in json.load(open(f))['items']: inc[i['id']]=i['incidents']
def grab(eid,f):
    t=json.load(open(M+f)); it=t.get('items') if isinstance(t,dict) else t
    inc[eid]=next(i['incidents'] for i in it if i.get('incidents'))
grab(16462494,'2026-12-05_barcelona-vs-celta-vigo_16462494/raw/incidents.json')
grab(16938782,'2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json')
grab(16462535,'2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json')
grab(16462559,'2026-12-19_barcelona-vs-real-sociedad_16462559/raw/statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json')
R=831005; D={}
B=[r for r in L if r['team']=='FC Barcelona']; Z=[r for r in L if r['team']=='Brazil']
r0=next(r for r in B if r['eventId']==17625402); r0['inSquad']=True; r0['started']=False  # unused sub, lineups in the match folder
def res(r):
    a,b=map(int,r['score'].split('-')); 
    if r['away']=='FC Barcelona': a,b=b,a
    return a,b
def rec(rs):
    s=[res(r) for r in rs]; n=len(s); w=sum(a>b for a,b in s); d=sum(a==b for a,b in s)
    return dict(n=n,w=w,d=d,l=n-w-d,gf=sum(a for a,b in s),ga=sum(b for a,b in s),gf_pg=round(sum(a for a,b in s)/n,2),ga_pg=round(sum(b for a,b in s)/n,2),winpct=round(100*w/n,1))
S1=[r for r in B if r['date']<'2026-07-01']; S2=[r for r in B if r['date']>'2026-07-01']
tot=lambda rs:dict(n=len(rs),apps=sum(r['minutes']>0 for r in rs),starts=sum(bool(r['started']) and r['minutes']>0 for r in rs),minutes=sum(r['minutes'] for r in rs),goals=sum(r['goals'] for r in rs),assists=sum(r['assists'] for r in rs),avail_pct=round(100*sum(r['minutes'] for r in rs)/(90*len(rs)),1),
  g90=round(90*sum(r['goals'] for r in rs)/max(1,sum(r['minutes'] for r in rs)),2),mins_per_goal=round(sum(r['minutes'] for r in rs)/max(1,sum(r['goals'] for r in rs)),1))
D['year']={'barca':tot(B),'barca_jan_may':tot(S1),'barca_aug_dec':tot(S2),'brazil':tot(Z),'all_minutes':sum(r['minutes'] for r in L)}
D['record']={'played':rec([r for r in B if r['minutes']]),'not_played':rec([r for r in B if not r['minutes']]),'jan_may_played':rec([r for r in S1 if r['minutes']]),'jan_may_not':rec([r for r in S1 if not r['minutes']]),'aug_dec_played':rec([r for r in S2 if r['minutes']]),'aug_dec_not':rec([r for r in S2 if not r['minutes']])}
D['absences']=[dict(date=r['date'],opp=r['home'] if r['away']=='FC Barcelona' else r['away'],comp=r['comp'],score=r['score'],inSquad=r['inSquad'],reason=r.get('missing')) for r in B if not r['minutes']]
# starts, 26/27
W=[]
on=[0,0,0]; off=[0,0,0]; goaltimes=[]
for r in S2:
    a,b=res(r); hb=r['home']=='FC Barcelona'
    if r['comp']=='Copa del Rey': continue
    if not r['minutes']: off[0]+=90; off[1]+=a; off[2]+=b; continue
    v=inc[r['eventId']]; G=[(x['time'],x.get('addedTime') or 0,x['homeScore'],x['awayScore'],x['isHome'],(x.get('player')or{}).get('id'),x.get('incidentClass')) for x in v if x['incidentType']=='goal']; G.sort()
    assert len(G)==a+b,(r,len(G))
    i,o=0 if r['started'] else None,90
    for x in v:
        if x['incidentType']=='substitution':
            if (x.get('playerOut')or{}).get('id')==R: o=x['time']
            if (x.get('playerIn')or{}).get('id')==R: i=x['time']
    assert abs((o-i)-r['minutes'])<=0,(r['date'],i,o,r['minutes'])
    ona=onb=0
    for t,ad,h,aw,ih,pid,cl in G:
        inn=(t>i or i==0) and (t<=o or o==90); f=(ih==hb)
        if t in(i,o) and o!=90: print('TIE',r['date'],t)
        if inn: ona+=f; onb+=not f
        if pid==R: goaltimes.append((r['date'],t,ad,cl))
    on[0]+=r['minutes']; on[1]+=ona; on[2]+=onb; off[0]+=90-r['minutes']; off[1]+=a-ona; off[2]+=b-onb
    opp=r['away'] if hb else r['home']
    at=[g for g in G if g[0]<=o]; hs,as_=(at[-1][2:4] if at else (0,0)); 
    if not hb: hs,as_=as_,hs
    W.append(dict(date=r['date'],eventId=r['eventId'],opp=opp,comp=r['comp'],home=hb,started=r['started'],on=i,off=o,minutes=r['minutes'],goals=r['goals'],rating=r['rating'],lead_at_off=hs-as_ if (r['started'] and o<90) else None,score_at_off=f'{hs}-{as_}' if (r['started'] and o<90) else None,final=f'{a}-{b}'))
p=lambda x:dict(minutes=x[0],gf=x[1],ga=x[2],gf90=round(90*x[1]/x[0],2),ga90=round(90*x[2]/x[0],2))
D['on_off_2627']={'on':p(on),'off':p(off)}
D['appearances_2627']=W
st=[w for w in W if w['started']]; so=[w for w in st if w['off']<90]
D['starts_2627']=dict(starts=len(st),full90=len(st)-len(so),withdrawn=len(so),withdrawn_leading2=sum(w['lead_at_off']>=2 for w in so),withdrawn_leading1=sum(w['lead_at_off']==1 for w in so),withdrawn_level=[w['opp'] for w in so if w['lead_at_off']==0],mean_off=round(sum(w['off'] for w in so)/len(so),1),mean_minutes_start=round(sum(w['minutes'] for w in st)/len(st),1))
D['goal_times']=goaltimes
bk={}
for _,t,ad,cl in goaltimes:
    k=min((t-1)//15,5); bk[k]=bk.get(k,0)+1
D['goal_bins']={f'{k*15+1}-{k*15+15}':bk.get(k,0) for k in range(6)}
D['goals_first60']=sum(t<=60 for _,t,_,_ in goaltimes)
# season-by-season
c=json.load(open('raw/careerStatistics.json')); c=(c[0] if isinstance(c,list) else c)['careerStatistics']
sea={}
for e in c:
    if e['team']['id']!=2817: continue
    y=e['year']; y={'2023':'22/23','2024':'23/24','2025':'24/25','2026':'25/26'}.get(y,y); s=e['statistics']
    q=sea.setdefault(y,dict(apps=0,minutes=0,goals=0,assists=0,ll_minutes=0,ll_goals=0,comp={}))
    q['apps']+=s['appearances'];q['minutes']+=s['minutesPlayed'];q['goals']+=s['goals'];q['assists']+=s.get('assists') or 0; q['comp'][e['uniqueTournament']['name']]=s['goals']
    if e['uniqueTournament']['id']==8: q['ll_minutes']=s['minutesPlayed'];q['ll_goals']=s['goals'];q['ll_g90']=round(90*s['goals']/s['minutesPlayed'],2)
for y,q in sea.items():
    n=18 if y=='26/27' else 38; q['ll_avail_pct']=round(100*q['ll_minutes']/(90*n),1); q['g90']=round(90*q['goals']/q['minutes'],2)
D['seasons']=dict(sorted(sea.items())); D['barca_total']=dict(goals=sum(q['goals'] for q in sea.values()),assists=sum(q['assists'] for q in sea.values()),apps=sum(q['apps'] for q in sea.values()),flick_goals=sum(sea[y]['goals'] for y in('24/25','25/26','26/27')))
# Barça shirt v Brazil shirt
def s90(rows):
    a={}
    for r in rows:
        if not r['minutes']: continue
        for f in glob.glob(f"raw/lineups-2026/*-{r['eventId']}.json"): 
            t=json.load(open(f))['items'][0]['lineups']; break
        else:
            m=next(m for m in json.load(open('match-log.json'))['matches'] if m['eventId']==r['eventId']); t=json.load(open(m['rawFile'])); t=t['items'][0] if 'items' in t else (t[0] if isinstance(t,list) else t); t=t.get('lineups',t)
        s=next(p for sd in('home','away') for p in t[sd]['players'] if p['player']['id']==R)['statistics']
        for k in('minutesPlayed','goals','goalAssist','onTargetScoringAttempt','totalShots','keyPass','touches','totalPass','accuratePass','wonContest','bigChanceCreated','duelWon','duelLost','possessionLostCtrl','ballRecovery'): a[k]=a.get(k,0)+(s.get(k) or 0)
    a['per90']={k:round(90*v/a['minutesPlayed'],2) for k,v in a.items() if k!='minutesPlayed'}; 
    rs=[r['rating'] for r in rows if r['rating']]; a['mean_rating']=round(sum(rs)/len(rs),2); a['n']=len(rs); return a
D['shirts']={'barca_2026':s90(B),'brazil_2026':s90(Z)}
# squad running + shares, LaLiga
P=json.load(open('raw/barca-squad-laliga-2627.json'))['items'][0]['playerStatistics']
sq=[]
for x in P:
    s=x['statistics']
    sq.append(dict(name=x['player']['name'],pos=x['player']['position'],min=s['minutesPlayed'],km90=s.get('kilometersCoveredPer90'),spr90=s.get('numberOfSprintsPer90'),sprintm90=s.get('metersCoveredSprintingPer90'),top=s.get('topSpeed'),goals=s['goals'],xG=s.get('expectedGoals'),shots=s['totalShots'],kp=s['keyPasses'],xA=s.get('expectedAssists'),bcc=s['bigChancesCreated'],sot=s['shotsOnTarget'],assists=s['assists']))
sq.sort(key=lambda q:-q['min']); D['squad']=sq
T=next(r for r in json.load(open('raw/laliga-standings.json'))['items'][0]['standings'][0]['rows'] if r['team']['id']==2817)
sh={}
me=next(q for q in sq if q['name']=='Raphinha')
for k in('goals','xG','shots','sot','kp','xA','bcc','assists'):
    t=sum((q[k] or 0) for q in sq); sh[k]=dict(player=me[k],squad=round(t,2),pct=round(100*me[k]/t,1))
D['shares']=sh; D['table']={k:T[k] for k in('matches','points','scoresFor','scoresAgainst','expectedGoals')}
D['goal_share_team']=round(100*24/T['scoresFor'],1)
# rest days before each 26/27 Barça appearance (any Barça/Brazil appearance counts)
ap=[r for r in L if r['minutes']]; rest=[]
for a,b in zip(ap,ap[1:]):
    if b['team']=='FC Barcelona' and b['date']>'2026-08-23': rest.append(dict(date=b['date'],opp=b['away'] if b['home']=='FC Barcelona' else b['home'],days=(dt.date.fromisoformat(b['date'])-dt.date.fromisoformat(a['date'])).days,minutes=b['minutes'],rating=b['rating'],goals=b['goals'],started=b['started']))
D['rest']=rest
st_=[x for x in rest if x['started']]
g=lambda f:[x for x in st_ if f(x['days'])]
D['rest_groups']={k:dict(n=len(v),minutes=sum(x['minutes'] for x in v),goals=sum(x['goals'] for x in v),g90=round(90*sum(x['goals'] for x in v)/sum(x['minutes'] for x in v),2),rating=round(sum(x['rating'] for x in v)/len(v),2)) for k,v in (('3-4',g(lambda d:d<=4)),('5+',g(lambda d:d>=5)))}
nx=json.load(open('raw/barca-fixtures.json'))['items'][0]['nextMatches']
D['next']=[dict(date=n['startTime'][:10],home=n['homeTeam'],away=n['awayTeam'],comp=n['uniqueTournament'],eventId=n['id']) for n in nx if n['startTime']<'2027-02-15']
json.dump(D,open('derived.json','w'),ensure_ascii=False,indent=1); json.dump(L,open('year-2026.json','w'),ensure_ascii=False,indent=1)
