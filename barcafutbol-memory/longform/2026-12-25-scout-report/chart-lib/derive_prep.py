"""Prep derivations for the 25 Dec scout report. Run from the piece folder: python3 -I chart-lib/derive_prep.py
Reads raw/ only, writes data.json. per90 = total*90/minutesPlayed; percentile = (others below + 0.5*ties)/(n-1)*100."""
import json,glob
L=lambda f:json.load(open(f))['items']
F6='../2026-12-11-scout-report/raw/'
prof={p['id']:p for f in('raw/feeder-cb-profiles-89.json','raw/ger-fra-cb-profiles-93.json','raw/pool-cb-profiles-142.json') for p in L(f)}
def per(s):
    g=lambda k:(s.get(k) or 0); n=90/s['minutesPlayed']
    r=lambda x,d=2:round(x,6)
    return dict(minutes=s['minutesPlayed'],rating=r(g('rating')),passPct=r(g('accuratePassesPercentage'),1),passes_p90=r(g('totalPasses')*n,1),
      finalThirdPasses_p90=r(g('accurateFinalThirdPasses')*n),oppHalfPasses_p90=r(g('accurateOppositionHalfPasses')*n),longBalls_p90=r(g('accurateLongBalls')*n),longBallPct=r(g('accurateLongBallsPercentage'),1),
      keyPasses_p90=r(g('keyPasses')*n),tackles_p90=r(g('tackles')*n),interceptions_p90=r(g('interceptions')*n),recoveries_p90=r(g('ballRecovery')*n),clearances_p90=r(g('clearances')*n),
      possWonAttThird_p90=r(g('possessionWonAttThird')*n),groundDuelPct=r(g('groundDuelsWonPercentage'),1),aerialPct=r(g('aerialDuelsWonPercentage'),1),aerialsWon=g('aerialDuelsWon'),
      dribbledPast_p90=r(g('dribbledPast')*n),fouls_p90=r(g('fouls')*n),possessionLost_p90=r(g('possessionLost')*n),errorsToShot=g('errorLeadToShot'),errorsToGoal=g('errorLeadToGoal'),topSpeed=s.get('topSpeed'))
def pool(files,minm):
    out={}
    for f in files:
        for t in L(f):
            for p in t['playerStatistics']:
                pl,s=p['player'],p['statistics']; pos=pl.get('positionsDetailed') or []
                if pos[:1]==['DC'] and (s.get('minutesPlayed') or 0)>=minm: out[pl['id']]=dict(id=pl['id'],name=pl['name'],team=t['name'],pos=pos,**per(s))
    return list(out.values())
ned=pool(sorted(glob.glob('raw/ned-teamstats*')),600); gf=pool(sorted(glob.glob('raw/ger-fra-teamstats*')),600)
fee=pool([f for f in sorted(glob.glob(F6+'*teamstats*')) if '/ned-' not in f],600)
low={'dribbledPast_p90','fouls_p90','possessionLost_p90','errorsToShot'}
def pct(P,pid):
    me=[p for p in P if p['id']==pid][0]; o=[p for p in P if p['id']!=pid]; R={}
    for k in me:
        if k in('id','name','team','pos','minutes','aerialsWon','errorsToGoal'):continue
        if me[k] is None: continue
        v=[p[k] for p in o if p[k] is not None]; below=sum(x<me[k] for x in v)+.5*sum(x==me[k] for x in v); q=below/len(v)*100
        R[k]=round(100-q if k in low else q)
    return R
SL=L('raw/shortlist-profile-attributes-seasonStatistics.json')
short=[dict(id=p['id'],name=p['name'],team=p['team'],dateOfBirth=p['dateOfBirth'],foot=p['preferredFoot'],height=p['height'],marketValueEUR=p['marketValue'],contractUntil=p['contractUntil'],strengths=p['strengths'],weaknesses=p['weaknesses'],league=p['seasonStatistics']['uniqueTournament'],apps=p['seasonStatistics']['statistics']['appearances'],**per(p['seasonStatistics']['statistics'])) for p in SL]
c=L('raw/player-1000228-career-ratings-lastMatches.json')[0]
nm=lambda v:v['name'] if isinstance(v,dict) else v
log=[dict(eventId=r['eventId'],ts=r['startTimestamp'],home=r['event']['homeTeam']['name'],away=r['event']['awayTeam']['name'],score=f"{r['event']['homeScore'].get('current')}-{r['event']['awayScore'].get('current')}",rating=r['rating']) for r in sorted(c['seasonRatings'],key=lambda r:r['startTimestamp'])]
car=[dict(season=x['year'],team=nm(x['team']),comp=nm(x['uniqueTournament']),**per(x['statistics'])) for x in c['careerStatistics'] if x['statistics'].get('minutesPlayed')]
def bm(f):
    m=L(f)[0]; ps=m['lineups']['home']['players']+m['lineups']['away']['players']; b=[p for p in ps if p['player']['id']==1000228]
    miss=[p for s in('home','away') for p in m['lineups'][s].get('missingPlayers') or [] if p['player']['id']==1000228]
    return dict(eventId=m['id'],url=f"https://www.sofascore.com/football/match/{m['slug']}#id:{m['id']}",date=m['date'],home=m['homeTeam'],away=m['awayTeam'],score=f"{m['homeScore']}-{m['awayScore']}",inSquad=bool(b),substitute=b[0]['substitute'] if b else None,stats=b[0].get('statistics') if b else None,missing=[{k:x.get(k) for k in('type','description','expectedEndDate')} for x in miss])
ms=[bm(f'raw/match-{i}-{s}.json') for i,s in((16312124,'statistics-lineups'),(16316804,'statistics-lineups'),(16945614,'lineups'),(16312144,'lineups'))]
allp=gf+ned+fee
cand=[dict(p,dob=prof[p['id']]['dateOfBirth'],foot=prof[p['id']]['preferredFoot'],value=prof[p['id']]['marketValue'],contract=prof[p['id']]['contractUntil']) for p in allp if p['id'] in prof and prof[p['id']]['preferredFoot'] in('Left','Both') and prof[p['id']]['dateOfBirth']>='2001-12-25']
for pid in(1890313,1064177):
    q=next(p for p in allp if p['id']==pid); z=prof[pid]
    short.append(dict(q,dateOfBirth=z['dateOfBirth'],foot=z['preferredFoot'],height=z['height'],marketValueEUR=z['marketValue'],contractUntil=z['contractUntil'],strengths=None,weaknesses=None,league='VriendenLoterij Eredivisie'))
cand.sort(key=lambda p:-p['rating'])

# --- role split: league matches by starting slot in the back four (lineup order is keeper, then right to left; checked against averageY) ---
ids=[r['eventId'] for r in log]; role=[]
for i in ids:
    f=f'raw/match-{i}-lineups-averagePositions.json'
    import os
    if os.path.exists(f): m=L(f)[0]; ap=m['averagePositions']
    else: m=L(f'raw/match-{i}-statistics-lineups.json')[0]; ap=L(f'raw/match-{i}-incidents-shotmap-averagePositions.json')[0]['averagePositions']
    side='home' if m['homeTeam']=='AFC Ajax' else 'away'; form=m[side+'Formation']; pl=m['lineups'][side]['players']
    st=[p for p in pl if not p['substitute']]; b=[p for p in pl if p['player']['id']==1000228][0]; idx=[p['player']['id'] for p in st].index(1000228) if not b['substitute'] else None
    a=[q for q in ap[side] if q['player']['id']==1000228][0]
    r='sub' if idx is None else {1:'RB',2:'RCB',3:'LCB',4:'LB'}.get(idx,'MF') if form.startswith('4') else f'slot{idx}'
    role.append(dict(eventId=i,date=m['date'],opponent=m['awayTeam'] if side=='home' else m['homeTeam'],venue=side,score=f"{m['homeScore']}-{m['awayScore']}",formation=form,role=r,avgX=round(a['averageX'],1),avgY=round(a['averageY'],1),backFour=[p['player']['name'] for p in st[1:5]],stats=b['statistics']))
def agg(R):
    t=lambda k:sum((x['stats'].get(k) or 0) for x in R); m=t('minutesPlayed'); n=90/m
    return dict(matches=len(R),minutes=m,meanRating=round(sum(x['stats']['rating'] for x in R)/len(R),2),passPct=round(100*t('accuratePass')/t('totalPass'),1),passes_p90=round(t('totalPass')*n,1),oppHalfPasses_p90=round(t('accurateOppositionHalfPasses')*n,1),keyPasses_p90=round(t('keyPass')*n,2),recoveries_p90=round(t('ballRecovery')*n,2),tackles_p90=round(t('totalTackle')*n,2),interceptions_p90=round(t('interceptionWon')*n,2),duelPct=round(100*t('duelWon')/(t('duelWon')+t('duelLost')),1),aerialsWonLost=[t('aerialWon'),t('aerialLost')],meanAvgX=round(sum(x['avgX'] for x in R)/len(R),1),meanAvgY=round(sum(x['avgY'] for x in R)/len(R),1))
split={k:agg([x for x in role if x['role']==k]) for k in sorted({x['role'] for x in role})}
split['all']=agg(role)
D=dict(meta=dict(piece='Scout report, Fri 25 Dec 2026 (Sydney)',pick='Youri Baas (1000228)',pulled='2026-12-23 23:35-23:41 UTC',source='raw/*.json only',pools=dict(eredivisie=f'{len(ned)} listed centre-backs, 600+ league min, pulled 23 Dec UTC',gerFra=f'{len(gf)}, pulled 23 Dec UTC',otherFeeders=f'{len(fee)}, raw of 9-10 Dec UTC (POR, BEL, AUT, SUI, DEN)')),
 shortlist=short,baas_percentiles_eredivisie=pct(ned,1000228),leftFootedU25=cand,baas_season_log=log,baas_career=car,baas_matches=ms,baas_league_role_log=role,baas_role_split=split,pool_eredivisie=ned,pool_ger_fra=gf,pool_other_feeders=fee)
json.dump(D,open('data.json','w'),ensure_ascii=False,indent=1)
print(D['meta']['pools']); print(D['baas_percentiles_eredivisie'])
for p in short: print({k:p[k] for k in p if k not in('dateOfBirth','strengths','weaknesses','league','id','height')})
print([(p['name'],p['team'],p['minutes'],p['rating']) for p in cand])
for m in ms: print({k:v for k,v in m.items() if k!='stats'}, m['stats'] and {k:m['stats'].get(k) for k in('minutesPlayed','rating','touches','totalPass','accuratePass','duelWon','duelLost','aerialWon','aerialLost','interceptionWon','ballRecovery','totalTackle','challengeLost','goals','errorLeadToAShot')})


for x in role: print(x['date'],x['opponent'],x['score'],x['formation'],x['role'],x['avgX'],x['avgY'],x['stats']['minutesPlayed'],x['stats']['rating'],x['backFour'])
for k,v in split.items(): print(k,v)
