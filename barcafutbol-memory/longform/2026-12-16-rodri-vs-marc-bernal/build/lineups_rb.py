import json, glob, os, sys
B = sys.argv[1]; R = os.path.join(B, 'raw')
data = json.load(open(os.path.join(B, 'data.json')))
IDS = {'Rodri': 827606, 'Marc Bernal': 1526618}
rows = []
for f in sorted(glob.glob(os.path.join(R, 'lineups', '*.json'))):
    m = json.load(open(f))['items'][0]
    side = 'home' if m['homeTeam'] == 'FC Barcelona' else 'away'
    L = m['lineups'][side]; pl = {p['player']['id']: p for p in L['players']}
    row = {'date': m['startTime'][:10], 'eventId': m['id'], 'competition': m['uniqueTournament'], 'home': m['homeTeam'], 'away': m['awayTeam'], 'score': f"{m['homeScore']}-{m['awayScore']}", 'barca_formation': L.get('formation'), 'file': 'raw/lineups/' + os.path.basename(f),
           'barca_starting_midfielders_position_M': [p['player']['name'] for p in L['players'] if not p.get('substitute') and p.get('position') == 'M']}
    for n, pid in IDS.items():
        p = pl.get(pid)
        if not p: row[n] = {'status': 'not in matchday squad'}; continue
        st = p.get('statistics', {}); mins = st.get('minutesPlayed')
        if not mins: row[n] = {'status': 'unused substitute'}; continue
        row[n] = {'status': 'started' if not p.get('substitute') else 'sub on', 'minutes': mins, 'rating': st.get('rating'),
                  'touches': st.get('touches'), 'accuratePass': st.get('accuratePass'), 'totalPass': st.get('totalPass'),
                  'tackles': st.get('totalTackle'), 'interceptions': st.get('interceptionWon'), 'ballRecovery': st.get('ballRecovery')}
    r, b = row['Rodri'], row['Marc Bernal']
    if r.get('minutes') and b.get('minutes'):
        tot = r['minutes'] + b['minutes']
        row['pair_note'] = ('minutes sum to %d: consistent with a like-for-like swap (no overlap), confirm with incidents' % tot) if tot <= 91 else ('minutes sum to %d: both on the pitch together for roughly %d min (estimate = sum - 90, ignores stoppage time)' % (tot, tot - 90))
    rows.append(row)
rows.sort(key=lambda x: x['date'])
summ = {}
for n in IDS:
    s = [x[n] for x in rows]
    summ[n] = {'starts': sum(1 for x in s if x['status'] == 'started'), 'sub_apps': sum(1 for x in s if x['status'] == 'sub on'),
               'unused_sub': sum(1 for x in s if x['status'] == 'unused substitute'), 'not_in_squad': sum(1 for x in s if x['status'] == 'not in matchday squad'),
               'minutes_sum': sum(x.get('minutes', 0) for x in s),
               'not_in_squad_matches': [f"{x['date']} {x['home']} v {x['away']}" for x in rows if x[n]['status'] == 'not in matchday squad']}
both_start = [x['date'] for x in rows if x['Rodri']['status'] == 'started' and x['Marc Bernal']['status'] == 'started']
both_play = [x for x in rows if x['Rodri'].get('minutes') and x['Marc Bernal'].get('minutes')]
data['lineups_2627_LaLiga_UCL'] = {'source': 'run yxSAqqpurhgumhqHs, dataset SsktBNcCDpbNhNHwj (23 Barça LaLiga + UCL 26/27 matches, matchSections lineups); one file per match in raw/lineups/',
   'note': 'Minutes and ratings here are per-match lineup statistics; season totals in seasons{} come from seasonStatistics and may differ slightly. Overlap minutes are estimates from minutes only (no incidents pulled).',
   'summary': summ, 'matches_both_started': both_start, 'matches_both_played': len(both_play),
   'like_for_like_swaps_by_minutes': [f"{x['date']} {x['home']} v {x['away']}" for x in both_play if x['Rodri']['minutes'] + x['Marc Bernal']['minutes'] <= 91],
   'overlap_matches_by_minutes': [f"{x['date']} {x['home']} v {x['away']} (~{x['Rodri']['minutes'] + x['Marc Bernal']['minutes'] - 90} min)" for x in both_play if x['Rodri']['minutes'] + x['Marc Bernal']['minutes'] > 91],
   'matches': rows}
json.dump(data, open(os.path.join(B, 'data.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in data['lineups_2627_LaLiga_UCL'].items() if k != 'matches'}, indent=1, ensure_ascii=False))
# sanity: lineup minutes vs seasonStatistics
for n in IDS:
    lg = sum(x[n].get('minutes', 0) for x in rows if x['competition'] == 'LaLiga'); uc = sum(x[n].get('minutes', 0) for x in rows if x['competition'] != 'LaLiga')
    print(n, 'lineup LaLiga', lg, 'season', data['players'][n]['seasons']['LaLiga 26/27']['minutes'], '| lineup UCL', uc, 'season', data['players'][n]['seasons']['UCL 26/27']['minutes'])
