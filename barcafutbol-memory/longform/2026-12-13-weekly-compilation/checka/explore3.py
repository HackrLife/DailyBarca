import json, datetime as dt
from zoneinfo import ZoneInfo
B='/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/'
M=B+'2026-12-12_malaga-vs-barcelona_16462535/raw/review/'
t=json.load(open(M+'team-2817-postmatch-noSquad.json'))['items'][0]
print([k for k in t.keys()])
st=t['standings']
print(type(st), str(st)[:300] if not isinstance(st,list) else '')
tabs = st['tables'] if isinstance(st,dict) else st
for tb in (tabs if isinstance(tabs,list) else [tabs]):
    print(tb.get('name'))
    for r in tb['rows']:
        print(r.get('position'), r['team']['name'], 'P',r.get('matches'),'W',r.get('wins'),'D',r.get('draws'),'L',r.get('losses'),'GF',r.get('scoresFor'),'GA',r.get('scoresAgainst'),'Pts',r.get('points'))
    break
def fmt(ts):
    u=dt.datetime.fromtimestamp(ts,dt.timezone.utc)
    return u.strftime('%a %Y-%m-%d %H:%M UTC'), u.astimezone(ZoneInfo('Europe/Madrid')).strftime('%a %d %H:%M CET'), u.astimezone(ZoneInfo('Australia/Sydney')).strftime('%a %d %H:%M Syd')
print('== lastMatches')
for m in t['lastMatches']:
    print(m.get('id'), fmt(m['startTimestamp']), (m.get('tournament') or {}).get('name') if isinstance(m.get('tournament'),dict) else m.get('tournament'), m['homeTeam']['name'] if isinstance(m['homeTeam'],dict) else m['homeTeam'], (m.get('homeScore') or {}).get('current') if isinstance(m.get('homeScore'),dict) else m.get('homeScore'), (m.get('awayScore') or {}).get('current') if isinstance(m.get('awayScore'),dict) else m.get('awayScore'), m['awayTeam']['name'] if isinstance(m['awayTeam'],dict) else m['awayTeam'], m.get('status',{}).get('type') if isinstance(m.get('status'),dict) else m.get('status'), m.get('winnerCode'))
print('== nextMatches')
for m in t['nextMatches'][:3]:
    print(m.get('id'), fmt(m['startTimestamp']), m.get('tournament',{}).get('name') if isinstance(m.get('tournament'),dict) else m.get('tournament'), m['homeTeam']['name'] if isinstance(m['homeTeam'],dict) else m['homeTeam'], m['awayTeam']['name'] if isinstance(m['awayTeam'],dict) else m['awayTeam'], m.get('venue'))
