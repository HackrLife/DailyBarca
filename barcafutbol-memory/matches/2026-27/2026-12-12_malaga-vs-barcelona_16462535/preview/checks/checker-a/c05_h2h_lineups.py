"""Checker A: head-to-head (chart 11), predicted XIs and absences (chart 14), refresh vs older. Raw only."""
import json, os
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
R = lambda p: json.load(open(os.path.join(B, 'raw', p)))['items']
h = R('headToHead-matches-matchContext.json')[0]
print('== teamDuel', h['headToHead'].get('teamDuel'), ' managerDuel', h['headToHead'].get('managerDuel'))
hm = h['headToHeadMatches']
hm = hm if isinstance(hm, list) else hm.get('events', hm)
print('   headToHeadMatches n =', len(hm))
fin = sorted([e for e in hm if e.get('statusType') == 'finished'], key=lambda e: e['startTimestamp'])
other = [e for e in hm if e.get('statusType') != 'finished']
bw = mw = d = bg = mg = 0
for e in fin:
    hs, as_ = e['homeScore'], e['awayScore']
    hs = hs if isinstance(hs, int) else hs.get('display')
    as_ = as_ if isinstance(as_, int) else as_.get('display')
    barca_home = e['homeTeamId'] == 2817
    b, m = (hs, as_) if barca_home else (as_, hs)
    bg += b; mg += m
    r = 'D' if b == m else ('B' if b > m else 'M')
    bw += r == 'B'; mw += r == 'M'; d += r == 'D'
    print(f"   {e['startTime'][:10]} {e.get('uniqueTournament') or e.get('tournament')}: {e['homeTeam']} {hs}-{as_} {e['awayTeam']}  [{r}] id {e['id']}")
print(f'   finished {len(fin)}: Barça {bw} Málaga {mw} draws {d}; goals Barça {bg} Málaga {mg}; total {bg+mg}')
print('   not finished:', [(e['startTime'][:10], e['homeTeam'], e['awayTeam'], e.get('round'), e.get('statusType')) for e in other])

def lu(path):
    return R(path)[0]['lineups']
old, new = lu('lineups-headToHeadMatches.json'), lu('refresh-2026-12-11-lineups.json')
for tag, L in [('OLD (run 1, 9 Dec)', old), ('REFRESH (run 5, 10 Dec 23:37 UTC)', new)]:
    print(f'== {tag} confirmed={L.get("confirmed")}')
    for side in ['home', 'away']:
        t = L[side]
        xi = [p['player']['name'] for p in t['players'] if not p['substitute']]
        bench = [p['player']['name'] for p in t['players'] if p['substitute']]
        print(f'  {side} formation {t.get("formation")} XI ({len(xi)}): {"; ".join(xi)}')
        print(f'      bench: {", ".join(bench)}')
        for mp in t.get('missingPlayers', []):
            print(f"      missing: {mp['player']['name']} type={mp.get('type')} reason={mp.get('reason')} desc={mp.get('description')} until={mp.get('expectedEndDate')}")
