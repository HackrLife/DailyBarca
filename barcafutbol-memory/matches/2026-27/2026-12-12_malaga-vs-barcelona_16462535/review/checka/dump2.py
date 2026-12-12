import json
R='raw/review/'
s=json.load(open(R+'statistics-incidents-lineups.json'))['items'][0]
L=s['lineups']
keys=['minutesPlayed','rating','goals','goalAssist','totalShots','expectedGoals','expectedAssists','keyPass','accuratePass','totalPass','touches','totalTackle','wonTackle','duelWon','duelLost','wonContest','totalContest','progressiveBallCarriesCount','possessionLostCtrl','saves','goalsPrevented','bigChanceCreated','ballRecovery','accurateOppositionHalfPasses']
for side in ('away','home'):
    print('==',side, L[side].get('formation'))
    for p in L[side]['players']:
        st=p.get('statistics',{})
        print(p['player']['name'], p.get('substitute'), p.get('position'), {k:st.get(k) for k in keys if k in st})
    print('missing', [ (x['player']['name'],x.get('type'),x.get('reason')) for x in L[side].get('missingPlayers',[])])
print(sorted(set(k for side in ('away','home') for p in L[side]['players'] for k in p.get('statistics',{}))))
