import json,glob,datetime as D
J=lambda f:json.load(open(f))
near=lambda a,b:abs(a-b)<1e-6
# --- Rodri split
cal={m['eventId']:m for m in J('../../calendar.json')}
files=glob.glob('../2026-12-16-rodri-vs-marc-bernal/raw/lineups/*.json')+['../../matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw/lineups.json']
def find(o,pid):
    out=[]
    if isinstance(o,dict):
        if 'player' in o and isinstance(o['player'],dict) and o['player'].get('id')==pid: out.append(o)
        for v in o.values(): out+=find(v,pid)
    elif isinstance(o,list):
        for v in o: out+=find(v,pid)
    return out
rows=[]
for f in files:
    d=J(f); it=d['items'][0] if isinstance(d,dict) and 'items' in d else d
    if isinstance(it,list): it=it[0]
    eid=it.get('id') or it.get('eventId') or 16462559
    m=cal[eid]
    def st(pid):
        q=[x for x in find(it.get('lineups',it),pid) if 'substitute' in x]
        if not q: return None
        s=q[0].get('statistics') or {}
        return (not q[0]['substitute'],s.get('minutesPlayed') or 0,s)
    rows.append((m['date_utc'][:10],m['comp'],m['home'],m['score'],m['away'],st(992587),st(827606)))
rows.sort()
print(len(rows))
for r in rows:
    p,q=r[5],r[6]
    print(*r[:5],'| Pedri',p and p[:2],p and [p[2].get(k) for k in('accuratePass','keyPass','rating','duelWon','errorLeadToAShot')],'| Rodri',q and q[:2])
starts=[r for r in rows if r[5] and r[5][0]]
print('starts',len(starts),'full90',sum(r[5][1]>=90 for r in starts),'apps',sum(1 for r in rows if r[5] and r[5][1]>0),'<7:',sum(1 for r in rows if r[5] and r[5][1]>0 and r[5][2]['rating']<7))
c8=J('chart-data/08-with-and-without-rodri.json')
for nm,sel in(('with',True),('without',False)):
    g=[r for r in starts if bool(r[6] and r[6][0])==sel]; mn=sum(r[5][1] for r in g)
    print(nm,len(g),mn,c8[nm]['n'],c8[nm]['min'])
    for k,v in c8[nm].items():
        if k in('n','min'):continue
        t=sum(r[5][2].get(k) or 0 for r in g)*90/mn
        print('  ',k,round(t,3),'OK' if near(t,v) else f'BAD {v}')
    if not sel: print('  Rodri min in these',[(r[2],r[4],r[6] and r[6][1]) for r in g])
for l,r in zip(c8['log'],rows):
    ok=l['date']==r[0] and l['rodri_started']==bool(r[6] and r[6][0]) and l['rodri_min']==(r[6][1] if r[6] else 0) and l['match']==f'{r[2]} {r[3]} {r[4]}'
    ps='started' if r[5] and r[5][0] else 'sub on' if r[5] and r[5][1] else 'out'
    if not ok or not l['status'].startswith(ps): print('LOG BAD',l,r[0],r[2:5],r[6] and r[6][:2])
# --- season comparisons
def S(f,pid): 
    return next(i for i in J(f)['items'] if i['id']==pid)
pl=S('raw/profile-season-laliga2627.json',992587); vl=S('raw/vitinha-ligue1-2627-heatmap-full.json',902029)
pu=S('raw/ucl2627-full.json',992587); vu=S('raw/vitinha-ucl2627-full.json',902029)
po=S('raw/pedri-laliga2526-season-ratings-lastmatches.json',992587)
s=lambda i:i['seasonStatistics']['statistics']
car=J('raw/vitinha-careerStatistics.json')['items'][0]['careerStatistics']
def lab(c): return (c.get('uniqueTournament') if isinstance(c.get('uniqueTournament'),str) else (c.get('uniqueTournament')or{}).get('name'), c.get('seasonYear') or c.get('year') or (c.get('season') if isinstance(c.get('season'),str) else (c.get('season')or{}).get('year')))
vo=[c for c in car if lab(c)[0]=='Ligue 1' and '25/26' in str(lab(c)[1])]
print([ (lab(c),c['statistics']['minutesPlayed'],c['statistics'].get('appearances')) for c in vo], [lab(c) for c in car][:8])
vo=vo[0]['statistics']
def P(x,k): return x.get(k,0)*90/x['minutesPlayed']
def lost(x): return 100*x['possessionLost']/x['touches']
def chk(f,A,B,f2):
    for row in J(f):
        k=f2[row[0]]
        a,b=(k(A),k(B)) if callable(k) else (P(A,k),P(B,k))
        print(f[11:13],row[0],round(a,4),round(b,4),'OK' if near(a,row[1]) and near(b,row[2]) else f'BAD {row}')
M={"Touches":'touches',"Completed passes":'accuratePasses',"… in own half":'accurateOwnHalfPasses',"… in opposition half":'accurateOppositionHalfPasses',"… in final third":'accurateFinalThirdPasses',"Completed long balls":'accurateLongBalls',"Pass accuracy %":lambda x:100*x['accuratePasses']/x['totalPasses'],"Possession lost per 100 touches":lost,
"Key passes":'keyPasses',"Key passes per 100 passes":lambda x:100*x['keyPasses']/x['totalPasses'],"Expected assists":'expectedAssists',"Big chances created":'bigChancesCreated',"Completed dribbles":'successfulDribbles',"Shots":'totalShots',"Expected goals":'expectedGoals',
"Ball recoveries":'ballRecovery',"Tackles":'tackles',"Interceptions":'interceptions',"Possession won in attacking third":'possessionWonAttThird',"Duels contested":lambda x:(x['totalDuelsWon']+x['duelLost'])*90/x['minutesPlayed'],"Duels won %":lambda x:100*x['totalDuelsWon']/(x['totalDuelsWon']+x['duelLost']),"Times dribbled past":'dribbledPast'}
for f in('04-build-up','05-creation','06-without-the-ball'): chk(f'chart-data/{f}.json',s(pl),s(vl),M)
chk('chart-data/09-champions-league.json',s(pu),s(vu),M)
for g,(o,n) in zip(J('chart-data/12-year-on-year.json'),((s(po),s(pl)),(vo,s(vl)))):
    for row in g[4]:
        a,b=P(o,M[row[0]]),P(n,M[row[0]]); print('12',g[0],row[0],round(a,3),round(b,3),'OK' if near(a,row[1]) and near(b,row[2]) else f'BAD {row}')
# other passing ratios
for k in('accurateChippedPasses','totalChippedPasses','accurateCrosses','totalCross','accurateOwnHalfPasses','totalLongBalls'): print(k,round(P(s(pl),k),3),round(P(s(vl),k),3))
print('combined Pedri shots',s(pl)['totalShots']+s(pu)['totalShots'],'xG',s(pl)['expectedGoals']+s(pu)['expectedGoals'],'min',s(pl)['minutesPlayed']+s(pu)['minutesPlayed'],'V shots',s(vl)['totalShots']+s(vu)['totalShots'],s(vl)['minutesPlayed']+s(vu)['minutesPlayed'])
# --- ratings
c11=J('chart-data/11-match-ratings.json')
for n,items in(('Pedri',((pl,'L'),(pu,'U'))),('Vitinha',((vl,'L'),(vu,'U')))):
    out=[]
    for it,l in items:
        for r in it['seasonRatings']:
            out.append([D.datetime.utcfromtimestamp(r['startTimestamp']).strftime('%Y-%m-%d'),r['rating'],l,r['opponent']['name'],r['isHome']])
    out.sort(); print(n,len(out),'match chart',[o[:4] for o in out]==c11[n],'min',min(o[1] for o in out),'<7',sum(o[1]<7 for o in out)); 
    for a,b in zip(out,c11[n]):
        if a[:4]!=b: print('  ',a,b)
    print('  U:',[(o[0],o[3],'H' if o[4] else 'A') for o in out if o[2]=='U'])
# --- heatmap
for n,it in(('Pedri',pl),('Vitinha',vl)):
    try: h=it['seasonHeatmap']
    except KeyError: h=J('raw/pedri-lastmatches-heatmap.json')['items'][0]['seasonHeatmap']
    pt=h['points']; T=sum(q['count'] for q in pt); w=lambda f:round(100*sum(q['count'] for q in pt if f(q))/T,2)
    a,b=100/3,200/3
    print(n,len(pt),T,h.get('matches'),'depth',w(lambda q:q['x']<a),w(lambda q:a<=q['x']<b),w(lambda q:q['x']>=b),'low y',w(lambda q:q['y']<a),w(lambda q:a<=q['y']<b),'high y',w(lambda q:q['y']>=b))
    c3=J('chart-data/03-where-they-play.json')[n]; print('  chart',c3['zones'],'points same',sorted(map(str,[(q['x'],q['y'],q['count']) for q in c3['points']]))==sorted(map(str,[(q['x'],q['y'],q['count']) for q in pt])))
    best=max(((sum(q['count'] for q in pt if abs(q['x']-x)<=6 and abs(q['y']-y)<=8),x,y) for x in range(0,101,2) for y in range(0,101,2)));print('  densest',best)
# best recoverer at Barca (all positions)
R=[]
for p in J('raw/teamstats/laliga-o04-team-2817.json')['items'][0]['playerStatistics']:
    q=p['statistics']
    if q.get('minutesPlayed',0)>=300: R.append((round(P(q,'ballRecovery'),2),p['player']['name'],q['minutesPlayed']))
print(sorted(R,reverse=True)[:6])
lm=[]
for it in J('raw/ucl2526-season-ratings-both.json')['items']:
    lm.append({r['eventId']:(r['opponent']['name'],r['rating']) for r in it['seasonRatings']})
print('common UCL25/26',{k:(lm[0][k],lm[1][k]) for k in lm[0] if k in lm[1]})
