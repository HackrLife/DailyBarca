"""Checker A: recompute every chart-data figure and the article's stats from raw/. Run from match folder."""
import json,glob,re,datetime as D
R='raw/';C='preview/chart-data/'
POOL='/home/user/DailyBarca/barcafutbol-memory/longform/2026-12-30-pedri-vs-vitinha/raw/teamstats/laliga-*.json'
L=lambda f:json.load(open(f))['items']
cd=lambda n:json.load(open(glob.glob(C+n+'*')[0]))
n=0;bad=[]
def eq(lbl,got,exp,tol=1e-6):
    global n;n+=1
    ok=abs(got-exp)<=tol if isinstance(got,(int,float)) and isinstance(exp,(int,float)) else got==exp
    if not ok: bad.append((lbl,'claimed',got,'raw',exp))
def say(*a): print(*a)
# ---- 01
tab=[t for t in L(R+'teams-standings-lastMatches.json') if t['id']==2817 or t.get('standings')][0]['standings']['tables']
tot=[t for t in tab if t['type']=='total'][0]
rows=tot['rows']; say('row keys',list(rows[0]))
c=cd('01')
ids={}
for r,x in zip(rows,c['rows']):
    ids[r['team']['id']]=r['team']['name']; say(r['position'],r['team']['name'],'|',x['team'],r['points'],r['scoresFor'],r['scoresAgainst'],r.get('expectedGoals'),{k:v for k,v in r.items() if 'xpect' in k or k=='promotion'} if x['pos'] in(1,18) else '')
    for a,b in dict(pos='position',p='matches',w='wins',d='draws',l='losses',gf='scoresFor',ga='scoresAgainst',pts='points').items(): eq(f"01 {x['team']} {a}",x[a],r[b])
    eq('01 xg '+x['team'],x['xg'],r['expectedGoals']);eq('01 xga '+x['team'],x['xga'],r['expectedGoalsAgainst'])
    eq('01 gd '+x['team'],int(x['gd']),r['scoresFor']-r['scoresAgainst'])
P={r['position']:r for r in rows}
xg={}
for t in L(R+'teams-standings-lastMatches.json'):pass
eq('gap',c['derived']['gap'],P[1]['points']-P[10]['points']);eq('lead',8,P[1]['points']-P[2]['points']);eq('e18',8,P[10]['points']-P[18]['points'])
eq('fewer GA than Esp',sorted(r['team']['name'] for r in rows if r['scoresAgainst']<17),['Real Madrid'])
eq('top10 min GF',min(rows[:10],key=lambda r:r['scoresFor'])['team']['name'],'Espanyol')
eq('top10 others >19',True,all(r['scoresFor']>19 for r in rows[:9]))
# pool xG
pool={}
for f in glob.glob(POOL):
    for t in L(f): pool[t['id']]=t
say('pool teams',len(pool),[k for k in list(pool.values())[0]])
# ---- 02/03
M={}
for f in glob.glob(R+'match*details-stat*'):
    for m in L(f): M[m['id']]=m
def st(m,k,side):
    al=[s for s in m['statistics'] if s['period']=='ALL'][0]
    v=[i for g in al['groups'] for i in g['statisticsItems'] if i['key']==k]
    return v[0][side+'Value'] if v else 0
def view(m):
    h=m['homeTeam']=='Espanyol';s,o=('home','away') if h else ('away','home')
    return dict(id=m['id'],date=m['date'],H=h,opp=m['awayTeam'] if h else m['homeTeam'],gf=m[s+'Score'],ga=m[o+'Score'],xg=st(m,'expectedGoals',s),xga=st(m,'expectedGoals',o),sh=st(m,'totalShotsOnGoal',s),sha=st(m,'totalShotsOnGoal',o),pos=st(m,'ballPossession',s),mgr=m[s+'Manager'])
lg=sorted([view(m) for m in M.values() if m.get('season')=='LaLiga 26/27' and 'Espanyol' in(m['homeTeam'],m['awayTeam'])],key=lambda v:v['date'])
eq('n league',17,len(lg))
for v in lg: say(v)
G=lg[:10];S=lg[11:]
eq('Gonz all',True,all(v['mgr']=='Manolo Gonzalez' for v in G)); eq('caretaker','Sergio García',lg[10]['mgr'])
c=cd('02')
for key,g in(('gonzalez',G),('sarabia',S)):
    q=c[key];N=len(g);eq('02n',q['n'],N);eq('02ids',sorted(q['ids']),sorted(v['id'] for v in g))
    pts=sum(3*(v['gf']>v['ga'])+(v['gf']==v['ga']) for v in g);eq('02pts',q['points'],pts);eq('02ppg',q['ppg'],pts/N)
    for k in('gf','ga','xg','xga','sh','sha','pos'): eq(f'02 {key} {k}',q[k],sum(v[k] for v in g)/N)
    eq('02wdl',q['WDL'],[sum(v['gf']>v['ga'] for v in g),sum(v['gf']==v['ga'] for v in g),sum(v['gf']<v['ga'] for v in g)])
say('ga fall',1-.5/1.4,'xga fall',1-1.13/1.417)
c=cd('03');s7=lg[10:]
eq('unbeaten 7 exactly',[True,False],[all(v['gf']>=v['ga'] for v in s7),lg[9]['gf']>=lg[9]['ga']])
for q,v in zip(c['games'],s7):
    d=D.date.fromisoformat(v['date'])
    for a,b in dict(eventId='id',esp_xg='xg',opp_xg='xga',gf='gf',ga='ga').items(): eq('03 '+a,q[a],v[b])
    say(q['label'].replace('\n',' | '),v['opp'],v['H'],d)
    eq('03 lab',q['label'].split('\n')[1:],[f"{d.day} {d:%b}",f"{v['gf']}-{v['ga']}"]); eq('03 venue',q['label'].startswith('v '),v['H'])
for a,b in dict(xg='xg',xga='xga',gf='gf',ga='ga').items(): eq('03tot '+a,c['totals'][a],round(sum(v[b] for v in s7),2))
eq('03 clean',c['totals']['clean'],sum(v['ga']==0 for v in s7))
eq('home W',['Levante UD'],[v['opp'] for v in lg if v['H'] and v['gf']>v['ga']])
say('home D',[v['opp'] for v in lg if v['H'] and v['gf']==v['ga']],'L',[v['opp'] for v in lg if v['H'] and v['gf']<v['ga']])
# ---- 04
for q in cd('04')['panels']:
    m=L(R+f"match-{q['eventId']}-lineups-averagePositions.json")[0]
    side='home' if q['eventId']==16462529 else 'away'
    eq('04form',q['formation'],m['lineups'][side]['formation'])
    st_={p['shirtNumber']:p['player']['name'] for p in m['lineups'][side]['players'] if not p['substitute']}
    ap={p['player']['name']:p for p in m['averagePositions'][side]}
    eq('04 set',sorted(p['shirt'] for p in q['players']),sorted(st_))
    for p in q['players']:
        nm=st_.get(p['shirt'],'?');a=ap[nm];eq('04x '+nm,p['x'],a['averageX']);eq('04y '+nm,p['y'],a['averageY'])
        if p['label'].split()[-1].replace('Milla','Milla') not in nm: say('04 label?',p['label'],nm)
# ---- 05
c=cd('05')
for k,i in(('espanyol',2814),('barca',2817)):
    g=[x for x in L(R+f'team-{i}-seasonStatistics-squad.json')[0]['seasonStatistics']['goalDistributions'] if x['type']=='overall'][0]
    for q,p in zip(c[k],g['periods']):
        eq('05lab',q['minutes'],f"{p['periodStart']}-{p['periodEnd']}");eq('05s',q['scored'],p.get('scoredGoals',0));eq('05c',q['conceded'],p.get('concededGoals',0))
    eq('05 sum',(g['scoredGoals'],g['concededGoals']),(sum(q['scored'] for q in c[k]),sum(q['conceded'] for q in c[k])))
# ---- players
PS={};POS={}
for i in(2814,2817):
    POS.update({x['player']['id']:x['player'].get('positionsDetailed') for x in L(R+f'team-{i}-seasonStatistics-squad.json')[0]['squad']})
    for p in L(R+f'team-{i}-playerStatistics.json')[0]['playerStatistics']: PS[p['player']['name']]=p['statistics']|{'_t':i}
p90=lambda s,k:s[k]*90/s['minutesPlayed']
for num in('07','09','10'):
    for q in cd(num)['rows']:
        s=PS[q['player']];eq(num+'min '+q['player'],q['minutes'],s['minutesPlayed'])
        for k,v in q['raw'].items(): eq(f"{num} {q['player']} raw {k}",v,s[k])
        for k,v in q['values'].items(): eq(f"{num} {q['player']} {k}",v,s[k] if k=='assists' else p90(s,k))
c=cd('08');mp={'Save %':'savesPercentage','Saves':'saves','Goals conceded':'goalsConceded','xG on target faced':'expectedGoalsOnTargetConceded','Goals prevented':'goalsPrevented','Runs out':'runsOut'}
F,J=PS['Ángel Fortuño'],PS['Joan García']
for lab,a,b,_ in c['rows']:
    for v,s in((a,F),(b,J)):
        k=mp[lab]; eq('08 '+lab,v,s[k] if k=='savesPercentage' else p90(s,k),1e-4)
for nm,r in c['raw'].items():
    for k,v in r.items(): eq('08raw '+nm+k,v,PS[nm][k],1e-3)
say('Fortuño',{k:F.get(k) for k in('appearances','matchesStarted','minutesPlayed','goalsConceded','saves','cleanSheet')},'JG',J['appearances'])
lab={'Dribbles':'successfulDribbles','Shots':'totalShots','Key passes':'keyPasses','Fouls won':'wasFouled','Ground duels won':'groundDuelsWon','Tackles':'tackles','Interceptions':'interceptions','Dribbled past':'dribbledPast','Fouls made':'fouls','Goals':'goals','xG':'expectedGoals','Offsides':'offsides','Aerials won':'aerialDuelsWon','Clearances':'clearances'}
for num in('12','13'):
    c=cd(num)
    for z in'ab':
        s=PS[c[z]['player']]
        for l,v,_ in c[z]['rows']: eq(f'{num} {c[z]["player"]} {l}',v,p90(s,lab[l]))
        for k,v in c[z]['raw'].items(): eq(num+k,v,s[k])
        say(c[z]['player'],c[z]['text'],'GD%',s['groundDuelsWonPercentage'],'A%',s['aerialDuelsWonPercentage'],s['aerialDuelsWon'],'tot',(s['aerialDuelsWon']/s['aerialDuelsWonPercentage']*100 if s['aerialDuelsWonPercentage'] else 0), 'min',s['minutesPlayed'])
# ---- 06
def stk(minm=600):
    out=[]
    for t in pool.values():
        for p in t['playerStatistics']:
            s=p['statistics'];yield t['id'],p['player'],s
sq={}
for t in pool.values():
    for x in t.get('squad') or []: sq[x['player']['id']]=x['player'].get('positionsDetailed') or []
say('sample player keys',list(next(stk())[1]), 'squad n',len(sq))
g=[(p['name'],s) for i,p,s in stk() if s['minutesPlayed']>=600 and ((p.get('positionsDetailed') or sq.get(p['id']) or ['?'])[0]=='ST')]
c=cd('06');say(c['set'],'n=',len(g));eq('06 n',32,len(g))
r=PS['Roberto Fernández'];rp=dict(g).get('Roberto Fernández');eq('06 pool same min',rp and rp['minutesPlayed'],r['minutesPlayed'])
for q in c['rows']:
    k=q['metric'];eq('06tot '+k,q['total'],r[k]);eq('06p90 '+k,q['p90'],p90(r,k))
    v=p90(r,k);b=sum(p90(s,k)<v-1e-12 for _,s in g);a=sum(p90(s,k)>v+1e-12 for _,s in g)
    say(k,'below',b,'above',a,'of',len(g),100*b/len(g),'claimed',q['percentile']); eq('06pct '+k,q['percentile'],100*b/len(g),.51)
# ---- 11
b=[x for x in L(R+'build-day-match-form-managers-lineups.json') if x.get('headToHeadMatches')][0]['headToHeadMatches']
h=sorted([x for x in b if x['uniqueTournament']=='LaLiga' and x['statusType']=='finished'],key=lambda x:x['startTimestamp'])[-10:]
c=cd('11');w=d=bg=eg=0;cw=cdr=cb=ce=0
for q,x in zip(c['games'],h):
    dt=D.datetime.fromisoformat(x['startTime'][:19])
    H=x['homeTeam']=='Espanyol';e,ba=(x['homeScore'],x['awayScore']) if H else (x['awayScore'],x['homeScore'])
    say(q['date'],q['score'],q['home'],'|',x['startTime'],x['homeTeam'],x['homeScore'],x['awayScore'],x['season'])
    eq('11id',q['eventId'],x['id']);eq('11date',q['date'],f"{dt.day} {dt:%b %Y}");eq('11s',q['score'],f"{x['homeScore']}-{x['awayScore']}");eq('11be',(q['b'],q['e']),(ba,e));eq('11c',q['cornella'],H);eq('11res',q['res'],'Barça' if ba>e else 'Draw' if ba==e else 'Espanyol')
    w+=ba>e;d+=ba==e;bg+=ba;eg+=e
    if H:cw+=ba>e;cdr+=ba==e;cb+=ba;ce+=e
eq('11 der',[c['derived'][k] for k in('w','d','bg','eg')],[w,d,bg,eg]);eq('11 corn',[c['derived']['cornella'][k] for k in('w','d','bg','eg')],[cw,cdr,cb,ce])
eq('duel',c['derived']['duel'],[0,3,7])
# ---- article misc
E=L(R+'team-2814-seasonStatistics-squad.json')[0]['seasonStatistics']['statistics'];B=L(R+'team-2817-seasonStatistics-squad.json')[0]['seasonStatistics']['statistics']
for t,s in(('E',E),('B',B)): say(t,s['shotsAgainst']/s['matches'],s['bigChancesAgainst']/s['matches'],s['offsidesAgainst'],s['assists'],s['matches'])
say('ratio',E['shotsAgainst']/E['matches']/(B['shotsAgainst']/B['matches']))
eq('06 table xg esp/barca',[x[k] for x in cd('01')['rows'] if x['pos'] in(1,10) for k in('xg','xga')][0::2],[round(B['expectedGoals'],2),round(E['expectedGoals'],2)])
say('xga esp sum matches',sum(v['xga'] for v in lg),'xg',sum(v['xg'] for v in lg))
say('Roberto',{k:r.get(k) for k in('goals','penaltyGoals','shotsFromInsideTheBox','totalShots','expectedGoals','offsides','appearances')})
say('KP squad',sorted([(s['keyPasses'],n_) for n_,s in PS.items() if s['_t']==2814],reverse=True)[:4])
say('assists',sorted([(s['assists'],n_) for n_,s in PS.items() if s['_t']==2814],reverse=True)[:6])
say('Zar foul mins',687/19)
for q in('Raphinha','Lamine Yamal','Fermín López','Bryan Zaragoza'): say(q,{k:PS[q].get(k) for k in('goals','appearances','yellowCards','minutesPlayed','goalsFromInsideTheBox','penaltyGoals','matchesStarted')})
say('league scorers',sorted([(s['goals'],p['name']) for i,p,s in stk()],reverse=True)[:5])
wd=lambda *a:D.date(*a).strftime('%A')
say('days',wd(2026,1,3),wd(2027,1,2),wd(2026,12,31),wd(2027,1,1),wd(2027,1,7),wd(2027,1,10),wd(2026,10,25),wd(2026,12,29))
x=cd('14');m=[z for z in L(R+'build-day-match-form-managers-lineups.json') if z.get('lineups')][0]['lineups']
for k,s in(('barca','away'),('espanyol','home')): say(k,x[k],[p['player']['name'] for p in m[s]['players'] if not p['substitute']])
print('CHECKED',n,'BAD',len(bad));[print(b) for b in bad]
