import json,glob
R='raw/'
seen=set()
for f in sorted(glob.glob(R+'match-1*details*')):
    for m in json.load(open(f))['items']:
        print('\n##',m['id'],m['startTime'],m['round'],m['homeTeam'],m['homeScore'],m['awayScore'],m['awayTeam'],m.get('homeFormation'),m.get('awayFormation'),'venue',m.get('venue'),'att',m.get('attendance'))
        for i in m['incidents']:
            t=i.get('incidentType')
            if t in('goal','card','penaltyShot','inGamePenalty','varDecision'): print(' ',t,i.get('incidentClass'),i.get('time'),i.get('addedTime'),'H' if i.get('isHome') else 'A',(i.get('player') or {}).get('name'),'<-',(i.get('assist1') or {}).get('name'),i.get('reason'),i.get('homeScore'),i.get('awayScore'))
        al=[s for s in m['statistics'] if s['period']=='ALL'][0]
        for g in al['groups']:
            for s in g['statisticsItems']:
                if s['key'] in('ballPossession','expectedGoals','bigChanceCreated','totalShotsOnGoal','shotsOnGoal','goalkeeperSaves'): print('   ',s['key'],s['home'],s['away'],end=';')
for f in sorted(glob.glob(R+'match-1*lineups-av*')):
    for m in json.load(open(f))['items']:
        print('\n##',m['id'],[(s,m['lineups'][s].get('formation')) for s in('home','away')])
        for s in('home','away'):
            pl=m['lineups'][s]['players']
            r=sorted([((p.get('statistics') or {}).get('rating') or 0,p['player']['name'],(p['statistics'].get('minutesPlayed') if p.get('statistics') else None),p.get('position'),(p.get('statistics')or{}).get('saves')) for p in pl],reverse=True)
            print(s,r[:16])
            ap={x['player']['name']:(round(x['averageX']),round(x['averageY'])) for x in m['averagePositions'][s]}
            if any('Fortu' in q[1] or 'Roberto Fern' in q[1] for q in r): print('  AP',{p['player']['name']:ap.get(p['player']['name']) for p in pl if not p.get('substitute')})
