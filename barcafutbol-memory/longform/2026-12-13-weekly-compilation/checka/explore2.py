import json, datetime as dt
from zoneinfo import ZoneInfo
B='/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/'
C=B+'2026-12-08_barcelona-vs-manchester-city_16938782/raw/'
M=B+'2026-12-12_malaga-vs-barcelona_16462535/raw/review/'
L=lambda p: json.load(open(p))['items'][0]
def inc(lst):
    for i in lst:
        t=i.get('incidentType')
        if t in ('goal','substitution','card','varDecision','period'):
            print(t,i.get('time'),i.get('addedTime'),i.get('isHome'),i.get('incidentClass'),
                  (i.get('player') or {}).get('name'),(i.get('assist1') or {}).get('name'),
                  (i.get('playerIn') or {}).get('name'),(i.get('playerOut') or {}).get('name'),i.get('homeScore'),i.get('awayScore'),i.get('text'))
print('== City incidents'); inc(L(C+'incidents.json')['incidents'])
print('== Malaga incidents'); inc(L(M+'statistics-incidents-lineups.json')['incidents'])
def shots(lst):
    for s in lst:
        if s.get('shotType')=='goal' or s.get('isHome') is not None and s.get('shotType') in('post',) or True:
            print(s.get('time'),s.get('addedTime'),s.get('isHome'),s['player']['name'],s.get('shotType'),s.get('bodyPart'),s.get('situation'),s.get('xg'),s.get('goalType'))
print('== City shotmap'); shots(L(C+'shotmap.json')['shotmap'])
print('== Malaga shotmap'); shots(L(M+'shotmap-momentum-averagePositions-bestPlayers.json')['shotmap'])
