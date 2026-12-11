import json,os
R=json.load(open('checks/checker-a/recomputed.json'))
C=lambda n: json.load(open('chart-data/'+n))
bad=[];n=0
def chk(label,a,b,tol=0.0015):
    global n; n+=1
    ok = (abs(a-b)<=tol) if isinstance(a,(int,float)) and isinstance(b,(int,float)) else a==b
    if not ok: bad.append((label,a,b))
c=C('01-the-need.json')
for r in c['rows']:
    s=[x for x in R['barca_st_listed'] if x['id']==r['id']][0]
    chk('01 age '+r['name'],r['age_on_2026_12_11'],s['age']); chk('01 contract '+r['name'],r['contractUntil'],s['contract'])
lmin={831005:1117,794839:308,1961596:17,1539491:0}; lg={831005:21,794839:3,1961596:0,1539491:0}
for r in c['rows']: chk('01 min '+r['name'],r['laliga_minutes'],lmin[r['id']]); chk('01 goals '+r['name'],r['laliga_goals'],lg[r['id']])
c=C('02-the-screen.json'); chk('02 stages',[s[0] for s in c['stages']],[R['pool_n'],R['cleared_bar'],R['age_band_18_23'],5,1]); chk('02 by league',c['pool_by_league'],R['pool_by_league']); chk('02 teams',c['teams_read'],90)
for f,xk,yk in [('03-press-and-chances.json','ballRecovery_p90','xG_p90'),('07-engine.json','km_p90','sprints_p90')]:
    c=C(f); chk(f+' n',len(c['points']),133)
    vb=[p for p in c['points'] if p['name']=='Thom van Bergen'][0]
    chk(f+' vb x',vb['x'],R['vb_pool_row'][xk],0.0006); chk(f+' vb y',vb['y'],R['vb_pool_row'][yk],0.0006)
    m=c['medians']; chk(f+' med xG',m['xG_p90'],R['pool_medians']['xG_p90'],0.0006); chk(f+' med rec',m['ballRecovery_p90'],R['pool_medians']['ballRecovery_p90'],0.0006)
    chk(f+' med km',m['km_p90'],R['median_km_p90_all133'],0.0006); chk(f+' med spr',m['sprints_p90'],R['median_sprints_p90_all133'],0.0006)
c=C('04-form.json'); chk('04 n',len(c['matches']),15)
for a,b in zip(c['matches'],R['vb_form']):
    for k in ['round','gf','ga','res','rating','home']: chk('04 R%s %s'%(b['round'],k),a[k],b[k])
c=C('05-pizza.json')
for m in c['metrics']:
    chk('05 pct '+m['metric'],m['percentile'],R['vb_pool_pct'][m['metric']],0.06); chk('05 rank '+m['metric'],m['pool_rank_of_133'],R['vb_pool_rank'][m['metric']])
c=C('06-heatmaps.json'); z=c['zone_shares']
chk('06 vb pts',z['1413536']['points'],876); chk('06 vb own',z['1413536']['own_half_pct'],30.4,0.05); chk('06 gj pts',z['794839']['points'],181); chk('06 gj own',z['794839']['own_half_pct'],22.7,0.05)
c=C('08-finishing.json')['season']
for k in ['goals','penaltyGoals','penaltiesTaken','expectedGoals','expectedGoalsOnTarget','totalShots','shotsOnTarget','shotsOffTarget','blockedShots','shotsFromInsideTheBox','shotsFromOutsideTheBox','minutesPlayed']:
    chk('08 '+k,c[k],R['vb_season_stats'][k] if k in R['vb_season_stats'] else {'penaltyGoals':1,'penaltiesTaken':2}[k],0.0001)
c=C('09-three-seasons.json')
ref={s['year']:s for s in R['vb_eredivisie_xg_seasons']}
for s in c['seasons']:
    r=ref[s['season']]; chk('09 xg90 '+s['season'],s['xG_p90'],r['xG_p90'],0.0006); chk('09 np '+s['season'],s['np_goals_p90'],r['np_p90'],0.0006); chk('09 sh '+s['season'],s['shots_p90'],r['shots_p90'],0.0006); chk('09 gap '+s['season'],s['goals_minus_xG'],r['g_minus_xG'],0.006)
c=C('10-vs-incumbents.json')['rows']
for p,row in c.items():
    for k in ['np_goals_p90','xG_p90','shots_p90','xA_p90','keyPasses_p90','touchesInOppBox_p90','possWonAttThird_p90','ballRecovery_p90']:
        chk('10 %s %s'%(p,k),row[k],R['incumbents'][p][k],0.0006)
    for k in ['aerialWonPct','passPct']: chk('10 %s %s'%(p,k),row[k],R['incumbents'][p][k],0.06)
c=C('11-risks.json')
for m in c['metrics']:
    ref=R['vb_pool_pct_inverted'] if m['inverted'] else R['vb_pool_pct']
    chk('11 '+m['metric'],m['percentile'],ref[m['metric']],0.06)
c=C('12-shortlist.json')
for r in c['rows']:
    s=R['shortlist'][r['name']]
    for k in ['minutes','age','value','contract']: chk('12 %s %s'%(r['name'],k),r[k],s[k])
    for k in ['np_goals_p90','xG_p90','shots_p90','xA_p90','possWonAttThird_p90','ballRecovery_p90','aerialWonPct']: chk('12 %s %s'%(r['name'],k),r[k],s[k],0.0006)
c=C('13-value.json'); chk('13 n',len(c['points']),34)
bv={b[0]:b for b in R['band_values']}
for p in c['points']: chk('13 '+p['name']+' value',p['value_eur'],bv[p['name']][1]); chk('13 '+p['name']+' xg',p['xG_p90'],bv[p['name']][2],0.0006)
print('chart-data checks',n,'mismatches',len(bad))
for b in bad: print(b)
