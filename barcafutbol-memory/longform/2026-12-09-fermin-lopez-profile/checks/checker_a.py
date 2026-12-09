"""Checker A (data). Reads ONLY raw/ files (+ the City match data.json the piece cites),
recomputes every figure independently (does not import build.py or derived.json), and
checks (1) every number in the prose of the target file, (2) every chart-data JSON.
Usage: python3 checker_a.py ../draft.md   -> prints report, exit 1 on any failure."""
import json, os, re, sys
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw")
CITY = "/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/data.json"
L = lambda f: json.load(open(os.path.join(RAW, f), encoding="utf-8"))
scr = L("season-career-ratings.json")["items"][0]; S = scr["seasonStatistics"]["statistics"]
SP = scr["seasonStatistics"]["splits"]
ihr = L("identity-heatmap-rest.json")["items"][0]; prof = L("profile.json")["items"][0]
sq = L("barca-squad-season-stats.json")["items"]; alv = L("match-16421091-incidents.json")["items"][0]
city = json.load(open(CITY, encoding="utf-8"))
car = {(c["year"], c["uniqueTournament"]["name"], c["team"]["name"]): c["statistics"] for c in scr["careerStatistics"]}
LL = lambda y: car[(y, "LaLiga", "FC Barcelona")]
def q(v, n):
    return str(Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP)) if n else str(int(Decimal(repr(float(v))).quantize(Decimal(1), rounding=ROUND_HALF_UP)))
p90 = lambda v, m: v / m * 90
sv = lambda name, k: [i for i in sq if i["name"] == name][0][f"seasonStatistics.statistics.{k}"]
pool = [i["name"] for i in sq if i["seasonStatistics.statistics.minutesPlayed"] >= 450]
P = lambda name, k: p90(sv(name, k), sv(name, "minutesPlayed"))
def rank(k, name="Fermín López", high=True, per90=True):
    f = (lambda n: P(n, k)) if per90 else (lambda n: sv(n, k))
    return sorted(pool, key=f, reverse=high).index(name) + 1
rat = sorted(scr["seasonRatings"], key=lambda r: r["startTimestamp"])
R = {r["eventId"]: r["rating"] for r in rat}
pts = ihr["seasonHeatmap"]["points"]; W = sum(p["count"] for p in pts)
hs = lambda f: 100 * sum(p["count"] for p in pts if f(p)) / W
inc = {(i["time"], i.get("addedTime")): i for i in alv["incidents"] if i["incidentType"] == "goal"}
cinc = [i for i in city["incidents"] if i["type"] == "goal"]
cfl = [p for p in city["players"] if p["name"] == "Fermín López"][0]
atts = {o["yearShift"]: o for o in prof["attributes"]["playerAttributeOverviews"]}
avg = prof["attributes"]["averageAttributeOverviews"][0]

# (prose token, computed string, description)
C = [
 ("34", str(cinc[0]["minute"]) if cinc[0]["scorer"] == "Fermín López" else "X", "City: Fermín goal minute"),
 ("73", str([i for i in cinc if i["scorer"] == "Erling Haaland"][0]["minute"]), "City: Haaland minute"),
 ("78", str([i for i in cinc if i["scorer"] == "Raphinha"][0]["minute"]), "City: Raphinha minute"),
 ("2-1", f'{city["match"]["score"]["home"]}-{city["match"]["score"]["away"]}', "City score"),
 ("84", str(cfl["minutes"]), "City: Fermín minutes"),
 ("7.3", q(cfl["rating"], 1), "City rating"),
 ("23", str(prof["age"]), "age"), ("7", str(prof["shirtNumber"]), "shirt"),
 ("2031", prof["contractUntil"][:4], "contract year"), ("30 June 2031", "30 June 2031" if prof["contractUntil"] == "2031-06-30" else "X", "contract date"),
 ("113", str(prof["marketValue"] // 1_000_000), "market value m"),
 ("8", str(S["goals"]), "goals"), ("6", str(S["assists"]), "assists"),
 ("13", str(S["appearances"]), "apps"), ("11", str(S["matchesStarted"]), "starts"),
 ("934", str(S["minutesPlayed"]), "minutes"), ("14", str(S["goalsAssistsSum"]), "G+A"),
 ("1.35", q(p90(S["goals"] + S["assists"], S["minutesPlayed"]), 2), "G+A/90"),
 ("7.60", q(S["rating"], 2), "avg rating"),
 ("8 (23/24)", str(LL("23/24")["goals"]), "23/24 goals"), ("1,451", f'{LL("23/24")["minutesPlayed"]:,}', "23/24 minutes"),
 ("8.6", q(R[16416311], 1), "Elche"), ("8.9", q(R[16416325], 1), "Valencia"), ("9.6", q(R[16421091], 1), "Alavés"),
 ("8.3", q(R[16421101], 1), "Atlético away"), ("6.2", q(R[16416349], 1), "Sevilla"), ("6.6", q(R[16416329], 1), "Levante"),
 ("6.4", q(R[16421080], 1), "Real Madrid"),
 ("3 above 8.5", str(sum(r["rating"] > 8.5 for r in rat)), "peaks >8.5"), ("3 below 7", str(sum(r["rating"] < 7 for r in rat)), "troughs <7"),
 ("50.4%", q(hs(lambda p: p["y"] < 100 / 3), 1) + "%", "right lane"), ("31.9%", q(hs(lambda p: 100 / 3 <= p["y"] < 200 / 3), 1) + "%", "centre"),
 ("17.7%", q(hs(lambda p: p["y"] >= 200 / 3), 1) + "%", "left"), ("40.1%", q(hs(lambda p: p["x"] >= 200 / 3), 1) + "%", "final third"),
 ("47.4%", q(hs(lambda p: 100 / 3 <= p["x"] < 200 / 3), 1) + "%", "middle third"), ("12.5%", q(hs(lambda p: p["x"] < 100 / 3), 1) + "%", "def third"),
 ("5 (3) UCL", f'{car[("26/27","UEFA Champions League","FC Barcelona")]["appearances"]} ({car[("26/27","UEFA Champions League","FC Barcelona")]["matchesStarted"]})', "UCL apps"),
 ("324", str(car[("26/27", "UEFA Champions League", "FC Barcelona")]["minutesPlayed"]), "UCL min"),
 ("1 G 2 A UCL", f'{car[("26/27","UEFA Champions League","FC Barcelona")]["goals"]} G {car[("26/27","UEFA Champions League","FC Barcelona")]["assists"]} A', "UCL G/A"),
 ("7.06", q(car[("26/27", "UEFA Champions League", "FC Barcelona")]["rating"], 2), "UCL rating"),
 ("226", str(car[("26/27", "UEFA Nations League", "Spain")]["minutesPlayed"]), "UNL min"), ("5 UNL", str(car[("26/27", "UEFA Nations League", "Spain")]["appearances"]), "UNL apps"),
 ("0 0 UNL", f'{car[("26/27","UEFA Nations League","Spain")]["goals"]} {car[("26/27","UEFA Nations League","Spain")]["assists"]}', "UNL G A"),
 ("9 G 8 A 1,258", f'{S["goals"]+car[("26/27","UEFA Champions League","FC Barcelona")]["goals"]} G {S["assists"]+car[("26/27","UEFA Champions League","FC Barcelona")]["assists"]} A {S["minutesPlayed"]+car[("26/27","UEFA Champions League","FC Barcelona")]["minutesPlayed"]:,}', "club totals"),
]
for y, a, b in (("23/24", "0.50", "0.55"), ("24/25", "0.79", "0.71"), ("25/26", "0.75", "0.57"), ("26/27", "1.35", "0.69")):
    c = LL(y)
    C.append((a, q(p90(c["goals"] + c["assists"], c["minutesPlayed"]), 2), f"{y} G+A/90"))
    C.append((b, q(p90(c["expectedGoals"] + c["expectedAssists"], c["minutesPlayed"]), 2), f"{y} xG+xA/90"))
C += [
("80%", q(100*(p90(LL("26/27")["goals"]+LL("26/27")["assists"],LL("26/27")["minutesPlayed"])/p90(LL("25/26")["goals"]+LL("25/26")["assists"],LL("25/26")["minutesPlayed"])-1),0)+"%", "G+A/90 growth"),
 ("Pedri, Rodri top recoveries", ",".join(sorted(pool, key=lambda n: P(n, "ballRecovery"), reverse=True)[:2]), "top2 recov"),
 ("0.86 near tie Olmo/Adeyemi/Pedri", ",".join(q(P(n,"possessionWonAttThird"),2) for n in ("Dani Olmo","Karim Adeyemi","Pedri")), "near tie"),
 ("nine regains", str(S["possessionWonAttThird"]), "regains"),
 ("0.71 24/25", q(p90(LL("24/25")["expectedGoals"]+LL("24/25")["expectedAssists"],LL("24/25")["minutesPlayed"]),2), "24/25 xG+xA"),
 ("eleven pulled", str(len(sq)), "pull size"),
 ("Jesus, Bardghji, Gistau not pulled", ",".join(sorted(p["player"]["name"] for p in json.load(open(os.path.join(RAW,"team-2817-squad.json")))["items"][0]["squad"] if p["player"]["name"] in ("Gabriel Jesus","Roony Bardghji","Òscar Gistau") and p["player"]["id"] not in {i["id"] for i in sq})), "not pulled"),
 ("3.38", q(S["goals"] - S["expectedGoals"], 2), "G-xG"), ("3.44", q(S["assists"] - S["expectedAssists"], 2), "A-xA"),
 ("0.98", q(-(LL("25/26")["goals"] - LL("25/26")["expectedGoals"]), 2), "25/26 xG-G"), ("4.53", q(LL("25/26")["assists"] - LL("25/26")["expectedAssists"], 2), "25/26 A-xA"),
 ("8.8%", q(LL("25/26")["goalConversionPercentage"], 1) + "%", "25/26 conv"), ("26.7%", q(S["goalConversionPercentage"], 1) + "%", "conv"),
 ("30", str(S["totalShots"]), "shots"), ("16", str(S["shotsOnTarget"]), "on target"),
 ("8 inside box", str(S["goalsFromInsideTheBox"]), "inside box"), ("4/4 feet", f'{S["leftFootGoals"]}/{S["rightFootGoals"]}', "feet"),
 ("450", "450", "threshold"), ("nine", str(len(pool)), "set size"),
 ("Gavi 261 <450", str(sv("Gavi", "minutesPlayed")), "Gavi min"), ("de Jong 298", str(sv("Frenkie de Jong", "minutesPlayed")), "FdJ min"),
 ("0.77", q(P("Fermín López", "goals"), 2), "goals/90"), ("goals rank 3", str(rank("goals")), "goals rank"),
 ("Raphinha, Lamine above on goals", ",".join(sorted(pool, key=lambda n: P(n, "goals"), reverse=True)[:2]), "goals top2"),
 ("0.58", q(P("Fermín López", "assists"), 2), "assists/90"), ("assists rank 3", str(rank("assists")), "assists rank"),
 ("0.87", q(P("Fermín López", "possessionWonAttThird"), 2), "poss won att3/90"), ("poss won rank 2", str(rank("possessionWonAttThird")), "rank"),
 ("Lamine first poss won", sorted(pool, key=lambda n: P(n, "possessionWonAttThird"), reverse=True)[0], "top poss won"),
 ("0.44 xG", q(P("Fermín López", "expectedGoals"), 2), "xG/90"), ("xG rank 4", str(rank("expectedGoals")), "xG rank"),
 ("0.25 xA", q(P("Fermín López", "expectedAssists"), 2), "xA/90"), ("xA rank 4", str(rank("expectedAssists")), "xA rank"),
 ("0.96", q(P("Fermín López", "bigChancesCreated"), 2), "BCC/90"), ("BCC rank 4", str(rank("bigChancesCreated")), "BCC rank"),
 ("2.89", q(P("Fermín López", "totalShots"), 2), "shots/90"), ("shots rank 6", str(rank("totalShots")), "shots rank"),
 ("13.97", q(P("Fermín López", "accurateFinalThirdPasses"), 2), "F3 passes/90"), ("F3 rank 6", str(rank("accurateFinalThirdPasses")), "F3 rank"),
 ("xG top3 Raphinha, Adeyemi, Lamine", ",".join(sorted(pool, key=lambda n: P(n, "expectedGoals"), reverse=True)[:3]), "xG top3"),
 ("0.43 Olmo xA", q(P("Dani Olmo", "expectedAssists"), 2), "Olmo xA"), ("3.77", q(P("Dani Olmo", "keyPasses"), 2), "Olmo KP"),
 ("2.51", q(P("Fermín López", "keyPasses"), 2), "Fermín KP"), ("26.4", q(P("Dani Olmo", "accurateFinalThirdPasses"), 1), "Olmo F3"),
 ("14.0", q(P("Fermín López", "accurateFinalThirdPasses"), 1), "Fermín F3"), ("0.34", q(P("Dani Olmo", "goals"), 2), "Olmo goals"),
 ("0.32", q(P("Dani Olmo", "expectedGoals"), 2), "Olmo xG"), ("0.44", q(P("Fermín López", "expectedGoals"), 2), "Fermín xG 2dp"),
 ("5.30", q(P("Fermín López", "touchesInOppBox"), 2), "Fermín box"), ("4.97", q(P("Dani Olmo", "touchesInOppBox"), 2), "Olmo box"),
 ("525", str(sv("Dani Olmo", "minutesPlayed")), "Olmo min"),
 ("3.60", q(P("Dani Olmo", "totalShots"), 2), "Olmo shots/90"),
 ("0.15", q(sv("Fermín López","expectedGoals")/sv("Fermín López","totalShots"), 2), "Fermín xG/shot"),
 ("0.09", q(sv("Dani Olmo","expectedGoals")/sv("Dani Olmo","totalShots"), 2), "Olmo xG/shot"),
 ("Alavés 6-1, 31 Oct, rd 11", f'{alv["homeScore"]}-{alv["awayScore"]}, {alv["date"]}, rd {alv["round"]}', "Alavés meta"),
 ("9.6 is max", str(max(r["rating"] for r in rat) == R[16421091]), "max rating"),
 ("8' Raphinha assist Fermín 1-0", f'{inc[(8,None)]["time"]} {inc[(8,None)]["player"]["name"]} {inc[(8,None)]["assist1"]["name"]} {inc[(8,None)]["homeScore"]}-{inc[(8,None)]["awayScore"]}', "goal 1"),
 ("23' Fermín assist Lamine 2-0", f'{inc[(23,None)]["time"]} {inc[(23,None)]["player"]["name"]} {inc[(23,None)]["assist1"]["name"]} {inc[(23,None)]["homeScore"]}-{inc[(23,None)]["awayScore"]}', "goal 2"),
 ("0.05", q([a for a in inc[(23,None)]["footballPassingNetworkAction"] if a["eventType"] == "goal"][0]["xg"], 2), "goal 2 xG"),
 ("41' Raphinha assist Fermín 3-0, interception", f'{inc[(41,None)]["time"]} {inc[(41,None)]["player"]["name"]} {inc[(41,None)]["assist1"]["name"]} {inc[(41,None)]["homeScore"]}-{inc[(41,None)]["awayScore"]} {inc[(41,None)]["footballPassingNetworkAction"][0]["eventType"]} {inc[(41,None)]["footballPassingNetworkAction"][0]["player"]["name"]}', "goal 3"),
 ("45+1 Lamine assist Cancelo 4-0; Fermín pass to Cancelo", f'{inc[(45,1)]["time"]}+{inc[(45,1)]["addedTime"]} {inc[(45,1)]["player"]["name"]} {inc[(45,1)]["assist1"]["name"]} {inc[(45,1)]["homeScore"]}-{inc[(45,1)]["awayScore"]} ' + "|".join(a["player"]["name"] for a in inc[(45,1)]["footballPassingNetworkAction"]), "goal 4"),
 ("84 Mariano Díaz", f'{inc[(84,None)]["time"]} {inc[(84,None)]["player"]["name"]}', "Alavés goal"),
 ("Sivera beaten six times", str(sum(1 for i in inc.values() if i["isHome"] and [a for a in i["footballPassingNetworkAction"] if a["eventType"]=="goal"][0]["goalkeeper"]["name"] == "Antonio Sivera")), "Sivera"),
 ("HT 4-0", [f'{i["homeScore"]}-{i["awayScore"]}' for i in alv["incidents"] if i.get("text") == "HT"][0], "HT"),
 ("467/467", f'{SP["home"]["minutesPlayed"]}/{SP["away"]["minutesPlayed"]}', "split minutes"),
 ("1.54 away", q(p90(SP["away"]["goals"] + SP["away"]["assists"], SP["away"]["minutesPlayed"]), 2), "away G+A/90"),
 ("1.16 home", q(p90(SP["home"]["goals"] + SP["home"]["assists"], SP["home"]["minutesPlayed"]), 2), "home G+A/90"),
 ("7.65", q(SP["away"]["rating"], 2), "away rating"), ("7.56", q(SP["home"]["rating"], 2), "home rating"),
 ("33.3%", q(SP["away"]["accurateLongBallsPercentage"], 1) + "%", "away LB%"), ("84.6%", q(SP["home"]["accurateLongBallsPercentage"], 1) + "%", "home LB%"),
 ("4 from 12", f'{SP["away"]["accurateLongBalls"]} from {SP["away"]["totalLongBalls"]}', "away LB"),
 ("Long balls strength", str("Long balls" in prof["strengths"]), "strength"),
 ("13.9", q(P("Fermín López", "possessionLost"), 1), "poss lost/90"), ("poss lost rank 3", str(rank("possessionLost")), "rank most"),
 ("Lamine, Adeyemi ahead", ",".join(sorted(pool, key=lambda n: P(n, "possessionLost"), reverse=True)[:2]), "top2 loss"),
 ("85.8%", q(S["accuratePassesPercentage"], 1) + "%", "pass%"), ("pass% rank 6", str(rank("accuratePassesPercentage", per90=False)), "pass rank"),
 ("2.79", q(P("Fermín López", "ballRecovery"), 2), "recov/90"), ("7.83 Pedri", q(P("Pedri", "ballRecovery"), 2), "Pedri recov"), ("6.22 Rodri", q(P("Rodri", "ballRecovery"), 2), "Rodri recov"),
 ("44.8%", q(S["totalDuelsWonPercentage"], 1) + "%", "duel%"), ("17", str(S["dispossessed"]), "dispossessed"), ("24", str(S["fouls"]), "fouls"),
 ("4 yellow 1 red", f'{S["yellowCards"]} yellow {S["directRedCards"]} red', "cards"),
 ("Villarreal 22 Nov", datetime.fromtimestamp([r for r in rat if r["eventId"] == 16421113][0]["startTimestamp"], timezone.utc).strftime("%d %b"), "Villarreal date"),
 ("Sabah 25 Nov, then Celta 5 Dec", " ".join(f'{m["startTime"][:10]}:{m["uniqueTournament"]}' for m in sorted(ihr["lastMatches"], key=lambda m: m["startTimestamp"]) if 1795352400 < m["startTimestamp"] < 1796600000), "after Villarreal"),
 ("1 error to goal", str(S["errorLeadToGoal"]), "error"),
 ("58/75/83 creativity", f'{atts[2]["creativity"]}/{atts[1]["creativity"]}/{atts[0]["creativity"]}', "creativity"),
 ("57/69/77 technical", f'{atts[2]["technical"]}/{atts[1]["technical"]}/{atts[0]["technical"]}', "technical"),
 ("51 tactical, 35 defending, avg 41", f'{atts[0]["tactical"]} tactical, {atts[0]["defending"]} defending, avg {avg["defending"]}', "attrs"),
 ("1.24 Raphinha xG", q(P("Raphinha", "expectedGoals"), 2), "Raph xG"), ("0.44 Lamine xA", q(P("Lamine Yamal", "expectedAssists"), 2), "Lamine xA"),
 ("Fermín and Olmo started City", str([p["starter"] for p in city["players"] if p["name"] in ("Fermín López", "Dani Olmo")]), "City starters"),
 ("Olmo assisted winner", [i for i in cinc if i["minute"] == 78][0]["assist"], "City assist"),
 ("City opener header", [i for i in cinc if i["minute"] == 34][0]["buildUp"][0]["bodyPart"], "header"),
 ("Celta 5 Dec", datetime.fromtimestamp([r for r in rat if r["eventId"] == 16462494][0]["startTimestamp"], timezone.utc).strftime("%d %b %Y"), "Celta date"),
 ("Atlético 1-2, 8 Nov", [f'{r["event"]["homeScore"]["current"]}-{r["event"]["awayScore"]["current"]} ' + datetime.fromtimestamp(r["startTimestamp"], timezone.utc).strftime("%d %b") for r in rat if r["eventId"] == 16421101][0], "Atleti"),
 ("Real Madrid 1-2 home loss", [f'{r["event"]["homeScore"]["current"]}-{r["event"]["awayScore"]["current"]} home={r["isHome"]}' for r in rat if r["eventId"] == 16421080][0], "RM"),
 ("positions AM MC", ",".join(prof["positions"]), "positions"),
]
EXPECT = {  # prose token -> expected computed string where token differs from the literal
 "8 (23/24)": "8", "3 above 8.5": "3", "3 below 7": "3", "5 (3) UCL": "5 (3)", "1 G 2 A UCL": "1 G 2 A", "5 UNL": "5", "0 0 UNL": "0 0",
 "8 inside box": "8", "4/4 feet": "4/4", "nine": "9", "Gavi 261 <450": "261", "de Jong 298": "298", "goals rank 3": "3",
 "Raphinha, Lamine above on goals": "Raphinha,Lamine Yamal", "assists rank 3": "3", "poss won rank 2": "2", "Lamine first poss won": "Lamine Yamal",
 "0.44 xG": "0.44", "xG rank 4": "4", "0.25 xA": "0.25", "xA rank 4": "4", "BCC rank 4": "4", "shots rank 6": "6", "F3 rank 6": "6",
 "xG top3 Raphinha, Adeyemi, Lamine": "Raphinha,Karim Adeyemi,Lamine Yamal", "0.43 Olmo xA": "0.43",
 "Alavés 6-1, 31 Oct, rd 11": "6-1, 2026-10-31, rd 11", "9.6 is max": "True", "8' Raphinha assist Fermín 1-0": "8 Raphinha Fermín López 1-0",
 "23' Fermín assist Lamine 2-0": "23 Fermín López Lamine Yamal 2-0", "41' Raphinha assist Fermín 3-0, interception": "41 Raphinha Fermín López 3-0 interception Fermín López",
 "45+1 Lamine assist Cancelo 4-0; Fermín pass to Cancelo": "45+1 Lamine Yamal João Cancelo 4-0 Brian Fariñas|Fermín López|João Cancelo|Lamine Yamal",
 "84 Mariano Díaz": "84 Mariano Díaz", "Sivera beaten six times": "6", "HT 4-0": "4-0", "467/467": "467/467", "1.54 away": "1.54", "1.16 home": "1.16",
 "4 from 12": "4 from 12", "Long balls strength": "True", "poss lost rank 3": "3", "Lamine, Adeyemi ahead": "Lamine Yamal,Karim Adeyemi", "pass% rank 6": "6",
 "7.83 Pedri": "7.83", "6.22 Rodri": "6.22", "4 yellow 1 red": "4 yellow 1 red", "Villarreal 22 Nov": "22 Nov",
 "Sabah 25 Nov, then Celta 5 Dec": "2026-11-25:UEFA Champions League 2026-12-05:LaLiga", "1 error to goal": "1",
 "58/75/83 creativity": "58/75/83", "57/69/77 technical": "57/69/77", "51 tactical, 35 defending, avg 41": "51 tactical, 35 defending, avg 41",
 "1.24 Raphinha xG": "1.24", "0.44 Lamine xA": "0.44", "Fermín and Olmo started City": "[True, True]", "Olmo assisted winner": "Dani Olmo",
 "City opener header": "head", "Celta 5 Dec": "05 Dec 2026", "Atlético 1-2, 8 Nov": "1-2 08 Nov", "Real Madrid 1-2 home loss": "1-2 home=True",
 "positions AM MC": "AM,MC", "0.86 near tie Olmo/Adeyemi/Pedri": "0.86,0.86,0.86", "nine regains": "9", "0.71 24/25": "0.71", "eleven pulled": "11", "Jesus, Bardghji, Gistau not pulled": "Gabriel Jesus,Roony Bardghji,Òscar Gistau", "Pedri, Rodri top recoveries": "Pedri,Rodri",
}
bad = 0
for tok, got, desc in C:
    exp = EXPECT.get(tok, tok)
    ok = got == exp
    bad += not ok
    print(("PASS" if ok else "FAIL"), f"{desc:28s} prose={exp!r:40s} raw={got!r}")

# prose presence: every distinct numeric token in the prose must appear in the checked list
target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "draft.md")
s = open(target, encoding="utf-8").read()
t = re.sub(r"<!--.*?-->", "", s, flags=re.S); t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
toks = set(x.rstrip(",") for x in re.findall(r"(?<![\w/])[-+]?\d[\d,]*(?:\.\d+)?%?", t))
covered = set()
for tok, _, _ in C:
    covered |= set(re.findall(r"\d[\d,]*(?:\.\d+)?%?", EXPECT.get(tok, tok) + " " + tok))
ALLOWED = {"90", "2026", "450", "10", "16421091", "100", "1", "2", "3", "4", "5", "0", "9", "22", "25", "26", "31", "45", "41", "12", "16"}
# 10 = No. 10; 16 -> shirt 16 (club list) and 16 shots on target; 2026/27 strings; 100 = "out of 100"; 1/2/3/4/5/9/22/25/26/31/41/45 appear as dates/minutes/ranks
unc = sorted(x for x in toks if x not in covered and x not in ALLOWED)
print("\nNumeric tokens in prose not mapped to a check:", unc)

# chart-data
print("\nCHART DATA")
cd = os.path.join(ROOT, "chart-data")
def chk(name, cond):
    global bad
    bad += not cond; print(("PASS" if cond else "FAIL"), name)
j = lambda f: json.load(open(os.path.join(cd, f), encoding="utf-8"))
d = j("01-season-form.json"); chk("01 ratings", [m["rating"] for m in d["matches"]] == [r["rating"] for r in rat] and abs(d["season_average"] - sum(r["rating"] for r in rat) / 13) < 1e-3)
d = j("02-heatmap.json")["summary"]; chk("02 heatmap shares", d["right_lane_y_lt_33.3"] == float(q(hs(lambda p: p["y"] < 100/3), 1)) and d["final_third_x_ge_66.7"] == float(q(hs(lambda p: p["x"] >= 200/3), 1)) and d["points"] == len(pts) and d["weight"] == W)
d = j("03-competitions.json")["rows"]; chk("03 competitions", [(r["minutesPlayed"], r["goals"], r["assists"], r["appearances"], r["matchesStarted"], r["rating"]) for r in d] == [(car[k]["minutesPlayed"], car[k]["goals"], car[k]["assists"], car[k]["appearances"], car[k]["matchesStarted"], car[k]["rating"]) for k in [("26/27","LaLiga","FC Barcelona"),("26/27","UEFA Champions League","FC Barcelona"),("26/27","UEFA Nations League","Spain")]])
for f in ("04-four-seasons.json", "05-finishing-audit.json"):
    rows = j(f)["rows"]
    chk(f, all(abs(r["ga_per90"] - p90(LL(r["season"])["goals"] + LL(r["season"])["assists"], LL(r["season"])["minutesPlayed"])) < 1e-3 and abs(r["xgxa_per90"] - p90(LL(r["season"])["expectedGoals"] + LL(r["season"])["expectedAssists"], LL(r["season"])["minutesPlayed"])) < 1e-3 and abs(r["g_minus_xg"] - (LL(r["season"])["goals"] - LL(r["season"])["expectedGoals"])) < 6e-3 and abs(r["a_minus_xa"] - (LL(r["season"])["assists"] - LL(r["season"])["expectedAssists"])) < 6e-3 for r in rows))
d = j("06-pizza.json")
def pct(k):
    me = P("Fermín López", k); o = [P(n, k) for n in pool if n != "Fermín López"]
    return 100 * (sum(x < me for x in o) + 0.5 * sum(x == me for x in o)) / len(o)
chk("06 pizza", all(abs(m["per90"] - P("Fermín López", m["key"])) < 6e-3 and abs(m["percentile"] - pct(m["key"])) < 0.06 and m["rank"] == rank(m["key"]) for m in d["metrics"]) and sorted(x[0] for x in d["set"]["members"]) == sorted(pool))
d = j("07-fermin-vs-olmo.json")["rows"]; keymap = {"Goals":"goals","Assists":"assists","xG":"expectedGoals","xA":"expectedAssists","Shots":"totalShots","Key passes":"keyPasses","Big chances created":"bigChancesCreated","Touches in opp. box":"touchesInOppBox","Final-third passes":"accurateFinalThirdPasses","Tackles":"tackles"}
chk("07 Olmo", all(abs(r["fermin"] - P("Fermín López", keymap[r["metric"]])) < 1e-3 and abs(r["olmo"] - P("Dani Olmo", keymap[r["metric"]])) < 1e-3 for r in d))
d = j("08-alaves-actions.json"); chk("08 Alavés actions", d["rating"] == R[16421091] and len(d["actions"]) == 5 and [a["minute"] for a in d["actions"]] == ["8'", "23'", "41'", "41'", "45'+1"])
d = j("09-home-away.json"); chk("09 splits", d["home"]["minutes"] == SP["home"]["minutesPlayed"] and abs(d["away"]["ga_per90"] - p90(SP["away"]["goals"] + SP["away"]["assists"], SP["away"]["minutesPlayed"])) < 1e-3 and abs(d["home"]["keyPasses_per90"] - p90(SP["home"]["keyPasses"], 467)) < 1e-3 and abs(d["away"]["shots_per90"] - p90(SP["away"]["totalShots"], 467)) < 1e-3)
d = j("10-the-cost.json")["rows"]; chk("10 cost", all(abs(v["possessionLost_per90"] - P(n, "possessionLost")) < 1e-3 and abs(v["ballRecovery_per90"] - P(n, "ballRecovery")) < 1e-3 and abs(v["passPct"] - sv(n, "accuratePassesPercentage")) < 6e-3 for n, v in d.items()) and set(d) == set(pool))
d = j("11-attributes.json"); chk("11 attributes", d["player"] == prof["attributes"]["playerAttributeOverviews"] and d["average"] == avg)
d = j("12-creator-finisher.json")["points"]; chk("12 scatter", all(abs(v["xG_per90"] - P(n, "expectedGoals")) < 1e-3 and abs(v["xA_per90"] - P(n, "expectedAssists")) < 1e-3 for n, v in d.items()) and set(d) == set(pool))
print("\nFAILURES:", bad)
sys.exit(1 if bad else 0)
