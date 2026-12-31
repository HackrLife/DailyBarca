"""Build data.json for Espanyol v FC Barcelona (event 16462582) from raw/*.json. Every derived figure is computed here.
LaLiga position-group percentiles read longform/2026-12-30-pedri-vs-vitinha/raw/teamstats (pulled 28 Dec 2026, no LaLiga match since)."""
import json, os, glob
R=os.path.dirname(os.path.abspath(__file__)); RAW=R+'/raw/'
TS=os.path.normpath(R+'/../../../longform/2026-12-30-pedri-vs-vitinha/raw/teamstats/')
L=lambda f: json.load(open(RAW+f))['items']
ESP,BAR=2814,2817
gaps=[]
meta=L('meta.json')[0]
ident={'event':meta['id']==16462582,'kickoff':meta['startTime']=='2027-01-02T20:00:00Z','home':meta['homeTeamId']==ESP,'away':meta['awayTeamId']==BAR,
 'laliga_26_27':meta['uniqueTournamentId']==8 and meta['seasonId']==97268,'round18':meta['round']==18,'notstarted':meta['statusType']=='notstarted'}
assert all(ident.values()),ident
if meta['referee'] is None: gaps.append('referee not published at scrape time')

# standings
T=L('teams-standings-lastMatches.json')
rows=[{'pos':r['position'],'team':r['team']['name'],'id':r['team']['id'],'P':r['matches'],'W':r['wins'],'D':r['draws'],'L':r['losses'],'GF':r['scoresFor'],'GA':r['scoresAgainst'],
 'pts':r['points'],'xG':r.get('expectedGoals'),'xGA':r.get('expectedGoalsAgainst'),'rating':r.get('avgRating')} for r in next(t for t in T[0]['standings']['tables'] if t['type']=='total')['rows']]

# season stats
season={}
for tid,k in((ESP,'espanyol'),(BAR,'barcelona')):
    s=L(f'team-{tid}-seasonStatistics-squad.json')[0]; st=s['seasonStatistics']
    n=st['statistics']['matches']
    season[k]={'source':f'raw/team-{tid}-seasonStatistics-squad.json','statistics':st['statistics'],'ranks':st['ranks'],
      'perMatch':{q:round(st['statistics'][q]/n,2) for q in('goalsScored','goalsConceded','expectedGoals','shots','shotsAgainst','shotsOnTarget','shotsOnTargetAgainst','bigChances','bigChancesAgainst','corners','fouls','totalCrosses','fastBreakShots') if st['statistics'].get(q) is not None},
      'perMatch_formula':'season total / matches','goalPeriods_raw':st['goalDistributions'],
      'injuries':[{'player':p['player']['name'],'id':p['player']['id'],**{a:(p['player'].get('injuryStatus') or p['player'].get('injury')).get(a) for a in('reason','status','expectedReturnDateData')}}
                  for p in s['squad'] if p['player'].get('injuryStatus') or p['player'].get('injury')]}

# match-by-match, split by coach
M={}
for f in sorted(glob.glob(RAW+'match*.json')):
    for i in json.load(open(f))['items']:
        if i.get('statusType')=='finished' and 'homeManager' in i and 'statistics' in i: M[i['id']]=(i,os.path.basename(f))
KEYS=('ballPossession','expectedGoals','totalShotsOnGoal','shotsOnGoal','bigChanceCreated','cornerKicks','fouls','yellowCards')
def stat(i,home):
    d={}
    for p in i.get('statistics') or []:
        if p['period']!='ALL': continue
        for g in p['groups']:
            for x in g['statisticsItems']:
                if x['key'] in KEYS: d[x['key']]=(x['homeValue'],x['awayValue']) if home else (x['awayValue'],x['homeValue'])
    return d
log=[]
for i,f in sorted(M.values(),key=lambda x:x[0]['date']):
    if 'Espanyol' not in(i['homeTeam'],i['awayTeam']) or i['season']=='LaLiga 25/26': continue
    h=i['homeTeam']=='Espanyol'; gf,ga=(i['homeScore'],i['awayScore']) if h else (i['awayScore'],i['homeScore'])
    log.append({'eventId':i['id'],'url':i['url'],'date':i['date'],'comp':i['tournament'],'round':i.get('round'),'venue':'H' if h else 'A','opponent':i['awayTeam'] if h else i['homeTeam'],
      'gf':gf,'ga':ga,'result':'W' if gf>ga else 'D' if gf==ga else 'L','coach':i['homeManager'] if h else i['awayManager'],
      'formation':i.get('homeFormation') if h else i.get('awayFormation'),'stats_espanyol_opponent':stat(i,h),'source':'raw/'+f})
split={}
for c in dict.fromkeys(m['coach'] for m in log):
    ms=[m for m in log if m['coach']==c and m['comp']=='LaLiga']; n=len(ms)
    if not n: continue
    s=lambda k,j: sum(m['stats_espanyol_opponent'][k][j] for m in ms if k in m['stats_espanyol_opponent'])
    W,D,Lo=(sum(m['result']==r for m in ms) for r in 'WDL')
    split[c]={'laliga_matches':n,'W':W,'D':D,'L':Lo,'points':3*W+D,'pointsPerMatch':round((3*W+D)/n,2),'GF':sum(m['gf'] for m in ms),'GA':sum(m['ga'] for m in ms),
      'cleanSheets':sum(m['ga']==0 for m in ms),'xG':round(s('expectedGoals',0),2),'xGA':round(s('expectedGoals',1),2),'xG_pm':round(s('expectedGoals',0)/n,2),'xGA_pm':round(s('expectedGoals',1)/n,2),
      'shots_pm':round(s('totalShotsOnGoal',0)/n,1),'shotsAgainst_pm':round(s('totalShotsOnGoal',1)/n,1),'possession_avg':round(s('ballPossession',0)/n,1),
      'formula':'sums over the LaLiga match pages; per match = sum / matches; points = 3W + D','eventIds':[m['eventId'] for m in ms]}
_six=[m for m in log if m['comp']=='LaLiga' and m['coach'] in('Eder Sarabia','Jon Lopez')]; _x=lambda j: round(sum(m['stats_espanyol_opponent']['expectedGoals'][j] for m in _six),2)
six={'note':"Eder Sarabia's five match pages plus Deportivo (16421108), where the page names Jon Lopez but La Grada, 28 Dec, gives Sarabia's debut",'matches':len(_six),**{r:sum(m['result']==r for m in _six) for r in 'WDL'},
 'points':sum({'W':3,'D':1,'L':0}[m['result']] for m in _six),'GF':sum(m['gf'] for m in _six),'GA':sum(m['ga'] for m in _six),'cleanSheets':sum(m['ga']==0 for m in _six),'xG':_x(0),'xGA':_x(1)}
E_row=next(r for r in rows if r['id']==ESP)
checks={'log_matches==table':len([m for m in log if m['comp']=='LaLiga'])==E_row['P'],'log_points==table':sum(v['points'] for v in split.values())==E_row['pts'],
 'log_GF==table':sum(v['GF'] for v in split.values())==E_row['GF'],'log_GA==table':sum(v['GA'] for v in split.values())==E_row['GA'],
 'sum_match_xG':round(sum(v['xG'] for v in split.values()),2),'table_xG':E_row['xG'],'sum_match_xGA':round(sum(v['xGA'] for v in split.values()),2),'table_xGA':E_row['xGA']}

# goals and shots, sampled matches
sample={}
for i,f in M.values():
    if not i.get('shotmap'): continue
    sm=i['shotmap']; 
    sample[i['id']]={'match':i['name'],'date':i['date'],'url':i['url'],'score':f"{i['homeScore']}-{i['awayScore']}",'formations':[i.get('homeFormation'),i.get('awayFormation')],
      'coaches':[i['homeManager'],i['awayManager']],'source':'raw/'+f,'shots':[{'home':s.get('isHome'),'player':(s.get('player') or {}).get('name'),'type':s.get('shotType'),'situation':s.get('situation'),
      'xg':s.get('xg'),'xgot':s.get('xgot'),'time':s.get('time'),'xy':s.get('playerCoordinates')} for s in sm]}

# players
def group(p):
    d=(p.get('positionsDetailed') or [None])[0]
    return {'GK':'GK','DC':'CB','DR':'FB','DL':'FB','DM':'CM','MC':'CM','AM':'AM','MR':'WG','ML':'WG','RW':'WG','LW':'WG','ST':'ST'}.get(d)
P90=('goals','assists','expectedGoals','expectedAssists','keyPasses','bigChancesCreated','totalShots','shotsOnTarget','successfulDribbles','tackles','interceptions','clearances','groundDuelsWon','aerialDuelsWon','accurateFinalThirdPasses','accurateLongBalls','touches','fouls','wasFouled','possessionWonAttThird','blockedShots','dribbledPast')
league=[]
for f in sorted(glob.glob(TS+'/laliga-*.json')):
    it=json.load(open(f))['items'][0]
    for p in it['playerStatistics']: league.append((it['id'],p))
MIN=600
def p90(st): return {k:round(st[k]*90/st['minutesPlayed'],3) for k in P90 if st.get(k) is not None and st['minutesPlayed']}
pool={}
for t,p in league:
    if p['statistics']['minutesPlayed']>=MIN and group(p['player']): pool.setdefault(group(p['player']),[]).append(p90(p['statistics']))
players={}
for tid,k in((ESP,'espanyol'),(BAR,'barcelona')):
    out=[]
    old={p['player']['id']:p['statistics']['minutesPlayed'] for t,p in league if t==tid}
    for p in L(f'team-{tid}-playerStatistics.json')[0]['playerStatistics']:
        s=p['statistics']; g=group(p['player']); v=p90(s) if s['minutesPlayed'] else {}
        r={'id':p['player']['id'],'name':p['player']['name'],'positions':p['player'].get('positionsDetailed'),'group':g,'laliga':s,'per90':v,'per90_formula':'total * 90 / minutesPlayed',
           'minutes_match_28Dec_pool':old.get(p['player']['id'])==s['minutesPlayed']}
        if g and s['minutesPlayed']>=MIN:
            r['percentile']={m:round(100*sum(x[m]<v[m] for x in pool[g] if m in x)/len([x for x in pool[g] if m in x])) for m in v}
            r['percentile_set']=f'LaLiga 26/27 {g}, {MIN}+ minutes, n={len(pool[g])}; share of the group strictly below the player'
        out.append(r)
    players[k]=sorted(out,key=lambda r:-r['laliga']['minutesPlayed'])
checks['espanyol_players_same_minutes_as_28Dec_pool']=all(r['minutes_match_28Dec_pool'] for r in players['espanyol'])
checks['barca_players_same_minutes_as_28Dec_pool']=all(r['minutes_match_28Dec_pool'] for r in players['barcelona'])

x=L('match-lineups-headToHead-form-managers-streaks.json')[0]; lu=x['lineups']
lineups={s:{'formation':lu[s].get('formation'),'predictedXI':[q['player']['name'] for q in lu[s]['players']],
   'missing':[{'player':m['player']['name'],'reason':m.get('description'),'expectedEnd':m.get('expectedEndDate')} for m in lu[s].get('missingPlayers') or []]} for s in('home','away')}
lineups['confirmed']=lu['confirmed']
h2h=[{'eventId':h['id'],'date':h['startTime'][:10],'comp':h['uniqueTournament'],'home':h['homeTeam'],'away':h['awayTeam'],'hs':h['homeScore'],'as':h['awayScore'],'url':h.get('url')} for h in x['headToHeadMatches'] if h.get('statusType','finished')=='finished' and h['homeScore'] is not None]
recent=[h for h in h2h if h['comp']=='LaLiga'][:10]
gaps+=['predicted line-ups are Sofascore predictions, not confirmed; refresh on build day','no player pass maps pulled (playerDetails not run for finished Espanyol matches)',
 'season heatmaps saved for Roberto Fernández, Gordon, Lamine Yamal, Javi Hernández, El Hilali and Raphinha only','no lineups or shot maps for the ten Espanyol matches pulled as statistics only','Copa match at Sestao River has no xG']
json.dump({'identity':ident,'match':meta,'standings':rows,'seasonStats':season,'espanyolLog':log,'coachSplit':split,'sarabiaSixMatches':six,'checks':checks,'sampledMatches':sample,'players':players,'lineups':lineups,
 'headToHead':{'recentLaLiga10':recent,'all':h2h,'sofascoreTeamDuel':x['headToHead'].get('teamDuel')},'teamStreaks':x.get('teamStreaks'),'pregameForm':x.get('pregameForm'),'transcription_gaps':gaps},
 open(R+'/data.json','w'),ensure_ascii=False,indent=1)
print(six); print(json.dumps(checks,indent=1)); print(json.dumps(split,indent=1,ensure_ascii=False))
for r in players['espanyol'][:18]: print(r['name'],r['group'],r['laliga']['minutesPlayed'],r.get('percentile_set','')[:60],{m:r['percentile'][m] for m in('expectedGoals','keyPasses','expectedAssists','tackles','aerialDuelsWon','successfulDribbles') if m in r['percentile']} if 'percentile' in r else '')
for r in recent: print(r)
print({k:len(v['shots']) for k,v in sample.items()})
