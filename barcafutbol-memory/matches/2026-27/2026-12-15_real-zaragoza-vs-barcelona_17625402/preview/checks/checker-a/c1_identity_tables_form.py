"""Checker A, part 1: event identity, standings, last matches, form, streaks. Reads raw/ only."""
import json, os, datetime as dt
R = os.path.join(os.path.dirname(__file__), '../../../raw')
def load(f):
    return json.load(open(os.path.join(R, f)))

meta = load('meta.json')['items'][0]
print('IDENTITY', meta['id'], meta['homeTeam'], meta['homeTeamId'], 'v', meta['awayTeam'], meta['awayTeamId'],
      meta['season'], meta['roundName'], meta['startTime'],
      dt.datetime.fromtimestamp(meta['startTimestamp'], dt.timezone.utc).isoformat(), 'venue', meta['venue'],
      'managers', meta['homeManager'], '/', meta['awayManager'], 'h2h', meta['headToHeadHomeWins'], meta['headToHeadDraws'], meta['headToHeadAwayWins'])

T = {t['id']: t for t in load('teams-standings-lastMatches.json')['items']}
for tid in (2817, 2815):
    st = T[tid]['standings']
    print('\n== STANDINGS', tid, st['season'])
    for tab in st['tables']:
        print(' table:', tab.get('name'), tab.get('type'), len(tab['rows']))
        if tab.get('type') == 'total':
            rows = tab['rows']
            for r in rows[:6]:
                keys = {k: r.get(k) for k in ('position', 'matches', 'wins', 'draws', 'losses', 'scoresFor', 'scoresAgainst', 'points', 'expectedGoals')}
                print('   ', r['team']['name'] if isinstance(r['team'], dict) else r['team'], keys)
            me = [r for r in rows if (r['team']['id'] if isinstance(r['team'], dict) else r.get('teamId')) == tid]
            print('  ME', me[0] if me else None)

def is_home(e, tid):
    return e['homeTeamId'] == tid

for tid in (2817, 2815):
    lm = sorted([e for e in T[tid]['lastMatches'] if e['statusType'] == 'finished'], key=lambda e: e['startTimestamp'])
    print('\n== LAST MATCHES', tid)
    for e in lm:
        print('  ', e['startTime'][:16], e['season'], e.get('round'), e.get('roundName'), e['homeTeam'], e['homeScore'], '-', e['awayScore'], e['awayTeam'], 'id', e['id'])
    last10 = lm[-10:]
    W = D = L = GF = GA = CS = 0
    for e in last10:
        h = is_home(e, tid)
        gf = e['homeScore'] if h else e['awayScore']; ga = e['awayScore'] if h else e['homeScore']
        GF += gf; GA += ga; CS += (ga == 0)
        W += gf > ga; D += gf == ga; L += gf < ga
    print('  LAST10 W D L GF GA CS', W, D, L, GF, GA, CS)
    # unbeaten run, win run
    run_nl = run_w = 0; brk_nl = brk_w = False
    for e in reversed(lm):
        h = is_home(e, tid)
        gf = e['homeScore'] if h else e['awayScore']; ga = e['awayScore'] if h else e['homeScore']
        # use winnerCode for cups with pens
        wc = e.get('winnerCode'); won = (wc == 1 and h) or (wc == 2 and not h); lost = (wc == 1 and not h) or (wc == 2 and h)
        if not brk_w:
            if won: run_w += 1
            else: brk_w = True
        if not brk_nl:
            if not lost: run_nl += 1
            else: brk_nl = True
    print('  RUN wins', run_w, 'no-loss', run_nl)
    # current-season only
    cur = [e for e in lm if '26/27' in e['season']]
    print('  current season matches by comp:', {s: sum(1 for e in cur if e['season'] == s) for s in set(e['season'] for e in cur)})

ms = load('match-h2h-pregameForm-managers-teamStreaks-lineups.json')['items'][0]
print('\nSTREAKS', [(s['name'], s['team'], s['value']) for s in ms['teamStreaks']['general']])
print('TEAMDUEL', ms['headToHead'])
