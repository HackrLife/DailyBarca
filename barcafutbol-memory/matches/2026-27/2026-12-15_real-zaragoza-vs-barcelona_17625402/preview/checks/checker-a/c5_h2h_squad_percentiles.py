"""Checker A, part 5: head-to-head, Barca absentees/squad, Jardi percentiles, duel per-90s, average-position metres. Own code, raw/ only."""
import json, os
R = os.path.join(os.path.dirname(__file__), '../../../raw')
def load(f): return json.load(open(os.path.join(R, f)))
ms = load('match-h2h-pregameForm-managers-teamStreaks-lineups.json')['items'][0]

# ---- H2H
H = [e for e in ms['headToHeadMatches'] if e.get('statusType') == 'finished']
H.sort(key=lambda e: e['startTimestamp'])
print('H2H finished listed:', len(H), 'all listed', len(ms['headToHeadMatches']), 'first', H[0]['startTime'][:10], 'last', H[-1]['startTime'][:10])
def bar_res(e):
    bh = e['homeTeamId'] == 2817
    bg = e['homeScore'] if bh else e['awayScore']; zg = e['awayScore'] if bh else e['homeScore']
    wc = e.get('winnerCode')
    if wc == 3 or (wc is None and bg == zg): r = 'D'
    elif (wc == 1 and bh) or (wc == 2 and not bh): r = 'B'
    else: r = 'Z'
    return r, bg, zg
cnt = {'B': 0, 'D': 0, 'Z': 0}
for e in H: cnt[bar_res(e)[0]] += 1
print('ALL W/D/L (Barca):', cnt)
last10 = H[-10:]
bg = sum(bar_res(e)[1] for e in last10); zg = sum(bar_res(e)[2] for e in last10)
for e in last10:
    print('  ', e['startTime'][:10], e.get('tournament') or e.get('uniqueTournament'), e.get('season'), e['homeTeam'], e['homeScore'], '-', e['awayScore'], e['awayTeam'], bar_res(e)[0], e['id'])
print('LAST10 results', [bar_res(e)[0] for e in last10], 'Barca goals', bg, 'Zaragoza goals', zg)
print('Copa meetings:')
for e in H:
    t = (e.get('uniqueTournament') or e.get('tournament') or '')
    if 'Copa' in t:
        print('  ', e['startTime'][:10], t, e.get('season'), e.get('roundName'), e['homeTeam'], e['homeScore'], '-', e['awayScore'], e['awayTeam'], e['id'],
              'agg', e.get('homeScoreAggregated') if 'homeScoreAggregated' in e else '', e.get('aggregatedWinnerCode'))
print('Keys of an h2h item:', list(H[-1].keys())[:60])

# ---- Barca missing players + squad
away = ms['lineups']['away']
print('\nlineups confirmed', ms['lineups'].get('confirmed'), 'home players', len(ms['lineups']['home'].get('players', [])), 'away players', len(away.get('players', [])))
for p in away.get('missingPlayers', []):
    print('  MISSING', p['player']['name'], p.get('type'), p.get('description'), p.get('reason'), p.get('expectedEndDate'))
print('home missing', [(p['player']['name'], p.get('type'), p.get('description')) for p in ms['lineups']['home'].get('missingPlayers', [])])
sq = load('team-2817-seasonStatistics-squad.json')['items'][0]['squad']
print('Barca squad size', len(sq))
inj = [(s['player']['name'], (s['player'].get('injury') or {}).get('reason') if isinstance(s['player'].get('injury'), dict) else s['player'].get('injury')) for s in sq if s['player'].get('injury')]
print('Barca squad injury flags', inj)
zsq = load('team-2815-seasonStatistics-squad.json')['items'][0]['squad']
print('Zaragoza squad size', len(zsq), 'injury flags', [s['player']['name'] for s in zsq if s['player'].get('injury')])
print('Zaragoza squad names', [(s['player']['name'], s['player'].get('position')) for s in zsq])

# ---- Jardi percentiles recomputed
P = {}
for f in ('players-profile-attributes-characteristics-seasonStatistics-offset0-9.json',
          'players-profile-attributes-characteristics-seasonStatistics-offset9-8.json'):
    for it in load(f)['items']: P[it['name']] = (it.get('teamId') or (2815 if it.get('team') == 'Real Zaragoza' else None), it.get('position'), it['seasonStatistics']['statistics'])
for it in load('zaragoza-extra-players-seasonStatistics-subset.json')['items']:
    P[it['name']] = (2815, it['position'], {k.split('.')[-1]: v for k, v in it.items() if k.startswith('seasonStatistics.statistics.')})
setz = [n for n, (t, pos, s) in P.items() if (t == 2815 or n in ('Hugo Pinilla', 'Marcos Cuenca', 'Eduardo Espiau', 'Joaquin Delgado', 'Jaume Jardí', 'Diego González'))
        and pos != 'G' and (s.get('minutesPlayed') or 0) >= 300]
print('\nPercentile set', len(setz), setz)
def v(n, k):
    s = P[n][2]; m = s['minutesPlayed']
    if k == 'gmx': return (s['goals'] - s['expectedGoals']) / m * 90
    return (s.get(k) or 0) / m * 90
for k in ('goals', 'expectedGoals', 'totalShots', 'assists', 'expectedAssists', 'keyPasses', 'bigChancesCreated', 'gmx'):
    j = v('Jaume Jardí', k); others = [v(n, k) for n in setz if n != 'Jaume Jardí']
    pct = (sum(1 for o in others if o < j) + 0.5 * sum(1 for o in others if o == j)) / len(others) * 100
    rank = 1 + sum(1 for o in others if o > j)
    print('  %-18s Jardi p90 %.3f pct %.1f rank %d/%d max other %.3f' % (k, j, pct, rank, len(setz), max(others)))

# ---- Duel raw values
for n, ks in (('Gerard Martín', ['ballRecovery', 'tackles', 'interceptions', 'clearances', 'dribbledPast']),
              ('João Cancelo', ['ballRecovery', 'tackles', 'interceptions', 'clearances', 'dribbledPast']),
              ('Pau Sans', ['shotsOnTarget', 'touchesInOppBox', 'wasFouled']),
              ('Rubén Díez', ['accuratePasses', 'accurateFinalThirdPasses', 'tackles', 'accuratePassesPercentage', 'expectedAssists']),
              ('Gavi', ['accuratePasses', 'accurateFinalThirdPasses', 'tackles', 'accuratePassesPercentage', 'expectedAssists', 'accurateCrosses'])):
    s = P[n][2]; m = s['minutesPlayed']
    print('  ', n, m, {k: (s.get(k), round((s.get(k) or 0) / m * 90, 2)) for k in ks})

# ---- average-position metres
def ap(mid, side):
    d = load(f'zaragoza-match-{mid}-lineups-averagePositions.json')['items'][0]['averagePositions'][side]
    return {p['player']['name']: (p['averageX'], p['averageY']) for p in d}
A = ap('16599873', 'home'); C = ap('16599841', 'away')
for n in ('Marco Sangalli', 'Sergio Escudero'):
    dx = A[n][0] - C[n][0]
    print('  %s Aguilas x %.1f Castilla x %.1f diff %.2f units = %.2f m (105m pitch) / %.2f m (100m pitch)' % (n, A[n][0], C[n][0], dx, dx * 1.05, dx))
