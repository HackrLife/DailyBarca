import json,datetime,glob
J=lambda f:json.load(open('raw/'+f))['items']
CD=lambda n:json.load(open(glob.glob('chart-data/'+n+'-*')[0]))
bad=[];n=0
def eq(lbl,a,b,t=1e-6):
    global n;n+=1
    ok=(a==b) if not isinstance(a,float) and not isinstance(b,float) else abs(a-b)<t
    if not ok: bad.append((lbl,a,b))
# 01 results
ms={}
for it in J('r0201-matchlists.json'):
    if it['id']==42:
        for m in it['lastMatches']:
            if m['uniqueTournament'] not in('Club Friendly Games','Emirates Cup'): ms[m['id']]=m
L=sorted(ms.values(),key=lambda m:m['startTimestamp']);c=CD('01');print(len(L),len(c))
for m,r in zip(L,c):
    h=m['homeTeamId']==42;gf,ga=m['homeScoreDetail']['normaltime'],m['awayScoreDetail']['normaltime']
    if not h: gf,ga=ga,gf
    eq('01id',m['id'],r['event_id']);eq('01gf',gf,r['gf']);eq('01ga',ga,r['ga']);eq('01v','H' if h else 'A',r['venue']);eq('01opp',m['awayTeam'] if h else m['homeTeam'],r['opponent']);eq('01comp',m['uniqueTournament'],r['competition']);eq('01date',m['startTime'][:16].replace('T',' ')+' UTC',r['date_utc'])
    eq('01res','W' if gf>ga else 'L' if gf<ga else 'D',r['result'])
for a,b in((0,17),(17,27)):
    s=c[a:b];print(len(s),'CS',sum(x['ga']==0 for x in s),{k:sum(x['result']==k for x in s) for k in'WDL'},s[0]['date_utc'],s[-1]['date_utc'])
pl=[x for x in c if x['competition']=='Premier League'];print('PL W',sum(x['result']=='W' for x in pl),'1goal',sum(x['gf']-x['ga']==1 for x in pl),'L',sum(x['result']=='L' for x in pl))
print('3+ goal wins',[ (x['match'],x['gf']-x['ga']) for x in c if x['gf']-x['ga']>=3]);print('biggest losses',sorted([(x['gf']-x['ga'],x['match']) for x in c if x['result']=='L']))
# 02/07 seasons
S=CD('02');S7=CD('07');eq('02=07',S,S7)
for f,s in zip(('1920','2021','2122','2223','2324','2425','2526'),S):
    i=J(f'arsenal-pl{f}.json')[0];q=i['seasonStatistics'];r=[r for t in i['standings']['tables'] if t['type']=='total' for r in t['rows'] if r['team']['id']==42][0];st=q['statistics']
    eq(f+'season',q['seasonYear'],s['season']);eq(f+'sseason',i['standings'].get('seasonYear'),s['season'])
    for k,v in(('pos',r['position']),('pts',r['points']),('P',r['matches']),('GF',r['scoresFor']),('GA',r['scoresAgainst']),('headed',st['headedGoals']),('cs',st['cleanSheets']),('corners',st['corners'])): eq(f+k,v,s[k])
    eq(f+'gfpm',r['scoresFor']/r['matches'],s['gfpm']);eq(f+'gapm',r['scoresAgainst']/r['matches'],s['gapm']);eq(f+'hp',100*st['headedGoals']/r['scoresFor'],s['headed_pct'])
    print(f,r['position'],r['points'],r['scoresFor'],r['scoresAgainst'],st['headedGoals'],st['cleanSheets'],'statsGF',st['goalsScored'],'errShot',st.get('errorsLeadingToShot'))
# tables
ST=[x for x in J('r0201-standings-fcb-ars.json') if x['id']==42][0]['standings'];t=ST['tables'][0]
print('PL table updated',datetime.datetime.utcfromtimestamp(t['updatedAtTimestamp']),[ (k,v) for k,v in t['rows'][0].items() if k!='team'])
rows=t['rows'];T8=CD('08')
for r,x in zip(rows,T8):
    for k,v in(('team',r['team']['name']),('pos',r['position']),('P',r['matches']),('W',r['wins']),('D',r['draws']),('L',r['losses']),('GF',r['scoresFor']),('GA',r['scoresAgainst']),('Pts',r['points']),('xG',r['expectedGoals']),('xGA',r['expectedGoalsAgainst'])): eq('08'+k+r['team']['name'],v,x[k])
    eq('08pm',r['expectedGoals']/r['matches'],x['xGpm']);eq('08apm',r['expectedGoalsAgainst']/r['matches'],x['xGApm'])
gd=sorted(((r['expectedGoals']-r['expectedGoalsAgainst'])/r['matches'],r['team']['name']) for r in rows)[::-1];print(gd[:4])
print('P',{r['team']['name']:r['matches'] for r in rows if r['matches']!=18})
A=[x for x in J('r0201-arsenal-seasonstats.json')][0]['seasonStatistics'];F=J('r0201-fcb-seasonstats.json')[0]['seasonStatistics'];U={x['name']:x['seasonStatistics'] for x in J('r0201-ucl-seasonstats-ars-fcb.json')}
# 05
K={'Expected assists':'expectedAssists','Distance covered':'kilometersCovered','Possession':'averageBallPossession','Completed passes':'accuratePasses','Big chances':'bigChances','Expected goals':'expectedGoals','Goals':'goalsScored','Corners':'corners','Shots':'shots','Completed dribbles':'successfulDribbles','Accurate long balls':'accurateLongBalls','Interceptions':'interceptions','Tackles':'tackles'}
c5=CD('05');eq('05n',len(c5),13)
for l,v in c5.items(): eq('05'+l,A['ranks'][K[l]]['rank'],v)
# 06
P=J('r0201-arsenal-playerStatistics.json')[0]['playerStatistics'];c6={x['name']:x for x in CD('06')}
q=[p for p in P if p['statistics']['minutesPlayed']>=450 and p['player']['position']!='G'];eq('06n',len(q),len(c6))
for p in q:
    s=p['statistics'];x=c6[p['player']['name']];eq('06min',s['minutesPlayed'],x['min'])
    for k in('goals','assists','keyPasses','expectedAssists','expectedGoals','touches','touchesInOppBox','ballRecovery','rating','matchesStarted','bigChancesCreated'): eq('06'+k+x['name'],s[k],x[k])
    for k,z in(('kp90','keyPasses'),('xa90','expectedAssists'),('box90','touchesInOppBox'),('rec90','ballRecovery')): eq('06'+k,s[z]*90/s['minutesPlayed'],x[k])
print('squad top assists',sorted(((p['statistics']['assists'],p['player']['name']) for p in P),reverse=True)[:4]);print('goals',sorted(((p['statistics']['goals'],p['player']['name']) for p in P),reverse=True)[:4]);print('kp90',sorted(((round(p['statistics']['keyPasses']*90/p['statistics']['minutesPlayed'],2),p['player']['name'],p['statistics']['minutesPlayed']) for p in P),reverse=True)[:6])
for p in P:
    if 'Saka' in p['player']['name']: print('Saka apps',{k:v for k,v in p['statistics'].items() if k in('appearances','matchesStarted','minutesPlayed','countRating')})
# 09
st={i['id']:i for f in'12' for i in J(f'r0201-match-stats-{f}.json')}
for e,x in zip((16363650,16938807,16938859,16363907,16363664,16938805,16363709,16363749),CD('09')):
    i=st[e];v=[(z['homeValue'],z['awayValue']) for p in i['statistics'] if p['period']=='ALL' for g in p['groups'] for z in g['statisticsItems'] if z['key']=='expectedGoals'][0]
    if i['homeTeam']!='Arsenal': v=v[::-1]
    eq('09'+x[0],list(v),x[1:])
# 11
ov=[g for g in A['goalDistributions'] if g['type']=='overall'][0]
for p in ov['periods']: eq('11',[p['scoredGoals'],p['concededGoals']],CD('11')[str(p['periodStart'])])
# 13,14
K={'Possession (%)':'averageBallPossession','Goals':'goalsScored','Expected goals':'expectedGoals','Shots':'shots','Big chances':'bigChances','Completed dribbles':'successfulDribbles','Crosses':'totalCrosses','Goals conceded':'goalsConceded','Shots faced':'shotsAgainst','Big chances faced':'bigChancesAgainst','Passes faced in own third':'totalFinalThirdPassesAgainst','Ball recoveries':'ballRecovery','Opponents caught offside':'offsidesAgainst'}
for x in CD('13')+CD('14'):
    a,b=(U['Arsenal'],U['FC Barcelona']) if x[0]=='Champions League' else(A,F);k=K[x[1]]
    for s,v in((a,x[2]),(b,x[3])):
        s=s['statistics'];eq('13/14'+x[0]+x[1],float(s[k] if k=='averageBallPossession' else s[k]/s['matches']),float(v))
# 03
av={i['id']:i['averagePositions'] for i in J('r0201-match-avgpos.json')};c3=CD('03')
for e,side,(ti,x) in zip((16363907,16938805),('away','home'),c3.items()):
    l=json.load(open(f'raw/match-{e}-lineups.json'))['items'][0]['lineups'][side]['players'];ids={p['player']['id'] for p in l if not p.get('substitute')}
    a={p['player']['id']:p for p in av[e][side] if p['player']['id'] in ids};eq('03n',len(a),11)
    for p in x[:-1]:
        r=a[p['id']];eq('03x',r['averageX'],p['x']);eq('03y',r['averageY'],p['y']);eq('03s',str(r['player']['jerseyNumber']),p['shirt'])
    o=[p['averageX'] for p in a.values() if p['player']['position']!='G'];eq('03m',sum(o)/10,x[-1]['mean_x']);print(ti,sum(o)/10)
# 04
c4=CD('04')
for nme,i in(('Calafiori',957602),('Rice',856714)):
    h=J(f'players-heatmap-{i}.json')[0];print(h['name'],[(k,v) for k,v in h['seasonHeatmap'].items() if k!='points']);p=h['seasonHeatmap']['points'];t=sum(z['count'] for z in p)
    eq('04pts',p,c4[nme]['pts']);th=[0,0,0];la=[0,0,0]
    for z in p: th[min(2,int(z['x']*3/100))]+=z['count'];la[2-min(2,int(z['y']*3/100))]+=z['count']
    th=[100*a/t for a in th];la=[100*a/t for a in la];print(nme,t,'own/mid/final',th,'L/C/R',la,'mean x',sum(z['x']*z['count'] for z in p)/t,'mean y',sum(z['y']*z['count'] for z in p)/t)
    for a,b in zip(th+la,c4[nme]['thirds']+c4[nme]['lanes']): eq('04'+nme,a,b,1e-6)
# 12
m=CD('12');print(m)
# UCL table
for it in J('ucl2627-standings.json'):
    t=it['standings']['tables'][0]
    for r in t['rows'][:11]: print(r['position'],r['team']['name'],r['matches'],r['points'],r['scoresFor'],r['scoresAgainst'])
d=J('arsenal-2627-squad-performance.json')[0]
for m in (d.get('nextMatches') or [])[:6]: print('NEXT',m['startTime'],m['uniqueTournament'],m['homeTeam'],m['awayTeam'])
# madrid
inc=json.load(open('raw/match-16938805-main.json'))['items'][0]['incidents'];raw=[g for g in inc if g['incidentType']=='goal' and not g['isHome']][::-1]
c10=CD('10');eq('10n',len(raw),len(c10))
for g,x in zip(raw,c10):
    eq('10',[g['time'],g.get('addedTime'),g['player']['name'],[g['homeScore'],g['awayScore']],g['footballPassingNetworkAction']],[x['minute'],x['added'],x['scorer'],x['score'],x['seq']])
    print('\n',g['time'],g.get('addedTime'),g['player']['name'])
    for a in x['seq']:
        P=lambda q:q and(round(100-q['x'],1),round(100-q['y'],1))
        print('  ',a['eventType'],a['player']['name'] if isinstance(a['player'],dict) else a['player'],'raw',(a['playerCoordinates']['x'],a['playerCoordinates']['y']),'flip',P(a['playerCoordinates']),'->',P(a.get('passEndCoordinates')),'assist' if a.get('isAssist') else '',a.get('xg'),a.get('goalShotCoordinates'))
print('\nITEMS',n,'BAD',len(bad));[print(b) for b in bad]
