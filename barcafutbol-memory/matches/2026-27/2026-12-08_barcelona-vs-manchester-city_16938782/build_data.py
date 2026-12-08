import json, os, datetime
R = '/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/'
RAW = R + 'raw/'
def item(f): return json.load(open(RAW + f))['items'][0]

meta = item('meta.json'); mx = item('meta-extra.json')
stats = item('statistics.json')['statistics']
lu = item('lineups.json')['lineups']
inc = item('incidents.json')['incidents']
shots = item('shotmap.json')['shotmap']
mom = item('momentum.json')['momentum']
avg = item('averagePositions.json')['averagePositions']
best = item('bestPlayers.json')['bestPlayers']
mgr = item('managers.json')['managers']
th = item('teamHeatmaps.json')
heat_raw = item('heatmaps.json')
last = item('team-2817-postmatch-lastMatches+nextMatches+squad.json')
ss = item('team-2817-postmatch-standings+seasonStatistics+squad.json')
tmeta = item('team-2817-postmatch-meta+squad.json')

gaps = []
HOME, AWAY = meta['homeTeam'], meta['awayTeam']
side_name = {'home': HOME, 'away': AWAY}

ko = datetime.datetime.fromtimestamp(meta['startTimestamp'], datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
match = {
    'eventId': meta['id'], 'date': meta['date'], 'kickoffUTC': ko, 'startTimeField': mx['startTime'],
    'startTimestamp': meta['startTimestamp'], 'homeTeam': HOME, 'homeTeamId': mx['homeTeamId'],
    'awayTeam': AWAY, 'awayTeamId': mx['awayTeamId'], 'score': {'home': meta['homeScore'], 'away': meta['awayScore']},
    'halftime': {'home': meta['homeScoreHalftime'], 'away': meta['awayScoreHalftime']},
    'status': meta['statusType'], 'statusDescription': mx['statusDescription'], 'winner': mx['winner'],
    'competition': meta['tournament'], 'season': meta['season'], 'seasonId': meta['seasonId'], 'round': meta['round'],
    'roundName': meta['roundName'], 'formations': {'home': meta['homeFormation'], 'away': meta['awayFormation']},
    'managers': {'home': mgr['homeManager'], 'away': mgr['awayManager']}, 'referee': meta['referee'],
    'refereeCountry': mx['refereeCountry'], 'venue': meta['venue'], 'venueCity': mx['venueCity'],
    'attendance': meta['attendance'], 'customId': mx['customId'], 'slug': meta['slug'], 'sofascoreUrl': meta['url'],
    'playerOfTheMatch': {'name': meta['playerOfTheMatch'], 'id': meta['playerOfTheMatchId'], 'rating': meta['playerOfTheMatchRating']},
    'hasXg': mx['hasXg'], 'lineupsConfirmed': mx['lineupsConfirmed'],
}
if meta['attendance'] is None: gaps.append('attendance is null in the Sofascore item')
if meta['roundName'] is None: gaps.append('roundName is null (league round; round number = %s)' % meta['round'])

# team stats by period
team_stats = {}
for p in stats:
    d = {}
    for g in p['groups']:
        for s in g['statisticsItems']:
            e = {'name': s['name'], 'group': g['groupName'], 'home': s['home'], 'away': s['away'],
                 'homeValue': s.get('homeValue'), 'awayValue': s.get('awayValue')}
            if 'homeTotal' in s: e['homeTotal'] = s['homeTotal']; e['awayTotal'] = s['awayTotal']
            d.setdefault(s['key'], e)  # duplicate keys across groups carry identical values
    team_stats[p['period']] = d

# players
players = []
for side in ('home', 'away'):
    for x in lu[side]['players']:
        pl = x['player']; st = x.get('statistics', {})
        players.append({
            'name': pl['name'], 'id': pl['id'], 'team': side_name[side], 'side': side,
            'position': x.get('position'), 'positionName': x.get('positionName'), 'shirt': x.get('shirtNumber'),
            'starter': not x.get('substitute'), 'captain': x.get('captain', False),
            'minutes': st.get('minutesPlayed'), 'rating': st.get('rating'),
            'played': bool(st.get('minutesPlayed')),
            'stats': {k: v for k, v in st.items() if k not in ('statisticsType',)},
        })
missing = {side: [{'name': m['player']['name'], 'id': m['player']['id'], 'type': m.get('type'), 'description': m.get('description'),
                   'expectedEndDate': m.get('expectedEndDate')} for m in lu[side].get('missingPlayers', [])] for side in ('home', 'away')}

# incidents in chronological order (raw is reverse)
def tkey(i): return (i.get('time', 0), i.get('addedTime', 0) if i.get('addedTime') != 999 else 99)
events = []
for i in sorted(inc, key=tkey):
    t = i['incidentType']; side = 'home' if i.get('isHome') else 'away'
    e = {'type': t, 'minute': i.get('time'), 'addedTime': i.get('addedTime') if i.get('addedTime') not in (None, 999) else None}
    if t == 'goal':
        fpna = i.get('footballPassingNetworkAction')
        e.update({'team': side_name[side], 'scorer': i['player']['name'], 'scorerId': i['player']['id'],
                  'assist': i.get('assist1', {}).get('name'), 'goalClass': i.get('incidentClass'),
                  'scoreAfter': '%d-%d' % (i['homeScore'], i['awayScore']),
                  'buildUp': [{'player': a['player']['name'], 'eventType': a['eventType'], 'time': a.get('time'),
                               'from': a.get('playerCoordinates'), 'to': a.get('passEndCoordinates'),
                               'bodyPart': a.get('bodyPart'), 'isAssist': a.get('isAssist', False),
                               'xg': a.get('xg'), 'xgot': a.get('xgot'), 'situation': a.get('situation')} for a in (fpna or [])]})
    elif t == 'card':
        e.update({'team': side_name[side], 'player': i.get('playerName'), 'card': i.get('incidentClass'), 'reason': i.get('reason'), 'rescinded': i.get('rescinded')})
    elif t == 'substitution':
        e.update({'team': side_name[side], 'in': i['playerIn']['name'], 'out': i['playerOut']['name'], 'injury': i.get('injury')})
    elif t == 'varDecision':
        e.update({'team': side_name[side], 'player': i.get('player', {}).get('name'), 'decision': i.get('incidentClass'), 'confirmed': i.get('confirmed')})
    elif t == 'period':
        e.update({'text': i.get('text'), 'score': '%d-%d' % (i['homeScore'], i['awayScore'])})
    elif t == 'injuryTime':
        e.update({'length': i.get('length')})
    events.append(e)

shotmap = []
for s in sorted(shots, key=lambda s: s['timeSeconds']):
    shotmap.append({'player': s['player']['name'], 'playerId': s['player']['id'], 'team': HOME if s['isHome'] else AWAY,
                    'minute': s['time'], 'addedTime': s.get('addedTime'), 'timeSeconds': s['timeSeconds'],
                    'xg': s.get('xg'), 'xgot': s.get('xgot'), 'outcome': s['shotType'], 'goalType': s.get('goalType'),
                    'situation': s.get('situation'), 'bodyPart': s.get('bodyPart'), 'goalMouthLocation': s.get('goalMouthLocation'),
                    'playerCoordinates': s.get('playerCoordinates'), 'goalMouthCoordinates': s.get('goalMouthCoordinates'),
                    'blockCoordinates': s.get('blockCoordinates')})

avgpos = {side: [{'player': a['player']['name'], 'id': a['player']['id'], 'averageX': a['averageX'], 'averageY': a['averageY'],
                  'pointsCount': a['pointsCount']} for a in avg[side]] for side in ('home', 'away')}

def bp(lst): return [{'player': b['player']['name'], 'id': b['player']['id'], 'team': b['team']['name'], 'rating': b['value']} for b in lst]
bestp = {'home': bp(best['bestHomeTeamPlayers']), 'away': bp(best['bestAwayTeamPlayers']), 'leaderboard': bp(best['leaderboard']),
         'playerOfTheMatch': bp([best['playerOfTheMatch']])[0]}

team_heat = {k: {kk: len(v) for kk, v in th[k].items()} for k in ('homeTeamHeatmap', 'awayTeamHeatmap')}

gaps.append('playerDetails (per-player heatmaps and action maps) could not be read: the field alone exceeds the 262144-byte get-dataset-items page limit in dataset Nwk3vvRhQk81RzQJY and again in the playerDetails-only re-run (run 7g1uoKroMnhHpTdxC, dataset 5u7gvjsaZzOE4hmSk); the shell cannot reach api.apify.com')
gaps.append('field "heatmaps" does not exist in the item (read returned {}); team heatmaps are in homeTeamHeatmap/awayTeamHeatmap and were saved to raw/teamHeatmaps.json')
gaps.append('per-player heatmap point counts unavailable (depend on playerDetails); averagePositions.pointsCount is present instead')

# team context
nm = last['nextMatches']; lm = last['lastMatches']
lm_this = [m for m in lm if m['id'] == meta['id']]
table = ss['standings']['tables'][0]
rows = [{'position': r['position'], 'team': r['team']['name'], 'matches': r['matches'], 'wins': r['wins'], 'draws': r['draws'],
         'losses': r['losses'], 'goalsFor': r['scoresFor'], 'goalsAgainst': r['scoresAgainst'], 'points': r['points']} for r in table['rows']]
context = {
    'teamLastMatchesEntry': lm_this[0] if lm_this else None,
    'nextMatches': [{'id': m['id'], 'kickoffUTC': m['startTime'], 'competition': m['uniqueTournament'], 'round': m['round'], 'roundName': m['roundName'],
                     'home': m['homeTeam'], 'away': m['awayTeam'], 'url': m['url']} for m in nm[:5]],
    'standings': {'season': ss['standings']['season'], 'type': table['type'],
                  'updatedAtUTC': datetime.datetime.fromtimestamp(table['updatedAtTimestamp'], datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                  'rows': rows},
    'pregameForm': tmeta['pregameForm'],
    'seasonStatisticsLaLiga': ss['seasonStatistics']['statistics'],
    'seasonStatisticsRanks': ss['seasonStatistics']['ranks'],
}

data = {
    'source': 'Sofascore via Apify actor zen-studio/sofascore-scraper; computed from raw/*.json by build_data.py',
    'generatedUTC': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'match': match, 'teamStatistics': team_stats, 'players': players, 'missingPlayers': missing,
    'incidents': events, 'shotmap': shotmap, 'momentum': {'graphPoints': mom['graphPoints'], 'note': 'positive = home (Barcelona) pressure, negative = away'},
    'averagePositions': avgpos, 'bestPlayers': bestp, 'teamHeatmapPointCounts': team_heat,
    'playerDetails': {'available': False, 'perPlayer': [], 'note': 'not readable, see transcription_gaps'},
    'teamContext': context, 'transcription_gaps': gaps,
}
# note: the team dataset's standings and seasonStatistics are LaLiga (Barcelona's primary tournament), not the UCL league phase
gaps.append('team dataset standings and seasonStatistics are LaLiga 26/27 (team primary tournament), not the Champions League league-phase table')
json.dump(data, open(R + 'data.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(players), len(events), len(shotmap))
