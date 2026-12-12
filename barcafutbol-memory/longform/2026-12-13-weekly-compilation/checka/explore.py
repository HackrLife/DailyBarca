import json, datetime as dt
B='/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/'
C=B+'2026-12-08_barcelona-vs-manchester-city_16938782/raw/'
M=B+'2026-12-12_malaga-vs-barcelona_16462535/raw/review/'
L=lambda p: json.load(open(p))['items'][0]
cs=L(C+'statistics.json'); ms=L(M+'statistics-incidents-lineups.json')
def stats(st):
    out={}
    for p in st:
        for g in p['groups']:
            for i in g['statisticsItems']:
                out[(p['period'],i['key'])]=(i.get('home'),i.get('away'),i.get('homeValue'),i.get('awayValue'),i.get('homeTotal'),i.get('awayTotal'))
    return out
for name,st in [('CITY',cs['statistics']),('MALAGA',ms['statistics'])]:
    print('=====',name)
    for k,v in stats(st).items(): print(k,v)
def lu(lus,side):
    print('--- lineups',side, 'formation',lus[side].get('formation'))
    for i,p in enumerate(lus[side]['players']):
        s=p.get('statistics',{})
        print(i,p['player']['name'],p.get('position'),'sub' if p.get('substitute') else 'XI',{k:s.get(k) for k in ['minutesPlayed','goals','goalAssist','keyPass','totalCross','accurateCross','duelWon','duelLost','touches','accuratePass','totalPass','totalShots','expectedGoals','bigChanceCreated','expectedAssists','aerialWon','aerialLost']})
    print('missing',[(m['player']['name'],m.get('type'),m.get('reason')) for m in lus[side].get('missingPlayers',[])])
lu(cs['lineups'],'home'); lu(cs['lineups'],'away')
lu(ms['lineups'],'away'); lu(ms['lineups'],'home')
