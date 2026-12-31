import json,glob,datetime as D
R='raw/'
L=lambda f:json.load(open(R+f))['items']
print('--managers');b=L('build-day-match-form-managers-lineups.json')
m=[x for x in b if x.get('lineups')][0]
for k in ['referee','homePregameForm','awayPregameForm','pregameForm','lineupsConfirmed','managerHeadToHeadAwayWins','homeFormation','awayFormation']: print(k,m[k])
for s in('home','away'):
    l=m['lineups'][s]; print(s,list(l),[ (p['player']['name'],p.get('position'),p.get('shirtNumber')) for p in l['players'] if not p.get('substitute')])
    print('missing',[(p['player']['name'],p.get('type'),p.get('reason'),p.get('description'),p.get('expectedEndDate')) for p in l.get('missingPlayers',[])])
print('--standings')
T=[t for t in L('teams-standings-lastMatches.json') if t.get('standings')]
tb=T[0]['standings']['tables']; print(type(tb), str(tb)[:900])
print('--goaldist')
for i in(2814,2817):
    t=L(f'team-{i}-seasonStatistics-squad.json')[0]; print(json.dumps(t['seasonStatistics']['goalDistributions'])[:1500])
    print([(s['player'].get('name'),s['player'].get('age'),s['player'].get('dateOfBirthTimestamp') and str(D.datetime(1970,1,1)+D.timedelta(seconds=s['player']['dateOfBirthTimestamp']))[:10],s['player'].get('positionsDetailed')) for s in t['squad']])
print('--lastmatches')
for src in ['teams-standings-lastMatches.json','build-day-barca-matches-squad.json']:
    for t in L(src):
        for k in('lastMatches','nextMatches'):
            for x in t.get(k) or []: print(t.get('id'),k,x['id'],x['startTime'],x['tournament'],x['round'],x['homeTeam'],x['awayTeam'],x['homeScore'],x['awayScore'],x.get('statusType'))
