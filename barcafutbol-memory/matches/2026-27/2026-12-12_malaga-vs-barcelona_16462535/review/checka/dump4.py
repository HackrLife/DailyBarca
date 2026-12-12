import json,datetime
R='raw/review/'
t=json.load(open(R+'team-2817-postmatch-noSquad.json'))['items'][0]
st=t['standings']
print(type(st), (st.keys() if isinstance(st,dict) else len(st)))
tabs=st['tables'] if isinstance(st,dict) else st
for tb in tabs[:2]:
    print(tb.get('name'))
    for r in tb['rows']:
        print(r.get('position'),r['team']['name'],r.get('matches'),r.get('wins'),r.get('draws'),r.get('losses'),r.get('scoresFor'),r.get('scoresAgainst'),r.get('points'))
for i,m in enumerate(t['nextMatches'][:3]):
    ts=m.get('startTimestamp'); d=datetime.datetime.fromtimestamp(ts,datetime.UTC)
    print(i,m['homeTeam']['name'],'v',m['awayTeam']['name'],m.get('tournament',{}).get('name'),m.get('roundInfo'),d,d.strftime('%A'))
for m in t['lastMatches'][-3:]:
    print('last',m['homeTeam']['name'],m.get('homeScore',{}).get('current'),m['awayTeam']['name'],m.get('awayScore',{}).get('current'),m.get('id'),datetime.datetime.fromtimestamp(m['startTimestamp'],datetime.UTC))
print(datetime.date(2026,12,12).strftime('%A'))
