import json,re,os
B=os.path.join(os.path.dirname(__file__),'..','..')
L=lambda p: json.load(open(f'{B}/raw/{p}'))
draft=open(f'{B}/preview/draft.md').read()
prose=re.sub(r'<!--.*?-->','',draft,flags=re.S)
thread=open(f'{B}/preview/thread.md').read()
ok=0;bad=[]
def chk(label,cond):
    global ok
    if cond: ok+=1
    else: bad.append(label)
meta=L('meta.json')['items'][0]; fm=L('fresh-match-meta-referee.json')['items'][0]
chk('event id',meta['id']==16938782==fm['id']); chk('ts',meta['startTimestamp']==fm['startTimestamp']==1796760000)
chk('referee', fm['referee']=='Clement Turpin' and 'Clement Turpin will referee' in prose)
chk('lineups unconfirmed', fm['lineupsConfirmed'] is False and 'No line-ups have been confirmed' in prose)
fl=L('fresh-match-lineups.json')['items'][0]['lineups']
mp={m['player']['name']:(m['type'],m['description']) for m in fl['home']['missingPlayers']}
for n in ['Lamine Yamal','Pedri','João Cancelo']: chk('muscle '+n, mp[n]==('missing','Muscle Injury'))
chk('dejong',mp['Frenkie de Jong']==('missing','Calf Injury')); chk('abdel',mp['Hamza Abdelkarim']==('missing','Thigh Injury'))
chk('espart',mp['Xavi Espart']==('missing','Ankle Injury')); chk('pesquer',mp['Jordi Pesquer']==('missing','national_team'))
chk('christensen',mp['Andreas Christensen']==('doubtful','Physical Discomfort')); chk('bernal',mp['Marc Bernal']==('doubtful','Physical Discomfort'))
chk('city none', fl['away']['missingPlayers']==[])
old={m['player']['name']:m['type'] for m in L('lineups.json')['items'][0]['lineups']['home']['missingPlayers']}
chk('bernal was missing in old pull', old['Marc Bernal']=='missing')
sq=[p for p in L('fresh-team-2817-squad.json')['items'][0]['squad']]
bern=[ (p.get('player',p).get('injury') or {}).get('status') for p in sq if p.get('player',p)['name']=='Marc Bernal']
print('fresh squad Bernal injury status:',bern)
bard=[ (p.get('player',p).get('injury') or {}).get('reason') for p in sq if p.get('player',p)['name']=='Roony Bardghji']
chk('bardghji', bard==['Cruciate Ligament Injury'])
csq=L('fresh-team-17-squad.json')['items'][0]['squad']
chk('city squad no injuries', not any(p.get('player',p).get('injury') for p in csq))
# Anderson
inc=L('city-match-16363689-statistics-incidents-shotmap-momentum.json')['items'][0]['incidents']
a=[i for i in inc if i.get('incidentType')=='substitution' and (i.get('playerOut') or {}).get('name')=='Elliot Anderson']
chk('anderson off injured 75', a and a[0]['time']==75 and a[0]['injury'])
lu=L('city-match-16363700-lineups-averagePositions.json')['items'][0]
an=[p for p in lu['lineups']['away']['players'] if p['player']['name']=='Elliot Anderson'][0]
chk('anderson 90 brentford', an['statistics']['minutesPlayed']==90)
ap={p['player']['name']:p for p in lu['averagePositions']['away']}
chk('enzo ahead', ap['Enzo Fernández']['averageX']>ap['Erling Haaland']['averageX'])
# Semenyo starts
st={}
for mid,side in [('16363664','away'),('16363689','home'),('16363700','away')]:
    pl=L(f'city-match-{mid}-lineups-averagePositions.json')['items'][0]['lineups'][side]['players']
    s=[p for p in pl if p['player']['name']=='Antoine Semenyo']
    st[mid]= (not s[0].get('substitute')) if s else None
print('Semenyo started:',st)
chk('semenyo', st['16363700'] is True and not st['16363664'] and not st['16363689'])
# goal timing claims
gd=L('team-2817-seasonStatistics.json')['items'][0]['seasonStatistics']['goalDistributions'][0]['periods']
cg=L('team-17-seasonStatistics.json')['items'][0]['seasonStatistics']['goalDistributions'][0]['periods']
chk('barca 6 of 18 after 75', gd[5]['concededGoals']==6 and sum(p['concededGoals'] for p in gd)==18 and 'a third of the total' in prose)
chk('city 8 46-60, 5 after 75', cg[3]['scoredGoals']==8 and cg[5]['scoredGoals']==5)
chk('city 8 of 17 first 30', cg[0]['concededGoals']+cg[1]['concededGoals']==8 and sum(p['concededGoals'] for p in cg)==17)
# managers
chk('manager duel', L('headToHead.json')['items'][0]['headToHead']['managerDuel']=={'homeWins':0,'awayWins':1,'draws':0})
# aerials per 90
u={it['id']:it['seasonStatistics']['statistics'] for it in L('players-seasonStatistics-ucl-96518.json')['items']}
chk('haaland 2 p90', u[839956]['aerialDuelsWon']/360*90==2.0); chk('cub 1.75 p90', u[1402913]['aerialDuelsWon']/360*90==1.75)
chk('no sofascore in prose', 'sofascore' not in prose.lower()); chk('no statsdex', 'statsdex' not in (draft+thread).lower()); chk('no llc','hackrlife media' not in (draft+thread).lower())
# thread counts
posts=re.split(r'^## Post (\d)/5 · (\d+) chars.*$',thread,flags=re.M)
for i in range(1,len(posts),3):
    chk(f'post {posts[i]} len', len(posts[i+2].strip())==int(posts[i+1]))
    print('post',posts[i],posts[i+1],len(posts[i+2].strip()))
# any src citing summary file
print('summary-file traces:',[m for m in re.findall(r'<!--(.*?)-->',draft,flags=re.S) if 'fresh-fresh' in m])
print('OK',ok,'BAD',bad)
