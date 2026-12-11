"""Checker A round 2: box-shot counts from per-match printed statistics (ruling 1). Raw only."""
import json, os
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
R = lambda p: json.load(open(os.path.join(B, 'raw', p)))['items']
t = dict(mi=0, mo=0, oi=0, oo=0, ms=0, os=0)
for eid in ['16421117', '16421128', '16462511']:
    it = R(f'malaga-match-{eid}-details-statistics-incidents-shotmap-momentum.json')[0]
    mh = it['homeTeamId'] == 2830
    st = {}
    for g in [p for p in it['statistics'] if p['period'] == 'ALL'][0]['groups']:
        for s in g['statisticsItems']:
            st.setdefault(s['key'], (s['homeValue'], s['awayValue']))
    g = lambda k: st[k] if mh else st[k][::-1]
    i, o, sh = g('totalShotsInsideBox'), g('totalShotsOutsideBox'), g('totalShotsOnGoal')
    print(eid, 'inside', i, 'outside', o, 'total', sh)
    t['mi'] += i[0]; t['oi'] += i[1]; t['mo'] += o[0]; t['oo'] += o[1]; t['ms'] += sh[0]; t['os'] += sh[1]
print('TOTAL Málaga inside', t['mi'], 'outside', t['mo'], 'of', t['ms'], '| opp inside', t['oi'], 'outside', t['oo'], 'of', t['os'])
# conceded goals within 12.6 m (12.0% of 105 m) of goal line, from shotmap
n = tot = 0
for eid in ['16421117', '16421128', '16462511']:
    it = R(f'malaga-match-{eid}-details-statistics-incidents-shotmap-momentum.json')[0]
    mh = it['homeTeamId'] == 2830
    for s in it['shotmap']:
        if s['isHome'] != mh and s['shotType'] == 'goal':
            tot += 1; n += s['playerCoordinates']['x'] * 1.05 <= 12.6 + 1e-9
print('conceded goals within 12.6 m of goal line:', n, 'of', tot)
