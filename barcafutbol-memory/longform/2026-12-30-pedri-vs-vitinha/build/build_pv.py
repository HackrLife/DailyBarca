"""Build data.json for Pedri vs Vitinha. Usage: python3 build/build_pv.py <folder>. Reads raw/ only, plus Pedri's lineup files
already in the repo (Rodri-Bernal raw/lineups, Real Sociedad match raw). Exits non-zero if a check fails."""
import json, sys, datetime, os, glob
B = os.path.abspath(sys.argv[1]); R = os.path.join(B, 'raw'); REPO = os.path.dirname(os.path.dirname(B))
def L(f): return json.load(open(os.path.join(R, f)))['items']
def pick(f, pid): return next(i for i in L(f) if i['id'] == pid)
P, V = 992587, 902029
LL, UC, CO = 'LaLiga 26/27', 'UCL 26/27', 'Combined league+UCL 26/27'
L1 = 'Ligue 1 26/27'
NAME = {P: 'Pedri', V: 'Vitinha'}; LEAGUE = {P: LL, V: L1}

COUNT = ['goals','assists','expectedGoals','expectedAssists','totalShots','shotsOnTarget','keyPasses','bigChancesCreated','bigChancesMissed',
 'accuratePasses','totalPasses','accurateOwnHalfPasses','totalOwnHalfPasses','accurateOppositionHalfPasses','totalOppositionHalfPasses',
 'accurateFinalThirdPasses','accurateLongBalls','totalLongBalls','accurateChippedPasses','totalChippedPasses','touches','touchesInOppBox',
 'successfulDribbles','totalContest','tackles','tacklesWon','interceptions','ballRecovery','clearances','outfielderBlocks','blockedShots',
 'defensiveContributions','possessionWonAttThird','groundDuelsWon','aerialDuelsWon','aerialLost','totalDuelsWon','duelLost','dribbledPast',
 'possessionLost','dispossessed','fouls','wasFouled','yellowCards','redCards','errorLeadToShot','errorLeadToGoal','cornersTaken','penaltyGoals',
 'kilometersCovered','numberOfSprints','metersCoveredHighSpeedRunning','metersCoveredSprinting']
RATE = ['accuratePassesPercentage','accurateLongBallsPercentage','groundDuelsWonPercentage','aerialDuelsWonPercentage',
 'totalDuelsWonPercentage','tacklesWonPercentage','successfulDribblesPercentage','rating','topSpeed','kilometersCoveredPer90','numberOfSprintsPer90']

def derived(s, m):
    def pct(a, b): return round(100 * (s.get(a) or 0) / s[b], 1) if s.get(b) else None
    return {'passAcc_pct_recomputed': pct('accuratePasses', 'totalPasses'),
        'ownHalfPassAcc_pct': pct('accurateOwnHalfPasses','totalOwnHalfPasses'), 'oppHalfPassAcc_pct': pct('accurateOppositionHalfPasses','totalOppositionHalfPasses'),
        'oppHalfShareOfPasses_pct': pct('totalOppositionHalfPasses','totalPasses'), 'finalThirdShareOfAccuratePasses_pct': pct('accurateFinalThirdPasses','accuratePasses'),
        'longBallShareOfPasses_pct': pct('totalLongBalls','totalPasses'), 'longBallAcc_pct': pct('accurateLongBalls','totalLongBalls'),
        'possessionLostPer100Touches': pct('possessionLost','touches'),
        'aerialDuels_total': (s.get('aerialDuelsWon') or 0) + (s.get('aerialLost') or 0),
        'tacklesPlusInterceptions_per90': round((s.get('tackles', 0) + s.get('interceptions', 0)) * 90 / m, 2) if m else None}

def block(s, src, apps=None):
    m = s['minutesPlayed']
    d = derived(s, m); d['minutesPerAppearance'] = round(m / s['appearances'], 1) if s.get('appearances') else None
    return {'source': src, 'minutes': m, 'appearances': s.get('appearances'), 'starts': s.get('matchesStarted'),
        'totals': {k: s[k] for k in COUNT if s.get(k) is not None},
        'sofascore_rates': {k: (round(s[k], 2) if isinstance(s[k], float) else s[k]) for k in RATE if s.get(k) is not None},
        'per90': {k: round(s[k] * 90 / m, 2) for k in COUNT if s.get(k) is not None and m}, 'derived': d}

def combine(a, b):
    m = a['minutesPlayed'] + b['minutesPlayed']
    c = {k: (a.get(k) or 0) + (b.get(k) or 0) for k in COUNT}
    return {'minutes': m, 'appearances': a['appearances'] + b['appearances'], 'starts': a['matchesStarted'] + b['matchesStarted'],
        'totals': {k: round(v, 4) for k, v in c.items()}, 'per90': {k: round(v * 90 / m, 2) for k, v in c.items()}, 'derived': derived(c, m)}

def day(ts): return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime('%Y-%m-%d')
def ratings(rs): return [{'date': day(r['startTimestamp']), 'eventId': r['eventId'], 'opponent': r['opponent']['name'], 'home': r['isHome'], 'rating': r['rating']} for r in sorted(rs, key=lambda r: r['startTimestamp'])]

def zones(h, src):
    pts = h['points']; n = sum(p['count'] for p in pts); s = lambda f: round(100 * sum(p['count'] for p in pts if f(p)) / n, 1)
    return {'source': src, 'matches': h.get('matches'), 'weighted_points': n, 'own_third_pct (x<33.3)': s(lambda p: p['x'] < 33.3),
        'middle_third_pct': s(lambda p: 33.3 <= p['x'] < 66.7), 'final_third_pct (x>=66.7)': s(lambda p: p['x'] >= 66.7), 'opposition_half_pct (x>=50)': s(lambda p: p['x'] >= 50),
        'central_lane_pct (33.3<=y<=66.7)': s(lambda p: 33.3 <= p['y'] <= 66.7), 'right_lane_pct (y<33.3)': s(lambda p: p['y'] < 33.3), 'left_lane_pct (y>66.7)': s(lambda p: p['y'] > 66.7),
        'mean_x': round(sum(p['x'] * p['count'] for p in pts) / n, 1), 'mean_y': round(sum(p['y'] * p['count'] for p in pts) / n, 1)}

checks = []
def check(name, ok, detail): checks.append({'check': name, 'ok': bool(ok), 'detail': detail})

F = {P: {'prof': 'profile-season-laliga2627.json', 'ucl': 'ucl2627-full.json'}, V: {'prof': 'vitinha-ligue1-2627-full.json', 'ucl': 'vitinha-ucl2627-full.json'}}
career = {P: L('careerStatistics-offset1.json')[0], V: L('vitinha-careerStatistics.json')[0]}
assert career[P]['id'] == P and career[V]['id'] == V
squad = L('team-2817-squad.json')[0]
data = {'piece': 'Pedri vs Vitinha (comparison, due Wed 30 Dec 2026 Sydney)', 'built': '2026-12-28 (Sydney)', 'formulas': {
    'per90': 'total * 90 / minutesPlayed (Sofascore minutesPlayed for that competition-season)',
    'derived *_pct': '100 * numerator / denominator from the totals: accurateX / totalX; oppHalfShareOfPasses = totalOppositionHalfPasses / totalPasses; finalThirdShare = accurateFinalThirdPasses / accuratePasses',
    'possessionLostPer100Touches': '100 * possessionLost / touches',
    'sofascore_rates': 'as published by Sofascore (rounded to 2 dp); not recomputed',
    CO: 'league + UCL totals summed, per90 = sum * 90 / summed minutes. Rating not combined',
    'percentile': '100 * (players in the set, other than him, with a lower value + 0.5 * players level with him) / (set size - 1), on unrounded per-90 values. Lower-is-better metrics are inverted, so a high percentile is always good. rank 1 = best'}, 'players': {}}
S = {}
for pid in (P, V):
    n, lg = NAME[pid], LEAGUE[pid]; p = pick(F[pid]['prof'], pid); u = pick(F[pid]['ucl'], pid)
    a, b = p['seasonStatistics'], u['seasonStatistics']
    assert (a['season'], a['seasonId']) == (('LaLiga 26/27', 97268) if pid == P else ('Ligue 1 26/27', 96127)); assert b['seasonId'] == 96518
    S[pid] = (a['statistics'], b['statistics'])
    e = {'identity': {k: p.get(k) for k in ['id','name','team','teamId','positions','positionNames','jerseyNumber','height','preferredFoot','dateOfBirth','age','nationality','contractUntil','marketValue','marketValueCurrency','strengths','weaknesses','url']},
         'attributes': p.get('attributes'), 'characteristics': p.get('characteristics'), 'seasons': {}}
    if pid == P: e['squad_injury_flag'] = next(x['player'] for x in squad['squad'] if x['player']['id'] == P).get('injury')
    for key, st, f in ((lg, a, F[pid]['prof']), (UC, b, F[pid]['ucl'])):
        x = block(st['statistics'], f); x['seasonRatingBreakdown'] = st.get('seasonRatingBreakdown'); sp = st.get('splits') or {}
        x['splits'] = {h: {'minutes': sp[h]['minutesPlayed'], 'apps': sp[h]['appearances'], 'rating': round(sp[h]['rating'], 2), 'accuratePassesPercentage': round(sp[h]['accuratePassesPercentage'], 1)} for h in sp if sp[h].get('minutesPlayed')}
        e['seasons'][key] = x
    e['seasons'][CO] = combine(*S[pid])
    e['match_ratings_league_2627'] = ratings(p['seasonRatings']); e['match_ratings_ucl_2627'] = ratings(u['seasonRatings'])
    cs = career[pid]['careerStatistics']
    e['career_by_competition'] = [{'season': c['year'], 'team': c['team']['name'], 'competition': c['uniqueTournament']['name'], 'apps': c['statistics'].get('appearances'), 'starts': c['statistics'].get('matchesStarted'), 'minutes': c['statistics'].get('minutesPlayed'), 'goals': c['statistics'].get('goals'), 'assists': c['statistics'].get('assists'), 'rating': c['statistics'].get('rating')} for c in cs]
    for comp, lab in ((('LaLiga' if pid == P else 'Ligue 1'), ('LaLiga' if pid == P else 'Ligue 1') + ' 25/26'), ('UEFA Champions League', 'UCL 25/26')):
        c = next(c for c in cs if c['year'] == '25/26' and c['uniqueTournament']['name'] == comp)
        e['seasons'][lab] = block({k: v for k, v in c['statistics'].items() if k != 'blockedShots'}, 'careerStatistics-offset1.json' if pid == P else 'vitinha-careerStatistics.json')
    cl = [c for c in cs if c['year'] == '26/27' and c['team']['name'] in ('FC Barcelona', 'Paris Saint-Germain')]
    e['club_2627_all_competitions'] = {'minutes': sum(c['statistics']['minutesPlayed'] for c in cl), 'apps': sum(c['statistics']['appearances'] for c in cl), 'starts': sum(c['statistics']['matchesStarted'] for c in cl), 'competitions': [c['uniqueTournament']['name'] for c in cl]}
    for key, st, comp in ((lg, a, a['uniqueTournament']), (UC, b, 'UEFA Champions League')):
        c = next(c for c in cs if c['year'] == '26/27' and c['uniqueTournament']['name'] == comp)['statistics']; s = st['statistics']
        diff = [k for k in COUNT if k != 'blockedShots' and (c.get(k) or 0) != (s.get(k) or 0)]
        check(f'{n} {key}: career row equals season page (blockedShots excluded: known mismatch)', not diff, f"{s['minutesPlayed']} min; differing fields: {diff}")
    for key, r, s in ((lg, p['seasonRatings'], S[pid][0]), (UC, u['seasonRatings'], S[pid][1])):
        check(f'{n} {key}: number of match ratings equals appearances', len(r) == s['appearances'], f"{len(r)} ratings, {s['appearances']} appearances")
    data['players'][n] = e

hp = pick('pedri-lastmatches-heatmap.json', P)['seasonHeatmap']
data['players']['Pedri']['heatmap_league_2627_zones'] = zones(hp, 'pedri-lastmatches-heatmap.json')
data['players']['Vitinha']['heatmap_league_2627_zones'] = zones(pick('vitinha-ligue1-2627-heatmap-full.json', V)['seasonHeatmap'], 'vitinha-ligue1-2627-heatmap-full.json')
for pid in (P, V):
    h = pick(F[pid]['ucl'], pid).get('seasonHeatmap')
    data['players'][NAME[pid]]['heatmap_ucl_2627_zones'] = zones(h, F[pid]['ucl']) if h else None
data['heatmap_note'] = 'Shares of heatmap points weighted by count; x=0 own goal, x=100 opponent goal; y<33.3 is the right lane (checked: in event 16938793 right-back Hakimi averages y=18, Espart y=17, left-back Lucas Hernández y=78). Not the touches stat.'

# --- percentile sets ---
LOWER = {'possessionLost','dribbledPast','fouls','dispossessed','possessionLostPer100Touches'}
PCT = ['goals','assists','expectedGoals','expectedAssists','totalShots','keyPasses','bigChancesCreated','accuratePasses','accurateOppositionHalfPasses','accurateFinalThirdPasses','accurateLongBalls','touches','successfulDribbles','tackles','interceptions','tacklesPlusInterceptions','ballRecovery','defensiveContributions','possessionWonAttThird','groundDuelsWon','totalDuelsWon','wasFouled','possessionLost','dribbledPast','dispossessed','fouls','kilometersCovered','numberOfSprints']
RATES = ['rating','accuratePassesPercentage','accurateLongBallsPercentage','totalDuelsWonPercentage','possessionLostPer100Touches']
MIN = 450
def val(s, k):
    if k == 'tacklesPlusInterceptions': return (s['tackles'] + s['interceptions']) * 90 / s['minutesPlayed']
    if k == 'possessionLostPer100Touches': return 100 * s['possessionLost'] / s['touches']
    if k in RATES: return s.get(k)
    return (s.get(k) or 0) * 90 / s['minutesPlayed']
def pset(rows, pid):
    me = next(r for r in rows if r['player']['id'] == pid)['statistics']; out = {}
    for k in PCT + RATES:
        mv = val(me, k); o = [val(r['statistics'], k) for r in rows if r['player']['id'] != pid]; miss = sum(x is None for x in o); o = [x for x in o if x is not None]
        better = (lambda x: x > mv) if k in LOWER else (lambda x: x < mv)
        lose = sum(better(x) for x in o); tie = sum(x == mv for x in o); so = sorted(o + [mv]); N = len(so)
        out[k] = {'value': round(mv, 2), 'percentile': round(100 * (lose + 0.5 * tie) / len(o)), 'rank': len(o) - lose - tie + 1, 'of': N, 'ties': tie, 'set_median': round((so[(N - 1) // 2] + so[N // 2]) / 2, 2), 'lower_is_better': k in LOWER}
        if miss: out[k]['missing_in_set'] = miss
    return out
data['percentiles'] = {}
data['discrepancy_blockedShots'] = 'careerStatistics blockedShots differs from the season page (Pedri LaLiga 0 v 3, Vitinha Ligue 1 1 v 6). The season page adds up (Pedri 1 on + 8 off + 3 blocked = 12 shots), so it is used; blockedShots is dropped from the 25/26 blocks, which come from the career table.'
for pid, pre in ((P, 'laliga'), (V, 'ligue1')):
    fs = sorted(glob.glob(os.path.join(R, 'teamstats', pre + '-*.json'))); rows = []; teams = []; tot = 0
    for f in fs:
        t = json.load(open(f))['items'][0]; teams.append(t['name']); tot += len(t['playerStatistics'])
        for r in t['playerStatistics']: rows.append({**r, 'teamName': t['name']})
    ids = [r['player']['id'] for r in rows]; dup = sorted({i for i in ids if ids.count(i) > 1})
    std = L('laliga-teams-standings.json' if pid == P else 'ligue1-teams-standings.json')[0]
    check(f'{pre}: clubs read match the league team list', {json.load(open(f))['items'][0]['id'] for f in fs} == {t['id'] for t in std['teams']}, f"{len(fs)} clubs, season field in file: {std.get('season')} ({std.get('seasonId')})")
    table = {r['team']['id']: r['matches'] for r in next(x for x in std['standings'] if x['type'] == 'total')['rows']}
    over = [(r['player']['name'], r['statistics']['appearances'], table[r['teamId']]) for r in rows if r['statistics'].get('appearances', 0) > table[r['teamId']] or r['statistics']['minutesPlayed'] > 90 * table[r['teamId']]]
    full = sum(max(r['statistics']['minutesPlayed'] for r in rows if r['teamId'] == t) == 90 * m for t, m in table.items())
    check(f'{pre}: no player has more games or minutes than his club has league matches (league data, not another competition)', not over, f'{over}; clubs with an ever-present on exactly 90 x matches: {full}')
    check(f'{pre}: no player listed twice', not dup, str(dup))
    me = next(r for r in rows if r['player']['id'] == pid)['statistics']; diff = [k for k in COUNT + ['minutesPlayed','appearances','matchesStarted'] if (me.get(k) or 0) != (S[pid][0].get(k) or 0)]
    check(f"{NAME[pid]}: row in the {pre} team set equals his season page", not diff, f"{me['minutesPlayed']} min; differing fields: {diff}")
    M = [r for r in rows if r['player'].get('position') == 'M' and r['statistics']['minutesPlayed'] >= MIN]
    C = [r for r in M if (r['player'].get('positionsDetailed') or [''])[0] in ('MC', 'DM', 'AM')]
    data['percentiles'][NAME[pid]] = {'league': LEAGUE[pid], 'clubs': len(teams), 'squad_players_read': tot, 'minimum_minutes': MIN,
        'all_midfielders': {'definition': 'Sofascore position M (includes wide midfielders and many wingers), 450+ league minutes', 'set_size': len(M), 'metrics': pset(M, pid)},
        'central_midfielders': {'definition': 'position M and first detailed position MC, DM or AM, 450+ league minutes', 'set_size': len(C), 'metrics': pset(C, pid),
            'members': [{'name': r['player']['name'], 'team': r['teamName'], 'minutes': r['statistics']['minutesPlayed']} for r in C]}}
    # share of own team's passes, per 90 v squad total per match
    tr = [r['statistics'] for r in rows if r['teamName'] == ('FC Barcelona' if pid == P else 'Paris Saint-Germain')]; tm = table[2817 if pid == P else 1644]
    tp = sum(s['totalPasses'] for s in tr) / tm; mine = me['totalPasses'] * 90 / me['minutesPlayed']
    data['players'][NAME[pid]]['team_pass_share_league'] = {'team_passes_per_match': round(tp, 1), 'player_passes_per90': round(mine, 1), 'share_pct': round(100 * mine / tp, 1), 'matches': tm, 'note': 'team total = sum of the current squad rows; passes by players who have left are missing'}

# --- direct matches ---
def direct(m, src, shots=None, avg=None):
    out = {'source': src, 'eventId': m['id'], 'date_utc': m['startTime'][:10], 'competition': m['uniqueTournament'], 'season': m['season'], 'round': m['round'], 'home': m['homeTeam'], 'away': m['awayTeam'], 'score': f"{m['homeScore']}-{m['awayScore']}", 'half_time': f"{m['homeScoreHalftime']}-{m['awayScoreHalftime']}", 'venue': m['venue'], 'formations': f"{m['homeFormation']} v {m['awayFormation']}", 'players': {}}
    for side in ('home', 'away'):
        for q in m['lineups'][side]['players']:
            if q['player']['id'] in NAME:
                s = {k: v for k, v in q['statistics'].items() if isinstance(v, (int, float))}; s['passAcc_pct'] = round(100 * s['accuratePass'] / s['totalPass'], 1)
                x = {'started': not q['substitute'], 'stats': s}
                if avg: x['average_position'] = next(({'x': round(z['averageX'], 1), 'y': round(z['averageY'], 1), 'points': z['pointsCount']} for z in avg[side] if z['player']['id'] == q['player']['id']), None)
                if shots is not None: x['shots'] = [{'minute': z['time'], 'type': z['shotType'], 'xg': round(z['xg'], 3), 'situation': z['situation'], 'bodyPart': z['bodyPart']} for z in shots if z['player']['id'] == q['player']['id']]
                out['players'][NAME[q['player']['id']]] = x
    out['team_stats'] = {i['name']: [i['home'], i['away']] for per in m['statistics'] if per['period'] == 'ALL' for g in per['groups'] for i in g['statisticsItems']}
    nm = lambda v: v.get('name') if isinstance(v, dict) else v
    out['goals_and_subs'] = [{'minute': i['time'], 'type': i['incidentType'], 'side': 'home' if i['isHome'] else 'away', **({'scorer': nm(i.get('player')), 'assist': nm(i.get('assist1')), 'score': f"{i['homeScore']}-{i['awayScore']}"} if i['incidentType'] == 'goal' else {'in': nm(i.get('playerIn')), 'out': nm(i.get('playerOut')), 'injury': i.get('injury')})} for i in sorted(m['incidents'], key=lambda i: i['time']) if i['incidentType'] in ('goal', 'substitution')]
    return out
d = L('match-16938793/details-statistics-incidents-momentum.json')[0]; d['lineups'] = L('match-16938793/lineups.json')[0]['lineups']; sh = L('match-16938793/shotmap-averagePositions.json')[0]
old = L('match-14566650-psg-2526.json')[0]
data['direct_matches'] = {'2026-10-20': direct(d, 'raw/match-16938793/', sh['shotmap'], sh['averagePositions']), '2025-10-01': direct(old, 'raw/match-14566650-psg-2526.json', None, old.get('averagePositions'))}
x = data['direct_matches']['2026-10-20']
check('direct match identity', (x['home'], x['away'], x['score'], x['date_utc'], x['competition'], x['round'], d['seasonId']) == ('Paris Saint-Germain', 'FC Barcelona', '4-2', '2026-10-20', 'UEFA Champions League', 3, 96518), 'event 16938793')

# --- Pedri per match (lineups) ---
inc = {}
for f in glob.glob(os.path.join(REPO, 'longform/2026-12-23-raphinha-profile/raw/incidents/*.json')) + glob.glob(os.path.join(REPO, 'matches/2026-27/2026-12-19_*/raw/statistics-incidents*.json')) + glob.glob(os.path.join(REPO, 'matches/2026-27/2026-12-05_*/raw/incidents.json')):
    for it in json.load(open(f))['items']:
        for i in it.get('incidents') or []:
            if i.get('incidentType') != 'substitution': continue
            g = lambda v: v.get('name') if isinstance(v, dict) else v
            if 'Pedri' in (g(i.get('playerIn')), g(i.get('playerOut'))): inc.setdefault(it.get('id') or int(f.split('/raw/')[0].rsplit('_', 1)[1]), []).append({'minute': i['time'], 'in': g(i.get('playerIn')), 'out': g(i.get('playerOut')), 'injury_flag': i.get('injury')})
rows = []
rs = 'matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw/'
files = sorted(glob.glob(os.path.join(REPO, 'longform/2026-12-16-rodri-vs-marc-bernal/raw/lineups/*.json'))) + [os.path.join(REPO, rs + 'lineups.json')]
for f in files:
    m = json.load(open(f))['items'][0]
    if 'startTime' not in m: m = {**json.load(open(os.path.join(REPO, rs + 'details.json')))['items'][0], 'lineups': m['lineups']}; m['uniqueTournament'] = m['tournament']
    side = 'home' if m['homeTeam'] == 'FC Barcelona' else 'away'; X = m['lineups'][side]
    r = {'date': m['startTime'][:10], 'eventId': m['id'], 'competition': m['uniqueTournament'], 'match': f"{m['homeTeam']} {m['homeScore']}-{m['awayScore']} {m['awayTeam']}", 'barca_formation': X['formation'], 'file': os.path.relpath(f, REPO)}
    q = next((q for q in X['players'] if q['player']['id'] == P), None); miss = next((z for z in X.get('missingPlayers') or [] if z['player']['id'] == P), None)
    if q and q['statistics'].get('minutesPlayed'):
        s = q['statistics']; r.update(status='sub on' if q['substitute'] else 'started', minutes=s['minutesPlayed'], rating=s.get('rating'), touches=s.get('touches'), accuratePass=s.get('accuratePass'), totalPass=s.get('totalPass'), keyPass=s.get('keyPass', 0), ballRecovery=s.get('ballRecovery'), captain=bool(q.get('captain')))
        r['starting_midfielders_M'] = [z['player']['name'] for z in X['players'] if not z['substitute'] and z['position'] == 'M']
    else: r['status'] = f"out: {miss.get('description')}" if miss else ('unused substitute' if q else 'not in squad'); r['minutes'] = 0
    if m['id'] in inc: r['substitution'] = inc[m['id']]
    rows.append(r)
rows.sort(key=lambda r: r['date'])
for comp, s in (('LaLiga', S[P][0]), ('UEFA Champions League', S[P][1])):
    rr = [r for r in rows if r['competition'] == comp]; t = sum(r['minutes'] for r in rr); st = sum(r['status'] == 'started' for r in rr); ap = sum(r['minutes'] > 0 for r in rr)
    check(f'Pedri {comp}: lineup minutes, apps and starts sum to season page', (t, ap, st) == (s['minutesPlayed'], s['appearances'], s['matchesStarted']), f"lineups {t}/{ap}/{st}, season {s['minutesPlayed']}/{s['appearances']}/{s['matchesStarted']}")
data['pedri_match_log_2627'] = {'source': '23 lineup files of the Rodri-Bernal folder + Real Sociedad (19 Dec); substitution data from raw files already in the repo', 'matches': rows}
v0 = data['direct_matches']['2026-10-20']['players']['Vitinha']; check('Vitinha: UCL minutes for this match within season total', v0['stats']['minutesPlayed'] <= S[V][1]['minutesPlayed'], 'no PSG lineups pulled: his minutes are checked against career row and team row only')
data['checks'] = checks
json.dump(data, open(os.path.join(B, 'data.json'), 'w'), indent=1, ensure_ascii=False)
for c in checks: print('OK  ' if c['ok'] else 'FAIL', c['check'], '|', c['detail'])
if not all(c['ok'] for c in checks): sys.exit(1)
