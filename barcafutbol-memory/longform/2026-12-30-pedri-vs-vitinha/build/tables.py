"""Print the markdown tables used in scrape-log.md from data.json. Usage: python3 build/tables.py <folder>"""
import json, sys, os
d = json.load(open(os.path.join(sys.argv[1], 'data.json'))); P, V = d['players']['Pedri'], d['players']['Vitinha']; CO = 'Combined league+UCL 26/27'
cols = [(P,'LaLiga 26/27'),(V,'Ligue 1 26/27'),(P,'UCL 26/27'),(V,'UCL 26/27'),(P,CO),(V,CO)]
B = [x['seasons'][k] for x, k in cols]
print('| Per 90 unless stated | Pedri LaLiga | Vitinha Ligue 1 | Pedri UCL | Vitinha UCL | Pedri both | Vitinha both |\n|---|---|---|---|---|---|---|')
row = lambda n, f: print('| ' + n + ' | ' + ' | '.join(str(f(b)) for b in B) + ' |')
row('Minutes / apps / starts', lambda b: f"{b['minutes']} / {b['appearances']} / {b['starts']}")
row('Sofascore rating', lambda b: b.get('sofascore_rates', {}).get('rating', 'n/a'))
for k in ['goals','assists','keyPasses','bigChancesCreated','expectedAssists','expectedGoals','totalShots']: row(k + ' (total)', lambda b: round(b['totals'].get(k, 0), 2))
for k in ['touches','accuratePasses','accurateOppositionHalfPasses','accurateFinalThirdPasses','accurateLongBalls','keyPasses','expectedAssists','totalShots','expectedGoals','successfulDribbles','tackles','interceptions','ballRecovery','defensiveContributions','possessionWonAttThird','totalDuelsWon','wasFouled','possessionLost','dispossessed','dribbledPast','fouls','kilometersCovered','numberOfSprints']: row(k, lambda b: b['per90'].get(k, 'n/a'))
for k in ['passAcc_pct_recomputed','ownHalfPassAcc_pct','oppHalfPassAcc_pct','oppHalfShareOfPasses_pct','longBallAcc_pct','possessionLostPer100Touches','aerialDuels_total']: row(k, lambda b: b['derived'].get(k))
row('Duels won %', lambda b: b.get('sofascore_rates', {}).get('totalDuelsWonPercentage', 'n/a')); row('Dribble success %', lambda b: b.get('sofascore_rates', {}).get('successfulDribblesPercentage', 'n/a'))
row('Errors to shot / goal (total)', lambda b: f"{b['totals'].get('errorLeadToShot',0)} / {b['totals'].get('errorLeadToGoal',0)}")
row('Rating parts pass/def/drib/shot', lambda b: '/'.join(str(round(b['seasonRatingBreakdown'].get(k) or 0, 2)) for k in ('passValue','defensiveValue','dribbleValue','shotValue')) if b.get('seasonRatingBreakdown') else 'n/a')
print()
q = {n: d['percentiles'][n] for n in ('Pedri', 'Vitinha')}
print('| Metric (per 90) | ' + ' | '.join(f"{n} {t.split('_')[0]} pct (rank/{q[n][t]['set_size']})" for t in ('all_midfielders','central_midfielders') for n in q) + ' |\n|---|---|---|---|---|')
for k in q['Pedri']['all_midfielders']['metrics']: print('| ' + k + (' (lower is better)' if q['Pedri']['all_midfielders']['metrics'][k]['lower_is_better'] else '') + ' | ' + ' | '.join(f"{q[n][t]['metrics'][k]['percentile']} ({q[n][t]['metrics'][k]['rank']})" for t in ('all_midfielders','central_midfielders') for n in q) + ' |')
