"""Checker A, part 4: player season stats, per-90s, shares. Reads raw/ only; own code."""
import json, os
R = os.path.join(os.path.dirname(__file__), '../../../raw')
def load(f): return json.load(open(os.path.join(R, f)))

P = {}
for f in ('players-profile-attributes-characteristics-seasonStatistics-offset0-9.json',
          'players-profile-attributes-characteristics-seasonStatistics-offset9-8.json'):
    for it in load(f)['items']:
        P[it['id']] = it
X = {}
for it in load('zaragoza-extra-players-seasonStatistics-subset.json')['items']:
    st = {k.split('.')[-1]: v for k, v in it.items() if k.startswith('seasonStatistics.statistics.')}
    X[it['id']] = dict(name=it['name'], team=it['team'], age=it['age'], position=it['position'],
                       season=it['seasonStatistics.season'], s=st)

def p90(v, m): return None if v is None or not m else v / m * 90

print('=== profiled players')
for pid, it in P.items():
    ss = it.get('seasonStatistics') or {}
    s = ss.get('statistics') or {}
    print(pid, it['name'], '| team', it.get('team'), '| age', it.get('age'), 'h', it.get('height'), 'pos', it.get('position'),
          '| season', ss.get('season'), '| apps', s.get('appearances'), 'starts', s.get('matchesStarted'), 'min', s.get('minutesPlayed'),
          'G', s.get('goals'), 'A', s.get('assists'), 'pen', s.get('penaltyGoals'), 'xG', s.get('expectedGoals'), 'shots', s.get('totalShots'),
          'KP', s.get('keyPasses'), 'CS', s.get('cleanSheet'), 'saves', s.get('saves'))
print('=== extra subset')
for pid, d in X.items():
    print(pid, d['name'], d['team'], d['age'], d['position'], d['season'], d['s'])

def S(pid):
    if pid in P: return P[pid]['seasonStatistics']['statistics']
    return X[pid]['s']

ids = {n: pid for pid, n in [(k, v['name']) for k, v in P.items()] + [(k, v['name']) for k, v in X.items()]}
def show(name, keys):
    s = S(ids[name]); m = s['minutesPlayed']
    print('  %-18s min %s | ' % (name, m) + ', '.join('%s %s (p90 %.2f)' % (k, s.get(k), p90(s.get(k), m)) if s.get(k) is not None else '%s NA' % k for k in keys))

print('\n=== article per-90 claims')
show('Pau Sans', ['totalShots', 'goals', 'penaltyGoals', 'touchesInOppBox', 'wasFouled', 'aerialDuelsWon', 'aerialLost'])
show('Eduardo Espiau', ['goals', 'totalShots', 'expectedGoals'])
show('Jaume Jardí', ['goals', 'assists', 'totalShots', 'keyPasses', 'penaltyGoals', 'expectedAssists', 'bigChancesCreated'])
show('Rubén Díez', ['goals', 'assists', 'keyPasses', 'totalCross', 'accurateCrosses', 'ballRecovery', 'possessionLost', 'expectedAssists'])
show('Gavi', ['keyPasses', 'ballRecovery', 'possessionLost', 'tackles', 'accuratePasses', 'accurateFinalThirdPasses'])
show('Gabriel Jesus', ['goals', 'expectedGoals', 'appearances', 'matchesStarted'])
show('Dani Olmo', ['keyPasses', 'assists', 'expectedAssists'])
show('Anthony Gordon', ['goals', 'assists', 'shotsOnTarget', 'touchesInOppBox'])
show('João Cancelo', ['dribbledPast', 'ballRecovery', 'tackles', 'interceptions'])
show('Alejandro Balde', ['dribbledPast'])
show('Gerard Martín', ['clearances', 'aerialDuelsWon', 'aerialLost', 'aerialDuelsWonPercentage'])
show('Sem Westerveld', ['cleanSheet', 'saves', 'appearances'])
for nm in ('Pau Sans', 'Gerard Martín'):
    s = S(ids[nm]); w = s.get('aerialDuelsWon'); l = s.get('aerialLost'); pct = s.get('aerialDuelsWonPercentage')
    tot = (w + l) if (w is not None and l is not None) else (round(w * 100 / pct) if pct else None)
    print('  aerial', nm, 'won', w, 'lost', l, 'pct', pct, 'total', tot)
dz = S(ids['Diego González']); print('  Diego González goals', dz.get('goals'), 'headed', dz.get('headedGoals'))
dz = P[ids['Rubén Díez']]; print('  Díez age', dz['age'], 'height', dz['height'])
hz = P[ids['Ander Herrera']]; print('  Herrera age', hz['age'], 'dob', hz.get('dateOfBirth'))
print('  Espiau age', X[ids['Eduardo Espiau']]['age'])

# Best goals among Zaragoza players pulled
zar = [(pid, (P[pid]['name'] if pid in P else X[pid]['name'])) for pid in list(P) + list(X)
       if ((P[pid].get('team') if pid in P else X[pid]['team']) or '') .startswith('Real Zaragoza') or (pid in P and P[pid].get('teamId') == 2815)]
print('\n=== Zaragoza players pulled, goals desc')
for pid, nm in sorted(zar, key=lambda t: -(S(t[0]).get('goals') or 0)):
    s = S(pid); print('  %-20s G %s A %s min %s' % (nm, s.get('goals'), s.get('assists'), s.get('minutesPlayed')))

# Gabriel Jesus "best finishing rate in the squad": goals p90 among Barca players pulled
print('\n=== Barca players pulled goals p90')
for pid, it in P.items():
    if it.get('teamId') == 2817 or it.get('team') == 'FC Barcelona':
        s = it['seasonStatistics']['statistics'] if it.get('seasonStatistics') else {}
        if s.get('minutesPlayed'):
            print('  %-20s G %s min %s p90 %.2f conv%% %s season %s' % (it['name'], s.get('goals'), s['minutesPlayed'], p90(s.get('goals') or 0, s['minutesPlayed']),
                  s.get('goalConversionPercentage'), it['seasonStatistics']['season']))
