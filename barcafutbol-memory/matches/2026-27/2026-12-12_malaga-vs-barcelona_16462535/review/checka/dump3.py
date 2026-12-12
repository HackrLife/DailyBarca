import json
R='raw/review/'
o=json.load(open(R+'shotmap-momentum-averagePositions-bestPlayers.json'))['items'][0]
for s in sorted(o['shotmap'],key=lambda s:(s['time'],s.get('addedTime',0))):
    print(s['isHome'],s['time'],s.get('addedTime'),s['player']['name'],s['shotType'],s.get('situation'),s.get('bodyPart'),s.get('goalMouthLocation'),s.get('xg'),s.get('xgot'),s['playerCoordinates'])
gp=o['momentum']['graphPoints']
print(len(gp)); print(gp)
for side in ('away','home'):
    for p in o['averagePositions'][side]:
        print(side,p['player']['name'],p['averageX'],p['averageY'],p.get('pointsCount'))
print('subs',o['averagePositions'].get('substitutions'))
print(json.dumps(o['bestPlayers'],ensure_ascii=False)[:1500])
