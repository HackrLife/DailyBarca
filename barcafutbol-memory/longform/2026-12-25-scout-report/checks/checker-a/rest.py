import json,runpy
L=lambda f:json.load(open('raw/'+f))['items'][0]
for f in('team-2817-playerStatistics-matches.json','team-2953-ajax.json','team-2817-matchcheck.json'):
    j=L(f)
    if 'standings' in j:
        for T in (j['standings'] if isinstance(j['standings'],list) else [j['standings']]):
            for t in T['tables'][:1]:
                for r in t['rows'][:5]: print(f,T.get('uniqueTournament'),r['position'],r['team']['name'] if isinstance(r['team'],dict) else r['team'],r['points'],r['matches'],r.get('scoresAgainst'))
t=L('team-2817-playerStatistics-matches.json')
for p in t['playerStatistics']:
    if p['player']['name'] in('Pau Cubarsí','Gerard Martín','Eric García','Andreas Christensen','Àlex Campos'): print(p['player']['name'],{k:p['statistics'].get(k) for k in('appearances','matchesStarted','minutesPlayed','uniqueTournament')},p.get('uniqueTournament'))
print([p['player']['name'] for p in t['playerStatistics']])
for i in(1094827,1402913):
    c=L(f'player-{i}-career-ratings-lastMatches.json')
    for x in c['careerStatistics']:
        s=x['statistics']; u=x['uniqueTournament'];u=u if isinstance(u,str) else u['name']
        if s.get('minutesPlayed') and x['year'] in('26/27','25/26','2026'): print(c['name'],x['year'],u,s['minutesPlayed'],s.get('topSpeed'),s.get('rating'))
m=L('match-16312124-incidents-shotmap-averagePositions.json')
for i in m['incidents']:
    if i.get('incidentType')=='goal': print(i['time'],i['homeScore'],i['player']['name'],(i.get('assist1')or{}).get('name'))
for f in('match-16312124-statistics-lineups.json',): print(L(f)['homeManager'])
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('checks/checker-a/pool.py')
P,p90=g['ned'],g['p90']
b=[x for x in P.values() if x['name']=='Aaron Bouwman'][0]
for k in('accurateOppositionHalfPasses','accurateFinalThirdPasses'): print('Bouwman rank',k,1+sum(p90(x,k)>p90(b,k) for x in P.values()))
A=g['A'];B=A[1000228];print('recov below',sum(p90(x,'ballRecovery')<p90(B,'ballRecovery') for x in A.values()),'above',sum(p90(x,'ballRecovery')>p90(B,'ballRecovery') for x in A.values()))
B=P[1000228]
for k in('tackles','dribbledPast'):
  r=lambda x:round(p90(x,k),2);o=[x for x in P.values() if x['id']!=1000228]
  print(k,'rounded',sum(r(x)<r(B) for x in o),sum(r(x)==r(B) for x in o),'exact',sum(p90(x,k)<p90(B,k) for x in o),sum(p90(x,k)==p90(B,k) for x in o),[(x['name'],p90(x,k)) for x in o if r(x)==r(B)])
print('fouls',B['s']['fouls'])
