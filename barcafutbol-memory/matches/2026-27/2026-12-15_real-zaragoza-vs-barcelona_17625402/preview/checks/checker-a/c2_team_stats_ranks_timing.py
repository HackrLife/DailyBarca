"""Checker A, part 2: team season stats, rank direction tests, goal timing. Reads raw/ only."""
import json, os, datetime as dt
R = os.path.join(os.path.dirname(__file__), '../../../raw')
def load(f): return json.load(open(os.path.join(R, f)))

z = load('team-2815-seasonStatistics-squad.json')['items'][0]['seasonStatistics']
b = load('team-2817-seasonStatistics-squad.json')['items'][0]['seasonStatistics']
print('ZAR season', z['season'], 'BAR season', b['season'])
for k in ['averageBallPossession', 'accuratePasses', 'shots', 'shotsOnTarget', 'keyPasses', 'cleanSheets', 'goalsConceded',
          'goalsScored', 'tackles', 'clearances', 'defensiveContributions', 'expectedGoals', 'interceptions']:
    print(' ZAR rank', k, z['ranks'].get(k))
print(' BAR possession', b['ranks']['averageBallPossession'], 'defContrib', b['ranks']['defensiveContributions'])

# Rank direction test from standings (all 40 PF teams)
T = {t['id']: t for t in load('teams-standings-lastMatches.json')['items']}
rows = []
for tab in T[2815]['standings']['tables']:
    if tab.get('type') == 'total': rows += tab['rows']
print('n PF teams', len(rows))
ga = sorted(r['scoresAgainst'] for r in rows); gf = sorted((r['scoresFor'] for r in rows), reverse=True)
print(' GA sorted asc first 5', ga[:5], '-> Zaragoza 13 position (fewest=1):', 1 + sum(1 for v in ga if v < 13))
print(' GF sorted desc first 5', gf[:5], '-> Zaragoza 31 position (most=1):', 1 + sum(1 for v in gf if v > 31))
print(' teams with GA<13:', [(r['team']['name'], r['scoresAgainst']) for r in rows if r['scoresAgainst'] < 13])
print(' teams with GA==13:', [(r['team']['name'], r['scoresAgainst']) for r in rows if r['scoresAgainst'] == 13])
# Barca LaLiga GA rank 4 check
lrows = [r for tab in T[2817]['standings']['tables'] if tab.get('type') == 'total' for r in tab['rows']]
print(' LaLiga GA asc', sorted((r['scoresAgainst'], r['team']['name']) for r in lrows)[:5], 'BAR GA rank given', b['ranks']['goalsConceded'])

# Goal timing
def gd(s, typ='overall'):
    return [x for x in s['goalDistributions'] if x['type'] == typ][0]
for name, s in (('ZAR', z), ('BAR', b)):
    g = gd(s); p = g['periods']
    sc = [x['scoredGoals'] for x in p]; cc = [x['concededGoals'] for x in p]
    print(name, 'matches', g['matches'], 'scored by block', sc, sum(sc), 'conceded', cc, sum(cc),
          '1H scored', sum(sc[:3]), '2H scored', sum(sc[3:]), '76-90', sc[5], cc[5], 'share 76-90 scored %.1f%%' % (100 * sc[5] / sum(sc)))
print('Spain local kickoff', dt.datetime(2026, 12, 15, 20, 0) + dt.timedelta(hours=1), 'weekday', dt.date(2026, 12, 15).strftime('%A'),
      'Castilla date', dt.date(2026, 12, 12).strftime('%A'))
