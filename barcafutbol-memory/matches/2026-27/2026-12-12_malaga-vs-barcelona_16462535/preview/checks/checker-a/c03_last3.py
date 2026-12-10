"""Checker A: Málaga last three LaLiga games (charts 05, 06, 07). Raw only."""
import json, os
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
R = lambda p: json.load(open(os.path.join(B, 'raw', p)))['items']
MAL = 2830
tot = dict(mx=0, ox=0, mb=0, ob=0, mg=0, og=0, msh=0, osh=0)
shots_all = {'taken': [], 'conceded': []}
conc_16_45 = 0
for eid in ['16421117', '16421128', '16462511']:
    it = R(f'malaga-match-{eid}-details-statistics-incidents-shotmap-momentum.json')[0]
    lu = R(f'malaga-match-{eid}-lineups-averagePositions.json')[0]
    mh = it['homeTeamId'] == MAL
    side = 'home' if mh else 'away'
    opp = 'away' if mh else 'home'
    st = {}
    for g in [p for p in it['statistics'] if p['period'] == 'ALL'][0]['groups']:
        for s in g['statisticsItems']:
            st.setdefault(s['key'], (s['homeValue'], s['awayValue']))
    gi = lambda k: (st[k][0], st[k][1]) if mh else (st[k][1], st[k][0])
    xg = gi('expectedGoals'); bc = gi('bigChanceCreated'); sh = gi('totalShotsOnGoal'); sot = gi('shotsOnGoal')
    mg, og = (it['homeScore'], it['awayScore']) if mh else (it['awayScore'], it['homeScore'])
    hs = (it['homeScoreHalftime'], it['awayScoreHalftime'])
    goals = [(i['time'], i.get('addedTime'), i.get('player', {}).get('name'), i.get('incidentClass'), i['isHome']) for i in it['incidents'] if i['incidentType'] == 'goal']
    goals.sort(key=lambda g: (g[0], g[1] or 0))
    conc = [g for g in goals if g[4] != mh]
    conc_16_45 += sum(1 for g in conc if 16 <= g[0] <= 45)
    print(f"== {eid} {it['startTime']} R{it['round']} {it['homeTeam']} {it['homeScore']}-{it['awayScore']} {it['awayTeam']} HT {hs}")
    print(f"   Málaga formation (details) {it['homeFormation'] if mh else it['awayFormation']}; lineups formation {lu['lineups'][side].get('formation')}")
    print(f'   xG Mál {xg[0]} v opp {xg[1]}; big chances {bc}; shots {sh}; shots on target {sot}')
    print('   goals:', goals)
    print('   conceded goal minutes:', [g[0] for g in conc])
    for i in it['shotmap']:
        rec = dict(x=i['playerCoordinates']['x'], y=i['playerCoordinates']['y'], xg=i.get('xg'), goal=i['shotType'] == 'goal', eid=eid)
        (shots_all['taken'] if i['isHome'] == mh else shots_all['conceded']).append(rec)
    smx = sum(i.get('xg') or 0 for i in it['shotmap'] if i['isHome'] == mh)
    sox = sum(i.get('xg') or 0 for i in it['shotmap'] if i['isHome'] != mh)
    print(f'   shotmap xG sum Mál {smx:.3f} opp {sox:.3f}; shotmap n Mál {sum(1 for i in it["shotmap"] if i["isHome"]==mh)} opp {sum(1 for i in it["shotmap"] if i["isHome"]!=mh)}')
    starters = [p['player']['name'] for p in lu['lineups'][side]['players'] if not p['substitute']]
    print('   Málaga starters:', starters)
    ap = lu['averagePositions']
    print('   averagePositions keys:', list(ap.keys()) if isinstance(ap, dict) else type(ap))
    tot['mx'] += xg[0]; tot['ox'] += xg[1]; tot['mb'] += bc[0]; tot['ob'] += bc[1]; tot['mg'] += mg; tot['og'] += og; tot['msh'] += sh[0]; tot['osh'] += sh[1]
print('== TOTALS', {k: round(v, 2) for k, v in tot.items()}, ' opp goals 16-45:', conc_16_45)

def inbox(s, depth, ylo, yhi):
    return s['x'] <= depth and ylo <= s['y'] <= yhi
for k, lst in shots_all.items():
    withxg = [s for s in lst if s['xg'] is not None]
    print(f'== shots {k}: all {len(lst)}, with xG {len(withxg)}, xG sum {sum(s["xg"] for s in withxg):.4f}, goals {sum(s["goal"] for s in lst)}')
    for depth, ylo, yhi in [(15.7, 20.35, 79.65), (17, 21, 79), (16.5, 20, 80), (18, 19, 81)]:
        print(f'   inside box (x<={depth}, {ylo}<=y<={yhi}): {sum(inbox(s, depth, ylo, yhi) for s in withxg)}')
    near = sorted([(round(s['x'], 1), round(s['y'], 1)) for s in withxg if 14 <= s['x'] <= 19 or (s['x'] <= 19 and (18 <= s['y'] <= 23 or 77 <= s['y'] <= 82))])
    print('   borderline shots (x,y):', near)

# goal locations (alt text chart 07: "most of the goals from inside the six-yard area and penalty spot")
print('== conceded goal shot locations (x = % of length from goal, y = % width)')
for s in shots_all['conceded']:
    if s['goal']:
        six = s['x'] <= 5.0 and 36.5 <= s['y'] <= 63.5
        spot = abs(s['x'] - 10.5) <= 2.5 and 40 <= s['y'] <= 60
        print(f"   {s['eid']} x {s['x']:.1f} y {s['y']:.1f} xg {s['xg']:.2f} six-yard {six} near-spot(8-13) {spot}")
print('   Málaga goals with xG:', sum(1 for s in shots_all['taken'] if s['goal'] and s['xg'] is not None), ' all shotmap goals:', sum(1 for s in shots_all['taken'] if s['goal']))

print('== chart 06 shirt numbers and avg positions (Málaga starters)')
for eid in ['16421117', '16421128', '16462511']:
    lu = R(f'malaga-match-{eid}-lineups-averagePositions.json')[0]
    it = R(f'malaga-match-{eid}-details-statistics-incidents-shotmap-momentum.json')[0]
    side = 'home' if it['homeTeamId'] == MAL else 'away'
    ap = {p['player']['id']: (round(p['averageX'], 1), round(p['averageY'], 1)) for p in lu['averagePositions'][side] if 'averageX' in p}
    print('  ', eid, [(p['player']['shortName'], p.get('shirtNumber') or p.get('jerseyNumber'), ap.get(p['player']['id'])) for p in lu['lineups'][side]['players'] if not p['substitute']])
