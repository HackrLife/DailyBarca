import json,glob,statistics as st,datetime as dt
R='raw/';F='../2026-12-11-scout-report/raw/'
def L(f):
    j=json.load(open(f)); return j['items'] if isinstance(j,dict) else j
def pool(fs):
    o={};teams=set()
    for f in fs:
        for t in L(f):
            teams.add(t['name'])
            for p in t['playerStatistics']:
                pos=p['player'].get('positionsDetailed') or []; s=p['statistics']
                if pos and pos[0]=='DC' and (s.get('minutesPlayed') or 0)>=600:
                    k=p['player']['id']
                    if k in o: print('DUP',p['player']['name'],o[k]['team'],t['name'],o[k]['s']['minutesPlayed'],s['minutesPlayed'])
                    o[k]=dict(id=k,name=p['player']['name'],team=t['name'],s=s,p=p['player'])
    print(len(teams),'teams',len(o)); return o
ned=pool(glob.glob(R+'ned-teamstats*'));gf=pool(glob.glob(R+'ger-fra-teamstats*'));g={}
for k in('por','bel','aut-sui-den'): g.update(pool(glob.glob(F+k+'-teamstats*')))
A={**ned,**gf,**g}
def p90(x,k): return (x['s'].get(k) or 0)*90/x['s']['minutesPlayed']
if __name__=='__main__':
    print(len(ned),len(gf),len(g),len(A))
    keys='accurateOppositionHalfPasses accurateFinalThirdPasses keyPasses ballRecovery totalPasses accuratePasses accurateLongBalls interceptions clearances tackles dribbledPast fouls'.split()
    B=1000228
    for nm,P in(('ALL',A),('NED',ned)):
        for k in keys+['accuratePassesPercentage','groundDuelsWonPercentage','aerialDuelsWonPercentage','rating']:
            f=(lambda x:x['s'].get(k) or 0) if 'ercent' in k or k=='rating' else (lambda x:p90(x,k))
            v=sorted(P.values(),key=lambda x:-f(x)); r=[x['id'] for x in v].index(B)+1
            me=f(P[B]); oth=[f(x) for x in P.values() if x['id']!=B]
            pc=100*(sum(o<me for o in oth)+.5*sum(o==me for o in oth))/len(oth)
            print(nm,k,round(me,3),'rank',r,'/',len(v),'pct',round(pc,1),'med',round(st.median(f(x) for x in P.values()),2),'| top',[(x['name'],x['team'],round(f(x),2)) for x in v[:6 if nm=='ALL' else 3]], 'bottom',[(x['name'],round(f(x),2)) for x in v[-3:]])
    bw=[x for x in A.values() if 'Bouwman' in x['name']]
    for x in bw: print(x['name'],x['team'],x['p'].get('positionsDetailed'),x['s']['minutesPlayed'],[round(p90(x,k),2) for k in keys])
    prof={x['id']:x for f in('feeder-cb-profiles-89','ger-fra-cb-profiles-93') for x in L(R+f+'.json')}
    print('checked',len(set(prof)&set(A)), 'by league',len(set(prof)&set(ned)),len(set(prof)&set(gf)),len(set(prof)&set(g)))
    print('unchecked gf',[x['name'] for k,x in gf.items() if k not in prof])
    un=[x for k,x in A.items() if k not in prof]
    print('unchecked rating max',sorted([(x['s'].get('rating'),x['name'],x['team'],x['s']['minutesPlayed']) for x in un],reverse=True,key=lambda z:z[0] or 0)[:25])
    print('unchecked in ned:',[(x['name'],x['s'].get('rating'),x['s']['minutesPlayed']) for k,x in ned.items() if k not in prof])
    sel=[(x,prof[k]) for k,x in A.items() if k in prof and prof[k]['preferredFoot'] in('Left','Both') and prof[k]['dateOfBirth'][:10]>'2001-12-25']
    print('u25L',len(sel))
    c13={d['name']:d for d in json.load(open('chart-data/13-value.json'))}
    for x,q in sel:
        d=c13.get(x['name']); print(x['name'],x['team'],q['dateOfBirth'][:10],q['preferredFoot'],q['height'],q['marketValue'],q.get('marketValueCurrency'),q['contractUntil'],x['s']['minutesPlayed'],round(p90(x,'accurateOppositionHalfPasses'),2),d and (d['mv_m'],d['y'],d['minutes'],d['team']))
    print('near 25:',[(x['name'],prof[k]['dateOfBirth'][:10],prof[k]['preferredFoot']) for k,x in A.items() if k in prof and prof[k]['preferredFoot']!='Right' and '2001-06'<prof[k]['dateOfBirth']<'2002-01'])
    print('no foot',[(x['name'],prof[k]['dateOfBirth']) for k,x in A.items() if k in prof and not prof[k]['preferredFoot']])
    c3=json.load(open('chart-data/03-ball-and-recoveries.json')); bad=0
    ids=set()
    for d in c3:
        x=A.get(d['id']);ids.add(d['id'])
        if not x or x['s']['minutesPlayed']!=d['minutes'] or abs(p90(x,'accurateOppositionHalfPasses')-d['oppHalfPasses_p90'])>.0051 or abs(p90(x,'ballRecovery')-d['recoveries_p90'])>.0051 or x['team']!=d['team']: bad+=1;print('BAD',d)
    print('c3',len(c3),len(ids),'bad',bad)
