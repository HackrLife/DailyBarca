"""Every figure used in the piece, computed from raw files. Run from this folder."""
import json, glob
M='../../matches/2026-27/'
team=json.load(open('raw/team-last-next-standings.json'))['items'][0]
ss=json.load(open('raw/team-seasonStatistics-squad.json'))['items'][0]['seasonStatistics']['statistics']
rows=team['standings']['tables'][0]['rows']
R={r['team']['name']:r for r in rows}
ms=[m for m in team['lastMatches'] if m['uniqueTournamentId']!=853]
def gfga(m):
    h=m['homeTeamId']==2817
    return (m['homeScore'],m['awayScore']) if h else (m['awayScore'],m['homeScore'])
out={}
assert len(ms)==25
b=[m for m in ms if m['startTime']<'2026-12-02']; a=[m for m in ms if m['startTime']>='2026-12-02']
f=lambda L:dict(n=len(L),gf=sum(gfga(m)[0] for m in L),ga=sum(gfga(m)[1] for m in L),ga_pm=round(sum(gfga(m)[1] for m in L)/len(L),3),cs=sum(gfga(m)[1]==0 for m in L))
out['all_comps_before']=f(b); out['all_comps_since']=f(a)
# LaLiga split
def stat(o,key):
    if isinstance(o,dict):
        if o.get('key')==key: return o
        for v in o.values():
            r=stat(v,key)
            if r: return r
    elif isinstance(o,list):
        for v in o:
            r=stat(v,key)
            if r: return r
files={16462494:(M+'2026-12-05*/raw/statistics.json','away'),16462535:(M+'2026-12-12*/raw/review/statistics-incidents-lineups.json','home'),16462559:(M+'2026-12-19*/raw/statistics-incidents*.json','away')}
keys=['expectedGoals','bigChanceCreated','totalShotsOnGoal']
per={16462558:{k:json.load(open('raw/match-16462558-statistics-TRANSCRIBED.json'))['statistics_ALL'][k]['away'] for k in keys}}
for i,(g,side) in files.items():
    d=json.load(open(glob.glob(g)[0])); per[i]={k:stat(d,k)[side+'Value'] for k in keys}
# xG was revised after match night (Celta, Málaga). Use the later lineups pulls (sum of opponents' player xG),
# which add up to the season table's 18.70. Real Sociedad: match folder.
def oppxg(p):
    d=json.load(open(p)); tot={}
    def w(o):
        if isinstance(o,dict):
            if 'statistics' in o and isinstance(o['statistics'],dict) and 'teamId' in o and o['teamId']!=2817:
                pid=(o.get('player') or {}).get('id') or o.get('id'); tot[pid]=o['statistics'].get('expectedGoals') or 0
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(d); return round(sum(tot.values()),4)
for i in per:
    q=glob.glob('../2026-12-16-rodri-vs-marc-bernal/raw/lineups/*match-%d.json'%i) or glob.glob(M+'*_%d/raw/lineups.json'%i)
    per[i]['expectedGoals']=oppxg(q[0])
S={k:sum(p[k] for p in per.values()) for k in keys}
ll=[m for m in ms if m['uniqueTournamentId']==8]; la=[m for m in ll if m['startTime']>='2026-12-02']
assert {m['id'] for m in la}==set(per)
S['ga']=sum(gfga(m)[1] for m in la)
T={'ga':ss['goalsConceded'],'expectedGoals':R['FC Barcelona']['expectedGoalsAgainst'],'bigChanceCreated':ss['bigChancesAgainst'],'totalShotsOnGoal':ss['shotsAgainst']}
out['laliga_opponents_per_match']=per; out['laliga_since_2dec_4']={k:round(v,3) for k,v in S.items()}; out['laliga_season_18']=T
out['per_match_before_14']={k:round((T[k]-S[k])/14,3) for k in T}; out['per_match_since_4']={k:round(S[k]/4,3) for k in T}
# goal chase
g=[gfga(m)[0] for m in ll]; c=[]; t=0
for x in g: t+=x; c.append(t)
out['league_goals_by_match']=g; out['cumulative']=c; assert t==71
out['three_plus']=sum(x>=3 for x in g)
out['need_per_match_for_122']=(122-71)/20; out['pace_now']=71/18; xg=R['FC Barcelona']['expectedGoals']
out['xg_pm']=xg/18; out['total_if_rest_at_xg_rate']=71+20*xg/18
# Raphinha
rp=json.load(open('../2026-12-23-raphinha-profile/data.json'))['competitions']['LaLiga']
out['raphinha']={'laliga_goals':rp['goals'],'minutes':rp['minutes'],'share':rp['goals']/71,'teams_with_fewer':[r['team']['name'] for r in rows if r['scoresFor']<rp['goals']]}
# Rodri
pr=[i for i in json.load(open('raw/players-olmo-rodri-seasonStatistics.json'))['items'] if i['id']==827606][0]['seasonStatistics']['statistics']
out['rodri_season']={k:pr[k] for k in['appearances','matchesStarted','minutesPlayed','accuratePasses','totalPasses','totalDuelsWon','duelLost','totalDuelsWonPercentage','ballRecovery','tackles','interceptions']}
def pl(o,pid):
    if isinstance(o,dict):
        if (o.get('id')==pid or (o.get('player') or {}).get('id')==pid if isinstance(o.get('player'),dict) else o.get('id')==pid) and 'statistics' in o: return o['statistics']
        for v in o.values():
            r=pl(v,pid)
            if r: return r
    elif isinstance(o,list):
        for v in o:
            r=pl(v,pid)
            if r: return r
RL='../2026-12-16-rodri-vs-marc-bernal/raw/lineups/*match-%d.json'
lg={16421123:'Deportivo',16462558:'Atlético',16462494:'Celta',16938782:'Man City',16462535:'Málaga',17625402:'Zaragoza',16462559:'Real Sociedad'}
rod={}
for i,n in lg.items():
    p=glob.glob(RL%i) or glob.glob(M+f'*_{i}/raw/review/lineups.json') or glob.glob(M+f'*_{i}/raw/lineups.json')
    s=pl(json.load(open(p[0])),827606)
    rod[n]={k:(s or {}).get(k) for k in['minutesPlayed','duelWon','duelLost','accuratePass','totalPass','ballRecovery','rating']} if s else None
out['rodri_month']=rod
V=[v for v in rod.values() if v and v['minutesPlayed']]
out['rodri_month_sum']={k:sum(v[k] or 0 for v in V) for k in['minutesPlayed','duelWon','duelLost','accuratePass','totalPass','ballRecovery']}
json.dump(out,open('datapoints.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
