#!/usr/bin/env python3
"""Checker A: independent recompute of every number in the scout report from raw/ only.
Does NOT read data.json, derived.json, chart-data/ or chart-lib/derive.py.
Writes checks/checker-a/recomputed.json and prints a readable dump."""
import json, glob, os, statistics, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
PIECE = os.path.abspath(os.path.join(HERE, '..', '..'))
RAW = os.path.join(PIECE, 'raw')
MALAGA = '/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/lineups-headToHeadMatches.json'

def items(f):
    d = json.load(open(os.path.join(RAW, f) if not f.startswith('/') else f))
    return d['items'] if isinstance(d, dict) and 'items' in d else d

out = {}
def put(k, v):
    out[k] = v

# ---------------- leagues / teams ----------------
LEAGUE_LABEL = {37: 'Eredivisie', 238: 'Primeira Liga', 38: 'Belgian Pro League',
                45: 'Austrian Bundesliga', 215: 'Swiss Super League', 39: 'Danish Superliga'}
team_league = {}
for L in items('feeder-leagues-teams.json'):
    for t in L['teams']:
        team_league[t['id']] = LEAGUE_LABEL[L['id']]

team_files = sorted(glob.glob(os.path.join(RAW, '*-teamstats-*.json')))
teams = {}
rows = []
for f in team_files:
    for it in items(f):
        teams[it['id']] = it['name']
        for ps in it['playerStatistics']:
            rows.append((os.path.basename(f), it['id'], it['name'], ps))
put('teams_read', len(teams))
put('teams_not_in_league_list', [n for i, n in teams.items() if i not in team_league])

def is_striker(p):
    pd = p.get('positionsDetailed')
    if pd:
        return 'ST' in pd
    return p.get('position') == 'F'

def p90(s, k):
    return s.get(k, 0) * 90 / s['minutesPlayed']

pool = []
dup = {}
for f, tid, tname, ps in rows:
    p = ps['player']; s = ps['statistics']
    if not is_striker(p) or s.get('minutesPlayed', 0) < 600:
        continue
    dup.setdefault(p['id'], []).append(tname)
    r = dict(id=p['id'], name=p['name'], team=tname, teamId=tid, league=team_league.get(tid), file=f,
             minutes=s['minutesPlayed'], goals=s.get('goals', 0), pen=s.get('penaltyGoals', 0),
             xG=s.get('expectedGoals', 0))
    r['np_goals_p90'] = (s.get('goals', 0) - s.get('penaltyGoals', 0)) * 90 / s['minutesPlayed']
    r['xG_p90'] = p90(s, 'expectedGoals')
    r['shots_p90'] = p90(s, 'totalShots')
    r['xA_p90'] = p90(s, 'expectedAssists')
    r['keyPasses_p90'] = p90(s, 'keyPasses')
    r['touchesInOppBox_p90'] = p90(s, 'touchesInOppBox')
    r['possWonAttThird_p90'] = p90(s, 'possessionWonAttThird')
    r['ballRecovery_p90'] = p90(s, 'ballRecovery')
    r['unsuccessfulTouches_p90'] = p90(s, 'unsuccessfulTouches')
    r['dispossessed_p90'] = p90(s, 'dispossessed')
    r['possessionLost_p90'] = p90(s, 'possessionLost')
    r['bigChancesMissed_p90'] = p90(s, 'bigChancesMissed')
    r['aerialWonPct'] = s.get('aerialDuelsWonPercentage', 0)
    r['groundWonPct'] = s.get('groundDuelsWonPercentage', 0)
    r['passPct'] = s.get('accuratePassesPercentage', 0)
    r['rating'] = s.get('rating', 0)
    r['km_p90'] = s.get('kilometersCoveredPer90')
    r['sprints_p90'] = s.get('numberOfSprintsPer90')
    r['aerialDuelsWon'] = s.get('aerialDuelsWon'); r['aerialLost'] = s.get('aerialLost')
    pool.append(r)

put('pool_n', len(pool))
put('pool_duplicate_ids', {k: v for k, v in dup.items() if len(v) > 1})
by_league = {}
for r in pool:
    by_league[r['league']] = by_league.get(r['league'], 0) + 1
put('pool_by_league', by_league)

# physical availability per league
phys = {}
for r in pool:
    k = r['league']
    phys.setdefault(k, [0, 0])
    phys[k][0] += 1
    if r['km_p90']:
        phys[k][1] += 1
put('physical_data_available_by_league[n,with_km]', phys)

N = len(pool)
def pct(metric, pid, invert=False, sub=None):
    P = sub if sub is not None else pool
    me = [r for r in P if r['id'] == pid][0][metric]
    others = [r[metric] for r in P if r['id'] != pid]
    if invert:
        below = sum(1 for v in others if v > me)
    else:
        below = sum(1 for v in others if v < me)
    tied = sum(1 for v in others if v == me)
    return (below + 0.5 * tied) / len(others) * 100

def rank(metric, pid, invert=False, sub=None):
    P = sub if sub is not None else pool
    me = [r for r in P if r['id'] == pid][0][metric]
    if invert:
        return 1 + sum(1 for r in P if r['id'] != pid and r[metric] < me)
    return 1 + sum(1 for r in P if r['id'] != pid and r[metric] > me)

def med(metric):
    return statistics.median([r[metric] for r in pool])

VB = 1413536
vb = [r for r in pool if r['id'] == VB][0]
put('vb_pool_row', {k: vb[k] for k in vb})
M = ['np_goals_p90', 'xG_p90', 'shots_p90', 'touchesInOppBox_p90', 'xA_p90', 'keyPasses_p90', 'passPct',
     'possWonAttThird_p90', 'ballRecovery_p90', 'groundWonPct', 'aerialWonPct', 'rating']
put('vb_pool_pct', {m: round(pct(m, VB), 3) for m in M})
put('vb_pool_rank', {m: rank(m, VB) for m in M})
INV = ['unsuccessfulTouches_p90', 'dispossessed_p90', 'possessionLost_p90', 'bigChancesMissed_p90']
put('vb_pool_pct_inverted', {m: round(pct(m, VB, invert=True), 3) for m in INV})
put('vb_pool_rank_inverted(1=fewest)', {m: rank(m, VB, invert=True) for m in INV})
put('pool_medians', {m: med(m) for m in ['xG_p90', 'ballRecovery_p90', 'aerialWonPct', 'shots_p90', 'np_goals_p90', 'possWonAttThird_p90']})
# physical: with all 133 (None->0) and only tracked
for m in ['km_p90', 'sprints_p90']:
    allp = [dict(r, **{m: r[m] or 0}) for r in pool]
    trk = [r for r in pool if r[m]]
    put('vb_' + m + '_pct_all133', round(pct(m, VB, sub=allp), 3))
    put('vb_' + m + '_pct_trackedonly(n=%d)' % len(trk), round(pct(m, VB, sub=trk), 3))
    put('median_' + m + '_all133', statistics.median([r[m] or 0 for r in pool]))
    put('median_' + m + '_tracked', statistics.median([r[m] for r in trk]))
put('vb_km_p90_raw', vb['km_p90']); put('vb_sprints_p90_raw', vb['sprints_p90'])

# ranking of recoveries top 3
top_rec = sorted(pool, key=lambda r: -r['ballRecovery_p90'])[:3]
put('ballRecovery_top3', [(r['name'], r['team'], r['league'], round(r['ballRecovery_p90'], 3), round(r['xG_p90'], 3)) for r in top_rec])
put('xg060_rec350', [r['name'] for r in pool if r['xG_p90'] >= 0.60 and r['ballRecovery_p90'] >= 3.50])

ere = [r for r in pool if r['league'] == 'Eredivisie']
put('eredivisie_n', len(ere))
put('vb_ere_rank', {m: rank(m, VB, sub=ere) for m in ['ballRecovery_p90', 'possWonAttThird_p90', 'xG_p90']})

# ---------------- output bar, ages ----------------
bar = [r for r in pool if r['xG_p90'] >= 0.40 or r['np_goals_p90'] >= 0.50]
put('cleared_bar', len(bar))
ages = {}
for f in ['candidates-profile-26.json', 'agecheck-51-o0-l25.json', 'agecheck-51-o25-l26.json']:
    for it in items(f):
        ages[it['id']] = dict(it, src=f)
put('age_checked_n', len(ages))
bar_ids = {r['id'] for r in bar}
put('age_checked_equals_bar_set', set(ages) == bar_ids)
put('age_checked_not_in_bar', [ages[i]['name'] for i in set(ages) - bar_ids])
put('bar_not_age_checked', [r['name'] for r in bar if r['id'] not in ages])
band = [dict(r, age=ages[r['id']]['age'], value=ages[r['id']].get('marketValue'), contract=ages[r['id']].get('contractUntil'))
        for r in bar if r['id'] in ages and 18 <= (ages[r['id']]['age'] or 0) <= 23]
put('age_band_18_23', len(band))
put('vb_band_rank', {m: rank(m, VB, sub=band) for m in ['shots_p90', 'ballRecovery_p90', 'possWonAttThird_p90', 'rating', 'xG_p90', 'minutes']})
more_xg = [r for r in band if r['xG_p90'] > vb['xG_p90']]
put('band_more_xg_than_vb', [(r['name'], round(r['xG_p90'], 3), r['value']) for r in more_xg])
put('band_more_xg_and_cheaper', [r['name'] for r in more_xg if r['value'] is not None and r['value'] < 7200000])
put('band_values', sorted([(r['name'], r['value'], round(r['xG_p90'], 3), r['age']) for r in band], key=lambda x: -(x[1] or 0)))

# ---------------- shortlist ----------------
SL = {1413536: 'Thom van Bergen', 1188191: 'Oumar Diakité', 1394411: 'Steve Ngoura', 1489193: 'Artem Stepanov', 1177167: 'Nicolò Tresoldi'}
prof = {it['id']: it for it in items('shortlist-profile-attributes-seasonStatistics.json')}
sl = {}
for pid, nm in SL.items():
    r = [x for x in pool if x['id'] == pid][0]
    pr = prof[pid]
    sl[nm] = dict(team=r['team'], league=r['league'], minutes=r['minutes'], age=pr['age'], dob=pr['dateOfBirth'], height=pr['height'],
                  value=pr['marketValue'], contract=pr['contractUntil'], strengths=pr['strengths'], weaknesses=pr['weaknesses'],
                  np_goals_p90=r['np_goals_p90'], xG_p90=r['xG_p90'], shots_p90=r['shots_p90'], xA_p90=r['xA_p90'],
                  possWonAttThird_p90=r['possWonAttThird_p90'], ballRecovery_p90=r['ballRecovery_p90'],
                  aerialWonPct=r['aerialWonPct'], groundWonPct=r['groundWonPct'], passPct=r['passPct'], rating=r['rating'],
                  touchesInOppBox_p90=r['touchesInOppBox_p90'], keyPasses_p90=r['keyPasses_p90'],
                  pct={m: round(pct(m, pid), 2) for m in M}, band_age_value=(ages[pid]['age'], ages[pid]['marketValue'], ages[pid]['contractUntil']))
put('shortlist', sl)

# ---------------- Van Bergen season / career ----------------
vs = prof[VB]['seasonStatistics']
st = vs['statistics']
put('vb_season_name', vs['season'])
keys = ['goals', 'assists', 'matchesStarted', 'appearances', 'minutesPlayed', 'rating', 'expectedGoals', 'expectedGoalsOnTarget',
        'totalShots', 'shotsOnTarget', 'shotsOffTarget', 'blockedShots', 'shotsFromInsideTheBox', 'shotsFromOutsideTheBox',
        'goalsFromInsideTheBox', 'goalsFromOutsideTheBox', 'leftFootGoals', 'rightFootGoals', 'headedGoals', 'hitWoodwork',
        'bigChancesMissed', 'topSpeed', 'wasFouled', 'kilometersCovered', 'kilometersCoveredPer90', 'numberOfSprintsPer90',
        'aerialDuelsWon', 'aerialLost', 'aerialDuelsWonPercentage', 'groundDuelsWonPercentage', 'unsuccessfulTouches',
        'dispossessed', 'penaltyGoals', 'penaltiesTaken', 'ballRecovery', 'possessionWonAttThird', 'touchesInOppBox', 'keyPasses',
        'accuratePassesPercentage', 'expectedAssists']
put('vb_season_stats', {k: st.get(k) for k in keys})
put('vb_team_vs_profile_same', {k: (st.get(k), [x for x in rows if x[3]['player']['id'] == VB][0][3]['statistics'].get(k)) for k in ['minutesPlayed', 'expectedGoals', 'goals', 'ballRecovery', 'totalShots']})
put('vb_derived', dict(
    xG_per_shot=st['expectedGoals'] / st['totalShots'],
    inside_share=st['shotsFromInsideTheBox'] / st['totalShots'] * 100,
    fouled_p90=st['wasFouled'] * 90 / st['minutesPlayed'],
    tracked_minutes=st['kilometersCovered'] / st['kilometersCoveredPer90'] * 90,
    goals_minus_xG=st['goals'] - st['expectedGoals'],
    bcm_p90=st['bigChancesMissed'] * 90 / st['minutesPlayed'],
    aerials_total=st['aerialDuelsWon'] + st['aerialLost']))
sp = vs['splits']
put('vb_splits', {k: {x: sp[k].get(x) for x in ['goals', 'expectedGoals', 'minutesPlayed', 'appearances']} for k in ['home', 'away']})
put('vb_profile', {k: prof[VB][k] for k in ['dateOfBirth', 'age', 'height', 'preferredFoot', 'positions', 'contractUntil', 'marketValue', 'strengths', 'weaknesses', 'team']})

car = items('player-1413536-career-ratings-lastMatches.json')[0]
seasons = []
for c in car['careerStatistics']:
    s = c['statistics']
    seasons.append(dict(year=c['year'], comp=c['uniqueTournament']['name'], team=c['team']['name'], goals=s.get('goals'),
                        pen=s.get('penaltyGoals'), min=s.get('minutesPlayed'), apps=s.get('appearances'), xG=s.get('expectedGoals'),
                        shots=s.get('totalShots'), rating=s.get('rating')))
put('vb_career', seasons)
ere_seasons = [s for s in seasons if 'Eredivisie' in s['comp'] and s['xG'] is not None]
for s in ere_seasons:
    s['xG_p90'] = s['xG'] * 90 / s['min']; s['np_p90'] = (s['goals'] - s['pen']) * 90 / s['min']
    s['shots_p90'] = s['shots'] * 90 / s['min']; s['g_minus_xG'] = s['goals'] - s['xG']
put('vb_eredivisie_xg_seasons', ere_seasons)
put('vb_3season_total', dict(goals=sum(s['goals'] for s in ere_seasons), xG=sum(s['xG'] for s in ere_seasons),
                             gap=sum(s['goals'] for s in ere_seasons) - sum(s['xG'] for s in ere_seasons)))

# season ratings / form / team record
sr = car['seasonRatings']
form = []
for m in sorted(sr, key=lambda m: m['startTimestamp']):
    e = m['event']
    home = m['isHome']
    gf = e['homeScore']['current'] if home else e['awayScore']['current']
    ga = e['awayScore']['current'] if home else e['homeScore']['current']
    form.append(dict(round=e['roundInfo']['round'], date=dt.datetime.utcfromtimestamp(m['startTimestamp']).strftime('%Y-%m-%d'),
                     opp=m['opponent']['name'], home=home, gf=gf, ga=ga, res='W' if gf > ga else ('D' if gf == ga else 'L'),
                     rating=m['rating'], comp=e['tournament']['uniqueTournament']['name']))
put('vb_form', form)
W = sum(1 for f in form if f['res'] == 'W'); D = sum(1 for f in form if f['res'] == 'D'); L = sum(1 for f in form if f['res'] == 'L')
GF = sum(f['gf'] for f in form); GA = sum(f['ga'] for f in form)
put('groningen_record', dict(W=W, D=D, L=L, GF=GF, GA=GA, n=len(form), goals_share=10 / GF * 100, ga_share=13 / GF * 100))
put('games_rating_ge_8_5', [(f['round'], f['opp'], f['rating']) for f in form if f['rating'] >= 8.5])
put('vb_next_match', [(m['startTime'], m['homeTeam'], m['awayTeam'], m['round'], m['statusType']) for m in car['lastMatches'] if m['statusType'] == 'notstarted'])

# heatmaps
hm = {}
for f in ['shortlist-heatmap-o0-l3.json', 'shortlist-heatmap-o3-l3.json']:
    for it in items(f):
        pts = it['seasonHeatmap']['points']
        n_entries = len(pts); n_counts = sum(p['count'] for p in pts)
        own_e = sum(1 for p in pts if p['x'] < 50); own_c = sum(p['count'] for p in pts if p['x'] < 50)
        hm[it['name']] = dict(matches=it['seasonHeatmap'].get('matches'), entries=n_entries, counts=n_counts,
                              own_half_pct_entries=own_e / n_entries * 100, own_half_pct_counts=own_c / n_counts * 100)
put('heatmaps', hm)

# ---------------- Barca ----------------
squad = items('team-2817-squad.json')[0]
put('barca_manager', squad['manager'])
REF = dt.date(2026, 12, 11)
def age_on(dob, ref=REF):
    return ref.year - dob.year - ((ref.month, ref.day) < (dob.month, dob.day))
sts = []
for s in squad['squad']:
    p = s['player']
    if 'ST' in (p.get('positionsDetailed') or []):
        dob = dt.datetime.utcfromtimestamp(p['dateOfBirthTimestamp']).date()
        cu = dt.datetime.utcfromtimestamp(p['contractUntilTimestamp']).date() if p.get('contractUntilTimestamp') else None
        sts.append(dict(id=p['id'], name=p['name'], pos=p['positionsDetailed'], dob=str(dob), age=age_on(dob), contract=str(cu),
                        value=p.get('proposedMarketValue'), injury=p.get('injury', {}).get('reason')))
put('barca_st_listed', sts)
rdob = dt.date(1996, 12, 14)
put('raphinha_30th_birthday_weekday', dt.date(2026, 12, 14).strftime('%A'))
put('vb_next_match_weekday', dt.date(2026, 12, 13).strftime('%A'))
put('vb_turns23', '2027-01-06 ' + dt.date(2027, 1, 6).strftime('%A'))
lal = items('team-2817-playerStatistics-laliga.json')[0]['playerStatistics']
lmap = {x['player']['id']: x['statistics'] for x in lal}
put('barca_laliga_goals_sum', sum(x['statistics'].get('goals', 0) for x in lal))
put('barca_laliga_players', len(lal))
put('gistau_in_laliga_stats', 1539491 in lmap)
for pid, nm in [(831005, 'Raphinha'), (794839, 'Gabriel Jesus'), (1961596, 'Hamza Abdelkarim')]:
    s = lmap[pid]
    put('laliga_' + nm, {k: s.get(k) for k in ['goals', 'penaltyGoals', 'minutesPlayed', 'expectedGoals', 'appearances', 'matchesStarted', 'totalShots',
                                                 'expectedAssists', 'keyPasses', 'touchesInOppBox', 'possessionWonAttThird', 'ballRecovery',
                                                 'aerialDuelsWonPercentage', 'aerialDuelsWon', 'aerialLost', 'groundDuelsWonPercentage', 'accuratePassesPercentage', 'rating']})
inc = {}
for pid, nm, s in [(VB, 'Thom van Bergen', st), (794839, 'Gabriel Jesus', lmap[794839]), (831005, 'Raphinha', lmap[831005])]:
    m = s['minutesPlayed']
    inc[nm] = dict(minutes=m, np_goals_p90=(s['goals'] - s.get('penaltyGoals', 0)) * 90 / m, xG_p90=s['expectedGoals'] * 90 / m,
                   shots_p90=s['totalShots'] * 90 / m, xA_p90=s['expectedAssists'] * 90 / m, keyPasses_p90=s['keyPasses'] * 90 / m,
                   touchesInOppBox_p90=s['touchesInOppBox'] * 90 / m, possWonAttThird_p90=s['possessionWonAttThird'] * 90 / m,
                   ballRecovery_p90=s['ballRecovery'] * 90 / m, aerialWonPct=s.get('aerialDuelsWonPercentage'),
                   groundWonPct=s.get('groundDuelsWonPercentage'), passPct=s.get('accuratePassesPercentage'), rating=s.get('rating'))
put('incumbents', inc)
put('jesus_profile_strengths', prof[794839]['strengths'])
put('jesus_profile_season_minutes', prof[794839]['seasonStatistics']['statistics'].get('minutesPlayed'))

mal = items(MALAGA)[0]['lineups']['away']['missingPlayers']
put('malaga_missing_abdelkarim', [(x['player']['name'], x.get('description'), x.get('expectedEndDate')) for x in mal if 'Abdelkarim' in x['player']['name']])

# misc ratios
put('ratios', dict(raph_share=21 / out['barca_laliga_goals_sum'] * 100, value_ratio=7200000 / 38000000 * 100, diak_games=672 / 90,
                   xg_rise=(ere_seasons[-1]['xG_p90'] / ere_seasons[-2]['xG_p90'] - 1) * 100 if len(ere_seasons) >= 2 else None))

json.dump(out, open(os.path.join(HERE, 'recomputed.json'), 'w'), indent=1, ensure_ascii=False, default=str)
for k, v in out.items():
    if k in ('band_values',):
        continue
    print(k, '=>', json.dumps(v, ensure_ascii=False, default=str)[:3000])

# ---- round 2 additions ----
import math
bcm = sorted(r['bigChancesMissed_p90'] for r in pool)
put('r2_bcm_rank_from_highest', 1 + sum(1 for r in pool if r['bigChancesMissed_p90'] > vb['bigChancesMissed_p90']))
put('r2_bcm_ties', sum(1 for r in pool if r['bigChancesMissed_p90'] == vb['bigChancesMissed_p90']))
h, a = sp['home'], sp['away']
put('r2_home_away', dict(home_xg90=h['expectedGoals']*90/h['minutesPlayed'], away_xg90=a['expectedGoals']*90/a['minutesPlayed'],
    home_g90=h['goals']*90/h['minutesPlayed'], away_g90=a['goals']*90/a['minutesPlayed'],
    home_g_per_xg=h['goals']/h['expectedGoals'], away_g_per_xg=a['goals']/a['expectedGoals']))
put('r2_vb_ere_2223', [s for s in seasons if s['year'] == '22/23' and 'Eredivisie' in s['comp']])
# heatmap smoothed density peaks (sigma 6 grid units), zones in Sofascore coords
def kde_peaks(name):
    for f in ['shortlist-heatmap-o0-l3.json', 'shortlist-heatmap-o3-l3.json']:
        for it in items(f):
            if it['name'] == name:
                pts = it['seasonHeatmap']['points']
    s2 = 2 * 6.0 ** 2
    grid = {}
    for gx in range(0, 101, 2):
        for gy in range(0, 101, 2):
            grid[(gx, gy)] = sum(p['count'] * math.exp(-((p['x']-gx)**2 + (p['y']-gy)**2) / s2) for p in pts)
    peaks = []
    for (gx, gy), v in grid.items():
        nb = [grid.get((gx+dx, gy+dy), -1) for dx in (-2, 0, 2) for dy in (-2, 0, 2) if dx or dy]
        if v >= max(nb):
            peaks.append((round(v, 1), gx, gy))
    return sorted(peaks, reverse=True)[:5]
put('r2_heat_peaks_vb(dens,x,y)', kde_peaks('Thom van Bergen'))
put('r2_heat_peaks_jesus(dens,x,y)', kde_peaks('Gabriel Jesus'))
print('R2', {k: v for k, v in out.items() if k.startswith('r2_')})
