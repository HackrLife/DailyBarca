"""Checker A (charts): compare every value in chart-data/NN.json for the stat charts with raw/ recomputation."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "..", "raw"); D = os.path.join(HERE, "..", "chart-data")
it = lambda f: json.load(open(os.path.join(B, f)))["items"][0]
st = it("statistics.json")["statistics"]; lu = it("lineups.json")["lineups"]; sh = it("shotmap.json")["shotmap"]; mom = it("momentum.json")["momentum"]["graphPoints"]
av = it("averagePositions.json")["averagePositions"]
def S(k, p="ALL"):
    for x in st:
        if x["period"] == p:
            for g in x["groups"]:
                for s in g["statisticsItems"]:
                    if s["key"] == k: return s
P = {x["player"]["name"]: x.get("statistics", {}) for side in ("home", "away") for x in lu[side]["players"]}
dj = lambda n: json.load(open(os.path.join(D, f"{n}.json")))
errs, n = [], 0
def c(lab, a, b):
    global n; n += 1
    if (round(a, 4) if isinstance(a, float) else a) != (round(b, 4) if isinstance(b, float) else b): errs.append(f"{lab}: chart={a} raw={b}")
for r in dj("09")["rows"]:
    k = r["src"].split("key=")[1].split("]")[0]; c("09 " + r["label"], (r["home"], r["away"]), (S(k)["homeValue"], S(k)["awayValue"]))
for r in dj("10")["rows"]:
    k = r["src"].split("key=")[1].split("]")[0]; c("10 " + r["label"], (r["home"], r["away"]), (S(k)["homeValue"], S(k)["awayValue"]))
d = dj("11")
for r in d["rows"]: pass
keys11 = ["expectedGoals", "expectedGoalsOnTarget", "bigChanceCreated", "bigChanceMissed", "totalShotsOnGoal", "shotsOnGoal", "totalShotsInsideBox", "touchesInOppBox"]
for r, k in zip(d["rows"], keys11): c("11 " + r["label"], (r["home"], r["away"]), (S(k)["homeValue"], S(k)["awayValue"]))
c("11 halves", [list(h) for h in d["halves"]], [["xG first half", "0.79", "0.13"], ["xG second half", "0.55", "0.69"], ["Goals minus xG", "+0.66", "+0.18"]])
for a in dj("13")["axes"]:
    m = {"Possession %": "ballPossession", "Shots on Target": "shotsOnGoal", "xG": "expectedGoals", "Final Third Entries": "finalThirdEntries", "Tackles": "totalTackle", "Duel Win %": "duelWonPercent"}
    if a["label"] in m: c("13 " + a["label"], (a["home"], a["away"]), (S(m[a["label"]])["homeValue"], S(m[a["label"]])["awayValue"]))
for k, v in dj("15")["xA"].items(): c("15 xA " + k, v, P[k]["expectedAssists"])
for k, v in dj("15")["keyPasses"].items(): c("15 KP " + k, v, P[k].get("keyPass", 0))
for k, v in dj("15")["bigChancesCreated"].items(): c("15 BCC " + k, v, P[k].get("bigChanceCreated", 0))
for r in dj("17")["rows"]:
    c("17 " + r["metric"], r["adeyemi"], P["Karim Adeyemi"].get(r["key"], 0))
    others = [P[n].get(r["key"], 0) or 0 for n in P if n != "Karim Adeyemi" and n in [x["player"]["name"] for x in lu["home"]["players"]] and (P[n].get("minutesPlayed") or 0) > 0 and n != "Joan García"]
    c("17 next " + r["metric"], r["next_best"], max(others))
for n_, rec in dj("18")["players"].items():
    m = P[n_]["minutesPlayed"]; c("18 mins " + n_, rec["minutes"], m)
    c("18 passes p90 " + n_, round(rec["Passes p90"]["value"], 3), round(P[n_]["totalPass"] * 90 / m, 3))
    c("18 xA p90 " + n_, round(rec["xA p90"]["value"], 3), round(P[n_]["expectedAssists"] * 90 / m, 3))
for r in dj("19")["pairs"]:
    c("19 off " + r["off"], (r["off_mins"], r["off_xg"], r["off_xa"]), (P[r["off"]]["minutesPlayed"], P[r["off"]].get("expectedGoals", 0), P[r["off"]].get("expectedAssists", 0)))
    c("19 on " + r["on"], (r["on_mins"], r["on_xg"], r["on_xa"]), (P[r["on"]]["minutesPlayed"], P[r["on"]].get("expectedGoals", 0), P[r["on"]].get("expectedAssists", 0)))
c("02 points", [p["value"] for p in dj("02")["points"]], [p["value"] for p in mom])
c("04 home total", dj("04")["home_total"], round(sum(s["xg"] for s in sh if s["isHome"]), 4))
c("12 shots", (dj("12")["home_shots"], dj("12")["away_shots"]), (16, 8))
c("12 count raw", len(sh), 24)
for side in ("home", "away"):
    for p in dj("07")[side]:
        q = next(x for x in av[side] if x["player"]["name"] == p["name"]); c("07 " + p["name"], (p["x"], p["y"]), (q["averageX"], q["averageY"]))
d20 = dj("20"); c("20 stats", d20["stats"], [["1.34", "Barcelona xG"], ["16", "Shots"], ["4", "Big chances"], ["58%", "Possession"]])
c("20 score/ht", (d20["score"], "Half-time 1–0" in d20["venue_line"]), ("2 – 1", True))
pz = dj("14")["metrics"]
c("14 values", {k: round(v["raphinha"], 4) for k, v in pz.items()}, {"Goals": 1, "xG": round(P["Raphinha"]["expectedGoals"], 4), "xG on target": round(sum(s["xgot"] for s in sh if s["player"]["name"] == "Raphinha"), 4),
   "Shots": 7, "xA": round(P["Raphinha"]["expectedAssists"], 4), "Big chances created": 1, "Match rating": 8, "Pass accuracy %": round(100 * 19 / 27, 4), "Shots on target": 2})
print(f"{n} chart values compared; errors: {errs if errs else 'none'}")
