import json,datetime
R='raw/'
J=lambda f:json.load(open(R+f))
ml=J('r0201-matchlists.json')
seen={}
for it in ml['items']:
    print(it['type'],it['id'],it['name'],it.get('tournament'),{k:len(v) for k,v in it.items() if isinstance(v,(list,dict))})
    for k in('lastMatches','nextMatches'):
        for m in it.get(k) or []:
            if 42 in(m['homeTeamId'],m['awayTeamId']): seen[m['id']]=m
def row(m):
    return m['startTime'][:16],m['uniqueTournament'],m['homeTeam'],m['homeScoreDetail'].get('display') if m.get('homeScoreDetail') else None,m['awayScoreDetail'].get('display') if m.get('awayScoreDetail') else None,m['awayTeam'],m['statusDescription'],m['roundName'] or m['round'],m['homeScoreDetail'],m['awayScoreDetail']
for m in sorted(seen.values(),key=lambda m:m['startTimestamp']): print(m['id'],*row(m))
