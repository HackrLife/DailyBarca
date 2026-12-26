import json,glob,collections
T=json.load(open('raw/team-last-next-standings.json'))['items'][0]
ms=[m for m in T['lastMatches'] if m['uniqueTournamentId']!=853]
mo=collections.defaultdict(lambda:[0,0,0])
for m in sorted(ms,key=lambda m:m['startTime']):
    h=m['homeTeamId']==2817; ga=m['awayScore'] if h else m['homeScore']
    k=m['startTime'][:7]; mo[k][0]+=1; mo[k][1]+=ga; mo[k][2]+=ga==0
    print(m['id'],m['startTime'][:10],m['uniqueTournament'],m['homeTeam'],m['homeScore'],m['awayScore'],m['awayTeam'])
for k,v in mo.items(): print(k,v,round(v[1]/v[0],2))
