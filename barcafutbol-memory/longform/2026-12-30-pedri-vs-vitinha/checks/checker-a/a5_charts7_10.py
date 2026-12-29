import json,glob
from decimal import Decimal as D,ROUND_HALF_UP
hu=lambda v,n:str(D(repr(v)).quantize(D(1).scaleb(-n),ROUND_HALF_UP))
K=['accuratePasses','accurateFinalThirdPasses','accurateLongBalls','keyPasses','expectedAssists','totalShots','successfulDribbles','ballRecovery','possessionWonAttThird','tackles','interceptions','totalDuelsWon']
def pool(l):
    o={}
    for f in glob.glob(f'raw/teamstats/{l}-*'):
        for p in json.load(open(f))['items'][0]['playerStatistics']:
            P,s=p['player'],p['statistics'];d=P.get('positionsDetailed')or['']
            if P.get('position')=='M' and d[0] in('MC','DM','AM') and s.get('minutesPlayed',0)>=450:o[P['id']]={k:(s.get(k)or 0)*90/s['minutesPlayed'] for k in K}
    return o
A,B=pool('laliga'),pool('ligue1');bad=0
for r,k in zip(json.load(open('chart-data/07-percentiles.json')),K):
    for O,i,t,c in((A,992587,r[1],r[2]),(B,902029,r[3],r[4])):
        v=O[i][k];x=[q[k] for j,q in O.items() if j!=i];pc=100*(sum(a<v for a in x)+sum(a==v for a in x)/2)/len(x)
        if hu(v,len(t.split('.')[1]))!=t or int(hu(pc,0))!=c:bad+=1;print('BAD',r,v,pc)
M=dict(zip(['Minutes','Touches','Completed passes','Completed long balls','Key passes','Ball recoveries','Possession lost','Duels won','Goals'],['minutesPlayed','touches','accuratePass','accurateLongBalls','keyPass','ballRecovery','possessionLostCtrl','duelWon','goals']))
def st(f):
    L=json.load(open(f))['items'][0]['lineups'];return {p['player']['id']:p.get('statistics')or{} for s in('home','away') for p in L[s]['players']}
a,b=st('raw/match-14566650-psg-2526.json'),st('raw/match-16938793/lineups.json')
for r in json.load(open('chart-data/10-two-meetings.json')):
    for n,s in(('oct2025',a),('oct2026',b)):
        w=[s[i].get(M[r['label']])or 0 for i in(992587,902029)]
        if w!=r[n]:bad+=1;print('BAD',r,w)
print('bad',bad)
