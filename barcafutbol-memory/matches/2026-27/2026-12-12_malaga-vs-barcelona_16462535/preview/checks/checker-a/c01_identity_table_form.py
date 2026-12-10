"""Checker A: identity, table, form, streaks. Reads raw/ only."""
import json, os, datetime as dt
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
R = lambda p: json.load(open(os.path.join(B, 'raw', p)))['items']

# ---------- identity ----------
m = R('meta.json')[0]
ref = R('refresh-2026-12-11-details.json')[0]
mg = R('refresh-2026-12-11-managers.json')[0]['managers']
print('== IDENTITY')
for k in ['id', 'date', 'startTime', 'homeTeam', 'awayTeam', 'tournament', 'season', 'round', 'statusType', 'venue', 'referee', 'homeManager', 'awayManager', 'lineupsConfirmed']:
    print(f'  meta.{k} = {m.get(k)}')
print('  refresh:', {k: ref[k] for k in ['id', 'startTimestamp', 'homeTeam', 'awayTeam', 'tournament', 'season', 'referee', 'venue', 'homeManager', 'awayManager', 'statusType']})
print('  refresh managers:', mg['homeManager']['name'], '/', mg['awayManager']['name'])
ts = dt.datetime.fromtimestamp(ref['startTimestamp'], dt.timezone.utc)
print('  kickoff UTC', ts, 'weekday', ts.strftime('%A'), ' Madrid (UTC+1 in Dec):', (ts + dt.timedelta(hours=1)).strftime('%H:%M'))

# ---------- table ----------
print('== TABLE')
teams = R('teams-standings-lastMatches.json')
tab = [t for t in teams[0]['standings']['tables'] if t['type'] == 'total'][0]
rows = tab['rows']
for r in rows:
    print(f"  {r['position']:>2} {r['team']['name']:<24} P{r['matches']} W{r['wins']} D{r['draws']} L{r['losses']} {r['scoresFor']}-{r['scoresAgainst']} GD{r['scoresFor']-r['scoresAgainst']:+} Pts{r['points']}")
tab2 = [t for t in teams[1]['standings']['tables'] if t['type'] == 'total'][0]
print('  Barça-item table identical to Málaga-item table:', [ (r['team']['id'], r['points']) for r in tab2['rows']] == [(r['team']['id'], r['points']) for r in rows])
byid = {r['team']['id']: r for r in rows}
bar, mal = byid[2817], byid[2830]
pos = {r['position']: r for r in rows}
print('  Barça lead over 2nd:', bar['points'] - pos[2]['points'], pos[2]['team']['name'])
print('  Málaga gap to 17th:', pos[17]['team']['name'], pos[17]['points'] - mal['points'])
print('  Málaga gap to 19th:', pos[19]['team']['name'], pos[19]['points'] - mal['points'])
print('  top-bottom gap:', bar['points'] - mal['points'], 'games diff', bar['matches'] - mal['matches'])
ga = sorted(((r['scoresAgainst'], r['team']['name']) for r in rows), reverse=True)[:4]
print('  most conceded:', ga)
print('  2nd-worst defence (by GA):', ga[1])

# ---------- form (last 10 finished, all comps) ----------
print('== FORM last 10 finished, all comps')
for it in teams:
    tid = it['id']
    lm = [x for x in it['lastMatches'] if x['statusType'] == 'finished']
    lm.sort(key=lambda x: x['startTimestamp'])
    last10 = lm[-10:]
    W = D = L = gf = ga_ = 0
    seq = []
    for x in last10:
        home = x['homeTeamId'] == tid
        f, a = (x['homeScore'], x['awayScore']) if home else (x['awayScore'], x['homeScore'])
        gf += f; ga_ += a
        wc = x['winnerCode']
        res = 'D' if wc == 3 else ('W' if (wc == 1) == home else 'L')
        seq.append(res)
        W += res == 'W'; D += res == 'D'; L += res == 'L'
        print(f"   {x['startTime'][:10]} {x['uniqueTournament']:<26} {x['homeTeam']} {x['homeScore']}-{x['awayScore']} {x['awayTeam']}  {res}")
    print(f'  {it["name"]}: {"".join(seq)} W{W} D{D} L{L} GF{gf} GA{ga_}')
    # trailing win streak, no-clean-sheet streak (all comps)
    ws = 0
    for r_ in reversed(seq):
        if r_ == 'W': ws += 1
        else: break
    ncs = 0
    for x in reversed(lm):
        home = x['homeTeamId'] == tid
        a = x['awayScore'] if home else x['homeScore']
        if a > 0: ncs += 1
        else: break
    print(f'   trailing win streak {ws}; games without clean sheet {ncs}')
    league = [x for x in lm if x['uniqueTournamentId'] == 8 and x['season'] == 'LaLiga 26/27']
    l5 = []
    for x in league[-5:]:
        home = x['homeTeamId'] == tid
        wc = x['winnerCode']
        l5.append('D' if wc == 3 else ('W' if (wc == 1) == home else 'L'))
    print('   last 5 LaLiga 26/27:', ''.join(l5))

pf = R('pregameForm-managers-teamStreaks.json')[0]
print('== PREGAME FORM', json.dumps(pf['pregameForm'], ensure_ascii=False)[:600])
print('== STREAKS')
for grp, lst in pf['teamStreaks'].items():
    for s in lst:
        print('  ', grp, s.get('team'), s.get('name'), s.get('value'), s.get('continued'))
