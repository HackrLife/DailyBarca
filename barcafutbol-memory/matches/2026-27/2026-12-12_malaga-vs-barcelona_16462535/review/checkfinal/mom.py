from load import *
mom=SMF['momentum']; gp=mom['graphPoints'] if isinstance(mom,dict) else mom
print(len(gp), sum(1 for g in gp if g['value']<0), sum(1 for g in gp if g['value']>0), sum(1 for g in gp if g['value']==0))
pos=[(g['minute'],g['value']) for g in gp if g['value']>0]; print(pos)
print(max(pos,key=lambda x:x[1]))
for s in SMF['shotmap']:
    if s['time'] in (63,67): print(s['time'],s.get('goalkeeper',{}).get('name'))
ap=SMF['averagePositions']
for side in ['away','home']:
    for p in ap[side]: print(side,p['player']['name'],round(p['averageX'],1),round(p['averageY'],1))
for i in S['incidents']:
    if i['incidentType']=='goal':
        print(i['time'],i['player']['name'])
        for a in i.get('footballPassingNetworkAction',[]):
            print('   ',a.get('player',{}).get('name'),a.get('eventType'),a.get('bodyPart'),a.get('isAssist'),a.get('playerCoordinates'),a.get('passEndCoordinates'))
