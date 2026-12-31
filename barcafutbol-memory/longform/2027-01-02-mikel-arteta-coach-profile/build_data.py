#!/usr/bin/env python3
"""Build data.json for the Mikel Arteta coach profile. Reads raw/ only. Run: python3 build_data.py"""
import json, os
from collections import Counter, defaultdict
from datetime import datetime, timezone
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, 'raw'); ARS = 42
def load(n): return json.load(open(os.path.join(R, n), encoding='utf-8'))['items']
def src(f, p): return f'raw/{f} :: items[{p}'
def utc(t): return datetime.fromtimestamp(t, timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
def rnd(x, n=2): return None if x is None else round(x, n)
checks = []
def check(name, ok, detail=''): checks.append({'check': name, 'ok': bool(ok), 'detail': detail})
gaps = [
 'seasonTopPlayers (Arsenal, run ChCE9pixwBGdDuKoe): over the 256 KB read limit as one field, and nested reads came back empty. playerStatistics covers the same players.',
 'Shot maps were pulled for the 8 sampled matches only. There is no season-long set-piece figure here; do not turn the sample into one.',
 'No season xG in the seasonStatistics section for 2019/20 to 2023/24 and 2025/26. League-table xG is used for 2022/23 onwards; none exists for 2019/20 to 2021/22.',
 '2022/23 goals by period cover 16 matches only (40 of 88 goals), so that season is flagged incomplete.',
 'Player table is Premier League only. No Champions League player pull was made.',
 'No xG for the EFL Cup ties and the Community Shield (hasXg empty in the match list).',
 'Heatmaps for Gabriel and Rice both hold exactly 1,499 points, so Sofascore appears to cap them near 1,500. Use the zone shares as shares, never as touch counts.',
 'Headed, left-foot and right-foot goals sum to 30 of 31 for 2026/27 in the source; one goal has no body part.',
 'Attendance for Fulham v Arsenal (16363749) is empty in the source.',
 'Sofascore gives no season PPDA or own final-third pass count in these pulls, so pressing height and field tilt cannot be stated as season figures.',
]
D = {'meta': {'subject': 'Mikel Arteta', 'team': 'Arsenal', 'team_id': ARS, 'source': 'Sofascore via Apify zen-studio/sofascore-scraper only',
     'pulled': '2026-12-30 23:37 to 23:41 UTC', 'cut_off': 'Fulham 1-2 Arsenal, 30 Dec 2026 (league round 18)',
     'conventions': 'x: 0 own goal, 100 opponent goal. y: low = right side, high = left side. per_match = total / matches. per90 = total * 90 / minutes. Ranks are Sofascore\'s own: rank 1 = highest value, except goalsConceded where rank 1 = fewest.'}}
# identity
sr = load('search-arsenal.json'); a = next(x for x in sr if x['id'] == ARS)
SSF = 'arsenal-2627-seasonstats-standings.json'; t = load(SSF)[0]
ok = a['name'] == 'Arsenal' and a['gender'] == 'M' and a['primaryUniqueTournament'] == 'Premier League' and a['manager'] == t['manager'] == 'Mikel Arteta'
check('team 42 is Arsenal men, Premier League, manager Mikel Arteta (search and team page)', ok, f"managerId {a['managerId']}")
assert ok, 'identity failed'
D['identity'] = {'team': a['name'], 'team_id': a['id'], 'league': a['primaryUniqueTournament'], 'manager': a['manager'], 'manager_id': a['managerId'], 'venue': a['venue'], 'url': a['url'], 'confirmed': ok, 'source': 'raw/search-arsenal.json :: items[id=42]; raw/' + SSF + ' :: items[0].manager'}
D['trophies_listed'] = {'under_arteta_window': [{'competition': x['uniqueTournament']['name'], 'season': s['year']} for x in t['trophies'] for s in x['seasons'] if s['year'] in ('19/20','20/21','21/22','22/23','23/24','24/25','25/26','26/27')],
  'note': 'Filter = season label 19/20 to 26/27. The source gives no date of appointment and no trophy dates.', 'source': src(SSF, '0].trophies')}
# matches
ML = 'arsenal-matchlist.json'; COMP = {'Premier League', 'UEFA Champions League', 'EFL Cup', 'Community Shield'}
ms, other = [], []
for i, m in enumerate(load(ML)):
    if 'homeTeamId' not in m: continue
    h = m['homeTeamId'] == ARS
    if m['homeScorePenalties'] is not None: pens = f"{m['homeScorePenalties']}-{m['awayScorePenalties']}"
    else: pens = None
    gf, ga = (m['homeScore'], m['awayScore']) if h else (m['awayScore'], m['homeScore'])
    hf, hga = (m['homeScoreHalftime'], m['awayScoreHalftime']) if h else (m['awayScoreHalftime'], m['homeScoreHalftime'])
    r = {'event_id': m['id'], 'date_utc': utc(m['startTimestamp']), 'competition': m['uniqueTournament'], 'season': m['season'], 'round': m['roundName'] or m['round'], 'match': f"{m['homeTeam']} {m['homeScore']}-{m['awayScore']} {m['awayTeam']}", 'penalties_home_away': pens,
         'opponent': m['awayTeam'] if h else m['homeTeam'], 'venue': 'H' if h else 'A', 'gf': gf, 'ga': ga, 'ht_gf': hf, 'ht_ga': hga, 'result': 'W' if gf > ga else 'L' if gf < ga else 'D',
         'arsenal_manager_listed': m['homeManager'] if h else m['awayManager'], 'opponent_manager': m['awayManager'] if h else m['homeManager'],
         'url': f"https://www.sofascore.com/football/match/{m['slug']}/{m['customId']}#id:{m['id']}", 'source': src(ML, f'{i}]')}
    assert r['url'] == m['url']
    (ms if m['uniqueTournament'] in COMP and m['startTimestamp'] >= 1785542400 else other).append(r)
ms.sort(key=lambda r: r['date_utc']); other.sort(key=lambda r: r['date_utc'])
D['matches_2026_27'] = ms
D['other_matches_in_pull'] = {'note': 'Friendlies, Emirates Cup and the last 2025/26 matches. Not counted in any 2026/27 total.', 'matches': other}
def rec(L): return {'P': len(L), 'W': sum(r['result']=='W' for r in L), 'D': sum(r['result']=='D' for r in L), 'L': sum(r['result']=='L' for r in L), 'GF': sum(r['gf'] for r in L), 'GA': sum(r['ga'] for r in L), 'clean_sheets': sum(r['ga']==0 for r in L), 'failed_to_score': sum(r['gf']==0 for r in L), 'one_goal_wins': sum(r['gf']-r['ga']==1 for r in L), 'wins_by_3plus': sum(r['gf']-r['ga']>=3 for r in L)}
PL = [r for r in ms if r['competition'] == 'Premier League']; UCL = [r for r in ms if r['competition'] == 'UEFA Champions League']
def half(L): return {k: rec([r for r in L if f(r)]) for k, f in (('leading', lambda r: r['ht_gf']>r['ht_ga']), ('level', lambda r: r['ht_gf']==r['ht_ga']), ('trailing', lambda r: r['ht_gf']<r['ht_ga']))}
D['records'] = {'formula': 'counts over matches_2026_27; result from the 90-minute or full-time score, shoot-outs counted as draws', 'premier_league': rec(PL), 'premier_league_home': rec([r for r in PL if r['venue']=='H']), 'premier_league_away': rec([r for r in PL if r['venue']=='A']), 'champions_league': rec(UCL), 'all_competitive': rec(ms),
  'pl_by_half_time_state': half(PL), 'since_21_nov_all_competitive': rec([r for r in ms if r['date_utc'] >= '2026-11-21']), 'before_21_nov_all_competitive': rec([r for r in ms if r['date_utc'] < '2026-11-21']),
  'split_note': '21 Nov is the first match after the November gap in the list; the split is a description chosen after seeing the results, not a test.',
  'not_arteta_on_the_teamsheet': [r['event_id'] for r in ms if r['arsenal_manager_listed'] != 'Mikel Arteta'], 'source': 'raw/' + ML}
# standings
def table(f):
    s = load(f)[0]['standings']; rows = s['tables'][0]['rows']; out = []
    for r in rows:
        q = {'pos': r['position'], 'team': r['team']['name'], 'P': r['matches'], 'W': r['wins'], 'D': r['draws'], 'L': r['losses'], 'GF': r['scoresFor'], 'GA': r['scoresAgainst'], 'GD': r['scoresFor']-r['scoresAgainst'], 'Pts': r['points'], 'xG': r.get('expectedGoals'), 'xGA': r.get('expectedGoalsAgainst'), 'avgRating': r.get('avgRating')}
        out.append(q)
    if all(q['xG'] is not None for q in out):
        for q in out:
            q['xG_rank'] = 1 + sum(o['xG'] > q['xG'] for o in out); q['xGA_rank_fewest'] = 1 + sum(o['xGA'] < q['xGA'] for o in out)
            q['xGD'] = rnd(q['xG'] - q['xGA'])
        for q in out: q['xGD_rank'] = 1 + sum(o['xGD'] > q['xGD'] for o in out)
    return {'season': s['season'], 'updated': utc(s['tables'][0]['updatedAtTimestamp']) if s['tables'][0].get('updatedAtTimestamp') else None, 'rows': out, 'formula': 'GD = GF - GA; xGD = table xG - table xGA (same table, same source); ranks counted across the table', 'source': src(f, '0].standings.tables[0].rows')}
D['standings_pl_2026_27'] = table(SSF); D['standings_ucl_2026_27'] = table('ucl2627-standings.json')
me = next(q for q in D['standings_pl_2026_27']['rows'] if q['team'] == 'Arsenal'); rp = D['records']['premier_league']
check('league table row equals the match list', (me['P'],me['W'],me['D'],me['L'],me['GF'],me['GA']) == (rp['P'],rp['W'],rp['D'],rp['L'],rp['GF'],rp['GA']), str(me))
mu = next(q for q in D['standings_ucl_2026_27']['rows'] if q['team'] == 'Arsenal'); ru = D['records']['champions_league']
check('UCL table row equals the match list', (mu['P'],mu['W'],mu['D'],mu['L'],mu['GF'],mu['GA']) == (ru['P'],ru['W'],ru['D'],ru['L'],ru['GF'],ru['GA']), str(mu))
D['league_position'] = {'pl': me, 'lead_over_second': me['Pts'] - D['standings_pl_2026_27']['rows'][1]['Pts'], 'ucl': mu}
# season statistics
PM = ['goalsScored','goalsConceded','shots','shotsOnTarget','bigChances','bigChancesCreated','corners','totalCrosses','accurateCrosses','fastBreakShots','successfulDribbles','totalPasses','tackles','interceptions','clearances','fouls','ballRecovery','defensiveContributions','shotsAgainst','shotsOnTargetAgainst','bigChancesAgainst','shotsFromInsideTheBoxAgainst','cornersAgainst','totalPassesAgainst','totalFinalThirdPassesAgainst','expectedGoals','errorsLeadingToShot']
def ss(item, f, idx):
    q = item['seasonStatistics']; s = q['statistics']; n = s['matches']
    gd = {g['type']: {'matches': g['matches'], 'scored': g['scoredGoals'], 'conceded': g['concededGoals'], 'periods': {f"{p['periodStart']}-{p['periodEnd']}": [p.get('scoredGoals', 0), p.get('concededGoals', 0)] for p in g['periods']}} for g in q['goalDistributions']}
    o = gd['overall']; comp = o['matches'] == n
    g = o['periods']; h1 = [k for k in ('1-15','16-30','31-45')]
    return {'team': item['name'], 'competition': q['uniqueTournament'], 'season': q['season'], 'season_id': q['seasonId'], 'matches': n, 'totals': {k: v for k, v in s.items() if not isinstance(v, dict)}, 'ranks': q.get('ranks'),
      'per_match': {k: rnd(s[k]/n) for k in PM if k in s},
      'derived': {'shot_conversion_pct': rnd(100*s['goalsScored']/s['shots'],1), 'non_penalty_goals': s['goalsScored']-s['penaltyGoals'], 'big_chance_conversion_pct': rnd(100*(s['bigChances']-s['bigChancesMissed'])/s['bigChances'],1), 'shots_share_pct': rnd(100*s['shots']/(s['shots']+s['shotsAgainst']),1), 'passes_share_pct': rnd(100*s['totalPasses']/(s['totalPasses']+s['totalPassesAgainst']),1), 'clean_sheet_pct': rnd(100*s['cleanSheets']/n,1), 'headed_goals_share_pct': rnd(100*s['headedGoals']/s['goalsScored'],1), 'inside_box_shot_share_pct': rnd(100*s['shotsFromInsideTheBox']/s['shots'],1), 'long_ball_share_of_passes_pct': rnd(100*s['totalLongBalls']/s['totalPasses'],1)},
      'derived_formulas': {'shot_conversion_pct':'goalsScored/shots','non_penalty_goals':'goalsScored-penaltyGoals','big_chance_conversion_pct':'(bigChances-bigChancesMissed)/bigChances','shots_share_pct':'shots/(shots+shotsAgainst)','passes_share_pct':'totalPasses/(totalPasses+totalPassesAgainst)','clean_sheet_pct':'cleanSheets/matches','headed_goals_share_pct':'headedGoals/goalsScored','inside_box_shot_share_pct':'shotsFromInsideTheBox/shots','long_ball_share_of_passes_pct':'totalLongBalls/totalPasses'},
      'goals_by_period_[scored,conceded]': gd, 'goals_by_period_complete': comp and o['scored']==s['goalsScored'] and o['conceded']==s['goalsConceded'],
      'goals_by_half_[scored,conceded]': {'first': [sum(g[k][j] for k in h1) for j in (0,1)], 'second': [sum(v[j] for k, v in g.items() if k not in h1) for j in (0,1)]}, 'source': src(f, f'{idx}].seasonStatistics')}
D['season_statistics'] = {'arsenal_pl': ss(t, SSF, 0)}
for f, tag in (('ucl2627-seasonstats-ars-fcb-mci.json','ucl'), ('league2627-seasonstats-fcb-mci.json','league')):
    for i, x in enumerate(load(f)):
        D['season_statistics'][{42:'arsenal',2817:'barcelona',17:'man_city'}[x['id']] + '_' + tag] = ss(x, f, i)
A = D['season_statistics']['arsenal_pl']
check('season statistics goals equal the league table', (A['totals']['goalsScored'],A['totals']['goalsConceded'])==(me['GF'],me['GA']))
# goals by game period, PL + UCL
B = D['season_statistics']['arsenal_ucl']
# past seasons
prog = []
for y in ('1920','2021','2122','2223','2324','2425','2526'):
    f = f'arsenal-pl{y}.json'; x = load(f)[0]; q = ss(x, f, 0); row = next(r for r in table(f)['rows'] if r['team']=='Arsenal')
    prog.append({'season': q['season'], 'table_row': row, 'points_per_match': rnd(row['Pts']/row['P']), 'xG_per_match': rnd(row['xG']/row['P']) if row['xG'] else None, 'xGA_per_match': rnd(row['xGA']/row['P']) if row['xGA'] else None, 'possession': rnd(q['totals']['averageBallPossession'],1), 'pass_accuracy': rnd(q['totals']['accuratePassesPercentage'],1), 'clean_sheets': q['totals']['cleanSheets'], 'stats': q})
row = me; prog.append({'season': A['season'] + ' (18 matches)', 'table_row': row, 'points_per_match': rnd(row['Pts']/row['P']), 'xG_per_match': rnd(row['xG']/row['P']), 'xGA_per_match': rnd(row['xGA']/row['P']), 'possession': rnd(A['totals']['averageBallPossession'],1), 'pass_accuracy': rnd(A['totals']['accuratePassesPercentage'],1), 'clean_sheets': A['totals']['cleanSheets'], 'stats': 'see season_statistics.arsenal_pl'})
D['progress_by_season'] = {'note': '2019/20 is the full club season. The pull does not split it by manager, so do not present it as Arteta\'s record. Distance and sprint totals use different definitions between seasons (kilometersCoveredPerGame 104.6 in 25/26, 120.7 in 26/27): do not compare them across seasons. avgRatingVersion also changed for 26/27.', 'seasons': prog, 'ucl_2025_26': ss(load('arsenal-ucl2526.json')[0], 'arsenal-ucl2526.json', 0)}
# sampled matches
PICK = {16363709:'Biggest win: joint-largest margin (3) and most goals scored, league', 16938807:'Biggest win: joint-largest margin (3), Champions League', 16363650:'Worst defeat: largest losing margin (3) and only league loss', 16938805:'Worst defeat: most goals conceded (4), home, elite opponent', 16938859:'Elite opponent away: Bayern', 16363664:'Elite opponent: second-placed Manchester City, the comparison side', 16363907:'Elite opponent away: Liverpool, a 1-0 win', 16363749:'Most recent match before the pull'}
SET = {'corner','set-piece','free-kick','throw-in-set-piece'}; OPEN = {'regular','assisted','fast-break'}
sam, agg, posn, shots_out = [], {'arsenal': defaultdict(lambda: [0,0,0.0]), 'opponents': defaultdict(lambda: [0,0,0.0])}, defaultdict(list), []
for eid, why in PICK.items():
    f, lf = f'match-{eid}-main.json', f'match-{eid}-lineups.json'; m = load(f)[0]; lu = load(lf)[0]['lineups']
    assert m['id'] == eid == load(lf)[0]['id']; h = m['homeTeamId'] == ARS; side, opp = ('home','away') if h else ('away','home')
    st = {}
    for p in m['statistics']:
        st[p['period']] = {i['key']: {'arsenal': i[side+'Value'], 'opponent': i[opp+'Value']} for g in p['groups'] for i in g['statisticsItems']}
    split = {'arsenal': defaultdict(lambda: [0,0,0.0]), 'opponents': defaultdict(lambda: [0,0,0.0])}
    for s in m['shotmap']:
        w = 'arsenal' if s['isHome'] == h else 'opponents'; k = s['situation']
        assert k in SET | OPEN | {'penalty'}, k
        g = 'set_piece' if k in SET else 'open_play' if k in OPEN else 'penalty'
        for d in (split, agg):
            for key in (g, 'situation:' + k):
                c = d[w][key]; c[0] += 1; c[1] += s['shotType']=='goal'; c[2] += s.get('xg') or 0
    goals = sorted([{'minute': i['time'], 'added': i.get('addedTime'), 'for': 'Arsenal' if i['isHome']==h else 'opponent', 'scorer': (i.get('player') or {}).get('name'), 'assist': (i.get('assist1') or {}).get('name'), 'class': i['incidentClass'], 'score_home_away': f"{i['homeScore']}-{i['awayScore']}"} for i in m['incidents'] if i['incidentType']=='goal'], key=lambda g: (g['minute'], g['added'] or 0))
    for g in goals:
        z = [s for s in m['shotmap'] if s['shotType']=='goal' and s['player']['name']==g['scorer'] and s['time']==g['minute']]
        g['situation'] = z[0]['situation'] if len(z)==1 else None; g['xg'] = rnd(z[0].get('xg'),3) if len(z)==1 else None
    ng = sum(s['shotType']=='goal' for s in m['shotmap'])
    check(f'{eid}: goals in incidents and shot map equal the score', len(goals)==ng==m['homeScore']+m['awayScore'], f'{len(goals)}/{ng}')
    check(f'{eid}: shot map count equals team shots', (sum(v[0] for k,v in split['arsenal'].items() if ':' not in k), sum(v[0] for k,v in split['opponents'].items() if ':' not in k)) == (st['ALL']['totalShotsOnGoal']['arsenal'], st['ALL']['totalShotsOnGoal']['opponent']))
    pl = {p['player']['id']: p for p in lu[side]['players']}
    xi = [{'id': p['player']['id'], 'name': p['player']['name'], 'line': p['position'], 'minutes': p['statistics'].get('minutesPlayed'), 'rating': p['statistics'].get('rating')} for p in lu[side]['players'] if not p['substitute']]
    ap = [{'id': p['player']['id'], 'name': p['player']['name'], 'x': rnd(p['averageX'],1), 'y': rnd(p['averageY'],1), 'points': p['pointsCount'], 'started': not pl[p['player']['id']]['substitute']} for p in m['averagePositions'][side]]
    out = [p for p in ap if p['started'] and pl[p['id']]['position'] != 'G']
    for p in ap:
        if p['started']: posn[(p['id'], p['name'])].append((eid, p['x'], p['y'], pl[p['id']]['statistics'].get('minutesPlayed')))
    gp = [q['value'] * (1 if h else -1) for q in m['momentum']['graphPoints']]
    mr = next(r for r in ms if r['event_id']==eid)
    key = ['ballPossession','expectedGoals','totalShotsOnGoal','shotsOnGoal','bigChanceCreated','cornerKicks','passes','accuratePasses','touchesInOppBox','finalThirdEntries','fouls','totalTackle','interceptionWon','ballRecovery','totalClearance','errorsLeadToShot','errorsLeadToGoal','goalsPrevented','kilometersCovered','numberOfSprints','duelWonPercent']
    fmt = lambda d: {k: {'shots': v[0], 'goals': v[1], 'xg_sum': rnd(v[2])} for k, v in sorted(d.items())}
    sam.append({'event_id': eid, 'why': why, 'match': mr['match'], 'date_utc': mr['date_utc'], 'competition': mr['competition'], 'url': mr['url'], 'venue_name': m['venue'], 'attendance': m['attendance'], 'referee': m['referee'], 'managers': {'arsenal': m['managers'][side+'Manager']['name'], 'opponent': m['managers'][opp+'Manager']['name']},
      'formation': {'arsenal': lu[side]['formation'], 'opponent': lu[opp]['formation']}, 'stats': {p: {k: v[k] for k in key if k in v} for p, v in st.items()}, 'goals': goals, 'shots_by_situation': {k: fmt(v) for k, v in split.items()}, 'arsenal_xi': xi, 'arsenal_average_positions': ap,
      'xi_outfield_mean_x': rnd(sum(p['x'] for p in out)/len(out),1), 'arsenal_substitutions': sorted([[i['time'], (i.get('playerIn') or {}).get('name'), (i.get('playerOut') or {}).get('name'), i.get('injury')] for i in m['incidents'] if i['incidentType']=='substitution' and i['isHome']==h], key=lambda z: z[0]),
      'arsenal_missing': [[p['player']['name'], p['type'], p.get('description')] for p in lu[side].get('missingPlayers', [])],
      'momentum': {'arsenal_positive_points_pct': rnd(100*sum(v>0 for v in gp)/len(gp),1), 'points': len(gp), 'formula': 'share of graph points with sign in Arsenal\'s favour; source sign: positive = home'},
      'arsenal_best_players': [[b['player']['name'], b['value']] for b in m['bestPlayers']['best' + side.capitalize() + 'TeamPlayers']],
      'source': f'raw/{f} :: items[0]; raw/{lf} :: items[0].lineups'})
def pack(d):
    n = sum(v[0] for k, v in d.items() if ':' not in k); g = sum(v[1] for k, v in d.items() if ':' not in k); x = sum(v[2] for k, v in d.items() if ':' not in k)
    return {'total': {'shots': n, 'goals': g, 'xg_sum': rnd(x)}, **{k: {'shots': v[0], 'goals': v[1], 'xg_sum': rnd(v[2]), 'share_of_shots_pct': rnd(100*v[0]/n,1), 'share_of_goals_pct': rnd(100*v[1]/g,1)} for k, v in sorted(d.items())}}
D['sampled_matches'] = sam
D['set_piece_vs_open_play_sample'] = {'scope': f'{len(sam)} sampled matches only (5 league, 3 Champions League), chosen as extremes, so not representative', 'grouping': {'set_piece': sorted(SET), 'open_play': sorted(OPEN), 'penalty': ['penalty']}, 'formula': 'count of shotmap rows by situation; goals = shotType "goal"; xg_sum = sum of shot xg', 'arsenal': pack(agg['arsenal']), 'opponents': pack(agg['opponents']), 'source': 'raw/match-<event_id>-main.json :: items[0].shotmap'}
check('sample is 5 league and 3 Champions League matches', Counter(s['competition'] for s in sam) == {'Premier League':5,'UEFA Champions League':3})
D['formations_sample'] = {'arsenal': dict(Counter(s['formation']['arsenal'] for s in sam)), 'opponents': dict(Counter(s['formation']['opponent'] for s in sam)), 'scope': 'line-up formation in the 8 sampled matches'}
D['average_positions_sample'] = {'formula': 'unweighted mean of per-match average x and y over sampled starts; one event-based position per match, not tracking data', 'players': sorted([{'id': k[0], 'name': k[1], 'starts_in_sample': len(v), 'mean_x': rnd(sum(z[1] for z in v)/len(v),1), 'mean_y': rnd(sum(z[2] for z in v)/len(v),1), 'per_match_[event,x,y,min]': v} for k, v in posn.items()], key=lambda p: -p['starts_in_sample']), 'source': 'raw/match-<event_id>-main.json :: items[0].averagePositions'}
# players
PF = 'arsenal-2627-playerStatistics.json'
P90 = ['goals','expectedGoals','assists','expectedAssists','keyPasses','bigChancesCreated','totalShots','touches','touchesInOppBox','accuratePasses','accurateFinalThirdPasses','accurateLongBalls','accurateCrosses','successfulDribbles','tackles','interceptions','clearances','ballRecovery','possessionWonAttThird','defensiveContributions','totalDuelsWon','aerialDuelsWon','possessionLost','kilometersCovered','numberOfSprints']
pt = []
for i, p in enumerate(load(PF)[0]['playerStatistics']):
    s = p['statistics']; mn = s['minutesPlayed']
    pt.append({'id': p['player']['id'], 'name': p['player']['name'], 'positions': p['player']['positionsDetailed'], 'minutes': mn, 'apps': s['appearances'], 'starts': s['matchesStarted'], 'share_of_minutes_pct': rnd(100*mn/(90*A['matches']),1), 'under_450_min': mn < 450, 'rating': rnd(s['rating']), 'totals': {k: s.get(k) for k in P90 + ['penaltyGoals','cornersTaken','bigChancesMissed','headedGoals','errorLeadToGoal','errorLeadToShot','saves','cleanSheet','goalsConceded','shotFromSetPiece']},
      'per90': {k: rnd(s[k]*90/mn) for k in P90 if s.get(k) is not None}, 'pass_accuracy_pct': rnd(s['accuratePassesPercentage'],1), 'source': src(PF, f'0].playerStatistics[{i}].statistics')})
pt.sort(key=lambda p: -p['minutes'])
D['player_table_pl_2026_27'] = {'formula': 'per90 = total*90/minutes; share_of_minutes = minutes/(90*18)', 'note': 'Premier League only. A missing count stays null. The rows carry no competition label; confirmed as league data by the check against the six player pages.', 'players': pt}
check('player goals sum to team goals', sum(p['totals']['goals'] for p in pt) == A['totals']['goalsScored'], f"players {sum(p['totals']['goals'] for p in pt)}, team {A['totals']['goalsScored']}")
top = sorted(pt, key=lambda p: -p['minutes'])[:11]
D['rotation'] = {'players_used': len(pt), 'players_450plus': sum(not p['under_450_min'] for p in pt), 'top11_share_of_minutes_pct': rnd(100*sum(p['minutes'] for p in top)/(11*90*A['matches']),1), 'formula': 'minutes of the 11 most used / (11*90*18)', 'source': 'raw/' + PF}
kp = []
rat = {p['id']: p['seasonRatings'] for f in ('players-ratings-934235-869792.json','players-ratings-856714-957602.json','players-ratings-547410-836705.json') for p in load(f)}
for i, p in enumerate(load('players-main-6.json')):
    q = p['seasonStatistics']; s = q['statistics']; T = next(z for z in pt if z['id']==p['id'])
    check(f"{p['name']}: player page equals squad row, league 26/27", q['seasonId']==96668 and all(s.get(k)==T['totals'].get(k) for k in ('goals','assists','keyPasses','tackles','touches')) and s['minutesPlayed']==T['minutes'], f"{s['minutesPlayed']} min")
    hm = load(f"players-heatmap-{p['id']}.json")[0]; assert hm['id']==p['id']; hp = hm['seasonHeatmap']['points']; n = sum(z['count'] for z in hp)
    sh = lambda c: rnd(100*sum(z['count'] for z in hp if c(z))/n,1)
    rr = sorted([{'date': utc(r['startTimestamp'])[:10], 'event_id': r['eventId'], 'opponent': r['opponent']['name'], 'H/A': 'H' if r['isHome'] else 'A', 'rating': r['rating']} for r in rat[p['id']]], key=lambda r: r['date'])
    at = next(z for z in p['attributes']['playerAttributeOverviews'] if z['yearShift']==0)
    kp.append({'id': p['id'], 'name': p['name'], 'age': p['age'], 'positions': p['positions'], 'foot': p['preferredFoot'], 'height_cm': p['height'], 'contract_until': p['contractUntil'], 'strengths': p['strengths'], 'weaknesses': p['weaknesses'], 'attributes_now': {k: at[k] for k in ('attacking','technical','tactical','defending','creativity')}, 'rating_breakdown': q['seasonRatingBreakdown'], 'minutes': s['minutesPlayed'], 'season_ratings': rr,
      'heatmap': {'matches': hm['seasonHeatmap']['matches'], 'points': n, 'own_middle_final_third_pct': [sh(lambda z: z['x']<100/3), sh(lambda z: 100/3<=z['x']<200/3), sh(lambda z: z['x']>=200/3)], 'right_centre_left_lane_pct': [sh(lambda z: z['y']<100/3), sh(lambda z: 100/3<=z['y']<200/3), sh(lambda z: z['y']>=200/3)], 'mean_x': rnd(sum(z['x']*z['count'] for z in hp)/n,1), 'mean_y': rnd(sum(z['y']*z['count'] for z in hp)/n,1), 'formula': 'count-weighted shares of heatmap points by thirds of x and y; not the touches stat'}, 'per90_and_totals': 'see player_table_pl_2026_27', 'source': f"raw/players-main-6.json :: items[{i}]; raw/players-heatmap-{p['id']}.json; raw/players-ratings-*.json"})
D['key_players'] = kp
SQ = 'arsenal-2627-squad-performance.json'
D['next_matches'] = {'matches': [{'date_utc': utc(x['startTimestamp']), 'match': f"{x['homeTeam']} v {x['awayTeam']}", 'competition': x['uniqueTournament'], 'event_id': x['id'], 'url': x['url']} for x in load(SQ)[0]['nextMatches'][:8]], 'source': src(SQ, '0].nextMatches')}
# comparison
cmp = {}
for k in ('arsenal_pl','man_city_league','barcelona_league','arsenal_ucl','man_city_ucl','barcelona_ucl'):
    q = D['season_statistics'][k]; cmp[k] = {'competition': q['competition'], 'matches': q['matches'], 'possession': rnd(q['totals']['averageBallPossession'],1), 'pass_accuracy': rnd(q['totals']['accuratePassesPercentage'],1), 'clean_sheets': q['totals']['cleanSheets'], **q['per_match'], **q['derived']}
D['comparison'] = {'note': 'Barcelona play in LaLiga: league figures are not like for like. The Champions League columns share a competition but not opponents, and hold 6 matches each.', 'teams': cmp, 'source': 'season_statistics block'}
D['checks'] = checks; D['transcription_gaps'] = gaps
json.dump(D, open(os.path.join(H, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for c in checks: print('OK  ' if c['ok'] else 'FAIL', c['check'], '|', c['detail'])
