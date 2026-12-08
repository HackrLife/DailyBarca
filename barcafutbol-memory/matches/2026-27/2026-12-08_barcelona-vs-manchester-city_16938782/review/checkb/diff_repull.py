"""Checker B: diff of the fresh re-pull (run dsTp5SJV16E9mAiP8, dataset VmEL9n9V11LfLTO19, 2026-12-08T23:48Z)
against raw/. Re-pull values transcribed from get-dataset-items output (fields: meta, momentum, incidents,
bestPlayers, statistics, shotmap). The shell cannot reach api.apify.com, so values were copied, not downloaded."""
import json, os
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "raw")
it = lambda f: json.load(open(os.path.join(RAW, f)))["items"][0]
meta = it("meta.json"); sh = it("shotmap.json")["shotmap"]; st = it("statistics.json")["statistics"]
mom = it("momentum.json")["momentum"]["graphPoints"]; inc = it("incidents.json")["incidents"]
best = it("bestPlayers.json")["bestPlayers"]
errs = []
def chk(label, a, b):
    if a != b: errs.append(f"{label}: raw={a} repull={b}")
R_META = dict(id=16938782, date="2026-12-08", startTimestamp=1796760000, homeTeam="FC Barcelona", awayTeam="Manchester City",
              homeScore=2, awayScore=1, homeScoreHalftime=1, awayScoreHalftime=0, season="UEFA Champions League 26/27", round=6,
              venue="Spotify Camp Nou", referee="Clement Turpin", homeFormation="4-3-3", awayFormation="4-2-3-1",
              playerOfTheMatch="Raphinha", playerOfTheMatchRating="8.0")
for k, v in R_META.items(): chk("meta." + k, meta[k], v)
R_MOM = [-7,-3,-10,-2,-6,-3,49,25,12,21,15,22,-41,-11,-4,5,15,13,7,5,32,-55,-82,-67,-37,37,26,54,66,55,39,62,61,75,45,25,10,45,8,11,58,35,21,2,8,4,3,7,39,26,52,25,10,-29,-20,-39,33,12,23,27,33,36,21,11,6,2,-23,-39,25,1,30,23,1,-11,-19,-17,-15,-35,-21,28,10,6,5,31,14,1,-3,7,-31,-21,-16,-50]
chk("momentum values", [p["value"] for p in mom], R_MOM)
R_GOALS = [(34, "Fermín López", None, 0.2779136300087), (73, "Erling Haaland", None, 0.24580831825733), (78, "Raphinha", "Dani Olmo", 0.26519140601158)]
g = sorted([(i["time"], i["player"]["name"], i.get("assist1", {}).get("name"), i["footballPassingNetworkAction"][-1]["xg"]) for i in inc if i["incidentType"] == "goal"])
chk("goals", g, R_GOALS)
R_SUBS = sorted([(50,"Nico O'Reilly","Elliot Anderson"),(66,"Antoine Semenyo","Jérémy Doku"),(66,"Rico Lewis","Matheus Nunes"),(66,"Rayan Cherki","Enzo Fernández"),
                 (70,"Marc Bernal","Anthony Gordon"),(84,"Alejandro Balde","Fermín López"),(84,"Gabriel Jesus","Karim Adeyemi"),(89,"Gavi","Dani Olmo")])
chk("subs", sorted((i["time"], i["playerIn"]["name"], i["playerOut"]["name"]) for i in inc if i["incidentType"] == "substitution"), R_SUBS)
chk("cards", sorted((i["time"], i["player"]["name"], i["incidentClass"]) for i in inc if i["incidentType"] == "card"), [(16,"Elliot Anderson","yellow"),(30,"Enzo Fernández","yellow")])
R_SHOTS = sorted([(5,"Anthony Gordon","save",0.1269),(10,"Raphinha","miss",0.0351),(22,"Erling Haaland","save",0.1128),(23,"Enzo Fernández","save",0.0207),
 (25,"Fermín López","block",0.0223),(27,"Raphinha","block",0.0352),(29,"Jules Koundé","miss",0.0895),(30,"Rodri","save",0.0371),(33,"Dani Olmo","miss",0.0570),
 (34,"Fermín López","goal",0.2779),(38,"Raphinha","block",0.0358),(41,"Karim Adeyemi","save",0.0771),(46,"Raphinha","save",0.0653),(50,"Raphinha","miss",0.0204),
 (52,"Jérémy Doku","save",0.1096),(56,"Karim Adeyemi","miss",0.0561),(58,"Karim Adeyemi","block",0.0422),(65,"Iliman Ndiaye","miss",0.1827),(67,"Rayan Cherki","miss",0.0587),
 (68,"Raphinha","miss",0.0964),(73,"Erling Haaland","goal",0.2458),(78,"Raphinha","goal",0.2652),(88,"Rayan Cherki","save",0.0380),(90,"Abdukodir Khusanov","save",0.0508)])
chk("shotmap", sorted((s["time"], s["player"]["name"], s["shotType"], round(s["xg"], 4)) for s in sh), R_SHOTS)
chk("goal timeSeconds", sorted(s["timeSeconds"] for s in sh if s["shotType"] == "goal"), [2014, 4353, 4651])
def S(p, k):
    for x in st:
        if x["period"] == p:
            for gg in x["groups"]:
                for s in gg["statisticsItems"]:
                    if s["key"] == k: return (s["homeValue"], s["awayValue"])
R_STATS = {("ALL","ballPossession"):(58,42),("ALL","expectedGoals"):(1.34,0.82),("ALL","bigChanceCreated"):(4,3),("ALL","totalShotsOnGoal"):(16,8),
 ("ALL","goalkeeperSaves"):(5,4),("ALL","cornerKicks"):(5,4),("ALL","fouls"):(14,18),("ALL","passes"):(556,402),("ALL","totalTackle"):(18,23),
 ("ALL","shotsOnGoal"):(6,6),("ALL","expectedGoalsOnTarget"):(1.77,1.49),("ALL","hitWoodwork"):(0,2),("ALL","shotsOffGoal"):(6,2),("ALL","blockedScoringAttempt"):(4,0),
 ("ALL","totalShotsInsideBox"):(13,6),("ALL","bigChanceScored"):(2,1),("ALL","bigChanceMissed"):(2,2),("ALL","touchesInOppBox"):(20,20),("ALL","accuratePasses"):(491,339),
 ("ALL","finalThirdEntries"):(42,30),("ALL","accurateLongBalls"):(18,26),("ALL","duelWonPercent"):(48,52),("ALL","groundDuelsPercentage"):(44,41),
 ("ALL","aerialDuelsPercentage"):(2,8),("ALL","dribblesPercentage"):(9,4),("ALL","interceptionWon"):(7,5),("ALL","ballRecovery"):(54,53),("ALL","totalClearance"):(21,17),
 ("ALL","goalsPrevented"):(0.4879,-0.228),("ALL","errorsLeadToShot"):(2,0),("1ST","expectedGoals"):(0.79,0.13),("2ND","expectedGoals"):(0.55,0.69),
 ("1ST","totalShotsOnGoal"):(10,2),("2ND","totalShotsOnGoal"):(6,6),("1ST","shotsOnGoal"):(4,2),("2ND","shotsOnGoal"):(2,4),("1ST","ballPossession"):(58,42),
 ("2ND","ballPossession"):(57,43),("1ST","bigChanceCreated"):(3,1),("2ND","bigChanceCreated"):(1,2),("1ST","hitWoodwork"):(0,1),("2ND","hitWoodwork"):(0,1),
 ("1ST","expectedGoalsOnTarget"):(1.21,0.35),("2ND","expectedGoalsOnTarget"):(0.56,1.14),("1ST","aerialDuelsPercentage"):(1,5),("2ND","aerialDuelsPercentage"):(1,3)}
for (p, k), v in R_STATS.items(): chk(f"stat {p}.{k}", S(p, k), v)
R_BEST = [("Raphinha","8.0"),("Erling Haaland","7.5"),("Karim Adeyemi","7.5"),("Joan García","7.4"),("Fermín López","7.3"),("Antoine Semenyo","7.3"),
          ("Dani Olmo","7.1"),("Rodri","7.1"),("Eric García","7.0"),("Ayyoub Bouaddi","7.0")]
lb = best.get("leaderboard") or []
chk("leaderboard", [(x["player"]["name"], x["value"]) for x in lb], R_BEST)
n = len(R_META) + 1 + 3 + 1 + 1 + 1 + 1 + len(R_STATS) + 1
print(f"items compared: {n} groups ({len(R_SHOTS)} shots, {len(R_MOM)} momentum points, {len(R_STATS)} stat pairs)")
print("DIFFS:", errs if errs else "none")
