#!/usr/bin/env python3
"""Recompute every number used in draft.md (weekly compilation, 13 Dec 2026).

Run from anywhere:  python3 -I datapoints.py > datapoints.txt
Reads only the raw match files listed below. Prints each number with its JSON path.
"""
import json
import os
from datetime import datetime, timezone

ROOT = "/home/user/DailyBarca/barcafutbol-memory/matches/2026-27"
CITY = ROOT + "/2026-12-08_barcelona-vs-manchester-city_16938782/raw"
MAL = ROOT + "/2026-12-12_malaga-vs-barcelona_16462535/raw/review"


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)["items"][0]


def out(label, value, src):
    print(f"{label}: {value}    [src: {src}]")


def stat(stats, period, key):
    for p in stats:
        if p["period"] == period:
            for g in p["groups"]:
                for s in g["statisticsItems"]:
                    if s["key"] == key:
                        return s
    raise KeyError((period, key))


def player(lineups, side, name):
    for i, p in enumerate(lineups[side]["players"]):
        if p["player"]["name"] == name:
            return i, p
    raise KeyError(name)


# ---------------------------------------------------------------- files
city_stats_item = load(CITY + "/statistics.json")
city_stats = city_stats_item["statistics"]
city_lu = city_stats_item["lineups"]
city_inc = load(CITY + "/incidents.json")["incidents"]
city_meta = load(CITY + "/meta.json")

mal_item = load(MAL + "/statistics-incidents-lineups.json")
mal_stats, mal_inc, mal_lu = mal_item["statistics"], mal_item["incidents"], mal_item["lineups"]
mal_meta = load(MAL + "/meta.json")
team = load(MAL + "/team-2817-postmatch-noSquad.json")

C = "matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/"
M = "matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/"

print("=== RESULTS ===")
out("Barça v City score", f"{city_meta['homeScore']}-{city_meta['awayScore']}", C + "meta.json items[0].homeScore/awayScore")
out("Málaga v Barça score", f"{mal_meta['homeScore']}-{mal_meta['awayScore']}", M + "meta.json items[0].homeScore/awayScore")
out("Málaga v Barça half-time", f"{mal_meta['homeScoreHalftime']}-{mal_meta['awayScoreHalftime']}", M + "meta.json items[0].homeScoreHalftime/awayScoreHalftime")
d1 = datetime.fromtimestamp(city_meta["startTimestamp"], timezone.utc)
d2 = datetime.fromtimestamp(mal_meta["startTimestamp"], timezone.utc)
out("City kick-off UTC", d1.isoformat(), C + "meta.json startTimestamp")
out("Málaga kick-off UTC", d2.isoformat(), M + "meta.json startTimestamp")
out("Calendar days between the two (UTC dates)", (d2.date() - d1.date()).days, "derived")

print("\n=== GOALS (incidents) ===")
for label, inc, path in (("City", city_inc, C + "incidents.json"), ("Málaga", mal_inc, M + "statistics-incidents-lineups.json")):
    for e in sorted((e for e in inc if e["incidentType"] == "goal"), key=lambda e: (e["time"], e.get("addedTime") or 0)):
        out(f"{label} goal", f"{e['time']}'{('+' + str(e['addedTime'])) if e.get('addedTime') else ''} {e['player']['name']} ({e.get('incidentClass')}) assist={(e.get('assist1') or {}).get('name')} score={e['homeScore']}-{e['awayScore']}", path + " items[0].incidents[goal]")

jesus_goals = [e["time"] for e in mal_inc if e["incidentType"] == "goal" and e["player"]["name"] == "Gabriel Jesus"]
out("Gabriel Jesus goal minutes / gap", f"{sorted(jesus_goals)} gap={max(jesus_goals) - min(jesus_goals)} min", M + "items[0].incidents")

print("\n=== PICK 1 (O'Hanlon, ESPN): record v PSG, Real Madrid, Atlético, City this season ===")
big = {"Paris Saint-Germain", "Real Madrid", "Atlético Madrid", "Manchester City"}
w = l = d = gf = ga = 0
margins = []
for m in team["lastMatches"]:
    opp = m["awayTeam"] if m["homeTeam"] == "FC Barcelona" else m["homeTeam"]
    if opp not in big or m["seasonYear"] not in ("26/27",):
        continue
    home = m["homeTeam"] == "FC Barcelona"
    f_, a_ = (m["homeScore"], m["awayScore"]) if home else (m["awayScore"], m["homeScore"])
    gf += f_; ga += a_
    margins.append(f_ - a_)
    w += f_ > a_; l += f_ < a_; d += f_ == a_
    out("  match", f"{datetime.fromtimestamp(m['startTimestamp'], timezone.utc).date()} {m['homeTeam']} {m['homeScore']}-{m['awayScore']} {m['awayTeam']} ({m['uniqueTournament'] if isinstance(m['uniqueTournament'], str) else m['tournament']})", M + f"team-2817-postmatch-noSquad.json items[0].lastMatches[id={m['id']}]")
out("Matches", w + l + d, "derived")
out("W-D-L", f"{w}-{d}-{l}", "derived")
out("Goals for-against", f"{gf}-{ga}", "derived")
out("Winning margins", [x for x in margins if x > 0], "derived")
out("City match xG Barça v City", f"{stat(city_stats, 'ALL', 'expectedGoals')['home']} v {stat(city_stats, 'ALL', 'expectedGoals')['away']}", C + "statistics.json items[0].statistics[ALL].expectedGoals")
out("City match shots", f"{stat(city_stats, 'ALL', 'totalShotsOnGoal')['home']} v {stat(city_stats, 'ALL', 'totalShotsOnGoal')['away']}", C + "statistics.json [ALL].totalShotsOnGoal")
out("City hit woodwork", stat(city_stats, "ALL", "hitWoodwork")["away"], C + "statistics.json [ALL].hitWoodwork.away")
out("City xG on target", stat(city_stats, "ALL", "expectedGoalsOnTarget")["away"], C + "statistics.json [ALL].expectedGoalsOnTarget.away")

print("\n=== PICK 2 (Elgammal, GOAL): ground v air; Gerard Martín ===")
out("Ground duels (Barça / City)", f"{stat(city_stats, 'ALL', 'groundDuelsPercentage')['home']} / {stat(city_stats, 'ALL', 'groundDuelsPercentage')['away']}", C + "statistics.json [ALL].groundDuelsPercentage")
out("Aerial duels (Barça / City)", f"{stat(city_stats, 'ALL', 'aerialDuelsPercentage')['home']} / {stat(city_stats, 'ALL', 'aerialDuelsPercentage')['away']}", C + "statistics.json [ALL].aerialDuelsPercentage")
i, gm = player(city_lu, "home", "Gerard Martín")
s = gm["statistics"]
out("Martín v City keyPass / totalCross / duelWon / duelLost", f"{s.get('keyPass', 0) or 0} / {s.get('totalCross')} / {s.get('duelWon')} / {s.get('duelLost')}", C + f"statistics.json items[0].lineups.home.players[{i}].statistics")
i, gm2 = player(mal_lu, "away", "Gerard Martín")
s = gm2["statistics"]
out("Martín v Málaga keyPass / goalAssist / bigChanceCreated", f"{s['keyPass']} / {s['goalAssist']} / {s['bigChanceCreated']}", M + f"statistics-incidents-lineups.json items[0].lineups.away.players[{i}].statistics")
mk = sorted(((p["statistics"].get("keyPass") or 0, p["player"]["name"]) for side in ("home", "away") for p in mal_lu[side]["players"] if p.get("statistics")), reverse=True)[:3]
out("Most key passes v Málaga (top 3, both teams)", mk, M + "items[0].lineups.*.players[].statistics.keyPass")

print("\n=== PICK 3 (Polo, Mundo Deportivo): Fermín and Olmo ===")
i, f = player(city_lu, "home", "Fermín López")
s = f["statistics"]
out("Fermín v City goals / keyPass / minutes", f"{s['goals']} / {s['keyPass']} / {s['minutesPlayed']}", C + f"statistics.json items[0].lineups.home.players[{i}].statistics")
i, o = player(city_lu, "home", "Dani Olmo")
s = o["statistics"]
out("Olmo v City goalAssist / bigChanceCreated", f"{s['goalAssist']} / {s['bigChanceCreated']}", C + f"statistics.json items[0].lineups.home.players[{i}].statistics")
city_xi = [p["player"]["name"] for p in city_lu["home"]["players"] if not p["substitute"]]
mal_xi = [p["player"]["name"] for p in mal_lu["away"]["players"] if not p["substitute"]]
out("City XI", city_xi, C + "statistics.json lineups.home.players[substitute=False]")
out("Málaga XI", mal_xi, M + "statistics-incidents-lineups.json lineups.away.players[substitute=False]")
out("Same starters (count of overlap / size)", f"{len(set(city_xi) & set(mal_xi))} / {len(mal_xi)}", "derived")
i, f = player(mal_lu, "away", "Fermín López")
s = f["statistics"]
out("Fermín v Málaga goals / minutes / shots / xG", f"{s['goals']} / {s['minutesPlayed']} / {s['totalShots']} / {s['expectedGoals']} (rounded {round(s['expectedGoals'], 2)})", M + f"statistics-incidents-lineups.json items[0].lineups.away.players[{i}].statistics")
i, o = player(mal_lu, "away", "Dani Olmo")
s = o["statistics"]
out("Olmo v Málaga accuratePass / totalPass / touches", f"{s['accuratePass']} / {s['totalPass']} / {s['touches']}", M + f"statistics-incidents-lineups.json items[0].lineups.away.players[{i}].statistics")
tt = sorted(((p["statistics"].get("touches") or 0, p["player"]["name"]) for side in ("home", "away") for p in mal_lu[side]["players"] if p.get("statistics")), reverse=True)[:2]
out("Most touches in the match (top 2, both teams)", tt, M + "lineups.*.players[].statistics.touches")
rows = team["standings"]["tables"][0]["rows"]
mrow = [r for r in rows if r["team"]["name"] == "Málaga CF"][0]
out("Málaga table row: pos / played / W-D-L / pts", f"{mrow['position']} / {mrow['matches']} / {mrow['wins']}-{mrow['draws']}-{mrow['losses']} / {mrow['points']}", M + "team-2817-postmatch-noSquad.json standings.tables[0].rows[Málaga CF]")

print("\n=== PICK 4 (Shah, Barca Blaugranes): the defence; rotation ===")
brow = [r for r in rows if r["team"]["name"] == "FC Barcelona"][0]
out("Barça table row: pos / played / W-D-L / GF / GA / pts", f"{brow['position']} / {brow['matches']} / {brow['wins']}-{brow['draws']}-{brow['losses']} / {brow['scoresFor']} / {brow['scoresAgainst']} / {brow['points']}", M + "team-2817-postmatch-noSquad.json standings.tables[0].rows[FC Barcelona]")
fewer = [(r["team"]["name"], r["scoresAgainst"], r["matches"]) for r in rows if r["scoresAgainst"] < brow["scoresAgainst"]]
out("Teams that have conceded fewer (name, GA, played)", fewer, M + "standings.tables[0].rows[].scoresAgainst")
out("Málaga xG", stat(mal_stats, "ALL", "expectedGoals")["home"], M + "statistics-incidents-lineups.json items[0].statistics[ALL].expectedGoals.home")
out("Málaga big chances / missed", f"{stat(mal_stats, 'ALL', 'bigChanceCreated')['home']} / {stat(mal_stats, 'ALL', 'bigChanceMissed')['home']}", M + "statistics[ALL].bigChanceCreated/bigChanceMissed.home")
out("Málaga hit woodwork", stat(mal_stats, "ALL", "hitWoodwork")["home"], M + "statistics[ALL].hitWoodwork.home")
i, jg = player(mal_lu, "away", "Joan García")
out("Joan García saves v Málaga", jg["statistics"]["saves"], M + f"statistics-incidents-lineups.json items[0].lineups.away.players[{i}].statistics.saves")
i, r_ = player(mal_lu, "away", "Rodri")
out("Rodri minutes v Málaga", r_["statistics"]["minutesPlayed"], M + f"lineups.away.players[{i}].statistics.minutesPlayed")
subs58 = [(e["playerOut"]["name"], e["time"]) for e in mal_inc if e["incidentType"] == "substitution" and e["isHome"] is False]
out("Barça substitutions (out, minute)", subs58, M + "items[0].incidents[substitution, isHome=False]")

print("\n=== PICK 5 (Esteemed Kompany): half by half v City ===")
for per in ("1ST", "2ND"):
    out(f"{per} shots", f"{stat(city_stats, per, 'totalShotsOnGoal')['home']} v {stat(city_stats, per, 'totalShotsOnGoal')['away']}", C + f"statistics.json [{per}].totalShotsOnGoal")
    out(f"{per} xG", f"{stat(city_stats, per, 'expectedGoals')['home']} v {stat(city_stats, per, 'expectedGoals')['away']}", C + f"statistics.json [{per}].expectedGoals")
    out(f"{per} possession", f"{stat(city_stats, per, 'ballPossession')['home']} v {stat(city_stats, per, 'ballPossession')['away']}", C + f"statistics.json [{per}].ballPossession")
    out(f"{per} duels won %", f"{stat(city_stats, per, 'duelWonPercent')['home']} v {stat(city_stats, per, 'duelWonPercent')['away']}", C + f"statistics.json [{per}].duelWonPercent")
out("Passes overall", f"{stat(city_stats, 'ALL', 'passes')['home']} v {stat(city_stats, 'ALL', 'passes')['away']}", C + "statistics.json [ALL].passes")
eq = [e for e in city_inc if e["incidentType"] == "goal" and e["isHome"] is False][0]
out("City goal", f"{eq['time']}' {eq['player']['name']}", C + "incidents.json items[0].incidents[goal, isHome=False]")
city_subs = sorted({e["time"] for e in city_inc if e["incidentType"] == "substitution" and e["isHome"] is False})
out("City substitution minutes", city_subs, C + "incidents.json items[0].incidents[substitution, isHome=False]")

print("\n=== NEXT MATCH ===")
nm = team["nextMatches"][0]
k = datetime.fromtimestamp(nm["startTimestamp"], timezone.utc)
from datetime import timedelta
out("Next match", f"{nm['homeTeam']} v {nm['awayTeam']} ({nm['uniqueTournament'] if isinstance(nm['uniqueTournament'], str) else nm['tournament']}) {k.isoformat()} = Sydney (UTC+11) {(k + timedelta(hours=11)).strftime('%a %d %b %H:%M')}", M + "team-2817-postmatch-noSquad.json items[0].nextMatches[0]")

print("\n=== EXTRA CHECKS ===")
for mp in city_lu["home"].get("missingPlayers", []):
    out("City match Barça missing/doubtful", f"{mp['player']['name']} ({mp.get('type')})", C + "statistics.json items[0].lineups.home.missingPlayers")
sm = load(MAL + "/shotmap-momentum-averagePositions-bestPlayers.json")["shotmap"]
for s_ in sm:
    if s_.get("shotType") == "goal":
        out("Málaga shotmap goal", f"{s_['time']}' {s_['player']['name']} bodyPart={s_.get('bodyPart')} situation={s_.get('situation')}", M + "shotmap-momentum-averagePositions-bestPlayers.json items[0].shotmap[shotType=goal]")
print("NOTE: Gabriel Jesus's first goal is 76' in incidents but 77' in shotmap; the draft gives no minute or gap for it.")
dates = {m["id"]: datetime.fromtimestamp(m["startTimestamp"], timezone.utc).date() for m in team["lastMatches"]}
out("Days from PSG (16938793) to Real Madrid (16421080)", (dates[16421080] - dates[16938793]).days, M + "team-2817-postmatch-noSquad.json lastMatches startTimestamp")
