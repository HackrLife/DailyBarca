"""Build data.json for Real Zaragoza v FC Barcelona, Copa del Rey 26/27 R32 (event 17625402) from raw/*.json only."""
import json, os, datetime

R = os.path.dirname(os.path.abspath(__file__)) + '/'
RAW = R + 'raw/'
def resp(f): return json.load(open(RAW + f))
def item(f, i=0): return resp(f)['items'][i]

ZAR, BARCA = 2815, 2817
gaps = []

meta = item('meta.json')
mx = item('match-h2h-pregameForm-managers-teamStreaks-lineups.json')
lu = mx['lineups']
tsl = resp('teams-standings-lastMatches.json')['items']
team_ss = {ZAR: item('team-2815-seasonStatistics-squad.json'), BARCA: item('team-2817-seasonStatistics-squad.json')}

# ---------- identity ----------
ko = datetime.datetime.fromtimestamp(meta['startTimestamp'], datetime.timezone.utc)
ko_madrid = ko + datetime.timedelta(hours=1)  # CET (UTC+1) in December
match = {
    'eventId': meta['id'], 'slug': meta['slug'], 'customId': meta['customId'], 'url': meta['url'],
    'date': meta['date'], 'kickoffUTC': ko.strftime('%Y-%m-%dT%H:%M:%SZ'),
    'kickoffSpain': ko_madrid.strftime('%Y-%m-%d %H:%M CET'), 'startTimestamp': meta['startTimestamp'],
    'homeTeam': meta['homeTeam'], 'homeTeamId': meta['homeTeamId'],
    'awayTeam': meta['awayTeam'], 'awayTeamId': meta['awayTeamId'],
    'competition': meta['tournament'], 'uniqueTournamentId': meta['uniqueTournamentId'],
    'season': meta['season'], 'seasonId': meta['seasonId'], 'round': meta['round'], 'roundName': meta['roundName'],
    'cupRoundType': meta['cupRoundType'], 'status': meta['statusType'],
    'venue': meta['venue'], 'venueCity': meta['venueCity'], 'venueCapacity': meta['venueCapacity'],
    'zaragozaHomeGround_teamRecord': {'venue': team_ss[ZAR]['venue'], 'city': team_ss[ZAR]['venueCity'],
                                      'capacity': team_ss[ZAR]['venueCapacity'],
                                      'note': 'team profile home ground, NOT confirmed as the match venue (match venue null)'},
    'referee': meta['referee'],
    'managers': {'home': mx['managers']['homeManager'], 'away': mx['managers']['awayManager']},
    'lineupsConfirmed': lu['confirmed'],
}
identity_check = {
    'eventId_17625402': meta['id'] == 17625402,
    'startTimestamp_1797364800': meta['startTimestamp'] == 1797364800,
    'kickoff_2026-12-15T20:00Z': meta['startTime'] == '2026-12-15T20:00:00Z',
    'date_2026-12-15': meta['date'] == '2026-12-15',
    'home_RealZaragoza_2815': meta['homeTeam'] == 'Real Zaragoza' and meta['homeTeamId'] == 2815,
    'away_Barcelona_2817': meta['awayTeam'] == 'FC Barcelona' and meta['awayTeamId'] == 2817,
    'competition_CopaDelRey_329': meta['tournament'] == 'Copa del Rey' and meta['uniqueTournamentId'] == 329,
    'season_26/27': meta['seasonYear'] == '26/27',
    'round_RoundOf32': meta['roundName'] == 'Round of 32',
    'status_notstarted': meta['statusType'] == 'notstarted',
}
if meta['referee'] is None: gaps.append('referee is null (not yet appointed in Sofascore at scrape time)')
if meta['venue'] is None: gaps.append('match venue is null in Sofascore; Zaragoza team profile lists La Romareda (33608) as home ground, not confirmed for this tie')
gaps.append('Sofascore match slug is "fc-barcelona-real-zaragoza" (Barça first) although homeTeam = Real Zaragoza; the home/away fields are authoritative')
if mx['pregameForm'] is None: gaps.append('match pregameForm is null (cup tie, teams in different leagues); league form taken from team pregameForm in raw/team-*-seasonStatistics-squad.json')

# ---------- standings ----------
def row(r):
    return {k: r.get(k) for k in ['position', 'matches', 'wins', 'draws', 'losses', 'scoresFor', 'scoresAgainst',
                                  'points', 'scoreDiffFormatted', 'avgRating', 'expectedGoals', 'expectedGoalsAgainst']} | {
        'team': r['team']['name'], 'teamId': r['team']['id']}
standings = {}
for it in tsl:
    st = it['standings']
    for t in st['tables']:
        rows = [row(r) for r in t['rows']]
        mine = next((r for r in rows if r['teamId'] == it['id']), None)
        if t['type'] == 'total' and mine:
            key = 'zaragoza' if it['id'] == ZAR else 'barcelona'
            standings[key] = {'competition': st['uniqueTournament'], 'season': st['season'], 'table': t.get('name'),
                              'row': mine, 'fullTable': rows,
                              'source': 'raw/teams-standings-lastMatches.json items[id=%d].standings (total table)' % it['id']}

# ---------- season stats ----------
KEEP = ['matches', 'goalsScored', 'goalsConceded', 'expectedGoals', 'expectedGoalsOnTarget', 'expectedAssists', 'shots',
        'shotsOnTarget', 'shotsFromInsideTheBox', 'shotsFromOutsideTheBox', 'goalsFromInsideTheBox', 'goalsFromOutsideTheBox',
        'headedGoals', 'penaltyGoals', 'penaltiesTaken', 'freeKickGoals', 'bigChances', 'bigChancesCreated', 'bigChancesMissed',
        'averageBallPossession', 'accuratePassesPercentage', 'totalCrosses', 'accurateCrosses', 'totalLongBalls',
        'accurateLongBalls', 'successfulDribbles', 'dribbleAttempts', 'corners', 'fastBreaks', 'fastBreakGoals', 'hitWoodwork',
        'cleanSheets', 'tackles', 'interceptions', 'clearances', 'saves', 'goalsPrevented', 'errorsLeadingToGoal',
        'errorsLeadingToShot', 'aerialDuelsWonPercentage', 'duelsWonPercentage', 'fouls', 'yellowCards', 'redCards',
        'avgRating', 'shotsAgainst', 'shotsOnTargetAgainst', 'bigChancesAgainst', 'bigChancesCreatedAgainst',
        'keyPasses', 'touches']
season_stats = {}
for tid, key in [(ZAR, 'zaragoza'), (BARCA, 'barcelona')]:
    t = team_ss[tid]; s = t['seasonStatistics']
    season_stats[key] = {
        'competition': s['season'], 'source': 'raw/team-%d-seasonStatistics-squad.json' % tid,
        'statistics': {k: s['statistics'].get(k) for k in KEEP},
        'ranks': s['ranks'],
        'ranksNote': 'Zaragoza ranks are out of %s teams (both Primera Federación groups)' % s['ranks']['goalsScored']['of'] if tid == ZAR else 'LaLiga, out of 20',
        'goalDistributions': {g['type']: {'matches': g['matches'], 'scored': g['scoredGoals'], 'conceded': g['concededGoals'],
                                          'periods': [{'from': p['periodStart'], 'to': p['periodEnd'], 'scored': p['scoredGoals'],
                                                       'conceded': p['concededGoals']} for p in g['periods']]}
                              for g in s['goalDistributions']},
        'leaguePregameForm': t.get('pregameForm'), 'manager': t.get('manager'),
        'homeGround': {'venue': t.get('venue'), 'city': t.get('venueCity'), 'capacity': t.get('venueCapacity')},
    }
zs = season_stats['zaragoza']['statistics']
zrow = standings['zaragoza']['row']
gaps.append('Zaragoza xG inconsistent across Sofascore endpoints: team seasonStatistics expectedGoals %.2f vs standings row expectedGoals %s '
            'for the same %s matches. Prefer the standings figure only with this caveat, or avoid xG for Zaragoza.' % (zs['expectedGoals'], zrow['expectedGoals'], zrow['matches']))
if (zs['penaltyGoals'] or 0) > (zs['penaltiesTaken'] or 0):
    gaps.append('Zaragoza seasonStatistics penaltyGoals (%s) > penaltiesTaken (%s): Sofascore data inconsistency at Primera Federación level' % (zs['penaltyGoals'], zs['penaltiesTaken']))
gaps.append('Zaragoza seasonStatistics avgRating is null (lower-division coverage)')

# ---------- recent matches ----------
def lastn(items, tid, n=10, comp=None):
    out = []
    ms = [m for m in items if m['statusType'] == 'finished' and (comp is None or m['uniqueTournament'] == comp)]
    for m in ms[-n:][::-1]:
        home = m['homeTeamId'] == tid
        gf, ga = (m['homeScore'], m['awayScore']) if home else (m['awayScore'], m['homeScore'])
        res = 'W' if gf > ga else ('L' if gf < ga else 'D')
        out.append({'id': m['id'], 'date': m['startTime'][:10], 'competition': m['uniqueTournament'], 'round': m['round'],
                    'roundName': m.get('roundName'), 'home': m['homeTeam'], 'away': m['awayTeam'],
                    'score': '%s-%s' % (m['homeScore'], m['awayScore']), 'venue': 'H' if home else 'A', 'result': res})
    return out
lm = {it['id']: it['lastMatches'] for it in tsl}
recent = {
    'zaragoza_last10_all': lastn(lm[ZAR], ZAR), 'zaragoza_last6_league': lastn(lm[ZAR], ZAR, 6, 'Primera Federación'),
    'zaragoza_copa_run': lastn(lm[ZAR], ZAR, 10, 'Copa del Rey'),
    'barcelona_last10_all': lastn(lm[BARCA], BARCA), 'barcelona_last6_laliga': lastn(lm[BARCA], BARCA, 6, 'LaLiga'),
    'barcelona_copa_2026_27_previous_rounds': lastn(lm[BARCA], BARCA, 10, 'Copa del Rey'),
    'source': 'raw/teams-standings-lastMatches.json lastMatches (30 most recent per team)',
}
if not recent['barcelona_copa_2026_27_previous_rounds']:
    gaps.append('Barça have no Copa del Rey 26/27 match in lastMatches: the round of 32 is their first cup tie this season (no previous round)')

# ---------- h2h ----------
h2h_list = []
for m in mx['headToHeadMatches']:
    if m['statusType'] != 'finished': continue
    h2h_list.append({'id': m['id'], 'date': m['startTime'][:10], 'competition': m['uniqueTournament'], 'season': m.get('season'),
                     'roundName': m.get('roundName'), 'home': m['homeTeam'], 'away': m['awayTeam'],
                     'score': '%s-%s' % (m['homeScore'], m['awayScore'])})
def barca_res(m):
    hs, as_ = map(int, m['score'].split('-'))
    b, o = (hs, as_) if m['home'] == 'FC Barcelona' else (as_, hs)
    return 'W' if b > o else ('L' if b < o else 'D')
for m in h2h_list: m['barcaResult'] = barca_res(m)
cup = [m for m in h2h_list if m['competition'] == 'Copa del Rey']
h2h = {
    'teamDuel_sofascore': mx['headToHead']['teamDuel'],
    'teamDuel_note': 'Sofascore teamDuel (homeWins = Zaragoza, awayWins = Barça); covers the last 10 meetings per Sofascore convention',
    'managerDuel': mx['headToHead']['managerDuel'],
    'finishedMeetings': h2h_list,
    'last10_finished_barca_record': {r: sum(1 for m in h2h_list[:10] if m['barcaResult'] == r) for r in 'WDL'},
    'allListed_finished_barca_record': {r: sum(1 for m in h2h_list if m['barcaResult'] == r) for r in 'WDL'},
    'allListed_count': len(h2h_list),
    'copaDelReyMeetings': cup,
    'copaDelRey_barca_record': {r: sum(1 for m in cup if m['barcaResult'] == r) for r in 'WDL'},
    'lastMeeting': h2h_list[0] if h2h_list else None,
    'source': 'raw/match-h2h-pregameForm-managers-teamStreaks-lineups.json',
}
if mx['headToHead']['managerDuel'] is None: gaps.append('managerDuel (Ibai Gómez v Flick) is null: no previous meetings recorded')
nonfin = [m for m in mx['headToHeadMatches'] if m['statusType'] not in ('finished', 'notstarted')]
if nonfin: gaps.append('h2h list contains %d non-finished, non-upcoming fixtures (%s); excluded' % (len(nonfin), ', '.join('%s %s' % (m['id'], m['statusType']) for m in nonfin)))
team_streaks = {'label': 'all-competition team streaks (Sofascore teamStreaks; "home" = Zaragoza, "away" = Barça)',
                **mx['teamStreaks']}

# ---------- lineups / availability ----------
lineups = {'status': 'NOT AVAILABLE: Sofascore has no predicted lineups yet (lineups.home/away players empty, confirmed false)',
           'homePlayers': len(lu['home']['players']), 'awayPlayers': len(lu['away']['players']),
           'source': 'raw/match-h2h-pregameForm-managers-teamStreaks-lineups.json'}
if not lu['home']['players'] and not lu['away']['players']:
    gaps.append('No predicted or confirmed lineups in Sofascore at scrape time (both sides empty). Likely XIs must be inferred from recent lineups; re-scrape on matchday.')
missing = {side: [{'name': m['player']['name'], 'id': m['player']['id'], 'position': m['player'].get('position'),
                   'type': m['type'], 'description': m['description'], 'expectedEndDate': m.get('expectedEndDate')}
                  for m in lu[side]['missingPlayers']] for side in ('home', 'away')}
squad_injuries = {}
for tid, key in [(ZAR, 'zaragoza'), (BARCA, 'barcelona')]:
    out = []
    for p in team_ss[tid]['squad']:
        pl = p.get('player', p)
        if pl.get('injury'):
            inj = pl['injury']
            out.append({'name': pl['name'], 'id': pl['id'], 'position': pl.get('position'), 'reason': inj.get('reason'),
                        'status': inj.get('status'), 'expectedReturnDateData': inj.get('expectedReturnDateData')})
    squad_injuries[key] = out
mids = {m['id'] for s in missing.values() for m in s}
sids = {m['id'] for s in squad_injuries.values() for m in s}
diff = ['%s in match missingPlayers but no squad injury flag' % m['name'] for s in missing.values() for m in s if m['id'] not in sids]
diff += ['%s has squad injury flag but not in match missingPlayers' % m['name'] for s in squad_injuries.values() for m in s if m['id'] not in mids]
if not missing['home'] and not squad_injuries['zaragoza']:
    gaps.append('Zaragoza: no missingPlayers and no squad injury flags in Sofascore (coverage at Primera Federación level may be thin; absence of data is not proof of full availability)')
availability = {'matchMissingPlayers': missing, 'squadInjuryFlags': squad_injuries, 'crossCheckNotes': diff,
                'source': 'raw/match-h2h-pregameForm-managers-teamStreaks-lineups.json (missingPlayers); raw/team-*-seasonStatistics-squad.json (squad[].player.injury)'}

# ---------- Zaragoza last 3 competitive ----------
zlast = []
for mid in (16599841, 16599873):
    d = item('zaragoza-match-%d-details-statistics-incidents-shotmap-momentum.json' % mid)
    l = item('zaragoza-match-%d-lineups-averagePositions.json' % mid)
    zh = d['homeTeamId'] == ZAR
    ms, os_ = ('home', 'away') if zh else ('away', 'home')
    allp = next(s for s in d['statistics'] if s['period'] == 'ALL')
    st = {}
    for g in allp['groups']:
        for it in g['statisticsItems']:
            st.setdefault(it['key'], {'name': it['name'], 'zaragoza': it[ms + 'Value'], 'opponent': it[os_ + 'Value'],
                                      'zaragozaDisplay': it[ms], 'opponentDisplay': it[os_]})
    shots = d['shotmap'] or []
    def shotsum(is_z):
        ss = [s for s in shots if s['isHome'] == (zh if is_z else not zh)]
        sit = {}
        for s in ss: sit[s.get('situation')] = sit.get(s.get('situation'), 0) + 1
        return {'shots': len(ss), 'xg': round(sum(s.get('xg') or 0 for s in ss), 3),
                'goals': sum(1 for s in ss if s['shotType'] == 'goal'), 'bySituation': sit,
                'list': [{'player': s['player']['name'], 'minute': s['time'], 'addedTime': s.get('addedTime'),
                          'shotType': s['shotType'], 'situation': s.get('situation'), 'bodyPart': s.get('bodyPart'),
                          'xg': s.get('xg'), 'xgot': s.get('xgot'), 'x': s['playerCoordinates']['x'],
                          'y': s['playerCoordinates']['y']} for s in sorted(ss, key=lambda s: s['timeSeconds'])]}
    goals = [{'minute': i['time'], 'addedTime': i.get('addedTime'), 'team': d['homeTeam'] if i['isHome'] else d['awayTeam'],
              'player': (i.get('player') or {}).get('name'), 'assist': (i.get('assist1') or {}).get('name'),
              'class': i.get('incidentClass'), 'score': '%s-%s' % (i['homeScore'], i['awayScore'])}
             for i in d['incidents'] if i['incidentType'] == 'goal'][::-1]
    cards = [{'minute': i['time'], 'team': d['homeTeam'] if i.get('isHome') else d['awayTeam'],
              'player': (i.get('player') or {}).get('name') or i.get('playerName'), 'card': i.get('incidentClass')}
             for i in d['incidents'] if i['incidentType'] == 'card'][::-1]
    side = l['lineups'][ms]
    xi = [{'name': p['player']['name'], 'id': p['player']['id'], 'position': p['position'],
           'rating': (p.get('statistics') or {}).get('rating'), 'minutes': (p.get('statistics') or {}).get('minutesPlayed'),
           'goals': (p.get('statistics') or {}).get('goals'), 'xg': (p.get('statistics') or {}).get('expectedGoals'),
           'xa': (p.get('statistics') or {}).get('expectedAssists'), 'keyPasses': (p.get('statistics') or {}).get('keyPass')}
          for p in side['players'] if not p['substitute']]
    avgpos = [{'player': a['player']['name'], 'id': a['player']['id'], 'averageX': a['averageX'], 'averageY': a['averageY'],
               'pointsCount': a.get('pointsCount')} for a in (l.get('averagePositions') or {}).get(ms, [])]
    zlast.append({
        'id': mid, 'date': d['date'], 'competition': d['uniqueTournament'], 'round': d['round'], 'home': d['homeTeam'], 'away': d['awayTeam'],
        'score': '%s-%s' % (d['homeScore'], d['awayScore']), 'halftime': '%s-%s' % (d['homeScoreHalftime'], d['awayScoreHalftime']),
        'zaragozaVenue': 'H' if zh else 'A', 'zaragozaFormation': d['homeFormation'] if zh else d['awayFormation'],
        'opponentFormation': d['awayFormation'] if zh else d['homeFormation'], 'referee': d['referee'], 'venue': d['venue'],
        'keyStats': {k: st[k] for k in ['ballPossession', 'expectedGoals', 'bigChanceCreated', 'totalShotsOnGoal', 'shotsOnGoal',
                                        'totalShotsInsideBox', 'totalShotsOutsideBox', 'touchesInOppBox', 'accuratePasses',
                                        'accurateCross', 'accurateLongBalls', 'cornerKicks', 'goalkeeperSaves', 'errorsLeadToGoal',
                                        'finalThirdEntries'] if k in st},
        'allStats': st, 'shotmap': {'zaragoza': shotsum(True), 'opponent': shotsum(False)},
        'goals': goals, 'cards': cards, 'zaragozaStartingXI': xi, 'zaragozaAveragePositions': avgpos,
        'momentum_note': 'graphPoints value > 0 = home-team pressure',
        'momentum': (d.get('momentum') or {}).get('graphPoints'),
        'source': 'raw/zaragoza-match-%d-*.json' % mid,
    })
    if d['referee'] is None: gaps.append('match %d: referee and venue null in Sofascore details' % mid)
# Copa R2 v Burgos: thin coverage
c = item('zaragoza-match-17619885-core-details-statistics.json')
ct = json.load(open(RAW + 'zaragoza-match-17619885-lineups-incidents-TRANSCRIBED.json'))
cst = {it['key']: {'zaragoza': it['homeValue'], 'opponent': it['awayValue']}
       for g in c['statistics'][0]['groups'] for it in g['statisticsItems']}
zlast.append({
    'id': c['id'], 'date': c['date'], 'competition': c['uniqueTournament'], 'roundName': c['roundName'],
    'home': c['homeTeam'], 'away': c['awayTeam'], 'score': '%s-%s' % (c['homeScore'], c['awayScore']),
    'halftime': '%s-%s' % (c['homeScoreHalftime'], c['awayScoreHalftime']), 'zaragozaVenue': 'H',
    'zaragozaFormation': c['homeFormation'], 'opponentFormation': c['awayFormation'], 'referee': c['referee'],
    'venue': c['venue'], 'venueCapacity': c['venueCapacity'], 'keyStats': cst,
    'goals': ct['goals'], 'cards': ct['cards'], 'zaragozaStartingXI': ct['zaragozaStartingXI'], 'zaragozaSubs': ct['zaragozaSubs'],
    'shotmap': None, 'momentum': None, 'zaragozaAveragePositions': None,
    'source': 'raw/zaragoza-match-17619885-core-details-statistics.json (verbatim) + raw/zaragoza-match-17619885-lineups-incidents-TRANSCRIBED.json (hand transcription)',
})
gaps.append('Copa R2 Zaragoza 5-0 Burgos (17619885): Sofascore has only xG/distance/sprints/cards; no shotmap, momentum, averagePositions or player stats. '
            'Played at Ibercaja Estadio (capacity 2000). Lineups/incidents saved as a hand transcription (response too long to copy verbatim inline).')

# ---------- players ----------
prof = {}
for f in ['players-profile-attributes-characteristics-seasonStatistics-offset0-9.json',
          'players-profile-attributes-characteristics-seasonStatistics-offset9-8.json']:
    for it in resp(f)['items']: prof[it['id']] = (it, f)
ratings, lastm = {}, {}
for f in sorted(os.listdir(RAW)):
    if f.startswith('players-seasonRatings-'):
        for it in resp(f)['items']: ratings.setdefault(it['id'], (it['seasonRatings'], f))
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
                           'competition': r['event']['tournament']['uniqueTournament']['name']} for r in (rl or [])],
        'lastMatches': [{'id': m['id'], 'date': m['startTime'][:10], 'competition': m.get('uniqueTournament'),
                         'home': m['homeTeam'], 'away': m['awayTeam'], 'score': '%s-%s' % (m.get('homeScore'), m.get('awayScore'))}
                        for m in (lml or [])[-8:]][::-1],
        'source': {'profile': f, 'seasonRatings': rf, 'lastMatches': lf},
    })
players.sort(key=lambda x: (x['teamId'] != ZAR, x['name']))
extra = [{'id': it['id'], 'name': it['name'], 'team': it['team'], 'position': it['position'], 'age': it['age'],
          'competition': it['seasonStatistics.season'],
          **{k.split('.')[-1]: v for k, v in it.items() if k.startswith('seasonStatistics.statistics.')}}
         for it in resp('zaragoza-extra-players-seasonStatistics-subset.json')['items']]
zar_scorers = sorted([{'name': p['name'], 'goals': p['seasonStatistics'].get('goals'), 'assists': p['seasonStatistics'].get('assists'),
                       'xG': p['seasonStatistics'].get('expectedGoals'), 'apps': p['seasonStatistics'].get('appearances')}
                      for p in players if p['teamId'] == ZAR] +
                     [{'name': e['name'], 'goals': e.get('goals'), 'assists': e.get('assists'), 'xG': e.get('expectedGoals'), 'apps': e.get('appearances')}
                      for e in extra], key=lambda r: -(r['goals'] or 0))
gaps.append('Team seasonTopPlayers (run 7GmgCaGbHwEwEnxI6): field alone exceeds 262144 bytes per team; not saved. Zaragoza scorer list below covers only the '
            '12 Zaragoza players pulled (runs mGnCpK3XGLqi6bxiu + glhjy8fV7p5h2AXnm): their goals sum to %d of 31; the remaining scorers are unknown.' % sum(r['goals'] or 0 for r in zar_scorers))
gaps.append('Barça players chosen as cup-rotation candidates (no Sofascore predicted XI): Szczęsny, Cancelo, Eric García, Gerard Martín, Balde, Marc Bernal, Gavi, Dani Olmo, Rodri, Gordon, Gabriel Jesus. '
            'Their seasonStatistics are LaLiga-only; seasonRatings are LaLiga-only.')
gaps.append('Rubén Díez appears twice in the Zaragoza squad (ids 904135 M and 1620354 F); the one starting matches and pulled is 904135.')

data = {
    'source': 'Sofascore via Apify actor zen-studio/sofascore-scraper; computed from raw/*.json by build_data.py',
    'generatedUTC': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'match': match, 'identityCheck': identity_check,
    'standings': standings, 'seasonStatistics': season_stats,
    'recentMatches': recent, 'headToHead': h2h, 'teamStreaks': team_streaks,
    'lineups': lineups, 'availability': availability,
    'zaragozaLast3Competitive': zlast, 'players': players,
    'zaragozaExtraPlayersSeasonStats': extra, 'zaragozaScorersKnown': zar_scorers,
    'transcription_gaps': gaps,
}
json.dump(data, open(R + 'data.json', 'w'), ensure_ascii=False, indent=1)
print('ok', all(identity_check.values()), len(players), 'players')
