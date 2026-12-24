import json
def L(f):
    j=json.load(open('raw/'+f+'.json')); return j['items'] if isinstance(j,dict) else j
def show(s):
    m=s['minutesPlayed'];g=lambda k:(s.get(k) or 0)
    r=lambda k:round(g(k)*90/m,3)
    return dict(min=m,app=s.get('appearances'),rat=round(g('rating'),3),pct=round(g('accuratePassesPercentage'),2),aer=round(g('aerialDuelsWonPercentage'),2),grd=round(g('groundDuelsWonPercentage'),2),top=s.get('topSpeed'),errS=s.get('errorLeadToShot'),errG=s.get('errorLeadToGoal'),pos=s.get('accuratePasses') and round(s['accuratePasses']*90/m,2),**{k:r(k) for k in 'totalPasses accurateOppositionHalfPasses accurateFinalThirdPasses keyPasses accurateLongBalls ballRecovery interceptions clearances tackles dribbledPast fouls'.split()})
print('SQUAD')
sq=L('team-2817-squad')[0]
print(sq.get('manager',{}).get('name') if isinstance(sq.get('manager'),dict) else sq.get('manager'))
for p in sq['squad']:
    q=p.get('player',p)
    pd=q.get('positionsDetailed') or []
    if 'D' in str(q.get('position')) or any(z.startswith('D') for z in pd): print(q['name'],q.get('position'),pd,q.get('preferredFoot'),q.get('dateOfBirth') or q.get('dateOfBirthTimestamp'),q.get('contractUntil') or q.get('contractUntilTimestamp'),q.get('injury'), 'cl' ,q.get('team'))
print('BARCA CB')
t=L('team-2817-playerStatistics-matches')[0]
for p in t['playerStatistics']:
    pos=p['player'].get('positionsDetailed') or []
    if 'DC' in pos: print(p['player']['name'],pos,p['player'].get('preferredFoot'),show(p['statistics']))
print('SHORT')
for p in L('shortlist-profile-attributes-seasonStatistics'):
    print(p['name'],p['team'],p['age'],p['dateOfBirth'],p['height'],p['preferredFoot'],p['positions'],p['marketValue'],p['marketValueCurrency'],p['contractUntil'],p['seasonStatistics']['uniqueTournament'] , p['seasonStatistics'].get('season'));print('   ',show(p['seasonStatistics']['statistics']))
    print('   T',json.dumps(p['transfers'])[:900])
print('CAREER')
c=L('player-1000228-career-ratings-lastMatches')[0]
for x in c['careerStatistics']:
    s=x['statistics']
    if s.get('minutesPlayed'): print(x['year'],x['team'] if isinstance(x['team'],str) else x['team']['name'],x['uniqueTournament'] if isinstance(x['uniqueTournament'],str) else x['uniqueTournament']['name'],show(s))
