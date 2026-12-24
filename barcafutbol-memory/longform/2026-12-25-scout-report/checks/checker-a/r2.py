import json,runpy,io,contextlib,statistics as st,re
L=lambda f:json.load(open(f))['items']
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('checks/checker-a/pool.py')
A,ned,p90=g['A'],g['ned'],g['p90']
S={p['id']:p for p in L('raw/shortlist-profile-attributes-seasonStatistics.json')}
pr={}
for f in('feeder-cb-profiles-89','ger-fra-cb-profiles-93','pool-cb-profiles-142'):
    for x in L('raw/'+f+'.json'): pr[x['id']]=x
print('missing prof',[x['name'] for k,x in A.items() if k not in pr],'nofoot',[(x['name'],x['team'],pr[k]['dateOfBirth']) for k,x in A.items() if not pr[k]['preferredFoot']],'nodob',[x['name'] for k,x in A.items() if not pr[k]['dateOfBirth']])
sel={k for k in A if pr[k]['preferredFoot'] in('Left','Both') and pr[k]['dateOfBirth'][:10]>'2001-12-25'}
print('sel',len(sel),'ambig team',[(A[k]['name'],A[k]['team'],pr[k]['team']) for k in A if A[k]['team']!=(pr[k]['team'] if isinstance(pr[k]['team'],str) else pr[k]['team'].get('name'))])
stt=lambda k:S[k]['seasonStatistics']['statistics'] if k in S else A[k]['s']
f=lambda k:(stt(k).get('accurateOppositionHalfPasses')or 0)*90/stt(k)['minutesPlayed']
print([(A[k]['name'],round(f(k),2)) for k in sorted(sel,key=f,reverse=True)[:5]])
bad=0;c=json.load(open('chart-data/13-value.json'))
for d in c:
    k=[k for k in sel if A[k]['name']==d['name'] and A[k]['team']==d['team']]
    if len(k)!=1 or abs(d['y']-f(k[0]))>1e-5 or d['mv_m']*1e6!=pr[k[0]]['marketValue'] and abs(d['mv_m']*1e6-pr[k[0]]['marketValue'])>1 or d['minutes']!=stt(k[0])['minutesPlayed']: bad+=1;print('B13',d)
print('c13',len(c),'bad',bad)
bad=0;c=json.load(open('chart-data/03-ball-and-recoveries.json'))
for d in c:
    x=A[d['id']];o=any(abs(d[a]-p90(x,k))>1e-5 for a,k in(('oppHalfPasses_p90','accurateOppositionHalfPasses'),('recoveries_p90','ballRecovery'))) or d['minutes']!=x['s']['minutesPlayed']
    if o: bad+=1;print('B3',d,stt(d['id'])['minutesPlayed'],f(d['id']))
print('c3',len(c),len({d['id'] for d in c}),'bad',bad)
print('SIX')
n=L('raw/player-1890313-profile-seasonStatistics.json')[0]['seasonStatistics']['statistics']
rows=json.load(open('chart-data/12-shortlist.json'))
for nm,r in zip(('Youri Baas','Ruud Nijstad','Ahmetcan Kaplan','Valentin Zabransky','Isaak Touré','Castello Lukeba'),rows):
    k=[k for k in sel if A[k]['name']==nm][0];s=stt(k);v=lambda q:(s.get(q)or 0)*90/s['minutesPlayed']
    age=2026-int(pr[k]['dateOfBirth'][:4])-(pr[k]['dateOfBirth'][5:10]>'12-25')
    e=[str(age),f"{s['minutesPlayed']:,}",f"{v('accurateOppositionHalfPasses'):.1f}",f"{v('keyPasses'):.2f}",f"{v('ballRecovery'):.2f}",f"{s['groundDuelsWonPercentage']:.1f}",f"{s['aerialDuelsWonPercentage']:.1f}",f"€{pr[k]['marketValue']/1e6:.1f}m"]
    print(nm,pr[k]['preferredFoot'],pr[k]['height'],pr[k]['dateOfBirth'][:10],pr[k]['contractUntil'],'OK' if e==r else ('BAD',r,e),{q:s.get(q) for q in('totalDuelsWonPercentage','totalDuelsWon','groundDuelsWon','aerialDuelsWon','errorLeadToShot','dribbledPast')})
print('nij same as pool',{q:(n[q],A[1890313]['s'].get(q)) for q in n if not isinstance(n[q],dict) and n[q]!=A[1890313]['s'].get(q)})
B=1000228
for q in 'accurateOppositionHalfPasses accurateFinalThirdPasses keyPasses ballRecovery'.split(): print(q,1+sum(p90(x,q)>p90(A[B],q) for x in A.values()))
print('median',st.median(p90(x,'accurateOppositionHalfPasses') for x in A.values()), 'dp',sum(p90(x,'dribbledPast')<p90(ned[B],'dribbledPast') for x in ned.values()))
for fn in('../2026-12-06-weekly-compilation/raw/atleti_lineups.json','../../matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json'):
    j=json.load(open(fn));m=j['items'][0] if isinstance(j,dict) and 'items' in j else j[0] if isinstance(j,list) else j
    lu=m.get('lineups',m);h=lu['home'];print(fn[-60:],m.get('id'),m.get('date'),m.get('homeTeam'),m.get('homeFormation') or h.get('formation'),[p['player']['name'] for p in h['players'] if not p['substitute']])
