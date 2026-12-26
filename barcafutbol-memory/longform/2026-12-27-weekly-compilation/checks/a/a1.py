import json,glob,datetime as D
from zoneinfo import ZoneInfo as Z
t=json.load(open('raw/team-last-next-standings.json'))['items'][0]
ms=sorted([m for m in t['lastMatches'] if m['uniqueTournamentId']!=853],key=lambda m:m['startTimestamp'])
print(len(ms)); cum=0;P=[]
for m in ms:
    h=m['homeTeamId']==2817; assert h or m['awayTeamId']==2817
    gf,ga=(m['homeScore'],m['awayScore']) if h else (m['awayScore'],m['homeScore'])
    P.append((m,gf,ga,h)); L=m['uniqueTournamentId']==8
    if L: cum+=gf
    print(m['id'],m['startTime'],m['uniqueTournament'],m['roundName'] or m['round'],m['homeTeam'],m['homeScore'],m['awayScore'],m['awayTeam'],m['statusDescription'],'cum',cum if L else '-',m['homeScoreDetail'])
print('W',sum(g>a for _,g,a,_ in P),'D',sum(g==a for _,g,a,_ in P))
mo={}
for m,g,a,h in P: mo.setdefault(m['startTime'][:7],[]).append(a)
for k,v in mo.items(): print(k,len(v),sum(v),sum(v)/len(v),v.count(0))
b=[p for p in P if p[0]['startTime']<'2026-12-02'];s=P[len(b):]
for x in(b,s): print(len(x),sum(p[2] for p in x),sum(p[2] for p in x)/len(x),sum(p[2]==0 for p in x))
av=[p[2] for p in P]; print('rolling6',[sum(av[i:i+6]) for i in range(len(av)-5)])
l=[p for p in P if p[0]['uniqueTournamentId']==8];print('3+',sum(p[1]>=3 for p in l), 'pre LL ga',sum(p[2] for p in l[:14]),'since',sum(p[2] for p in l[14:]))
al=[p[2] for p in l];print('LL roll4',[sum(al[i:i+4]) for i in range(15)])
for r in t['standings']['tables'][0]['rows']: print({k:v for k,v in r.items() if k in('position','matches','wins','draws','losses','scoresFor','scoresAgainst','points','expectedGoals','expectedGoalsAgainst')},r['team']['name'])
for m in t['nextMatches'][:4]:
    d=D.datetime.fromtimestamp(m['startTimestamp'],D.timezone.utc);print(m['homeTeam'],m['awayTeam'],m['uniqueTournament'],m['roundName'],m['round'],d,d.astimezone(Z('Europe/Madrid')).strftime('%a %d %b %H:%M %Z'),d.astimezone(Z('Australia/Sydney')).strftime('%a %d %b %H:%M'))
st=json.load(open('raw/team-seasonStatistics-squad.json'))['items'][0]['seasonStatistics']['statistics']
for k,v in st.items():
    if 'gainst' in k or 'xpected' in k: print(k,v)
print('dates',[(d,D.date(2026,12,d).strftime('%a')) for d in(2,19,21,22,23,25,26)])
def walk(o,p=''):
    if isinstance(o,dict):
        if o.get('key') in('expectedGoals','bigChanceCreated','totalShotsOnGoal') : print(p,{k:o.get(k) for k in('name','key','home','away','homeValue','awayValue')})
        for k,v in o.items(): walk(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+f'/{i}')
M='../../matches/2026-27/'
for g in(M+'*16462494/raw/statistics.json',M+'*16462535/raw/review/stat*.json',M+'*16462559/raw/stat*.json'):
    for f in glob.glob(g): print(f); walk(json.load(open(f)))
def inc(o):
    if isinstance(o,dict):
        if str(o.get('incidentType',o.get('type'))).lower()=='card' and 'ed' in str(o.get('incidentClass',o.get('class'))): print({k:v for k,v in o.items() if not isinstance(v,(dict,list))},(o.get('player') or {}))
        for v in o.values(): inc(v)
    elif isinstance(o,list): [inc(v) for v in o]
inc(json.load(open(glob.glob(M+'*16462559/raw/stat*.json')[0])))
