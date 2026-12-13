import json, sys, datetime, os
B = sys.argv[1]; R = os.path.join(B, 'raw')
def L(f): return json.load(open(os.path.join(R, f)))
def by(items): return {i['name']: i for i in items}

COUNT = ['goals','assists','expectedGoals','expectedAssists','totalShots','shotsOnTarget','keyPasses','bigChancesCreated',
 'accuratePasses','totalPasses','accurateOwnHalfPasses','totalOwnHalfPasses','accurateOppositionHalfPasses','totalOppositionHalfPasses',
 'accurateFinalThirdPasses','accurateLongBalls','totalLongBalls','accurateChippedPasses','totalChippedPasses','touches','touchesInOppBox',
 'successfulDribbles','totalContest','tackles','tacklesWon','interceptions','ballRecovery','clearances','outfielderBlocks','blockedShots',
 'defensiveContributions','possessionWonAttThird','groundDuelsWon','aerialDuelsWon','aerialLost','totalDuelsWon','duelLost','dribbledPast',
 'possessionLost','dispossessed','fouls','wasFouled','yellowCards','redCards','errorLeadToShot','errorLeadToGoal',
 'kilometersCovered','numberOfSprints','metersCoveredHighSpeedRunning','metersCoveredSprinting']
RATE = ['accuratePassesPercentage','accurateLongBallsPercentage','groundDuelsWonPercentage','aerialDuelsWonPercentage',
 'totalDuelsWonPercentage','tacklesWonPercentage','successfulDribblesPercentage','rating','topSpeed']

def block(s, src):
    m = s['minutesPlayed']
    out = {'source': src, 'minutes': m, 'appearances': s.get('appearances'), 'starts': s.get('matchesStarted'),
           'totals': {k: s.get(k) for k in COUNT if s.get(k) is not None},
           'sofascore_rates': {k: (round(s[k], 2) if isinstance(s.get(k), float) else s.get(k)) for k in RATE if s.get(k) is not None},
           'per90': {}, 'derived': {}}
    for k in COUNT:
        v = s.get(k)
        if v is not None and m: out['per90'][k] = round(v * 90 / m, 2)
    def pct(a, b):
        return round(100 * s[a] / s[b], 1) if s.get(b) else None
    out['derived'] = {
        'ownHalfPassAcc_pct': pct('accurateOwnHalfPasses','totalOwnHalfPasses'),
        'oppHalfPassAcc_pct': pct('accurateOppositionHalfPasses','totalOppositionHalfPasses'),
        'oppHalfShareOfPasses_pct': pct('totalOppositionHalfPasses','totalPasses'),
        'longBallShareOfPasses_pct': pct('totalLongBalls','totalPasses'),
        'aerialDuels_total': (s.get('aerialDuelsWon') or 0) + (s.get('aerialLost') or 0),
        'minutesPerAppearance': round(m / s['appearances'], 1) if s.get('appearances') else None,
        'tacklesPlusInterceptions_per90': round((s.get('tackles',0)+s.get('interceptions',0))*90/m, 2) if m else None,
    }
    return out

data = {'piece': 'Rodri vs Marc Bernal (comparison, due Wed 16 Dec 2026 Sydney)', 'built': '2026-12-14 (Sydney)',
  'formulas': {
    'per90': 'total * 90 / minutesPlayed (Sofascore minutesPlayed for that competition-season)',
    'ownHalfPassAcc_pct': '100 * accurateOwnHalfPasses / totalOwnHalfPasses',
    'oppHalfPassAcc_pct': '100 * accurateOppositionHalfPasses / totalOppositionHalfPasses',
    'oppHalfShareOfPasses_pct': '100 * totalOppositionHalfPasses / totalPasses',
    'longBallShareOfPasses_pct': '100 * totalLongBalls / totalPasses',
    'tacklesPlusInterceptions_per90': '(tackles + interceptions) * 90 / minutesPlayed',
    'sofascore_rates': 'as published by Sofascore (rounded to 2 dp here); not recomputed',
    'kilometersCovered/sprints per90': 'computed the same way; Sofascore also publishes its own *Per90 fields in raw (may differ slightly as their denominator may use tracked minutes)',
    'combined_2627': 'LaLiga + UCL 26/27 totals summed, per90 = sum * 90 / summed minutes; rates not combined'},
  'players': {}}

prof = by(L('profile-season-laliga2627.json')['items'])
ucl = by(L('ucl2627-season-ratings-lastmatches.json')['items'])
s2526 = by(L('season-ratings-laliga2526.json')['items'])
pl = by(L('rodri-pl2526-transfers.json')['items'])
ratings = by(L('season-ratings-laliga2627.json')['items'])
squad = L('team-2817-squad.json')['items'][0]

for name in ['Rodri', 'Marc Bernal']:
    p = prof[name]
    sq = next(x['player'] for x in squad['squad'] if x['player']['id'] == p['id'])
    entry = {'identity': {k: p.get(k) for k in ['id','name','team','teamId','positions','positionNames','jerseyNumber','height','preferredFoot','dateOfBirth','age','contractUntil','marketValue','marketValueCurrency','strengths','weaknesses','url']},
             'squad_injury_flag': sq.get('injury'),
             'attributes': p.get('attributes'), 'characteristics': p.get('characteristics'),
             'seasons': {}}
    entry['seasons']['LaLiga 26/27'] = block(p['seasonStatistics']['statistics'], 'profile-season-laliga2627.json (run CcR0eqmdQ8Gp1fq0E)')
    entry['seasons']['LaLiga 26/27']['seasonRatingBreakdown'] = p['seasonStatistics'].get('seasonRatingBreakdown')
    entry['seasons']['UCL 26/27'] = block(ucl[name]['seasonStatistics']['statistics'], 'ucl2627-season-ratings-lastmatches.json (run Fxhlr8HzMnwzpOQDc)')
    entry['seasons']['UCL 26/27']['seasonRatingBreakdown'] = ucl[name]['seasonStatistics'].get('seasonRatingBreakdown')
    # home/away LaLiga splits
    sp = p['seasonStatistics'].get('splits', {})
    entry['seasons']['LaLiga 26/27']['splits'] = {h: {'minutes': sp[h]['minutesPlayed'], 'apps': sp[h]['appearances'], 'rating': round(sp[h]['rating'],2), 'accuratePassesPercentage': round(sp[h]['accuratePassesPercentage'],1)} for h in sp}
    # combined
    a = p['seasonStatistics']['statistics']; b = ucl[name]['seasonStatistics']['statistics']
    mins = a['minutesPlayed'] + b['minutesPlayed']
    comb = {k: (a.get(k) or 0) + (b.get(k) or 0) for k in COUNT}
    entry['seasons']['Combined LaLiga+UCL 26/27'] = {'minutes': mins, 'appearances': a['appearances']+b['appearances'], 'starts': a['matchesStarted']+b['matchesStarted'],
        'totals': {k: round(v, 4) for k, v in comb.items()}, 'per90': {k: round(v*90/mins, 2) for k, v in comb.items()},
        'passAcc_pct_recomputed': round(100*comb['accuratePasses']/comb['totalPasses'], 1)}
    entry['match_ratings_laliga_2627'] = [{'date': datetime.datetime.fromtimestamp(r['startTimestamp'], datetime.UTC).strftime('%Y-%m-%d'), 'eventId': r['eventId'], 'opponent': r['opponent']['name'], 'home': r['isHome'], 'rating': r['rating']} for r in sorted(ratings[name]['seasonRatings'], key=lambda r: r['startTimestamp'])]
    entry['match_ratings_ucl_2627'] = [{'date': datetime.datetime.fromtimestamp(r['startTimestamp'], datetime.UTC).strftime('%Y-%m-%d'), 'eventId': r['eventId'], 'opponent': r['opponent']['name'], 'home': r['isHome'], 'rating': r['rating']} for r in sorted(ucl[name]['seasonRatings'], key=lambda r: r['startTimestamp'])]
    data['players'][name] = entry

# previous seasons
data['players']['Rodri']['seasons']['Premier League 25/26 (Man City)'] = block(pl['Rodri']['seasonStatistics']['statistics'], 'rodri-pl2526-transfers.json (run oXL5a6o2WyeTrlXzg)')
data['players']['Rodri']['seasons']['UCL 25/26 (Man City)'] = block(s2526['Rodri']['seasonStatistics']['statistics'], 'season-ratings-laliga2526.json (run 6tdQfcgsDq3g5p3B2; season 25/26 resolved to UCL for Rodri)')
data['players']['Rodri']['transfers'] = [{'from': t['fromTeamName'], 'to': t['toTeamName'], 'date': datetime.datetime.fromtimestamp(t['transferDateTimestamp'], datetime.UTC).strftime('%Y-%m-%d'), 'fee_sofascore': t.get('transferFeeDescription')} for t in pl['Rodri']['transfers']]
data['players']['Marc Bernal']['seasons']['LaLiga 25/26'] = block(s2526['Marc Bernal']['seasonStatistics']['statistics'], 'season-ratings-laliga2526.json (run 6tdQfcgsDq3g5p3B2)')
car = L('bernal-career-season-ratings.json')['items'][0]['careerStatistics']
data['players']['Marc Bernal']['career_by_competition'] = [{'season': c['year'], 'team': c['team']['name'], 'competition': c['uniqueTournament']['name'], 'apps': c['statistics'].get('appearances'), 'starts': c['statistics'].get('matchesStarted'), 'minutes': c['statistics'].get('minutesPlayed'), 'goals': c['statistics'].get('goals'), 'assists': c['statistics'].get('assists'), 'rating': c['statistics'].get('rating')} for c in car]

# Barca midfield context set
mid = L('barca-midfield-laliga2627.json')['items']
ctx = []
for i in mid:
    s = i['seasonStatistics']['statistics']; m = s['minutesPlayed']
    row = {'name': i['name'], 'positions': i['positions'], 'minutes': m, 'apps': s['appearances'], 'starts': s.get('matchesStarted'), 'rating': round(s['rating'], 2),
           'passAcc_pct': round(s['accuratePassesPercentage'], 1), 'eligible_450': m >= 450}
    for k in ['accuratePasses','accurateOppositionHalfPasses','accurateFinalThirdPasses','accurateLongBalls','keyPasses','expectedAssists','tackles','interceptions','ballRecovery','defensiveContributions','totalDuelsWon','possessionLost','dribbledPast','touches']:
        row[k + '_p90'] = round(s.get(k, 0) * 90 / m, 2) if m else None
    ctx.append(row)
# rank among eligible
elig = [r for r in ctx if r['eligible_450']]
for k in [x for x in ctx[0] if x.endswith('_p90')] + ['passAcc_pct', 'rating']:
    order = sorted(elig, key=lambda r: -r[k])
    for pos, r in enumerate(order, 1): r.setdefault('rank_among_eligible', {})[k] = f"{pos}/{len(order)}"
data['barca_midfield_context_laliga_2627'] = {'note': 'Barça central/attacking midfielders + Eric García, LaLiga 26/27, from run 8R1NDn8SbiQivkZlo. Ranks only among players with 450+ LaLiga minutes. Lower is better for possessionLost_p90 and dribbledPast_p90 even though rank 1 = highest value. NOT a league percentile set.', 'players': ctx}

json.dump(data, open(os.path.join(B, 'data.json'), 'w'), indent=1, ensure_ascii=False)
# print key comparison
for n in ['Rodri', 'Marc Bernal']:
    for sea in ['LaLiga 26/27', 'UCL 26/27', 'Combined LaLiga+UCL 26/27']:
        e = data['players'][n]['seasons'][sea]
        print(n, sea, e['minutes'], e.get('appearances'), e.get('starts'))
    e = data['players'][n]['seasons']['LaLiga 26/27']
    print(' rates', e['sofascore_rates']); print(' derived', e['derived'])
    print(' p90', {k: e['per90'][k] for k in ['accuratePasses','accurateOppositionHalfPasses','accurateFinalThirdPasses','accurateLongBalls','keyPasses','expectedAssists','tackles','interceptions','ballRecovery','defensiveContributions','totalDuelsWon','possessionLost','dribbledPast','touches','fouls','numberOfSprints','kilometersCovered'] if k in e['per90']})
    print(' splits', e['splits'])
for r in ctx: print(r['name'], r['minutes'], r['rating'], r['passAcc_pct'], r['accuratePasses_p90'], r['ballRecovery_p90'], r['defensiveContributions_p90'], r.get('rank_among_eligible',{}).get('ballRecovery_p90'))
