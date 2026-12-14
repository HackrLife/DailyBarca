"""Checker A, part 3: Zaragoza's last three matches (Castilla, Aguilas, Burgos): score, goals, assists, stats, xG, shapes."""
import json, os
R = os.path.join(os.path.dirname(__file__), '../../../raw')
def load(f): return json.load(open(os.path.join(R, f)))

def stats(m, period='ALL'):
    out = {}
    for p in m['statistics'] or []:
        if p['period'] != period: continue
        for g in p['groups']:
            for it in g['statisticsItems']:
                out[it['key']] = (it.get('homeValue'), it.get('awayValue'))
    return out

xg_tot_for = xg_tot_ag = 0; gf_tot = ga_tot = 0
for mid, f in (('16599841', 'zaragoza-match-16599841-details-statistics-incidents-shotmap-momentum.json'),
               ('16599873', 'zaragoza-match-16599873-details-statistics-incidents-shotmap-momentum.json')):
    m = load(f)['items'][0]
    zh = m['homeTeamId'] == 2815
    print('=====', mid, m['startTime'], m['season'], 'round', m['round'], m['homeTeam'], m['homeScore'], '-', m['awayScore'], m['awayTeam'],
          'HT', m['homeScoreHalftime'], m['awayScoreHalftime'], 'form', m['homeFormation'], m['awayFormation'], 'venue', m.get('venue'))
    s = stats(m)
    for k in ('ballPossession', 'expectedGoals', 'bigChanceCreated', 'bigChanceMissed', 'totalShotsOnGoal', 'shotsOnGoal', 'goalkeeperSaves'):
        print('  ', k, s.get(k), '(home, away)')
    for i in m['incidents']:
        if i.get('incidentType') == 'goal':
            print('   GOAL', i.get('time'), i.get('addedTime'), 'home' if i.get('isHome') else 'away', i['player']['name'] if i.get('player') else None,
                  'assist', (i.get('assist1') or {}).get('name'), i.get('incidentClass'))
    xf, xa = s['expectedGoals'] if zh else s['expectedGoals'][::-1]
    xg_tot_for += xf; xg_tot_ag += xa
    gf_tot += m['homeScore'] if zh else m['awayScore']; ga_tot += m['awayScore'] if zh else m['homeScore']

b = load('zaragoza-match-17619885-core-details-statistics.json')['items'][0]
print('===== 17619885', b['startTime'], b['season'], b['round'], b['roundName'], b['homeTeam'], b['homeScore'], b['awayScore'], b['awayTeam'],
      'HT', b['homeScoreHalftime'], b['awayScoreHalftime'], 'shotmap', b['shotmap'] is None, 'form', b.get('homeFormation'))
sb = {}
for p in b['statistics'] or []:
    for g in p['groups']:
        for it in g['statisticsItems']:
            sb.setdefault(p['period'], {})[it['key']] = (it.get('homeValue'), it.get('awayValue'))
print('  Burgos stats keys ALL', list(sb.get('ALL', {}).keys()), sb.get('ALL', {}).get('expectedGoals'))
bx = sb['ALL']['expectedGoals']
xg_tot_for += bx[0]; xg_tot_ag += bx[1]; gf_tot += b['homeScore']; ga_tot += b['awayScore']
print('LAST3 totals xG for %.2f against %.2f, GF %d GA %d' % (xg_tot_for, xg_tot_ag, gf_tot, ga_tot))
tr = load('zaragoza-match-17619885-lineups-incidents-TRANSCRIBED.json')
print('Burgos transcribed goals', tr['goals'])

# lineups + average positions
for mid in ('16599841', '16599873'):
    d = load(f'zaragoza-match-{mid}-lineups-averagePositions.json')['items'][0]
    L = d['lineups']; side = 'home' if mid == '16599873' else 'away'
    print('=====', mid, 'zar side', side, 'formation', L[side].get('formation'), 'confirmed', L.get('confirmed'))
    starters = [p for p in L[side]['players'] if not p.get('substitute')]
    subs = [p for p in L[side]['players'] if p.get('substitute')]
    print('  XI', [(p['player']['name'], p.get('shirtNumber') or p.get('jerseyNumber'), p.get('position'), p.get('captain')) for p in starters])
    print('  bench', [p['player']['name'] for p in subs])
    print('  missing', [(p['player']['name'], p.get('type'), p.get('reason'), p.get('description')) for p in L[side].get('missingPlayers', [])])
    ap = d['averagePositions']
    arr = ap[side] if isinstance(ap, dict) else ap
    for p in arr:
        nm = p['player']['name']
        print('   AP %-22s x=%.1f y=%.1f n=%s' % (nm, p['averageX'], p['averageY'], p.get('pointsCount')))
