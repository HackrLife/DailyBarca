"""Build data.json for Malaga CF v FC Barcelona (event 16462535) from raw/*.json only."""
import json, os, datetime

R = os.path.dirname(os.path.abspath(__file__)) + '/'
RAW = R + 'raw/'
def resp(f): return json.load(open(RAW + f))
def item(f, i=0): return resp(f)['items'][i]

MALAGA, BARCA = 2830, 2817
gaps = []

meta = item('meta.json')
h2hm = item('headToHead-matches-matchContext.json')
pf = item('pregameForm-managers-teamStreaks.json')
lu = item('lineups-headToHeadMatches.json')['lineups']
tsl = resp('teams-standings-lastMatches.json')['items']
team_ss = {MALAGA: item('team-2830-seasonStatistics-squad.json'), BARCA: item('team-2817-seasonStatistics-squad.json')}

# ---------- identity ----------
ko = datetime.datetime.fromtimestamp(meta['startTimestamp'], datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
match = {
    'eventId': meta['id'], 'slug': meta['slug'], 'customId': meta['customId'], 'url': meta['url'],
    'date': meta['date'], 'kickoffUTC': ko, 'startTimestamp': meta['startTimestamp'],
    'homeTeam': meta['homeTeam'], 'homeTeamId': meta['homeTeamId'],
    'awayTeam': meta['awayTeam'], 'awayTeamId': meta['awayTeamId'],
    'competition': meta['tournament'], 'uniqueTournamentId': meta['uniqueTournamentId'],
    'season': meta['season'], 'seasonId': meta['seasonId'], 'round': meta['round'], 'roundName': meta['roundName'],
    'status': meta['statusType'],
    'venue': meta['venue'], 'venueCity': meta['venueCity'], 'venueCapacity': meta['venueCapacity'],
    'referee': meta['referee'],
    'managers': {'home': pf['managers']['homeManager'], 'away': pf['managers']['awayManager']},
    'lineupsConfirmed': lu['confirmed'],
    'pregamePositions': {'home': meta['homePregamePosition'], 'away': meta['awayPregamePosition']},
}
identity_check = {
    'eventId_16462535': meta['id'] == 16462535,
    'startTimestamp_1797096600': meta['startTimestamp'] == 1797096600,
    'date_2026-12-12': meta['date'] == '2026-12-12',
    'home_Malaga': meta['homeTeam'] == 'Málaga CF',
    'away_Barcelona_2817': meta['awayTeam'] == 'FC Barcelona' and meta['awayTeamId'] == 2817,
    'competition_LaLiga_8': meta['tournament'] == 'LaLiga' and meta['uniqueTournamentId'] == 8,
    'season_26/27': meta['seasonYear'] == '26/27',
    'status_notstarted': meta['statusType'] == 'notstarted',
}
if meta['referee'] is None: gaps.append('referee is null (not yet appointed in Sofascore at scrape time)')
if meta['roundName'] is None: gaps.append('roundName is null (league round; round number = %s)' % meta['round'])

# ---------- standings ----------
table = next(t for t in tsl[0]['standings']['tables'] if t['type'] == 'total')
def row(r):
    return {k: r.get(k) for k in ['position', 'matches', 'wins', 'draws', 'losses', 'scoresFor', 'scoresAgainst',
                                  'points', 'scoreDiffFormatted', 'avgRating', 'expectedGoals', 'expectedGoalsAgainst']} | {
        'team': r['team']['name'], 'teamId': r['team']['id']}
rows = [row(r) for r in table['rows']]
standings = {
    'competition': tsl[0]['standings']['season'], 'source': 'raw/teams-standings-lastMatches.json items[id=2830].standings (total table)',
    'malaga': next(r for r in rows if r['teamId'] == MALAGA),
    'barcelona': next(r for r in rows if r['teamId'] == BARCA),
    'fullTable': rows,
}

# ---------- season stats ----------
KEEP = ['matches', 'goalsScored', 'goalsConceded', 'expectedGoals', 'expectedGoalsOnTarget', 'expectedAssists', 'shots',
        'shotsOnTarget', 'shotsFromInsideTheBox', 'shotsFromOutsideTheBox', 'goalsFromInsideTheBox', 'goalsFromOutsideTheBox',
        'headedGoals', 'penaltyGoals', 'penaltiesTaken', 'bigChances', 'bigChancesCreated', 'bigChancesMissed',
        'averageBallPossession', 'accuratePassesPercentage', 'totalCrosses', 'accurateCrosses', 'totalLongBalls',
        'accurateLongBalls', 'successfulDribbles', 'dribbleAttempts', 'corners', 'fastBreaks', 'fastBreakGoals',
        'cleanSheets', 'tackles', 'interceptions', 'clearances', 'saves', 'goalsPrevented', 'errorsLeadingToGoal',
        'errorsLeadingToShot', 'aerialDuelsWonPercentage', 'duelsWonPercentage', 'fouls', 'yellowCards', 'redCards',
        'avgRating', 'shotsAgainst', 'shotsOnTargetAgainst', 'bigChancesAgainst', 'bigChancesCreatedAgainst',
        'keyPasses', 'touches', 'numberOfSprintsPerGame', 'kilometersCoveredOutfieldPlayersPerGame']
season_stats = {}
for tid, key in [(MALAGA, 'malaga'), (BARCA, 'barcelona')]:
    s = team_ss[tid]['seasonStatistics']
    season_stats[key] = {
        'competition': s['season'], 'source': 'raw/team-%d-seasonStatistics-squad.json' % tid,
        'statistics': {k: s['statistics'].get(k) for k in KEEP},
        'ranks': s['ranks'],
        'goalDistributions': {g['type']: {'matches': g['matches'], 'scored': g['scoredGoals'], 'conceded': g['concededGoals'],
                                          'periods': [{'from': p['periodStart'], 'to': p['periodEnd'], 'scored': p['scoredGoals'],
                                                       'conceded': p['concededGoals']} for p in g['periods']]}
                              for g in s['goalDistributions']},
    }

# ---------- form, h2h, streaks ----------
pregame_form = {'label': pf['pregameForm']['label'], 'note': 'Sofascore pregame form (LaLiga context; value = points)',
                'home': pf['pregameForm']['homeTeam'], 'away': pf['pregameForm']['awayTeam']}
def lastn(items, tid, n=10, comp=None):
    out = []
    ms = [m for m in items if m['statusType'] == 'finished' and (comp is None or m['uniqueTournament'] == comp)]
    for m in ms[-n:][::-1]:
        home = m['homeTeamId'] == tid
        gf, ga = (m['homeScore'], m['awayScore']) if home else (m['awayScore'], m['homeScore'])
        res = 'W' if gf > ga else ('L' if gf < ga else 'D')
        out.append({'id': m['id'], 'date': m['startTime'][:10], 'competition': m['uniqueTournament'], 'round': m['round'],
                    'home': m['homeTeam'], 'away': m['awayTeam'], 'score': '%s-%s' % (m['homeScore'], m['awayScore']),
                    'venue': 'H' if home else 'A', 'result': res})
    return out
lm = {it['id']: it['lastMatches'] for it in tsl}
recent = {
    'malaga_last10_all': lastn(lm[MALAGA], MALAGA), 'malaga_last6_laliga': lastn(lm[MALAGA], MALAGA, 6, 'LaLiga'),
    'barcelona_last10_all': lastn(lm[BARCA], BARCA), 'barcelona_last6_laliga': lastn(lm[BARCA], BARCA, 6, 'LaLiga'),
    'source': 'raw/teams-standings-lastMatches.json lastMatches',
}
h2h_list = []
for m in h2hm['headToHeadMatches']:
    if m['statusType'] != 'finished': continue
    h2h_list.append({'id': m['id'], 'date': m['startTime'][:10], 'competition': m['uniqueTournament'],
                     'home': m['homeTeam'], 'away': m['awayTeam'], 'score': '%s-%s' % (m['homeScore'], m['awayScore'])})
def barca_res(m):
    hs, as_ = map(int, m['score'].split('-'))
    b = hs if m['home'] == 'FC Barcelona' else as_
    o = as_ if m['home'] == 'FC Barcelona' else hs
    return 'W' if b > o else ('L' if b < o else 'D')
for m in h2h_list: m['barcaResult'] = barca_res(m)
h2h = {
    'teamDuel_sofascore': h2hm['headToHead']['teamDuel'],
    'teamDuel_note': 'Sofascore teamDuel (homeWins = Málaga, awayWins = Barça); covers the last 10 meetings per Sofascore convention',
    'managerDuel': h2hm['headToHead']['managerDuel'],
    'finishedMeetings': h2h_list,
    'last10_finished_barca_record': {r: sum(1 for m in h2h_list[:10] if m['barcaResult'] == r) for r in 'WDL'},
    'allListed_finished_barca_record': {r: sum(1 for m in h2h_list if m['barcaResult'] == r) for r in 'WDL'},
    'lastMeeting': h2h_list[0] if h2h_list else None,
    'futureMeetingsListed': [{'id': m['id'], 'date': m['startTime'][:10], 'home': m['homeTeam'], 'away': m['awayTeam']}
                             for m in h2hm['headToHeadMatches'] if m['statusType'] == 'notstarted'],
    'source': 'raw/headToHead-matches-matchContext.json',
}
if h2hm['headToHead']['managerDuel'] is None: gaps.append('managerDuel (Funes v Flick) is null in Sofascore: no previous meetings recorded')
if any(m['statusType'] == 'postponed' for m in h2hm['headToHeadMatches']):
    gaps.append('h2h list contains a postponed fixture (1794355, 2011-08-21) with no score; excluded from records')
team_streaks = {'label': 'all-competition team streaks (Sofascore teamStreaks; "home" = Málaga, "away" = Barça)',
                **pf['teamStreaks']}

# ---------- lineups / missing ----------
def lineup_side(side):
    s = lu[side]
    return {'formation': s['formation'], 'confirmed': lu['confirmed'],
            'players': [{'name': p['player']['name'], 'id': p['player']['id'], 'position': p['position'],
                         'shirt': p.get('shirtNumber'), 'substitute': p['substitute'], 'seasonAvgRating': p.get('avgRating'),
                         'seasonRatingBreakdown': p.get('seasonRatingBreakdown')} for p in s['players']]}
lineups = {'status': 'predicted (Sofascore lineups.confirmed = false)', 'home': lineup_side('home'), 'away': lineup_side('away'),
           'source': 'raw/lineups-headToHeadMatches.json'}
missing = {side: [{'name': m['player']['name'], 'id': m['player']['id'], 'position': m['player'].get('position'),
                   'type': m['type'], 'description': m['description'], 'expectedEndDate': m.get('expectedEndDate')}
                  for m in lu[side]['missingPlayers']] for side in ('home', 'away')}
squad_injuries = {}
for tid, key in [(MALAGA, 'malaga'), (BARCA, 'barcelona')]:
    out = []
    for p in team_ss[tid]['squad']:
        pl = p.get('player', p)
        if pl.get('injury'):
            inj = pl['injury']
            out.append({'name': pl['name'], 'id': pl['id'], 'position': pl.get('position'), 'reason': inj.get('reason'),
                        'status': inj.get('status'), 'expectedReturnDateData': inj.get('expectedReturnDateData')})
    squad_injuries[key] = out
lu_missing_ids = {m['id'] for side in missing.values() for m in side}
sq_ids = {m['id'] for side in squad_injuries.values() for m in side}
diff = []
for m in missing['away']:
    if m['id'] not in sq_ids: diff.append('%s listed in match missingPlayers (%s) but has no squad injury flag' % (m['name'], m['description']))
for side in squad_injuries.values():
    for m in side:
        if m['id'] not in lu_missing_ids: diff.append('%s has squad injury flag but is not in match missingPlayers' % m['name'])
availability = {'matchMissingPlayers': missing, 'squadInjuryFlags': squad_injuries, 'crossCheckNotes': diff,
                'source': 'raw/lineups-headToHeadMatches.json (missingPlayers); raw/team-*-seasonStatistics-squad.json (squad[].player.injury)'}

# ---------- Malaga last 3 LaLiga ----------
mal3 = []
for mid in (16462511, 16421128, 16421117):
    d = item('malaga-match-%d-details-statistics-incidents-shotmap-momentum.json' % mid)
    l = item('malaga-match-%d-lineups-averagePositions.json' % mid)
    mh = d['homeTeamId'] == MALAGA
    ms, os_ = ('home', 'away') if mh else ('away', 'home')
    allp = next(s for s in d['statistics'] if s['period'] == 'ALL')
    st = {}
    for g in allp['groups']:
        for it in g['statisticsItems']:
            st.setdefault(it['key'], {'name': it['name'], 'malaga': it[ms + 'Value'], 'opponent': it[os_ + 'Value'],
                                      'malagaDisplay': it[ms], 'opponentDisplay': it[os_]})
    shots = d['shotmap']
    def shotsum(is_mal):
        ss = [s for s in shots if s['isHome'] == (mh if is_mal else not mh)]
        sit = {}
        for s in ss: sit[s.get('situation')] = sit.get(s.get('situation'), 0) + 1
        return {'shots': len(ss), 'xg': round(sum(s.get('xg') or 0 for s in ss), 3),
                'goals': sum(1 for s in ss if s['shotType'] == 'goal'), 'bySituation': sit,
                'list': [{'player': s['player']['name'], 'minute': s['time'], 'addedTime': s.get('addedTime'),
                          'shotType': s['shotType'], 'situation': s.get('situation'), 'bodyPart': s.get('bodyPart'),
                          'xg': s.get('xg'), 'xgot': s.get('xgot'), 'x': s['playerCoordinates']['x'],
                          'y': s['playerCoordinates']['y']} for s in sorted(ss, key=lambda s: s['timeSeconds'])]}
    goals = [{'minute': i['time'], 'addedTime': i.get('addedTime'),
              'team': d['homeTeam'] if i['isHome'] else d['awayTeam'], 'player': (i.get('player') or {}).get('name'),
              'assist': (i.get('assist1') or {}).get('name'), 'class': i.get('incidentClass'),
              'score': '%s-%s' % (i['homeScore'], i['awayScore'])}
             for i in d['incidents'] if i['incidentType'] == 'goal']
    cards = [{'minute': i['time'], 'team': d['homeTeam'] if i['isHome'] else d['awayTeam'],
              'player': (i.get('player') or {}).get('name'), 'card': i.get('incidentClass')}
             for i in d['incidents'] if i['incidentType'] == 'card']
    side = l['lineups'][ms]
    xi = [{'name': p['player']['name'], 'id': p['player']['id'], 'position': p['position'],
           'rating': (p.get('statistics') or {}).get('rating'), 'minutes': (p.get('statistics') or {}).get('minutesPlayed'),
           'goals': (p.get('statistics') or {}).get('goals'), 'xg': (p.get('statistics') or {}).get('expectedGoals'),
           'xa': (p.get('statistics') or {}).get('expectedAssists'), 'keyPasses': (p.get('statistics') or {}).get('keyPass')}
          for p in side['players'] if not p['substitute']]
    avgpos = [{'player': a['player']['name'], 'id': a['player']['id'], 'averageX': a['averageX'], 'averageY': a['averageY'],
               'pointsCount': a.get('pointsCount')} for a in (l.get('averagePositions') or {}).get(ms, [])]
    mal3.append({
        'id': mid, 'date': d['date'], 'round': d['round'], 'home': d['homeTeam'], 'away': d['awayTeam'],
        'score': '%s-%s' % (d['homeScore'], d['awayScore']), 'halftime': '%s-%s' % (d['homeScoreHalftime'], d['awayScoreHalftime']),
        'malagaVenue': 'H' if mh else 'A', 'malagaFormation': d['homeFormation'] if mh else d['awayFormation'],
        'opponentFormation': d['awayFormation'] if mh else d['homeFormation'], 'referee': d['referee'],
        'keyStats': {k: st[k] for k in ['ballPossession', 'expectedGoals', 'bigChanceCreated', 'totalShotsOnGoal', 'shotsOnGoal',
                                        'totalShotsInsideBox', 'totalShotsOutsideBox', 'touchesInOppBox', 'accuratePasses',
                                        'accurateCross', 'accurateLongBalls', 'cornerKicks', 'goalkeeperSaves', 'errorsLeadToGoal',
                                        'finalThirdEntries'] if k in st},
        'allStats': st,
        'shotmap': {'malaga': shotsum(True), 'opponent': shotsum(False)},
        'goals': goals, 'cards': cards, 'malagaStartingXI': xi, 'malagaAveragePositions': avgpos,
        'momentumPoints': len((d.get('momentum') or {}).get('graphPoints', [])),
        'momentum_note': 'graphPoints value > 0 = home-team pressure',
        'momentum': (d.get('momentum') or {}).get('graphPoints'),
        'source': 'raw/malaga-match-%d-*.json' % mid,
    })

# ---------- players ----------
prof = {}
for f in ['players-profile-attributes-characteristics-seasonStatistics-offset0-9.json',
          'players-profile-attributes-characteristics-seasonStatistics-offset9-8.json']:
    for it in resp(f)['items']: prof[it['id']] = (it, f)
ratings = {}
for f in sorted(os.listdir(RAW)):
    if f.startswith('players-seasonRatings-'):
        for it in resp(f)['items']: ratings.setdefault(it['id'], (it['seasonRatings'], f))
lastm = {}
for f in sorted(os.listdir(RAW)):
    if f.startswith('players-lastMatches-'):
        for it in resp(f)['items']: lastm.setdefault(it['id'], (it['lastMatches'], f))
PKEEP = ['appearances', 'matchesStarted', 'minutesPlayed', 'rating', 'goals', 'assists', 'expectedGoals', 'expectedAssists',
         'totalShots', 'shotsOnTarget', 'bigChancesCreated', 'bigChancesMissed', 'keyPasses', 'successfulDribbles',
         'successfulDribblesPercentage', 'touchesInOppBox', 'accuratePassesPercentage', 'accurateFinalThirdPasses',
         'accurateCrosses', 'totalCross', 'tackles', 'interceptions', 'clearances', 'ballRecovery', 'totalDuelsWon',
         'totalDuelsWonPercentage', 'aerialDuelsWon', 'aerialDuelsWonPercentage', 'dribbledPast', 'possessionWonAttThird',
         'possessionLost', 'errorLeadToGoal', 'errorLeadToShot', 'yellowCards', 'redCards', 'saves', 'savesPercentage',
         'goalsPrevented', 'goalsConceded', 'cleanSheet', 'penaltyGoals', 'headedGoals', 'goalsFromOutsideTheBox',
         'defensiveContributions', 'wasFouled', 'fouls']
players = []
for pid, (p, f) in prof.items():
    ss = p.get('seasonStatistics') or {}
    stt = ss.get('statistics') or {}
    rl, rf = ratings.get(pid, ([], None))
    lml, lf = lastm.get(pid, ([], None))
    players.append({
        'id': pid, 'name': p['name'], 'team': p['team'], 'teamId': p['teamId'], 'position': p['position'],
        'positions': p.get('positions'), 'age': p.get('age'), 'preferredFoot': p.get('preferredFoot'),
        'marketValueEUR': p.get('marketValue'), 'characteristics': p.get('characteristics'),
        'attributes_current': next((a for a in (p.get('attributes') or {}).get('playerAttributeOverviews', []) if a.get('yearShift') == 0), None),
        'seasonStatistics_competition': ss.get('season'),
        'seasonStatistics': {k: stt.get(k) for k in PKEEP if k in stt},
        'seasonRatings': [{'eventId': r['eventId'], 'date': datetime.datetime.fromtimestamp(r['startTimestamp'], datetime.timezone.utc).strftime('%Y-%m-%d'),
                           'opponent': r['opponent']['name'], 'isHome': r['isHome'], 'rating': r['rating'],
                           'competition': r['event']['tournament']['uniqueTournament']['name']} for r in rl],
        'lastMatchesCount': len(lml or []),
        'source': {'profile': f, 'seasonRatings': rf, 'lastMatches': lf},
    })
players.sort(key=lambda x: (x['teamId'] != MALAGA, x['name']))
gaps.append('Team seasonTopPlayers (run vKHtaq9GWKynAzxmp): the field alone exceeds 262144 bytes per team; not saved. '
            'Málaga "most dangerous" players picked from predicted-XI season rating breakdowns (xG/shots/key passes) instead.')
gaps.append('Optional tournament pull (topPlayers/topTeams) not run: same >256KB class as last time; standings already come from the team pull.')

data = {
    'source': 'Sofascore via Apify actor zen-studio/sofascore-scraper; computed from raw/*.json by build_data.py',
    'generatedUTC': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'match': match, 'identityCheck': identity_check,
    'standings': standings, 'seasonStatistics': season_stats,
    'pregameForm': pregame_form, 'recentMatches': recent, 'headToHead': h2h, 'teamStreaks': team_streaks,
    'lineups': lineups, 'availability': availability,
    'malagaLast3LaLiga': mal3, 'players': players,
    'transcription_gaps': gaps,
}
json.dump(data, open(R + 'data.json', 'w'), ensure_ascii=False, indent=1)
print('ok', all(identity_check.values()), len(players), 'players')
