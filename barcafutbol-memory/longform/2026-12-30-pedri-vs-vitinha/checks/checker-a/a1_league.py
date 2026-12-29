import json,glob,statistics as S
R=[]
allp=[]
for f in sorted(glob.glob('raw/teamstats/*.json')):
    d=json.load(open(f)); lg='L' if 'laliga' in f else 'F'
    for it in d['items']:
        for p in it['playerStatistics']:
            P=p['player'];s=p['statistics'];pd=P.get('positionsDetailed') or []
            allp.append((lg,it['name'],P,s))
            if P.get('position')=='M' and pd and pd[0] in('MC','DM','AM') and s.get('minutesPlayed',0)>=450:
                R.append(dict(lg=lg,team=it['name'],id=P['id'],name=P['name'],s=s,pos=pd))
g=lambda r,k:r['s'].get(k) or 0
p90=lambda r,k:g(r,k)*90/g(r,'minutesPlayed')
print(len(allp),'pool',len(R),[sum(r['lg']==l for r in R) for l in 'LF'], 'dup',len(R)-len({r['id'] for r in R}))
by={r['id']:r for r in R}
for r in R: assert g(r,'minutesPlayed')>=450
P,V,RO=by[992587],by[902029],by[827606]
keys=['minutesPlayed','appearances','matchesStarted','touches','accuratePasses','totalPasses','accuratePassesPercentage','accurateOwnHalfPasses','accurateOppositionHalfPasses','totalOwnHalfPasses','totalOppositionHalfPasses','accurateFinalThirdPasses','accurateLongBalls','accurateLongBallsPercentage','keyPasses','expectedAssists','bigChancesCreated','successfulDribbles','totalShots','expectedGoals','goals','penaltyGoals','assists','ballRecovery','tackles','interceptions','possessionWonAttThird','totalDuelsWon','duelLost','totalDuelsWonPercentage','dribbledPast','possessionLost','wasFouled','rating']
def rank(r,k):
    pool=[q for q in R if q['lg']==r['lg']];v=p90(r,k);vs=[p90(q,k) for q in pool]
    n=len(vs);w=sum(x<v for x in vs);t=sum(x==v for x in vs)-1
    return 1+sum(x>v for x in vs),n,round(100*(w+t/2)/(n-1),2)
for k in keys:
    print(k,'|',*[f"{g(r,k)} ({p90(r,k):.3f}) {rank(r,k)}" for r in (P,V,RO)],sep=' | ')
for r in (P,V,RO):
    d=r['s'];print(r['name'],'lost/100',100*g(r,'possessionLost')/g(r,'touches'),'att/key',g(r,'totalPasses')/g(r,'keyPasses'),'key/100',100*g(r,'keyPasses')/g(r,'totalPasses'),'oppshare att',g(r,'totalOppositionHalfPasses')/g(r,'totalPasses'),'opp/(own+opp)',g(r,'totalOppositionHalfPasses')/max(1,(g(r,'totalOppositionHalfPasses')+g(r,'totalOwnHalfPasses'))),'share acc',g(r,'accurateOppositionHalfPasses')/g(r,'accuratePasses'))
print('median all',S.median(p90(r,'accuratePasses') for r in R),*[S.median(p90(r,'accuratePasses') for r in R if r['lg']==l) for l in 'LF'])
for l in 'LF':
  for k in('accuratePasses','accurateLongBalls','ballRecovery','keyPasses'):
    print(l,k,[(r['name'],r['team'],round(p90(r,k),2)) for r in sorted((q for q in R if q['lg']==l),key=lambda r:-p90(r,k))[:4]])
print('fewest duels won F',[(r['name'],round(p90(r,'totalDuelsWon'),2)) for r in sorted((q for q in R if q['lg']=='F'),key=lambda r:p90(r,'totalDuelsWon'))[:3]])
print('fouled/tackles tail')
for t in('FC Barcelona','Paris Saint-Germain'):
    tp=[x for x in allp if x[1]==t]
    print(t,'sum passes',sum((x[3].get('totalPasses') or 0) for x in tp),'min',sum((x[3].get('minutesPlayed')or 0) for x in tp))
    tot=sum((x[3].get('totalPasses') or 0) for x in tp);mn=sum((x[3].get('minutesPlayed')or 0) for x in tp)
    for r in R:
        if r['team']==t: print('  ',r['name'],r['pos'],g(r,'minutesPlayed'),round(p90(r,'accuratePasses'),2),round(p90(r,'keyPasses'),2),'share',round(p90(r,'totalPasses')/(tot*11*90/mn),4))
# pools both high
print('both top10% pass&rec:',[(r['lg'],r['name'],rank(r,'accuratePasses')[2],rank(r,'ballRecovery')[2]) for r in R if rank(r,'accuratePasses')[2]>=85 and rank(r,'ballRecovery')[2]>=85])
# chart files
def cmp(a,b):return abs(a-b)<1e-6
c=json.load(open('chart-data/01-volume-and-invention.json'));print('c01',len(c),{x['id'] for x in c}==set(by), all(cmp(x['accPass'],p90(by[x['id']],'accuratePasses')) and cmp(x['key'],p90(by[x['id']],'keyPasses')) and x['min']==g(by[x['id']],'minutesPlayed') and x['name']==by[x['id']]['name'] and x['team']==by[x['id']]['team'] and x['league'][0]==('L') for x in c))
print({(x['league'],by[x['id']]['lg']) for x in c})
c=json.load(open('chart-data/02-one-hub-each.json'));m=dict(accPass='accuratePasses',key='keyPasses',rec='ballRecovery',touches='touches',longb='accurateLongBalls',totPass='totalPasses',drib='successfulDribbles')
for t,l in c.items():
    team={'barca':'FC Barcelona','psg':'Paris Saint-Germain'}[t];print('c02',t,{x['id'] for x in l}=={r['id'] for r in R if r['team']==team})
    for x in l:
        r=by[x['id']]
        for a,b in m.items():
            if not cmp(x[a],p90(r,b)):print('BAD',x['name'],a)
        if not cmp(x['ti'],p90(r,'tackles')+p90(r,'interceptions')) or not cmp(x['lost100'],100*g(r,'possessionLost')/g(r,'touches')) or not cmp(x['acc'],100*g(r,'accuratePasses')/g(r,'totalPasses')):print('BAD2',x['name'])
