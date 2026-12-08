"""Checker A (thread): every number, name, minute in thread posts recomputed from raw/ only (not data.json)."""
import json, os, math
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "raw")
it = lambda f: json.load(open(os.path.join(B, f)))["items"][0]
meta, sh, st = it("meta.json"), it("shotmap.json")["shotmap"], it("statistics.json")["statistics"]
lu, inc = it("lineups.json")["lineups"], it("incidents.json")["incidents"]
mom = it("momentum.json")["momentum"]["graphPoints"]; nxt = it("team-2817-postmatch-lastMatches+nextMatches+squad.json")["nextMatches"]
best = it("bestPlayers.json")["bestPlayers"]
def S(k, p="ALL"):
    for x in st:
        if x["period"] == p:
            for g in x["groups"]:
                for s in g["statisticsItems"]:
                    if s["key"] == k: return s
P = {x["player"]["name"]: x.get("statistics", {}) for side in ("home", "away") for x in lu[side]["players"]}
r2 = lambda v: f"{v:.2f}"
checks = []
def c(desc, got, want): checks.append((desc, got, want, str(got) == str(want)))
# identity
c("event id", meta["id"], 16938782); c("score", f"{meta['homeScore']}-{meta['awayScore']}", "2-1"); c("HT", f"{meta['homeScoreHalftime']}-{meta['awayScoreHalftime']}", "1-0")
c("competition", meta["tournament"], "UEFA Champions League"); c("date", meta["date"], "2026-12-08"); c("home", meta["homeTeam"], "FC Barcelona"); c("away", meta["awayTeam"], "Manchester City")
goals = sorted([i for i in inc if i["incidentType"] == "goal"], key=lambda i: i["time"])
# post 1
gs = {s["player"]["name"]: s for s in sh if s["shotType"] == "goal"}
gap = gs["Raphinha"]["timeSeconds"] - gs["Erling Haaland"]["timeSeconds"]
c("P1 Haaland minute", goals[1]["time"], 73); c("P1 gap", f"{gap//60} min {gap%60} s", "4 min 58 s")
second = [p for p in mom if p["minute"] > 45.5]
runs, cur = [], []
for p in second:
    if p["value"] < 0: cur.append(p["minute"])
    else:
        if cur: runs.append(cur); cur = []
if cur: runs.append(cur)
longest = max(runs, key=len)
c("P1 longest City run 2nd half", f"{longest[0]}-{longest[-1]} ({len(longest)})", "73-78 (6)")
c("P1 unique longest", sum(1 for r in runs if len(r) == len(longest)), 1)
# post 2
c("P2 xG", f"{r2(S('expectedGoals')['homeValue'])} v {r2(S('expectedGoals')['awayValue'])}", "1.34 v 0.82")
c("P2 shots", f"{S('totalShotsOnGoal')['homeValue']} v {S('totalShotsOnGoal')['awayValue']}", "16 v 8")
c("P2 on target", f"{S('shotsOnGoal')['homeValue']} v {S('shotsOnGoal')['awayValue']}", "6 v 6")
c("P2 big chances", f"{S('bigChanceCreated')['homeValue']} v {S('bigChanceCreated')['awayValue']}", "4 v 3")
c("P2 possession", S("ballPossession")["homeValue"], 58)
c("P2 1H xG", f"{r2(S('expectedGoals','1ST')['homeValue'])} v {r2(S('expectedGoals','1ST')['awayValue'])}", "0.79 v 0.13")
c("P2 2H xG", f"{r2(S('expectedGoals','2ND')['homeValue'])} v {r2(S('expectedGoals','2ND')['awayValue'])}", "0.55 v 0.69")
a = S("aerialDuelsPercentage"); c("P2 aerials City", f"{a['awayValue']} of {a['awayTotal']}", "8 of 10")
# post 3
c("P3 g1", (goals[0]["time"], goals[0]["player"]["name"], goals[0].get("assist1"), goals[0]["footballPassingNetworkAction"][-1]["bodyPart"], r2(gs["Fermín López"]["xg"])), (34, "Fermín López", None, "head", "0.28"))
c("P3 g2", (goals[1]["time"], goals[1]["player"]["name"], goals[1].get("assist1"), gs["Erling Haaland"]["bodyPart"], gs["Erling Haaland"]["situation"], r2(gs["Erling Haaland"]["xg"])), (73, "Erling Haaland", None, "head", "set-piece", "0.25"))
c("P3 g3", (goals[2]["time"], goals[2]["player"]["name"], goals[2]["assist1"]["name"], gs["Raphinha"]["bodyPart"], r2(gs["Raphinha"]["xg"])), (78, "Raphinha", "Dani Olmo", "left-foot", "0.27"))
acts = goals[2]["footballPassingNetworkAction"]
c("P3 actions", len(acts), 6); c("P3 sequence", [a["player"]["name"] for a in acts], ["Rodri", "Karim Adeyemi", "Raphinha", "Karim Adeyemi", "Dani Olmo", "Raphinha"])
c("P3 Adeyemi right (y<50 in attack frame = right)", acts[1]["playerCoordinates"]["y"] < 20, True)
# post 4
subs66 = sorted(i["playerIn"]["name"] for i in inc if i["incidentType"] == "substitution" and i["time"] == 66)
c("P4 66 subs", subs66, ["Antoine Semenyo", "Rayan Cherki", "Rico Lewis"])
cs = [s for s in sh if not s["isHome"] and s["time"] >= 66]; bs = [s for s in sh if s["isHome"] and s["time"] >= 66]
c("P4 City from 66", f"{len(cs)} shots, {r2(sum(s['xg'] for s in cs))}", "4 shots, 0.39")
c("P4 Barca from 66", f"{len(bs)} shots, {r2(sum(s['xg'] for s in bs))}, {sorted(set(s['player']['name'] for s in bs))}", "2 shots, 0.36, ['Raphinha']")
w = [p for p in mom if 73 <= p["minute"] <= 78]; c("P4 73-78", f"{len(w)} readings, {sum(1 for p in w if p['value']<0)} City", "6 readings, 6 City")
# post 5
R = P["Raphinha"]; c("P5 Raphinha", (R["minutesPlayed"], R["totalShots"], r2(R["expectedGoals"]), R["goals"], R["rating"]), (90, 7, "0.55", 1, 8))
c("P5 top rating", best["leaderboard"][0]["player"]["name"] + " " + best["leaderboard"][0]["value"], "Raphinha 8.0")
c("P5 top rating unique", sum(1 for x in best["leaderboard"] if x["value"] == "8.0"), 1)
O = P["Dani Olmo"]; c("P5 Olmo", (O["goalAssist"], r2(O["expectedAssists"]), O["bigChanceCreated"]), (1, "0.43", 2))
A = P["Karim Adeyemi"]; c("P5 Adeyemi", (A["progressiveBallCarriesCount"], A["wonContest"], A["totalContest"], A["rating"]), (8, 5, 10, 7.5))
J = P["Joan García"]; c("P5 Joan", (J["saves"], r2(J["goalsPrevented"]), J["rating"]), (5, "0.49", 7.4))
H = P["Erling Haaland"]; c("P5 Haaland", (H["totalShots"], H["onTargetScoringAttempt"], H["goals"], H["rating"]), (2, 2, 1, 7.5))
# post 6
c("P6 woodwork players", sorted(n for n, s in P.items() if s.get("hitWoodwork")), ["Abdukodir Khusanov", "Enzo Fernández"])
c("P6 team woodwork", S("hitWoodwork")["awayValue"], 2)
c("P6 GP", f"{r2(S('goalsPrevented')['homeValue'])} / {r2(S('goalsPrevented')['awayValue'])}", "0.49 / -0.23")
c("P6 Haaland goal header set piece", (gs["Erling Haaland"]["bodyPart"], gs["Erling Haaland"]["situation"]), ("head", "set-piece"))
# post 7
n0 = nxt[0]; c("P7 next", (n0["homeTeam"], n0["awayTeam"], n0["tournament"], n0["startTime"][:10]), ("Málaga CF", "FC Barcelona", "LaLiga", "2026-12-12"))
import datetime; c("P7 weekday", datetime.date(2026, 12, 12).strftime("%A"), "Saturday")
miss = {m["player"]["name"]: m["type"] for m in lu["home"].get("missingPlayers", [])}
c("P7 missing", [miss.get(n) for n in ("Lamine Yamal", "Pedri", "Frenkie de Jong")], ["missing"] * 3)
bad = [x for x in checks if not x[3]]
for d, g, w_, ok in checks: print(("OK  " if ok else "ERR ") + d, "|", g)
print(f"\n{len(checks)} checks, {len(bad)} errors")
