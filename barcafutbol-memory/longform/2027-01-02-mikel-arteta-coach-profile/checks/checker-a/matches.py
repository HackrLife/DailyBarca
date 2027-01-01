import json,glob
J=lambda f:json.load(open('raw/'+f))['items']
main={}
for f in glob.glob('raw/match-*-main.json'):
    i=json.load(open(f))['items'][0]; main[i['id']]=i
lin={}
for f in glob.glob('raw/match-*-lineups.json'):
    i=json.load(open(f))['items'][0]; lin[i['id']]=i['lineups']
st={i['id']:i for f in '12' for i in J(f'r0201-match-stats-{f}.json')}
sh={i['id']:i['shotmap'] for f in '12' for i in J(f'r0201-match-shots-{f}.json')}
ids=sorted(main,key=lambda e:main[e].get('startTimestamp') or 0)
fb={'f':0,'a':0}; fbg={'f':0,'a':0}
for e in ids:
    m=main[e];h=m['homeTeam']=='Arsenal' if isinstance(m['homeTeam'],str) else m['homeTeam']['name']=='Arsenal'
    i=st[e]
    print('\n=====',e,i['homeTeam'],i['homeScore'],i['awayScore'],i['awayTeam'],'| mgr',i['homeManager'],i['awayManager'])
    side='home' if h else 'away'
    L=lin[e]
    print('formations',L['home'].get('formation'),L['away'].get('formation'), 'keys',list(L[side])[:8])
    pl=L[side]['players']
    print('XI',[ (p['player']['name'],p.get('position')) for p in pl if not p.get('substitute')])
    for per in i['statistics']:
        if per['period'] in('ALL','1ST'):
            want=('expectedGoals','ballPossession','totalShotsOnGoal','shotsOnGoal','finalThirdEntries','duelWonPercent','errorsLeadToShot','errorsLeadToGoal','bigChanceCreated','groundDuelsPercentage','aerialDuelsPercentage')
            print(per['period'],{x['key']:(x['homeValue'],x['awayValue'],x['name']) for g in per['groups'] for x in g['statisticsItems'] if x['key'] in want})
    for x in sorted(i.get('incidents') or m['incidents'],key=lambda x:(x.get('time') or 0,x.get('addedTime') or 0)):
        t=x['incidentType']
        if t=='goal': print('GOAL',x['time'],x.get('addedTime'),'H' if x['isHome'] else 'A',x['player']['name'],'<-',(x.get('assist1') or {}).get('name'),x['homeScore'],x['awayScore'],x.get('incidentClass'),x.get('from'))
        elif t=='substitution' and x['isHome']==h: print('sub',x['time'],x['playerIn']['name'],'for',x['playerOut']['name'],'inj' if x.get('injury') else '')
    for q in sh[e]:
        k='f' if q['isHome']==h else 'a'
        if q['situation']=='fast-break':
            fb[k]+=1; fbg[k]+=q['shotType']=='goal'
        if q['shotType']=='goal': print('  shot-goal',q['time'],q.get('addedTime'),q['player']['name'],q['situation'],q['bodyPart'],round(q['xg'],3),'ARS' if k=='f' else 'opp')
    print('fb this match',[sum(1 for q in sh[e] if q['situation']=='fast-break' and (q['isHome']==h)==b) for b in(True,False)], 'shots',[sum(1 for q in sh[e] if (q['isHome']==h)==b) for b in(True,False)])
print('FAST BREAK',fb,fbg)
