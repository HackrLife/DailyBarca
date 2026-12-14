"""Checker A, round 2: new wording figures, recomputed from raw/ with own code."""
import json, os, re
R = os.path.join(os.path.dirname(__file__), '../../../raw')
D = os.path.join(os.path.dirname(__file__), '../..')
def load(f): return json.load(open(os.path.join(R, f)))

def ap(mid, side):
    d = load(f'zaragoza-match-{mid}-lineups-averagePositions.json')['items'][0]['averagePositions'][side]
    return {p['player']['name']: p['averageX'] for p in d}
A = ap('16599873', 'home'); C = ap('16599841', 'away')
for n in ('Marco Sangalli', 'Sergio Escudero'):
    dx = A[n] - C[n]
    print('%s diff %.6f units -> 1dp %s ; metres@105 %.2f' % (n, dx, format(round(dx, 1), '.1f'), dx * 1.05))

b = load('team-2817-seasonStatistics-squad.json')['items'][0]['seasonStatistics']
p = [x for x in b['goalDistributions'] if x['type'] == 'overall'][0]['periods']
print('Barca conceded 1-15', p[0]['concededGoals'], '76-90', p[5]['concededGoals'], 'total', sum(x['concededGoals'] for x in p))

P = {}
for f in ('players-profile-attributes-characteristics-seasonStatistics-offset0-9.json',
          'players-profile-attributes-characteristics-seasonStatistics-offset9-8.json'):
    for it in load(f)['items']: P[it['name']] = it
c = P['João Cancelo']['seasonStatistics']['statistics']; print('Cancelo dribbledPast', c['dribbledPast'], 'min', c['minutesPlayed'], P['João Cancelo']['seasonStatistics']['season'])
d = P['Rubén Díez']['seasonStatistics']['statistics']
print('Diez possessionLost', d['possessionLost'], 'p90 %.3f' % (d['possessionLost'] / d['minutesPlayed'] * 90), 'KP p90 %.3f' % (d['keyPasses'] / d['minutesPlayed'] * 90),
      'totalPasses', d.get('totalPasses'), 'inaccuratePasses', d.get('inaccuratePasses'), 'crosses', d.get('totalCross'), d.get('accurateCrosses'),
      'dribbles fail?', d.get('successfulDribbles'), d.get('dribbleAttempts') if 'dribbleAttempts' in d else None)
barca = [(n, it['seasonStatistics']['statistics']) for n, it in P.items() if it.get('team') == 'FC Barcelona']
print('Barca players pulled', len(barca), sorted(((s['goals'] or 0) / s['minutesPlayed'] * 90, n) for n, s in barca if s.get('minutesPlayed'))[-2:])
ms = load('match-h2h-pregameForm-managers-teamStreaks-lineups.json')['items'][0]
H = sorted([e for e in ms['headToHeadMatches'] if e['statusType'] == 'finished'], key=lambda e: e['startTimestamp'])
print('H2H finished', len(H), 'first', H[0]['startTime'][:10])
import datetime as dt
print('14 Dec 2026 is', dt.date(2026, 12, 14).strftime('%A'))
