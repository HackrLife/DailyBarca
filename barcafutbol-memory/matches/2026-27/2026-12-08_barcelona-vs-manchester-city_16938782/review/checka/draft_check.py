"""Checker A (review): recompute from raw/ every number in draft.md prose and in chart titles/subtitles/labels.
Reads raw/*.json only. Each claim = (text as it appears in the draft, recomputed value as text)."""
import json, os, re, math, sys
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "..", "raw")
it = lambda f: json.load(open(os.path.join(B, f)))["items"][0]
meta, sh, st = it("meta.json"), it("shotmap.json")["shotmap"], it("statistics.json")["statistics"]
lu, inc = it("lineups.json")["lineups"], it("incidents.json")["incidents"]
mom = it("momentum.json")["momentum"]["graphPoints"]; av = it("averagePositions.json")["averagePositions"]
th = it("teamHeatmaps.json"); best = it("bestPlayers.json")["bestPlayers"]["leaderboard"]
nxt = it("team-2817-postmatch-lastMatches+nextMatches+squad.json")["nextMatches"]
def S(k, p="ALL", f="homeValue"):
    for x in st:
        if x["period"] == p:
            for g in x["groups"]:
                for s in g["statisticsItems"]:
                    if s["key"] == k: return s[f]
P = {}; SIDE = {}
for side in ("home", "away"):
    for x in lu[side]["players"]:
        P[x["player"]["name"]] = x.get("statistics", {}); SIDE[x["player"]["name"]] = side
L = lambda n, k: P[n].get(k, 0) or 0
AP = {(side, p["player"]["name"]): p for side in ("home", "away") for p in av[side]}
f2 = lambda v: f"{v:.2f}"; f1 = lambda v: f"{v:.1f}"; f0 = lambda v: f"{v:.0f}"
goals = {i["time"]: i for i in inc if i["incidentType"] == "goal"}
gs = {s["time"]: s for s in sh if s["shotType"] == "goal"}
played = [n for n in P if L(n, "minutesPlayed") > 0]
home_out = [n for n in played if SIDE[n] == "home" and n != "Joan García"]
C = []
def c(label, got, want): C.append((label, str(got), str(want), str(got) == str(want)))
# identity
c("id", meta["id"], 16938782); c("score", f"{meta['homeScore']}-{meta['awayScore']}", "2-1"); c("ht", f"{meta['homeScoreHalftime']}-{meta['awayScoreHalftime']}", "1-0")
c("venue", meta["venue"], "Spotify Camp Nou"); c("comp", meta["season"], "UEFA Champions League 26/27"); c("date", meta["date"], "2026-12-08")
c("formations", (meta["homeFormation"], meta["awayFormation"]), ("4-3-3", "4-2-3-1"))
# goals
c("goal minutes/scorers", [(m, goals[m]["player"]["name"], goals[m].get("assist1", {}).get("name")) for m in sorted(goals)],
  [(34, "Fermín López", None), (73, "Erling Haaland", None), (78, "Raphinha", "Dani Olmo")])
c("gap s", gs[78]["timeSeconds"] - gs[73]["timeSeconds"], 298)
c("39 min at 1-0", 73 - 34, 39)
acts = goals[78]["footballPassingNetworkAction"]
c("6 actions", len(acts), 6); c("5 passes", sum(1 for a in acts if a["eventType"] == "pass"), 5)
rp = next(a for a in acts if a["player"]["name"] == "Raphinha" and a["eventType"] == "pass")["playerCoordinates"]; rs = acts[-1]["playerCoordinates"]
c("28 m", f0(math.hypot((rs["x"] - rp["x"]) * 1.05, (rs["y"] - rp["y"]) * 0.68)), "28")
c("winner xg/xgot", (f2(gs[78]["xg"]), f2(gs[78]["xgot"]), gs[78]["bodyPart"], gs[78]["goalMouthLocation"]), ("0.27", "0.26", "left-foot", "low-left"))
c("fermin", (f2(gs[34]["xg"]), f2(gs[34]["xgot"]), gs[34]["bodyPart"], gs[34]["situation"], gs[34]["goalMouthLocation"], len(goals[34]["footballPassingNetworkAction"])), ("0.28", "0.96", "head", "regular", "high-right", 1))
fa = goals[34]["footballPassingNetworkAction"][0]["playerCoordinates"]; c("fermin ~7 m", f0(math.hypot((100 - fa["x"]) * 1.05, (fa["y"] - 50) * .68)), "7")
ha = goals[73]["footballPassingNetworkAction"][0]["playerCoordinates"]; c("haaland ~5 m", f0(math.hypot(ha["x"] * 1.05, (ha["y"] - 50) * .68)), "5")
c("haaland", (f2(gs[73]["xg"]), f2(gs[73]["xgot"]), gs[73]["bodyPart"], gs[73]["situation"], gs[73]["goalMouthLocation"]), ("0.25", "0.86", "head", "set-piece", "low-left"))
c("Barça shots to 34'", sum(1 for s in sh if s["isHome"] and s["time"] <= 34), 8)
# momentum
fh = [p for p in mom if p["minute"] <= 45.5]; c("1H readings", (len(fh), sum(1 for p in fh if p["value"] > 0)), (46, 33))
c("73-78 all City", all(p["value"] < 0 for p in mom if 73 <= p["minute"] <= 78), True); c("79 positive", next(p["value"] for p in mom if p["minute"] == 79) > 0, True)
runs, cur = [], []
for p in [p for p in mom if p["minute"] > 45.5]:
    if p["value"] < 0: cur.append(p["minute"])
    elif cur: runs.append(cur); cur = []
if cur: runs.append(cur)
c("longest 2H run", max(len(r) for r in runs), 6); c("longest unique", sum(1 for r in runs if len(r) == 6), 1)
c("MOM 70 positive", next(p["value"] for p in mom if p["minute"] == 70) > 0, True)
# subs/cards
subs = sorted((i["time"], i["playerIn"]["name"], i["playerOut"]["name"]) for i in inc if i["incidentType"] == "substitution")
c("subs", subs, sorted([(50, "Nico O'Reilly", "Elliot Anderson"), (66, "Antoine Semenyo", "Jérémy Doku"), (66, "Rico Lewis", "Matheus Nunes"), (66, "Rayan Cherki", "Enzo Fernández"), (70, "Marc Bernal", "Anthony Gordon"), (84, "Alejandro Balde", "Fermín López"), (84, "Gabriel Jesus", "Karim Adeyemi"), (89, "Gavi", "Dani Olmo")]))
c("cards", sorted((i["time"], i["player"]["name"], i["incidentClass"]) for i in inc if i["incidentType"] == "card"), [(16, "Elliot Anderson", "yellow"), (30, "Enzo Fernández", "yellow")])
# team stats
for lab, k, p, want in [("xG", "expectedGoals", "ALL", "1.34/0.82"), ("1H xG", "expectedGoals", "1ST", "0.79/0.13"), ("2H xG", "expectedGoals", "2ND", "0.55/0.69"),
                        ("xGOT", "expectedGoalsOnTarget", "ALL", "1.77/1.49")]:
    c(lab, f"{f2(S(k,p))}/{f2(S(k,p,'awayValue'))}", want)
for lab, k, p, want in [("2H SoT", "shotsOnGoal", "2ND", "2/4"), ("1H BC", "bigChanceCreated", "1ST", "3/1"), ("1H BC scored/missed", "bigChanceScored", "1ST", "1/0"),
                        ("1H shots", "totalShotsOnGoal", "1ST", "10/2"), ("aerials", "aerialDuelsPercentage", "ALL", "2/8"), ("ground", "groundDuelsPercentage", "ALL", "44/41"),
                        ("dribbles", "dribblesPercentage", "ALL", "9/4"), ("tackles", "totalTackle", "ALL", "18/23"), ("duel%", "duelWonPercent", "ALL", "48/52"),
                        ("long balls", "accurateLongBalls", "ALL", "18/26"), ("possession", "ballPossession", "ALL", "58/42"), ("shots", "totalShotsOnGoal", "ALL", "16/8"),
                        ("SoT", "shotsOnGoal", "ALL", "6/6"), ("passes", "passes", "ALL", "556/402"), ("BC", "bigChanceCreated", "ALL", "4/3"), ("blocked", "blockedScoringAttempt", "ALL", "4/0"),
                        ("off target", "shotsOffGoal", "ALL", "6/2"), ("box touches", "touchesInOppBox", "ALL", "20/20"), ("inside box", "totalShotsInsideBox", "ALL", "13/6"),
                        ("F3 entries", "finalThirdEntries", "ALL", "42/30"), ("woodwork", "hitWoodwork", "ALL", "0/2"), ("errors to shot", "errorsLeadToShot", "ALL", "2/0")]:
    c(lab, f"{S(k,p)}/{S(k,p,'awayValue')}", want)
c("1H BC missed home", S("bigChanceMissed", "1ST"), 2)
c("aerial totals", (S("aerialDuelsPercentage", f="homeTotal"), S("aerialDuelsPercentage", f="awayTotal")), (10, 10))
c("ground totals", S("groundDuelsPercentage", f="homeTotal"), 85); c("long ball totals", (S("accurateLongBalls", f="awayTotal"), S("accurateLongBalls", f="homeTotal")), (52, 44))
c("pass acc", (f1(100 * S("accuratePasses") / S("passes")), f1(100 * S("accuratePasses", f="awayValue") / S("passes", f="awayValue"))), ("88.3", "84.3"))
c("goals minus xG", (f"{2 - S('expectedGoals'):+.2f}", f"{1 - S('expectedGoals', f='awayValue'):+.2f}"), ("+0.66", "+0.18"))
c("GP", (f2(S("goalsPrevented")), f2(S("goalsPrevented", f="awayValue"))), ("0.49", "-0.23"))
c("saves", (S("goalkeeperSaves"), S("goalkeeperSaves", f="awayValue")), (5, 4)); c("corners/fouls", (S("cornerKicks"), S("cornerKicks", f="awayValue"), S("fouls"), S("fouls", f="awayValue")), (5, 4, 14, 18))
# windows
cs = [s for s in sh if not s["isHome"] and s["time"] >= 66]; bs = [s for s in sh if s["isHome"] and s["time"] >= 66]
c("City from 66", (len(cs), f2(sum(s["xg"] for s in cs))), (4, "0.39")); c("Barça from 66", (len(bs), f2(sum(s["xg"] for s in bs)), {s["player"]["name"] for s in bs}), (2, "0.36", {"Raphinha"}))
c("Khusanov shot stoppage", [(s["time"], s.get("addedTime")) for s in sh if s["player"]["name"] == "Abdukodir Khusanov"], [(90, 2)])
# shot map
c("all goals in box", all(s["playerCoordinates"]["x"] < 15.7 for s in gs.values()), True)
nh = max((s for s in sh if s["isHome"] and s["shotType"] != "goal"), key=lambda s: s["xg"]); c("biggest home non-goal", (nh["player"]["name"], nh["time"], f2(nh["xg"])), ("Anthony Gordon", 5, "0.13"))
na = max((s for s in sh if not s["isHome"] and s["shotType"] != "goal"), key=lambda s: s["xg"]); c("biggest City non-goal", (na["player"]["name"], na["time"], f2(na["xg"]), na["shotType"]), ("Iliman Ndiaye", 65, "0.18", "miss"))
c("woodwork players", sorted(n for n in P if P[n].get("hitWoodwork")), ["Abdukodir Khusanov", "Enzo Fernández"])
# avg positions
c("Rodri X", f0(AP[("home", "Rodri")]["averageX"]), "44"); c("Olmo/Fermín X", (f0(AP[("home", "Dani Olmo")]["averageX"]), f0(AP[("home", "Fermín López")]["averageX"])), ("53", "54"))
c("Rodri deepest starting mid", min(["Rodri", "Dani Olmo", "Fermín López"], key=lambda n: AP[("home", n)]["averageX"]), "Rodri")
c("sides", (AP[("home", "Karim Adeyemi")]["averageY"] < 50, AP[("home", "Anthony Gordon")]["averageY"] > 50, 25 < AP[("home", "Raphinha")]["averageY"] < 50), (True, True, True))
c("Haaland highest", max(AP.items(), key=lambda kv: kv[1]["averageX"])[0], ("away", "Erling Haaland"))
c("missing", [m["type"] for m in lu["home"]["missingPlayers"] if m["player"]["name"] in ("Lamine Yamal", "Pedri", "Frenkie de Jong")], ["missing"] * 3)
# heatmaps
hp, ap_ = th["homeTeamHeatmap"]["playerPoints"], th["awayTeamHeatmap"]["playerPoints"]
fin = lambda pts: f1(100 * sum(1 for p in pts if p["x"] > 200 / 3) / len(pts)); own = lambda pts: f1(100 * sum(1 for p in pts if p["x"] < 100 / 3) / len(pts))
c("heat final third", (fin(hp), fin(ap_)), ("22.6", "22.4")); c("heat own third", (own(hp), own(ap_)), ("34.4", "29.6")); c("heat points", (len(hp), len(ap_)), (793, 638))
# players
c("Raphinha", (L("Raphinha", "totalShots"), f2(L("Raphinha", "expectedGoals")), L("Raphinha", "rating"), f2(L("Raphinha", "expectedAssists")), L("Raphinha", "bigChanceCreated"), L("Raphinha", "onTargetScoringAttempt"), L("Raphinha", "possessionLostCtrl"), f0(100 * L("Raphinha", "accuratePass") / L("Raphinha", "totalPass")), L("Raphinha", "minutesPlayed")), (7, "0.55", 8, "0.31", 1, 2, 20, "70", 90))
c("Raphinha most shots; next 3", sorted([L(n, "totalShots") for n in home_out])[-2:], [3, 7])
c("Raphinha most poss lost", max(home_out, key=lambda n: L(n, "possessionLostCtrl")), "Raphinha")
c("top rating", (best[0]["player"]["name"], best[0]["value"], sum(1 for b in best if b["value"] == "8.0")), ("Raphinha", "8.0", 1))
c("joint second 7.5", sorted(b["player"]["name"] for b in best if b["value"] == "7.5"), ["Erling Haaland", "Karim Adeyemi"])
c("pizza n", len(home_out), 14)
txa = sum(L(n, "expectedAssists") for n in played if SIDE[n] == "home")
c("Olmo", (f2(L("Dani Olmo", "expectedAssists")), f0(100 * L("Dani Olmo", "expectedAssists") / txa), L("Dani Olmo", "bigChanceCreated"), L("Dani Olmo", "accuratePass"), L("Dani Olmo", "totalPass"), L("Dani Olmo", "wasFouled"), L("Dani Olmo", "errorLeadToAShot"), f2(L("Dani Olmo", "expectedGoals"))), ("0.43", "38", 2, 46, 50, 4, 1, "0.06"))
c("Olmo top xA on pitch", max(played, key=lambda n: L(n, "expectedAssists")), "Dani Olmo")
c("Fermín", (L("Fermín López", "keyPass"), L("Fermín López", "totalTackle"), L("Fermín López", "minutesPlayed"), f1(L("Fermín López", "totalTackle") * 90 / 84), f1(L("Fermín López", "duelWon") * 90 / 84), L("Fermín López", "possessionLostCtrl"), L("Fermín López", "fouls")), (3, 7, 84, "7.5", "8.6", 17, 6))
c("Haaland", (f2(L("Erling Haaland", "expectedGoals")), L("Erling Haaland", "totalShots"), L("Erling Haaland", "onTargetScoringAttempt"), L("Erling Haaland", "touches")), ("0.36", 2, 2, 24))
c("Haaland City top xG", max([n for n in played if SIDE[n] == "away"], key=lambda n: L(n, "expectedGoals")), "Erling Haaland")
c("Adeyemi", (L("Karim Adeyemi", "progressiveBallCarriesCount"), f0(L("Karim Adeyemi", "totalBallCarriesDistance")), f0(L("Karim Adeyemi", "totalProgressiveBallCarriesDistance")), L("Karim Adeyemi", "wonContest"), L("Karim Adeyemi", "totalContest"), L("Karim Adeyemi", "rating"), L("Karim Adeyemi", "possessionLostCtrl"), L("Karim Adeyemi", "minutesPlayed")), (8, "322", "180", 5, 10, 7.5, 15, 84))
c("Adeyemi twice next prog carries", sorted(L(n, "progressiveBallCarriesCount") for n in home_out)[-2], 4)
c("Rodri", (L("Rodri", "totalPass"), L("Rodri", "accuratePass"), L("Rodri", "ballRecovery"), L("Rodri", "totalShots"), f2(L("Rodri", "expectedGoals")), L("Rodri", "bigChanceMissed"), L("Gordon" if False else "Anthony Gordon", "bigChanceMissed")), (69, 64, 11, 1, "0.04", 1, 1))
c("Rodri 30' header", [(s["time"], s["bodyPart"], s["situation"]) for s in sh if s["player"]["name"] == "Rodri"], [(30, "head", "set-piece")])
c("Bernal mins", L("Marc Bernal", "minutesPlayed"), 20)
c("Joan García", (L("Joan García", "saves"), L("Joan García", "savedShotsFromInsideTheBox"), f2(L("Joan García", "goalsPrevented"))), (5, 4, "0.49"))
c("Donnarumma GP", f2(L("Gianluigi Donnarumma", "goalsPrevented")), "-0.23")
c("Bouaddi", (L("Ayyoub Bouaddi", "rating"), L("Ayyoub Bouaddi", "duelWon"), L("Ayyoub Bouaddi", "duelWon") + L("Ayyoub Bouaddi", "duelLost"), L("Ayyoub Bouaddi", "totalTackle")), (7, 5, 7, 3))
c("Semenyo", (f2(L("Antoine Semenyo", "expectedAssists")), L("Antoine Semenyo", "bigChanceCreated"), L("Antoine Semenyo", "minutesPlayed"), L("Antoine Semenyo", "accuratePass"), L("Antoine Semenyo", "totalPass")), ("0.19", 1, 24, 10, 10))
c("Cherki shots", L("Rayan Cherki", "totalShots"), 2)
subs_on = lambda side: sum(L(i["playerIn"]["name"], "expectedGoals") + L(i["playerIn"]["name"], "expectedAssists") for i in inc if i["incidentType"] == "substitution" and i["isHome"] == (side == "home"))
c("bench sums", (f2(subs_on("away")), f2(subs_on("home"))), ("0.30", "0.01"))
c("Semenyo longest sub bar", max([i["playerIn"]["name"] for i in inc if i["incidentType"] == "substitution"], key=lambda n: L(n, "expectedGoals") + L(n, "expectedAssists")), "Antoine Semenyo")
c("Nunes high", (f0(AP[("away", "Matheus Nunes")]["averageX"]), AP[("away", "Matheus Nunes")]["averageY"] < 50), ("55", True))
c("next", (nxt[0]["homeTeam"], nxt[0]["tournament"], nxt[0]["startTime"][:10]), ("Málaga CF", "LaLiga", "2026-12-12"))

op = acts[4]["playerCoordinates"]; c("Olmo ~7 m outside box", f0((84.3 - op["x"]) * 1.05), "7")
c("five passes before goal", sum(1 for a in acts[:-1] if a["eventType"] == "pass"), 5)
c("nearly five minutes", 298 // 60, 4)
c("Rodri deepest STARTING mid; Bernal deeper", (AP[("home", "Marc Bernal")]["averageX"] < AP[("home", "Rodri")]["averageX"]), True)
c("13 of 16 inside box", S("totalShotsInsideBox"), 13)
c("City xG after 78'", f2(sum(s["xg"] for s in sh if not s["isHome"] and s["time"] > 78)), "0.09")
bad = [x for x in C if not x[3]]
for x in C: print(("OK  " if x[3] else "ERR ") + x[0], "|", x[1])
print(f"\n{len(C)} claims, {len(bad)} errors")
