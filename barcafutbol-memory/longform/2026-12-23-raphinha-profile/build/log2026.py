import json,glob
R=831005
idx={i['id']:i for i in json.load(open('raw/player-matches-index.json'))['items'] if 'startTime' in i}
team=[i for i in json.load(open('raw/barca-matches-index.json'))['items'] if 'startTime' in i]
idx.update({i['id']:i for i in team if i['id'] not in idx})
ML={m['eventId']:m for m in json.load(open('match-log.json'))['matches']}
rows={}
def find(d,side): 
    for p in d['lineups'][side]['players']:
        if p['player']['id']==R: return p
for f in sorted(glob.glob('raw/lineups-2026/*.json')):
    i=json.load(open(f))['items'][0]; m=idx[i['id']]
    p=find(i,'home') or find(i,'away'); miss=[x for s in('home','away') for x in i['lineups'][s].get('missingPlayers',[]) if x['player']['id']==R]
    s=(p or {}).get('statistics',{})
    rows[i['id']]=dict(eventId=i['id'],date=m['startTime'][:10],team='Brazil' if 'Brazil' in(m['homeTeam'],m['awayTeam']) else 'FC Barcelona',comp=m['uniqueTournament'],home=m['homeTeam'],away=m['awayTeam'],score=f"{m['homeScore']}-{m['awayScore']}",inSquad=bool(p),started=(not p['substitute']) if p else None,minutes=s.get('minutesPlayed',0) if p else 0,goals=s.get('goals',0),assists=s.get('goalAssist',0),rating=s.get('rating'),km=s.get('kilometersCovered'),sprints=s.get('numberOfSprints'),captain=(p or {}).get('captain'),missing=[(x.get('reason'),x.get('description'),x.get('type')) for x in miss])
for t in team:
    if t['id'] in rows or t['startTime']<'2026-01-01' or t['uniqueTournament']=='Club Friendly Games': continue
    m=ML.get(t['id'])
    rows[t['id']]=dict(eventId=t['id'],date=t['startTime'][:10],team='FC Barcelona',comp=t['uniqueTournament'],home=t['homeTeam'],away=t['awayTeam'],score=f"{t['homeScore']}-{t['awayScore']}",inSquad=m['inSquad'] if m else None,started=m['started'] if m else None,minutes=(m['minutesPlayed'] or 0) if m else 0,goals=(m['goals'] or 0) if m else 0,assists=(m['goalAssist'] or 0) if m else 0,rating=m['rating'] if m else None,km=None,sprints=None,captain=None,src='match-log' if m else 'not in player match list')
L=sorted(rows.values(),key=lambda r:r['date'])
json.dump(L,open('year-2026.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for r in L: print(r['date'],r['eventId'],r['team'][:4],r['comp'][:12],r['home'][:12],r['score'],r['away'][:12],'sq',r['inSquad'],'st',r['started'],r['minutes'],'G',r['goals'],'A',r['assists'],r['rating'],r['km'],r['sprints'],r['captain'],r.get('missing') or '',r.get('src',''))
