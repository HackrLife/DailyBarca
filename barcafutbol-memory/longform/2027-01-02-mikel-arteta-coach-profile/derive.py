"""derived.json from raw/ only. r0201-* files are the 2 Jan 2027 (Sydney) pull; older files are the 30 Dec prep."""
import json
L=lambda f:json.load(open('raw/'+f))['items']
P=json.load(open('data.json'))   # prep: match list and lineups (starters) only
D={}
ars=next(i for i in L('r0201-arsenal-seasonstats.json'))['seasonStatistics']
fcb=L('r0201-fcb-seasonstats.json')[0]['seasonStatistics']
ucl={i['name']:i['seasonStatistics'] for i in L('r0201-ucl-seasonstats-ars-fcb.json')}
T=next(i for i in L('r0201-standings-fcb-ars.json') if i['id']==42)['standings']['tables'][0]['rows']
D['table']=[{'pos':r['position'],'team':r['team']['name'],'P':r['matches'],'W':r['wins'],'D':r['draws'],'L':r['losses'],'GF':r['scoresFor'],'GA':r['scoresAgainst'],'Pts':r['points'],'xG':r['expectedGoals'],'xGA':r['expectedGoalsAgainst'],
  'xGpm':r['expectedGoals']/r['matches'],'xGApm':r['expectedGoalsAgainst']/r['matches']} for r in T]
for k,rev in(('xGpm',True),('xGApm',False)):
    for n,r in enumerate(sorted(D['table'],key=lambda r:r[k],reverse=rev),1): r[k+'_rank']=n
for n,r in enumerate(sorted(D['table'],key=lambda r:r['xGApm']-r['xGpm']),1): r['xGDpm_rank']=n
D['ranks']={k:v['rank'] for k,v in ars['ranks'].items()}
D['ars_pl']=ars['statistics'];D['periods']={str(p['periodStart']):[p.get('scoredGoals',0),p.get('concededGoals',0)] for p in next(g for g in ars['goalDistributions'] if g['type']=='overall')['periods']}
keys=['goalsScored','goalsConceded','expectedGoals','shots','shotsAgainst','bigChances','bigChancesAgainst','successfulDribbles','totalPasses','totalCrosses','offsidesAgainst','totalFinalThirdPassesAgainst','ballRecovery','shotsOnTarget','longBallsTotalAgainst']
def pm(s): return {**{k:s[k]/s['matches'] for k in keys},'possession':s['averageBallPossession'],'matches':s['matches'],'conv':100*s['goalsScored']/s['shots'],'offsides_total':s['offsidesAgainst']}
D['cmp']={'ars_pl':pm(ars['statistics']),'fcb_ll':pm(fcb['statistics']),'ars_ucl':pm(ucl['Arsenal']['statistics']),'fcb_ucl':pm(ucl['FC Barcelona']['statistics'])}
# seasons
S=[]
for f,lab in(('1920','19/20'),('2021','20/21'),('2122','21/22'),('2223','22/23'),('2324','23/24'),('2425','24/25'),('2526','25/26')):
    i=L(f'arsenal-pl{f}.json')[0];s=i['seasonStatistics']['statistics'];r=next(r for r in i['standings']['tables'][0]['rows'] if r['team']['id']==42)
    S.append({'season':lab,'pos':r['position'],'pts':r['points'],'P':r['matches'],'GF':r['scoresFor'],'GA':r['scoresAgainst'],'headed':s['headedGoals'],'cs':s['cleanSheets'],'corners':s['corners']})
r=D['table'][0];s=ars['statistics'];S.append({'season':'26/27','pos':r['pos'],'pts':r['Pts'],'P':18,'GF':r['GF'],'GA':r['GA'],'headed':s['headedGoals'],'cs':s['cleanSheets'],'corners':s['corners']})
for x in S: x.update(ppm=x['pts']/x['P'],gfpm=x['GF']/x['P'],gapm=x['GA']/x['P'],headed_pct=100*x['headed']/x['GF'])
D['seasons']=S
D['results']=[{k:m[k] for k in('date_utc','competition','match','opponent','venue','gf','ga','result','event_id')} for m in P['matches_2026_27']]
# players
pl=[]
for p in L('r0201-arsenal-playerStatistics.json')[0]['playerStatistics']:
    s=p['statistics'];m=s['minutesPlayed']
    if m<450 or p['player']['position']=='G': continue
    pl.append({'name':p['player']['name'],'min':m,**{k:s.get(k) for k in('goals','assists','keyPasses','expectedAssists','expectedGoals','touches','touchesInOppBox','ballRecovery','rating','matchesStarted','bigChancesCreated')},'kp90':s['keyPasses']*90/m,'xa90':s['expectedAssists']*90/m,'box90':s['touchesInOppBox']*90/m,'rec90':s['ballRecovery']*90/m})
D['players']=sorted(pl,key=lambda p:-p['min'])
# matches
st={i['id']:i for f in'12' for i in L(f'r0201-match-stats-{f}.json')};sh={i['id']:i['shotmap'] for f in'12' for i in L(f'r0201-match-shots-{f}.json')};av={i['id']:i['averagePositions'] for i in L('r0201-match-avgpos.json')}
M=[]
for m in P['sampled_matches']:
    e=m['event_id'];i=st[e];h=i['homeTeam']=='Arsenal';side='home' if h else 'away'
    o={}
    for per in i['statistics']:
        if per['period'] in('ALL','1ST','2ND'):
            o[per['period']]={x['key']:[x['homeValue'],x['awayValue']][::1 if h else -1] for g in per['groups'] for x in g['statisticsItems']}
    st_ids={p['id'] for p in m['arsenal_average_positions'] if p['started']}
    ap=[{'id':p['player']['id'],'name':p['player']['name'],'shirt':p['player']['jerseyNumber'],'x':p['averageX'],'y':p['averageY'],'gk':p['player']['position']=='G'} for p in av[e][side] if p['player']['id'] in st_ids]
    out=[p for p in ap if not p['gk']]
    M.append({'event_id':e,'match':m['match'],'date':m['date_utc'],'comp':m['competition'],'score':[i['homeScore'],i['awayScore']],'ars_home':h,'stats':o,'xi':ap,'n_out':len(out),'mean_x':sum(p['x'] for p in out)/len(out),'goals':m['goals'],'subs':m['arsenal_substitutions']})
D['matches']=sorted(M,key=lambda m:m['date'])
# set piece / fast break shots across the eight
from collections import Counter
agg={'for':Counter(),'against':Counter()}
for m in M:
    for q in sh[m['event_id']]:
        who='for' if q['isHome']==m['ars_home'] else 'against';g=q['shotType']=='goal'
        for k in('all',q['situation']):agg[who][k+':shots']+=1;agg[who][k+':goals']+=g;agg[who][k+':xg']+=q['xg'] or 0
D['situations']=agg
# Madrid goals
inc=L('match-16938805-main.json')[0]['incidents'];G=[]
for g in inc:
    if g['incidentType']=='goal' and not g['isHome']:
        G.append({'minute':g['time'],'added':g.get('addedTime'),'scorer':g['player']['name'],'score':[g['homeScore'],g['awayScore']],'seq':g['footballPassingNetworkAction']})
D['madrid']=G[::-1]
h=lambda f:L(f)[0]
for n,i in(('Calafiori','957602'),('Rice','856714')):
    pts=h(f'players-heatmap-{i}.json')['seasonHeatmap']['points'];t=sum(p['count'] for p in pts)
    D.setdefault('heat',{})[n]={'pts':pts,'n':t,'thirds':[100*sum(p['count'] for p in pts if a<=p['x']<b)/t for a,b in((0,100/3),(100/3,200/3),(200/3,101))],'lanes':[100*sum(p['count'] for p in pts if a<=p['y']<b)/t for a,b in((200/3,101),(100/3,200/3),(0,100/3))]}
json.dump(D,open('derived.json','w'),ensure_ascii=False,indent=1)
a=D['table'][0];print(a);print(D['ranks']);print(D['periods'])
for k,v in D['cmp'].items(): print(k,{x:round(y,2) for x,y in v.items()})
for s in S: print({k:round(v,2) if isinstance(v,float) else v for k,v in s.items()})
for m in D['matches']: print(m['match'],m['n_out'],round(m['mean_x'],1),m['stats']['ALL']['expectedGoals'])
print({k:{a:round(b,2) for a,b in v.items()} for k,v in agg.items()})
for n in D['heat']: print(n,{k:v for k,v in D['heat'][n].items() if k!='pts'})
for p in D['players']: print(p['name'],p['min'],round(p['kp90'],2),round(p['xa90'],2),round(p['box90'],2),p['assists'],p['goals'])
