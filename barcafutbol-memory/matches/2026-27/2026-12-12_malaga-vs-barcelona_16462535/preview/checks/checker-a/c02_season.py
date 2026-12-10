"""Checker A: season profiles (chart 03), goal timing (chart 04), table xG (chart 01). Raw only."""
import json, os
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
R = lambda p: json.load(open(os.path.join(B, 'raw', p)))['items']
for tid, nm in [(2817, 'Barça'), (2830, 'Málaga')]:
    ss = R(f'team-{tid}-seasonStatistics-squad.json')[0]['seasonStatistics']
    st, rk = ss['statistics'], ss['ranks']
    n = st['matches']
    print(f'== {nm} ({ss["season"]}, {n} matches)')
    for k in ['goalsScored', 'expectedGoals', 'shots', 'bigChances', 'successfulDribbles', 'goalsConceded', 'shotsAgainst', 'bigChancesAgainst']:
        r = rk.get(k, {})
        print(f'  {k:<22} total {st[k]:<9} per game {st[k]/n:.3f}  rank {r.get("rank")} of {r.get("of")}')
    print(f'  averageBallPossession {st["averageBallPossession"]} rank {rk.get("averageBallPossession")}')
    print(f'  goalsPrevented {st["goalsPrevented"]}  errorsLeadingToGoal {st["errorsLeadingToGoal"]}')
    od = [g for g in ss['goalDistributions'] if g['type'] == 'overall'][0]
    blk = [(p['periodStart'], p['periodEnd'], p['scoredGoals'], p['concededGoals']) for p in od['periods']]
    print('  goal blocks (start,end,scored,conceded):', blk, 'totals', sum(b[2] for b in blk), sum(b[3] for b in blk))
    print('  scored 16-45:', sum(b[2] for b in blk if 16 <= b[0] <= 31), ' conceded 16-45:', sum(b[3] for b in blk if 16 <= b[0] <= 31),
          ' conceded 76-90:', sum(b[3] for b in blk if b[0] == 76))
