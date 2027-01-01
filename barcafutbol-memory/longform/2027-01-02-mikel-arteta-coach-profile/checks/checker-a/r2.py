import json,re
J=lambda f:json.load(open('raw/'+f))['items']
i=J('arsenal-pl2526.json')[0];R=i['standings']['tables'][0]['rows'];s=i['seasonStatistics']['statistics']
a=[r for r in R if r['team']['id']==42][0]
print('25/26 rows',len(R),'fewest conceded',sorted((r['scoresAgainst'],r['team']['name']) for r in R)[:3],'xGA',sorted((r.get('expectedGoalsAgainst') or 99,r['team']['name']) for r in R)[:3])
print('xG/xGA/shots against pm',a['expectedGoals']/38,a['expectedGoalsAgainst']/38,s['shotsAgainst']/s['matches'])
T=[x for x in J('r0201-standings-fcb-ars.json') if x['id']==42][0]['standings']['tables'][0]['rows']
print('GD',sorted((r['scoresFor']-r['scoresAgainst'],r['position'],r['team']['name']) for r in T)[::-1][:4])
for f in('2223','2324'):
    r=[r for r in J(f'arsenal-pl{f}.json')[0]['standings']['tables'][0]['rows']];print(f,sorted((x['scoresFor'],x['team']['name']) for x in r)[::-1][:3],sorted((x['scoresAgainst'],x['team']['name']) for x in r)[:3])
P=J('r0201-arsenal-playerStatistics.json')[0]['playerStatistics']
print('xA90 450+',sorted(((round(p['statistics']['expectedAssists']*90/p['statistics']['minutesPlayed'],3),p['player']['name']) for p in P if p['statistics']['minutesPlayed']>=450),reverse=True)[:8])
print('key passes total',sorted(((p['statistics']['keyPasses'],p['player']['name']) for p in P),reverse=True)[:5])
u={x['name']:x['seasonStatistics']['statistics']['offsidesAgainst'] for x in J('r0201-ucl-seasonstats-ars-fcb.json')};print('UCL offsides',u)
m=[x for x in J('arsenal-matchlist.json') if x['id']==16248427];print('Shield',[x.get('venue') for x in m])
L=lambda f:set(re.findall(r'\]\((http[^)]+)\)',open(f).read()));print('links new/gone',L('draft.md')-L('checks/draft-r0.md'),L('checks/draft-r0.md')-L('draft.md'))
Q=lambda f:set(re.findall(r'"([^"]+)"',open(f).read()));print('quotes new/gone',Q('draft.md')-Q('checks/draft-r0.md'),Q('checks/draft-r0.md')-Q('draft.md'))
