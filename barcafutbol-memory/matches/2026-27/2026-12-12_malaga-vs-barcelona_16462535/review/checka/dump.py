import json,datetime
R='raw/review/'
m=json.load(open(R+'meta.json'))['items'][0]
print(datetime.datetime.utcfromtimestamp(m['startTimestamp']))
s=json.load(open(R+'statistics-incidents-lineups.json'))['items'][0]
for p in s['statistics']:
    print('PERIOD',p['period'])
    for g in p['groups']:
        for i in g['statisticsItems']:
            print(f"  {i['key']:35s} m={i.get('homeValue')} b={i.get('awayValue')}  [{i.get('home')} | {i.get('away')}]")
print('INCIDENTS')
for inc in s['incidents']:
    d={k:v for k,v in inc.items() if k not in('footballPassingNetworkAction',)}
    for k in ('player','playerIn','playerOut','assist1','assist2'):
        if k in d and isinstance(d[k],dict): d[k]=d[k].get('name')
    print(json.dumps(d,ensure_ascii=False))
    if 'footballPassingNetworkAction' in inc:
        for a in inc['footballPassingNetworkAction']:
            print('     ',a.get('player',{}).get('name'),a.get('eventType'),a.get('bodyPart'),a.get('isAssist'),a.get('playerCoordinates'),a.get('passEndCoordinates'),a.get('xg'),a.get('xgot'))
