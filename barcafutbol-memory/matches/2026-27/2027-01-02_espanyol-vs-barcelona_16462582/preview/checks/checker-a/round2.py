"""Round 2: figures in final.md and thread.md that are new, or matched from the text against raw."""
import json,glob,re
R='raw/';L=lambda f:json.load(open(f))['items']
g={i:{x['type']:x for x in L(R+f'team-{i}-seasonStatistics-squad.json')[0]['seasonStatistics']['goalDistributions']} for i in(2814,2817)}
h=g[2814]['home'];print('home conceded',h['concededGoals'],'76+',h['periods'][-1]['concededGoals'],'overall 76+',g[2814]['overall']['periods'][-1]['concededGoals'])
t=[t for t in L(R+'teams-standings-lastMatches.json') if t.get('standings')][0]
pos={r['team']['name']:r['position'] for x in t['standings']['tables'] if x['type']=='total' for r in x['rows']}
for o in['Deportivo de A Coruña','Athletic Club','Getafe','Deportivo Alavés','Celta Vigo','Valencia','Real Madrid','Atlético Madrid','Villarreal']: print(o,pos[o])
P={}
for i in(2814,2817):
    for p in L(R+f'team-{i}-playerStatistics.json')[0]['playerStatistics']: P[p['player']['name']]=p['statistics']
F=P['Fermín López'];print('Fermín',F['goals'],F['goalsFromInsideTheBox'],F['goalsFromOutsideTheBox'],F['yellowCards'])
A=P['Ángel Fortuño'];print('Fortuño CS',A['cleanSheet'],A['savesPercentage'],A['expectedGoalsOnTargetConceded'],A['goalsConceded'],A['appearances'])
r=P['Roberto Fernández'];print('Roberto headers',r['aerialDuelsWon'],r['headedGoals'])
s=[]
for f in glob.glob('/home/user/DailyBarca/barcafutbol-memory/longform/2026-12-30-pedri-vs-vitinha/raw/teamstats/laliga-*.json'):
    for p in L(f)[0]['playerStatistics']: s.append((p['statistics']['goals'],p['player']['name']))
print(sorted(s,reverse=True)[:3])
# all numeric tokens: final vs verified text
strip=lambda p:re.sub(r'https?://\S+|<!--.*?-->|charts/\S+','',open(p).read(),flags=re.S)
num=lambda s:sorted(re.findall(r'\d+(?:[.,]\d+)?(?:-\d+)?',s))
from collections import Counter
a,b=Counter(num(strip('preview/checks/verified-pre-gemini.md'))),Counter(num(strip('preview/final.md')))
print('only pre',a-b,'only final',b-a)
