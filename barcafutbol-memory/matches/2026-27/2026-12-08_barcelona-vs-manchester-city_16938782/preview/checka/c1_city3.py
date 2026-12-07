import json,os
R=os.path.join(os.path.dirname(__file__),'..','..','raw')
city_side={'16363664':'away','16363689':'home','16363700':'away'}
tot=dict(xg=0,oxg=0,big=0,obig=0)
for mid,side in city_side.items():
    it=json.load(open(f'{R}/city-match-{mid}-statistics-incidents-shotmap-momentum.json'))['items'][0]
    allp=[p for p in it['statistics'] if p['period']=='ALL'][0]
    vals={}
    for g in allp['groups']:
        for s in g['statisticsItems']:
            vals[s['key']]=(s.get('homeValue'),s.get('awayValue'),s.get('home'),s.get('away'))
    o='home' if side=='away' else 'away'
    gi=lambda k,sd: vals[k][0] if sd=='home' else vals[k][1]
    print(mid,side,'poss',gi('ballPossession',side),'xG',gi('expectedGoals',side),'oppxG',gi('expectedGoals',o),'big',gi('bigChanceCreated',side),'oppbig',gi('bigChanceCreated',o),'shots',gi('totalShotsOnGoal',side))
    tot['xg']+=gi('expectedGoals',side);tot['oxg']+=gi('expectedGoals',o);tot['big']+=gi('bigChanceCreated',side);tot['obig']+=gi('bigChanceCreated',o)
    # shotmap
    sm=it['shotmap']; ish = (side=='home')
    cs=[s for s in sm if s['isHome']==ish]
    print('  city shots in shotmap',len(cs),'xg sum',round(sum(s.get('xg',0) or 0 for s in cs),3))
    for nm in ['Erling Haaland','Enzo Fernández']:
        ps=[s for s in cs if s['player']['name']==nm]
        print('  ',nm,len(ps),'goals',sum(1 for s in ps if s['shotType']=='goal'),'xg',round(sum(s.get('xg',0) or 0 for s in ps),3),[(s['shotType'],s.get('situation'),s.get('bodyPart'),s.get('xg')) for s in ps])
print({k:round(v,2) for k,v in tot.items()})
