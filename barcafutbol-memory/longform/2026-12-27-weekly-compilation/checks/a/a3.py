import json,glob,os
# season-stat snapshots, to pin which season key equals the per-match "Big chances" item
fs=['raw/team-seasonStatistics-squad.json']+glob.glob('../../matches/2026-27/*/raw/**/*.json',recursive=True)+glob.glob('../2026-12-*/raw/**/*.json',recursive=True)
def f(o,p=''):
    if isinstance(o,dict):
        if 'bigChancesCreatedAgainst' in o: yield p,o
        for k,v in o.items(): yield from f(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from f(v,p+f'/{i}')
seen=set()
for x in fs:
    try: j=json.load(open(x))
    except Exception: continue
    for p,s in f(j):
        r=[s.get(k) for k in('matches','goalsScored','goalsConceded','bigChances','bigChancesCreated','bigChancesAgainst','bigChancesCreatedAgainst','shots','shotsAgainst')]
        print(x[-95:],p[:40],r)
# stand xGA snapshots for Barça
def g(o):
    if isinstance(o,dict):
        if 'expectedGoalsAgainst' in o and isinstance(o.get('team'),dict) and o['team'].get('id')==2817: yield o
        for v in o.values(): yield from g(v)
    elif isinstance(o,list):
        for v in o: yield from g(v)
for x in fs:
    try: j=json.load(open(x))
    except Exception: continue
    for r in g(j): print('xGA',x[-90:],r.get('matches'),r.get('scoresFor'),r.get('scoresAgainst'),r.get('expectedGoals'),r['expectedGoalsAgainst'])
