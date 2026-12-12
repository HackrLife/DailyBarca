import json
R='/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/'
def L(f): return json.load(open(R+f))['items'][0]
META=L('meta.json'); S=L('statistics-incidents-lineups.json'); SMF=L('shotmap-momentum-averagePositions-bestPlayers.json'); T=L('team-2817-postmatch-noSquad.json')
STAT={}
for p in S['statistics']:
    for g in p['groups']:
        for i in g['statisticsItems']:
            STAT[(p['period'],i['key'])]=(i.get('homeValue'),i.get('awayValue'),i.get('home'),i.get('away'))
def st(per,key): return STAT.get((per,key))
PL={}
for side in ['home','away']:
    for p in S['lineups'][side]['players']:
        PL[p['player']['name']]=dict(side=side,sub=p.get('substitute'),**p.get('statistics',{}))
