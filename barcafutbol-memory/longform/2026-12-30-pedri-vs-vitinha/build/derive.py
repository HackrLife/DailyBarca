"""derived.json for the article. Run from the piece folder: python3 build/derive.py"""
import json,glob,statistics as st
d=json.load(open('data.json'));P=d['players']['Pedri'];V=d['players']['Vitinha']
PL,VL=P['seasons']['LaLiga 26/27'],V['seasons']['Ligue 1 26/27']; PU,VU=P['seasons']['UCL 26/27'],V['seasons']['UCL 26/27']
o={'formulas':{'p90':'total*90/minutes','per100passes':'100*total/totalPasses','share':'100*(totalPasses*90/minutes)/(team passes per league match, from current squad rows)'}}
def x(b):
    t,m=b['totals'],b['minutes'];g=lambda k:t.get(k,0)
    r={k:v*90/m for k,v in t.items()}
    r.update(min=m,keyPer100=100*g('keyPasses')/g('totalPasses'),xAPer100=100*g('expectedAssists')/g('totalPasses'),longShare=100*g('totalLongBalls')/g('totalPasses'),longAcc=100*g('accurateLongBalls')/g('totalLongBalls'),
     acc=100*g('accuratePasses')/g('totalPasses'),ownAcc=100*g('accurateOwnHalfPasses')/g('totalOwnHalfPasses'),oppAcc=100*g('accurateOppositionHalfPasses')/g('totalOppositionHalfPasses'),oppShare=100*g('totalOppositionHalfPasses')/g('totalPasses'),
     lost100=100*g('possessionLost')/g('touches'),duelPct=100*g('totalDuelsWon')/((g('totalDuelsWon')+g('duelLost')) or 1),duels=(g('totalDuelsWon')+g('duelLost'))*90/m,passesPerShotAssist=g('totalPasses')/(g('keyPasses') or 1))
    return r
o['Pedri_league'],o['Vitinha_league'],o['Pedri_ucl'],o['Vitinha_ucl']=map(x,(PL,VL,PU,VU))
def rows(pre):
    R=[]
    for f in sorted(glob.glob(f'raw/teamstats/{pre}-*.json')):
        t=json.load(open(f))['items'][0]
        for r in t['playerStatistics']:
            s=r['statistics'];q=r['player'];m=s['minutesPlayed']
            if q.get('position')=='M' and m>=450 and (q.get('positionsDetailed') or [''])[0] in('MC','DM','AM'):
                R.append(dict(id=q['id'],name=q['name'],team=t['name'],min=m,accPass=(s.get('accuratePasses')or 0)*90/m,key=(s.get('keyPasses')or 0)*90/m,rec=(s.get('ballRecovery')or 0)*90/m,touches=(s.get('touches')or 0)*90/m,longb=(s.get('accurateLongBalls')or 0)*90/m,totPass=(s.get('totalPasses')or 0)*90/m,ti=((s.get('tackles')or 0)+(s.get('interceptions')or 0))*90/m,drib=(s.get('successfulDribbles')or 0)*90/m,lost100=100*(s.get('possessionLost')or 0)/s['touches'],acc=100*s['accuratePasses']/s['totalPasses']))
    return R
A,B=rows('laliga'),rows('ligue1');o['laliga_central'],o['ligue1_central']=A,B
print(len(A),len(B))
o['medians']={'laliga':{k:st.median(r[k] for r in A) for k in('accPass','key','rec','touches')},'ligue1':{k:st.median(r[k] for r in B) for k in('accPass','key','rec','touches')},'all':{k:st.median(r[k] for r in A+B) for k in('accPass','key')}}
o['trios']={'barca':sorted([r for r in A if r['team']=='FC Barcelona'],key=lambda r:-r['accPass']),'psg':sorted([r for r in B if 'Paris Saint' in r['team']],key=lambda r:-r['accPass'])}
o['share']={'Pedri':100*o['Pedri_league']['totalPasses']/P['team_pass_share_league']['team_passes_per_match'],'Vitinha':100*o['Vitinha_league']['totalPasses']/V['team_pass_share_league']['team_passes_per_match'],'Rodri':100*next(r for r in A if r['name']=='Rodri')['totPass']/P['team_pass_share_league']['team_passes_per_match']}
# Pedri starts, by whether Rodri started
RID=827606;W=[]
for m in d['pedri_match_log_2627']['matches']:
    f=m['file'];f='../../'+f
    it=json.load(open(f));it=it['items'][0] if 'items' in it else it
    ps=it['lineups']['home' if m['match'].startswith('FC Barcelona') else 'away']['players']
    g=lambda i:next((p for p in ps if p['player']['id']==i),None);r=g(RID);p=g(992587)
    W.append(dict(date=m['date'],comp=m['competition'],match=m['match'],status=m['status'],rodri_started=bool(r and not r.get('substitute')),rodri_min=((r or{}).get('statistics')or{}).get('minutesPlayed',0),s={k:v for k,v in ((p or{}).get('statistics')or{}).items() if isinstance(v,(int,float))}))
o['pedri_log']=W
def agg(sel):
    M=sum(w['s']['minutesPlayed'] for w in sel);g=lambda k:sum(w['s'].get(k,0) for w in sel)
    r={k:g(k)*90/M for k in('touches','accuratePass','totalPass','accurateOppositionHalfPasses','accurateLongBalls','keyPass','ballRecovery','possessionLostCtrl','duelWon','expectedAssists')};r.update(n=len(sel),min=M);return r
S=[w for w in W if w['status']=='started']
o['rodri_split']={'with':agg([w for w in S if w['rodri_started']]),'without':agg([w for w in S if not w['rodri_started']]),'with_laliga':agg([w for w in S if w['rodri_started'] and w['comp']=='LaLiga']),'without_laliga':agg([w for w in S if not w['rodri_started'] and w['comp']=='LaLiga'])}
json.dump(o,open('derived.json','w'),ensure_ascii=False,indent=1)
r2=lambda q:{k:(round(v,2) if isinstance(v,float) else v) for k,v in q.items()}
for k in('Pedri_league','Vitinha_league','Pedri_ucl','Vitinha_ucl'): print(k,r2(o[k]))
print(o['medians'],o['share']);
for t in('barca','psg'):
    for r in o['trios'][t]: print(r2(r))
for k,v in o['rodri_split'].items(): print(k,r2(v))
for k,n in(('accPass',6),('key',6),('rec',5),('longb',5)):
    for nm,X in(('LL',A),('L1',B)): print(k,nm,[(r['name'],round(r[k],2)) for r in sorted(X,key=lambda r:-r[k])[:n]])
