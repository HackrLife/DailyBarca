# independent cross-check of the first-14 split: opponents' player rows in the saved lineups
import json,glob,re
t=json.load(open('raw/team-last-next-standings.json'))['items'][0]
ids=[(m['id'],m['homeTeamId']==2817) for m in sorted(t['lastMatches'],key=lambda m:m['startTimestamp']) if m['uniqueTournamentId']==8]
tot={}
for i,h in ids:
    fs=glob.glob(f'../2026-12-16-rodri-vs-marc-bernal/raw/lineups/*{i}.json')or glob.glob(f'../../matches/2026-27/*_{i}/raw/lineups.json')
    if not fs: print(i,'none');continue
    it=json.load(open(fs[0]))['items'][0]
    side=it['lineups']['away' if h else 'home']['players']
    S=[p.get('statistics') or {} for p in side]
    r={k:round(sum(s.get(k) or 0 for s in S),2) for k in('expectedGoals','bigChanceCreated','bigChanceMissed','totalShots','goals')}
    print(i,'first14' if [x[0] for x in ids].index(i)<14 else 'last4',r,list(it.keys()))
print('--- xGA all sources per match (exact player sums)')
import collections
A=collections.defaultdict(dict)
for i,h in ids:
    for f in glob.glob('/home/user/DailyBarca/barcafutbol-memory/**/*.json',recursive=True):
        if str(i) not in f: continue
        try: j=json.load(open(f))
        except Exception: continue
        its=j.get('items',[j]) if isinstance(j,dict) else []
        for it in its:
            if isinstance(it,dict) and isinstance(it.get('lineups'),dict) and it.get('id',i)==i and 'away' in it['lineups']:
                side=it['lineups']['away' if h else 'home']['players']
                A[i][f[45:]]=round(sum((p.get('statistics') or {}).get('expectedGoals') or 0 for p in side),4)
for i,_ in ids: print(i,A[i])
def pick(i): 
    d=A[i]; k=[x for x in d if 'rodri-vs' in x] or list(d); return d[k[0]]
v=[pick(i) for i,_ in ids]; print('sum18',sum(v),'first14',sum(v[:14]),sum(v[:14])/14,'last4',sum(v[14:]),sum(v[14:])/4,'chg',(sum(v[14:])/4)/(sum(v[:14])/14)-1)
print('season total minus last4',(18.7-sum(v[14:]))/14)
