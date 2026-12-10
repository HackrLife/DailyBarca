"""Checker A: player stats, per-90s, percentiles (charts 08, 09, 10, 12, 13). Raw only."""
import json, os, glob
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
P = {}
for f in sorted(glob.glob(os.path.join(B, 'raw', 'players-profile-attributes-characteristics-seasonStatistics-offset*.json'))):
    for it in json.load(open(f))['items']:
        P.setdefault(it['id'], it)
print('== players loaded:', len(P))
for pid, it in P.items():
    ss = it['seasonStatistics']
    s = ss['statistics']
    print(f"  {pid:<8} {it['name']:<22} team {it.get('team')} age {it.get('age')} pos {it.get('position')} | {ss['season']} apps {s.get('appearances')} min {s.get('minutesPlayed')} G {s.get('goals')} A {s.get('assists')} xG {s.get('expectedGoals')} rating {round(s.get('rating') or 0,2)}")

def st(pid): return P[pid]['seasonStatistics']['statistics']
def p90(pid, k):
    s = st(pid)
    v = (s['goals'] - s['expectedGoals']) if k == 'g-xg' else s[k]
    return v / s['minutesPlayed'] * 90

NINO, CHU, LAR, PAB = 1402927, 1913386, 1002405, 927066
RAP, FER, GOR, ADE, JES = 831005, 1153270, 914902, 940054, 794839
CUB, RODRI = 1402913, 827606
SET = [NINO, CHU, LAR, PAB, RAP, FER, GOR, ADE, JES]
print('== set minutes:', {P[p]['name']: st(p)['minutesPlayed'] for p in SET})
print('   other pulled players minutes:', {P[p]['name']: st(p)['minutesPlayed'] for p in P if p not in SET})

print('== Niño facts')
s = st(NINO)
for k in ['goals', 'minutesPlayed', 'expectedGoals', 'shotsOnTarget', 'totalShots', 'aerialDuelsWon', 'aerialLost', 'aerialDuelsWonPercentage', 'keyPasses', 'appearances']:
    print('  ', k, s[k])
print('   age', P[NINO]['age'], 'dob', P[NINO].get('dateOfBirth'))

print('== Pizza (percentile = (below + 0.5*equal)/8*100)')
for lab, k in [('Goals', 'goals'), ('xG', 'expectedGoals'), ('Shots', 'totalShots'), ('Shots on target', 'shotsOnTarget'), ('Box touches', 'touchesInOppBox'), ('Aerials won', 'aerialDuelsWon'), ('Key passes', 'keyPasses'), ('Dribbles', 'successfulDribbles'), ('Goals minus xG', 'g-xg')]:
    vals = {p: p90(p, k) for p in SET}
    n = vals[NINO]
    below = sum(1 for p in SET if p != NINO and vals[p] < n - 1e-12)
    eq = sum(1 for p in SET if p != NINO and abs(vals[p] - n) <= 1e-12)
    pct = (below + 0.5 * eq) / 8 * 100
    band = '70+' if pct >= 70 else ('50-69' if pct >= 50 else '<50')
    order = sorted(vals.items(), key=lambda x: -x[1])
    print(f'  {lab:<16} Niño {n:.3f} pct {pct:.1f} [{band}]  rank order: ' + ', '.join(f'{P[p]["name"].split()[-1]} {v:.2f}' for p, v in order))

def matrix(title, ids, keys):
    print(f'== {title}')
    for p in ids:
        print(f"  {P[p]['name']:<18} ({st(p)['minutesPlayed']}') " + ' | '.join(f'{lab} {p90(p, k):.2f}' for lab, k in keys))
    for lab, k in keys:
        best = max(ids, key=lambda p: p90(p, k))
        print(f'    leader {lab}: {P[best]["name"]}')
matrix('Málaga matrix (chart 09)', [NINO, CHU, LAR, PAB], [('G', 'goals'), ('xG', 'expectedGoals'), ('SoT', 'shotsOnTarget'), ('BoxT', 'touchesInOppBox'), ('KP', 'keyPasses'), ('xA', 'expectedAssists'), ('Drb', 'successfulDribbles'), ('Tkl', 'tackles'), ('Aer', 'aerialDuelsWon')])
matrix('Barça matrix (chart 10)', [RAP, FER, GOR, ADE, JES], [('G', 'goals'), ('xG', 'expectedGoals'), ('xA', 'expectedAssists'), ('KP', 'keyPasses'), ('SoT', 'shotsOnTarget'), ('BoxT', 'touchesInOppBox'), ('Drb', 'successfulDribbles'), ('BCM', 'bigChancesMissed')])
print('   Cajuste minutes:', st(857671)['minutesPlayed'])
for p in [LAR, RAP, FER, ADE, CHU, PAB]:
    s = st(p)
    print(f"  {P[p]['name']}: goals {s['goals']} assists {s['assists']} min {s['minutesPlayed']} xG {s['expectedGoals']} dribbles {s['successfulDribbles']} tackles {s['tackles']} BCM {s['bigChancesMissed']} keyPasses {s['keyPasses']} apps {s['appearances']}")

print('== Niño v Cubarsí (chart 12)')
for lab, k in [('G', 'goals'), ('SoT', 'shotsOnTarget'), ('BoxT', 'touchesInOppBox'), ('xG', 'expectedGoals'), ('Aer', 'aerialDuelsWon')]:
    print(f'  Niño {lab} {p90(NINO, k):.2f}')
for lab, k in [('Int', 'interceptions'), ('Tkl', 'tackles'), ('Clr', 'clearances'), ('Rec', 'ballRecovery'), ('Aer', 'aerialDuelsWon')]:
    print(f'  Cubarsí {lab} {p90(CUB, k):.2f}')
for p in [NINO, CUB]:
    s = st(p)
    w, l = s['aerialDuelsWon'], s['aerialLost']
    print(f"  {P[p]['name']} aerials {w}/{w+l} = {w/(w+l)*100:.1f}% (raw pct {s['aerialDuelsWonPercentage']}) min {s['minutesPlayed']}")

print('== Rodri v Pablo Martínez (chart 13)')
for lab, k in [('KP', 'keyPasses'), ('xA', 'expectedAssists'), ('F3', 'accurateFinalThirdPasses'), ('Pass', 'accuratePasses'), ('Rec', 'ballRecovery'), ('Tkl', 'tackles'), ('Int', 'interceptions'), ('Lost', 'possessionLost')]:
    print(f'  {lab:<5} Rodri {p90(RODRI, k):.3f}  Pablo {p90(PAB, k):.3f}')
print('  Rodri pass %', st(RODRI)['accuratePassesPercentage'], 'min', st(RODRI)['minutesPlayed'], ' Pablo min', st(PAB)['minutesPlayed'])
