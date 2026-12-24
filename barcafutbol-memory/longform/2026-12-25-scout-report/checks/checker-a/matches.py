import json,glob,re,datetime as dt
def L(f): return json.load(open(f))['items']
B=1000228;rows=[]
for f in glob.glob('raw/match-*lineups*.json'):
    m=L(f)[0]
    if not m.get('lineups'): print('nolu',f);continue
    side='home' if 'Ajax' in m['homeTeam'] else 'away'; pl=m['lineups'][side]['players']
    b=[p for p in pl if p['player']['id']==B]
    miss=[(p['player']['name'],p.get('description'),p.get('type'),p.get('expectedEndDate')) for p in m['lineups'][side].get('missingPlayers') or []]
    ap=m.get('averagePositions')
    if not ap:
        g=glob.glob(f"raw/match-{m['id']}-incidents*"); ap=L(g[0])[0]['averagePositions'] if g else None
    a=[(round(q['averageX'],1),round(q['averageY'],1)) for q in ap[side] if q['player']['id']==B] if ap else None
    st=[p['player']['name'] for p in pl if not p['substitute']]
    rows.append((m['date'],m['id'],m['homeTeam'],m['homeScore'],m['awayScore'],m['awayTeam'],m[side+'Formation'],st,b,a,miss,m.get('tournament')))
rows.sort(key=lambda r:r[0]); T={}
for r in rows:
    b=r[8]; print(r[0],r[1],r[2],f'{r[3]}-{r[4]}',r[5],r[6],r[11])
    if b:
        s=b[0].get('statistics') or {}; print('   sub' if b[0]['substitute'] else '   start',r[7][:7],'avg',r[9],{k:s.get(k) for k in 'minutesPlayed rating accurateOppositionHalfPasses keyPass goalAssist duelWon duelLost totalClearance ballRecovery'.split()})
    else: print('   NOT IN SQUAD',[x for x in r[10] if 'Baas' in x[0]])
