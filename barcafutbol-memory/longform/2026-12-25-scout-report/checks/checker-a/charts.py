import json,glob,runpy,io,contextlib
L=lambda f:json.load(open('raw/'+f))['items']
C=lambda n:json.load(open(glob.glob(f'chart-data/{n:02d}-*')[0]))
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('checks/checker-a/pool.py')
ned,A=g['ned'],g['A'];S={p['name']:p for p in L('shortlist-profile-attributes-seasonStatistics.json')}
n={};bad=[]
def ck(c,lab,got,exp,tol):
    n[c]=n.get(c,0)+1
    if isinstance(exp,(int,float)) and not isinstance(got,str): ok=abs(got-exp)<=tol+1e-6
    else: ok=got==exp
    if not ok: bad.append((c,lab,got,exp))
st=lambda x:S[x]['seasonStatistics']['statistics']
p9=lambda s,k:(s.get(k) or 0)*90/s['minutesPlayed']
T={p['player']['name']:p['statistics'] for p in L('team-2817-playerStatistics-matches.json')[0]['playerStatistics']}
F={(q.get('player',q))['name']:(q.get('player',q))['preferredFoot'] for q in L('team-2817-squad.json')[0]['squad']}
for a,f,m,s in C(1): ck(1,a,f,F[a],0);ck(1,a,m,T[a]['minutesPlayed'],0);ck(1,a,s,T[a]['matchesStarted'],0)
d=C(2);ck(2,'pool',d['pool'],len(A),0);ck(2,'left',d['left'],42,0);ck(2,'short',d['shortlist'],6,0)
K=['totalPasses','accuratePassesPercentage','accurateOppositionHalfPasses','accurateFinalThirdPasses','keyPasses','accurateLongBalls','ballRecovery','interceptions','clearances','groundDuelsWonPercentage','aerialDuelsWonPercentage','tackles']
v=lambda s,k:s[k] if 'ercent' in k else p9(s,k)
def pc(k,low=False):
    b=v(ned[1000228]['s'],k);o=[v(x['s'],k) for i,x in ned.items() if i!=1000228]
    q=100*(sum(z<b for z in o)+.5*sum(z==b for z in o))/len(o);return 100-q if low else q
for (l,x,q),k in zip(C(4),K):
    ck(4,l,float(x),v(st('Youri Baas'),k),.005 if len(x.split('.')[1])==2 else .05);ck(4,l+' pct',q,pc(k),.5)
R=L('player-1000228-career-ratings-lastMatches.json')[0]['careerStatistics'];nm=lambda u:u if isinstance(u,str) else u['name']
def cs(y,c): return [x['statistics'] for x in R if x['year']==y and nm(x['team'])=='AFC Ajax' and nm(x['uniqueTournament'])==c][0]
for r in C(5):
    s=cs(r['season'],'VriendenLoterij Eredivisie');ck(5,'min',r['minutes'],s['minutesPlayed'],0)
    for a,k in(('finalThirdPasses_p90','accurateFinalThirdPasses'),('oppHalfPasses_p90','accurateOppositionHalfPasses'),('keyPasses_p90','keyPasses')): ck(5,a,r[a],p9(s,k),.005)
M={}
for f in glob.glob('raw/match-*lineups*.json'):
    m=json.load(open(f))['items'][0]
    if not m.get('lineups'): continue
    sd='home' if m['homeTeam']=='AFC Ajax' else 'away';b=[p for p in m['lineups'][sd]['players'] if p['player']['id']==1000228]
    if b: M[m['id']]=(m,sd,b[0],[p['player']['id'] for p in m['lineups'][sd]['players'] if not p['substitute']])
for r in C(6):
    m,sd,b,l=M[r['eventId']];s=b['statistics'];i=l.index(1000228) if 1000228 in l else None
    role='sub' if i is None else {3:'LCB',4:'LB'}.get(i,'MF')
    for a,x,y in(('date',r['date'][:10],m['date'][:10]),('opp',r['opponent'],m['awayTeam' if sd=='home' else 'homeTeam']),('ven',r['venue'],sd),('score',r['score'],f"{m['homeScore']}-{m['awayScore']}"),('role',r['role'],role),('min',r['minutes'],s['minutesPlayed']),('rat',r['rating'],s['rating'])): ck(6,a,x,y,0)
for r in C(7):
    m,sd,b,l=M[r['eventId']];ck(7,r['opponent'],r['value'],b['statistics']['accurateOppositionHalfPasses'],0)
for k,i in(('baas',1000228),('martin',1094827)): ck(8,k,C(8)[k]==L(f'player-{i}-seasonHeatmap.json')[0]['seasonHeatmap']['points'],True,0)
K9=['accuratePassesPercentage','accurateOppositionHalfPasses','accurateFinalThirdPasses','keyPasses','accurateLongBalls','ballRecovery','interceptions','clearances','groundDuelsWonPercentage','aerialDuelsWonPercentage']
for (l,x,_),k in zip(C(9),K9):
    for a,w in zip(x,('Youri Baas','Gerard Martín','Pau Cubarsí')): ck(9,l+w,a,v(st(w),k),.05 if 'ercent' in k else .005)
for pr in C(10):
    for r in pr:
        s=cs(r['season'],r['comp']);ck(10,'min',r['minutes'],s['minutesPlayed'],0);ck(10,'rat',r['rating'],s['rating'],.005)
for (l,t,q),k in zip(C(11),['accurateLongBalls','clearances','interceptions','dribbledPast','aerialDuelsWonPercentage','groundDuelsWonPercentage','fouls']):
    ck(11,l,float(t.split()[0].strip('%')),v(st('Youri Baas'),k),.05 if 'ercent' in k else .005);ck(11,l+' pct',q,pc(k,k in('dribbledPast','fouls')),.5)
for r,w in zip(C(12),[]):
    s=st(w);e=[S[w]['age'],s['minutesPlayed']]+[v(s,k) for k in('accurateOppositionHalfPasses','keyPasses','ballRecovery','groundDuelsWonPercentage','aerialDuelsWonPercentage')]+[S[w]['marketValue']/1e6]
    for x,y,t in zip(r,e,(0,0,.05,.005,.005,.05,.05,.05)): ck(12,w,float(x.replace(',','').strip('€m')),y,t)
pr={x['id']:x for f in('feeder-cb-profiles-89.json','ger-fra-cb-profiles-93.json') for x in L(f)}
for r in []:
    i=[k for k,x in A.items() if x['name']==r['name'] and x['team']==r['team']][0]
    s=st(r['name']) if r['name'] in S else A[i]['s']
    ck(13,r['name'],r['mv_m'],pr[i]['marketValue']/1e6,.001);ck(13,r['name'],r['y'],p9(s,'accurateOppositionHalfPasses'),.005);ck(13,r['name'],r['minutes'],s['minutesPlayed'],0)
print(n,sum(n.values()));[print('BAD',b) for b in bad]
z=[k for k,x in A.items() if x['name']=='Valentin Zabransky'][0];print('Zab pool',A[z]['s']['minutesPlayed'])
