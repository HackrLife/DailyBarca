import json
B='/home/user/DailyBarca/barcafutbol-memory/'
F=B+'longform/2026-12-20-weekly-compilation/'
RS=B+'matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw/'
Z=B+'matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/'
st=json.load(open(F+'raw/standings-TRANSCRIBED.json'))['rows']
b,m=st[0],st[1]
print('gap now',b['points']-m['points'])
pre=json.load(open(RS+'standings-TRANSCRIBED.json'))['total']
print('gap Sat',pre[0]['points']-pre[1]['points'], 'Madrid gained', m['points']-pre[1]['points'], m['matches']-pre[1]['matches'])
print('goals-xG', round(b['scoresFor']-b['expectedGoals'],2), 'conceded-xGA', round(b['scoresAgainst']-b['expectedGoalsAgainst'],2))
print('GD', b['scoresFor']-b['scoresAgainst'], m['scoresFor']-m['scoresAgainst'])
L=json.load(open(RS+'lineups.json'))['items'][0]['lineups']['home']['players']
LZ=json.load(open(Z+'lineups.json'))['lineups']['away']['players']
g=lambda P,n:[p for p in P if p['player']['name']==n][0]['statistics']
e1,e2=g(LZ,'Eric García'),g(L,'Eric García')
a=e1['accuratePass']+e2['accuratePass']; t=e1['totalPass']+e2['totalPass']
print('Eric week passes',a,t,round(100*a/t,2),'touches',e1['touches']+e2['touches'])
r=g(L,'Rodri'); print('Rodri',r['accuratePass'],r['totalPass'],round(100*r['accuratePass']/r['totalPass'],1))
c1,c2=g(LZ,'João Cancelo'),g(L,'João Cancelo'); print('Cancelo mins',c1['minutesPlayed']+c2['minutesPlayed'],'G',c1['goals']+c2['goals'],'A',c1['goalAssist']+c2['goalAssist'])
sm=json.load(open(Z+'shotmap.json'))['shotmap']
print('Zgz after red: home',sum(1 for s in sm if s['time']>66 and s['isHome']),'away',sum(1 for s in sm if s['time']>66 and not s['isHome']),' up to 66: home',sum(1 for s in sm if s['time']<=66 and s['isHome']),'away',sum(1 for s in sm if s['time']<=66 and not s['isHome']))
smr=json.load(open(RS+'statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json'))['items'][0]['shotmap']
print('Raphinha xG', round(sum(s['xg'] for s in smr if s['player']['name']=='Raphinha'),2))
print('Ten-man minutes regulation', 90-38)
