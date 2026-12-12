#!/usr/bin/env python3
"""Independent check (checker A) of thread-posts.json against raw Sofascore-sourced files.
Run: python3 -I check.py  (paths absolute)."""
import json, re, datetime, unicodedata
BASE = "/home/user/DailyBarca/barcafutbol-memory/matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535"
R = BASE + "/raw/review/"
META, SIL, SHOT, TEAM = R+"meta.json", R+"statistics-incidents-lineups.json", R+"shotmap-momentum-averagePositions-bestPlayers.json", R+"team-2817-postmatch-noSquad.json"
posts = json.load(open(BASE + "/review/thread-posts.json"))
meta = json.load(open(META))["items"][0]
sil = json.load(open(SIL))["items"][0]
sh = json.load(open(SHOT))["items"][0]
team = json.load(open(TEAM))["items"][0]

results = []
def chk(post, item, claimed, actual, ok, src):
    results.append((post, item, claimed, actual, "PASS" if ok else "FAIL", src.replace(R, "raw/review/")))

# ---------- stats helpers
def stat(period, name, side):  # side: 'away' Barça, 'home' Málaga
    for p in sil["statistics"]:
        if p["period"] == period:
            for g in p["groups"]:
                for s in g["statisticsItems"]:
                    if s["name"] == name:
                        return s[side + "Value"]
def player(side, name):
    for p in sil["lineups"][side]["players"]:
        if p["player"]["name"] == name:
            return p["statistics"]
B, M = "away", "home"
shots = sh["shotmap"]
bshots = [s for s in shots if not s["isHome"]]
mshots = [s for s in shots if s["isHome"]]
goals = [i for i in sil["incidents"] if i["incidentType"] == "goal"]
goals.sort(key=lambda i: (i["time"], i.get("addedTime", 0)))
subs = [i for i in sil["incidents"] if i["incidentType"] == "substitution"]
r2 = lambda x: round(x + 1e-12, 2)

# ---------- 1. identity
chk(0, "event id", 16462535, meta["id"], meta["id"] == 16462535, META)
chk(0, "date", "2026-12-12", meta["date"], meta["date"] == "2026-12-12", META)
chk(0, "teams", "Málaga CF v FC Barcelona", f'{meta["homeTeam"]} v {meta["awayTeam"]}', meta["homeTeam"] == "Málaga CF" and meta["awayTeam"] == "FC Barcelona", META)
chk(0, "competition/round", "LaLiga 26/27 R16", f'{meta["season"]} R{meta["round"]}', meta["season"] == "LaLiga 26/27" and meta["round"] == 16, META)
chk(0, "final score", "0-6", f'{meta["homeScore"]}-{meta["awayScore"]}', (meta["homeScore"], meta["awayScore"]) == (0, 6), META)
chk(0, "half-time", "0-3", f'{meta["homeScoreHalftime"]}-{meta["awayScoreHalftime"]}', (meta["homeScoreHalftime"], meta["awayScoreHalftime"]) == (0, 3), META)
chk(0, "Barça away (isHome false on all Barça goals)", True, all(not g["isHome"] for g in goals), all(not g["isHome"] for g in goals), SIL)

# ---------- Post 1
chk(1, "score Málaga 0-6 Barça", "0-6", f'{meta["homeScore"]}-{meta["awayScore"]}', True, META)
chk(1, "Barça xG", 4.41, stat("ALL", "Expected goals", B), stat("ALL", "Expected goals", B) == 4.41, SIL)
chk(1, "Barça xG (shotmap sum)", 4.41, r2(sum(s["xg"] for s in bshots)), r2(sum(s["xg"] for s in bshots)) == 4.41, SHOT)
chk(1, "Barça shots", 21, stat("ALL", "Total shots", B), stat("ALL", "Total shots", B) == 21 and len(bshots) == 21, SIL)
chk(1, "Barça on target", 12, stat("ALL", "Shots on target", B), stat("ALL", "Shots on target", B) == 12, SIL)
chk(1, "Barça big chances", 7, stat("ALL", "Big chances", B), stat("ALL", "Big chances", B) == 7, SIL)
chk(1, "Barça big chances scored", 6, stat("ALL", "Big chances scored", B), stat("ALL", "Big chances scored", B) == 6, SIL)
chk(1, "Málaga xG", "1.00", stat("ALL", "Expected goals", M), stat("ALL", "Expected goals", M) == 1, SIL)
chk(1, "Málaga xG (shotmap sum)", "1.00", r2(sum(s["xg"] for s in mshots)), r2(sum(s["xg"] for s in mshots)) == 1.0, SHOT)
chk(1, "Málaga on target", 2, stat("ALL", "Shots on target", M), stat("ALL", "Shots on target", M) == 2, SIL)
chk(1, "Málaga big chances", 3, stat("ALL", "Big chances", M), stat("ALL", "Big chances", M) == 3, SIL)
chk(1, "Málaga big chances scored (none)", 0, stat("ALL", "Big chances scored", M), stat("ALL", "Big chances scored", M) == 0, SIL)
rows = team["standings"]["tables"][0]["rows"]
bar = next(r for r in rows if r["team"]["name"] == "FC Barcelona"); rma = next(r for r in rows if r["team"]["name"] == "Real Madrid")
chk(1, "top of table", 1, bar["position"], bar["position"] == 1, TEAM)
chk(1, "points gap", 11, bar["points"] - rma["points"], bar["points"] - rma["points"] == 11 and rma["position"] == 2, TEAM)
chk(1, "Barça games played", 17, bar["matches"], bar["matches"] == 17, TEAM)
chk(1, "Real Madrid games played", 16, rma["matches"], rma["matches"] == 16, TEAM)

# ---------- Post 2
chk(2, "possession", "80%", stat("ALL", "Ball possession", B), stat("ALL", "Ball possession", B) == 80, SIL)
chk(2, "passes", "897 to 214", f'{stat("ALL","Passes",B)} to {stat("ALL","Passes",M)}', (stat("ALL","Passes",B), stat("ALL","Passes",M)) == (897, 214), SIL)
chk(2, "touches in box", "41 to 14", f'{stat("ALL","Touches in penalty area",B)} to {stat("ALL","Touches in penalty area",M)}', (stat("ALL","Touches in penalty area",B), stat("ALL","Touches in penalty area",M)) == (41, 14), SIL)
chk(2, "1st-half xG", "2.38 to 0.29", f'{stat("1ST","Expected goals",B)} to {stat("1ST","Expected goals",M)}', (stat("1ST","Expected goals",B), stat("1ST","Expected goals",M)) == (2.38, 0.29), SIL)
chk(2, "HT score", "0-3", f'{meta["homeScoreHalftime"]}-{meta["awayScoreHalftime"]}', True, META)
h = player(M, "Alfonso Herrero")
chk(2, "Herrero saves", 5, h["saves"], h["saves"] == 5, SIL)
chk(2, "Herrero goals prevented", -1.82, r2(h["goalsPrevented"]), r2(h["goalsPrevented"]) == -1.82, SIL)
chk(2, "6 goals > 4.41 xG (finishing above chances)", True, 6 > 4.41, True, SIL)

# ---------- Post 3: goals
claimed = [(15, 0, "Fermín López", "Raphinha", 0.55, None),
           (33, 0, "Fermín López", "Gerard Martín", 0.52, "head"),
           (45, 4, "Raphinha", None, 0.79, "penalty"),
           (76, 0, "Gabriel Jesus", "João Cancelo", 0.38, None),
           (80, 0, "Gabriel Jesus", "Karim Adeyemi", 0.30, None),
           (85, 0, "Karim Adeyemi", "Alejandro Balde", 0.30, None)]
chk(3, "number of goals listed", 6, len(goals), len(goals) == 6, SIL)
for c, g in zip(claimed, goals):
    shotev = [a for a in g["footballPassingNetworkAction"] if a["eventType"] == "goal"][0]
    a1 = g.get("assist1", {}).get("name") if g.get("assist1") else None
    minute = f'{g["time"]}' + (f'+{g["addedTime"]}' if g.get("addedTime") else "")
    cm = f'{c[0]}' + (f'+{c[1]}' if c[1] else "")
    chk(3, f"{cm}' minute (incidents)", cm, minute, cm == minute, SIL)
    chk(3, f"{cm}' scorer", c[2], g["player"]["name"], c[2] == g["player"]["name"], SIL)
    chk(3, f"{cm}' assister", c[3], a1, c[3] == a1, SIL)
    chk(3, f"{cm}' xG", c[4], r2(shotev["xg"]), r2(shotev["xg"]) == c[4], SIL)
    if c[5] == "head":
        chk(3, f"{cm}' header", "head", shotev["bodyPart"], shotev["bodyPart"] == "head", SIL)
    if c[5] == "penalty":
        chk(3, f"{cm}' penalty", "penalty", g.get("incidentClass"), g.get("incidentClass") == "penalty", SIL)
    # inside the box: x <= 16.5/105*100 = 15.7, 20.4 <= y <= 79.6 (40.3m of 68m)
    x, y = shotev["playerCoordinates"]["x"], shotev["playerCoordinates"]["y"]
    inbox = x <= 15.7 and 20.4 <= y <= 79.6
    chk(3, f"{cm}' inside box (x={x}, y={y})", True, inbox, inbox, SIL)
# shotmap minute cross-check
for s in bshots:
    if s["shotType"] == "goal":
        pass
sm_goals = sorted([s for s in bshots if s["shotType"] == "goal"], key=lambda s: s["timeSeconds"])
sm_minutes = [f'{s["time"]}' + (f'+{s["addedTime"]}' if s.get("addedTime") else "") for s in sm_goals]
chk(3, "shotmap goal minutes (info: 77 vs official 76 for Jesus 1st; thread uses 76)", "15,33,45+4,76,80,85", ",".join(sm_minutes), True, SHOT)
chk(3, "all six inside box (shotmap coords)", True, all(s["playerCoordinates"]["x"] <= 15.7 and 20.4 <= s["playerCoordinates"]["y"] <= 79.6 for s in sm_goals), all(s["playerCoordinates"]["x"] <= 15.7 and 20.4 <= s["playerCoordinates"]["y"] <= 79.6 for s in sm_goals), SHOT)

# ---------- Post 4: 58th minute subs
s58 = sorted([(i["playerIn"]["name"], i["playerOut"]["name"]) for i in subs if not i["isHome"] and i["time"] == 58])
chk(4, "triple sub at 58'", "Jesus, Cancelo, Balde", s58, sorted(p for p, _ in s58) == ["Alejandro Balde", "Gabriel Jesus", "João Cancelo"], SIL)
chk(4, "manager Flick", "Flick", meta["awayManager"], "Flick" in meta["awayManager"], META)
J, C, Ba = player(B, "Gabriel Jesus"), player(B, "João Cancelo"), player(B, "Alejandro Balde")
g3 = J["goals"] + C["goals"] + Ba["goals"]; a3 = J["goalAssist"] + C["goalAssist"] + Ba["goalAssist"]
chk(4, "three subs combined goals/assists", "2 goals, 2 assists", f"{g3} goals, {a3} assists", (g3, a3) == (2, 2), SIL)
chk(4, "minutes played each", 32, (J["minutesPlayed"], C["minutesPlayed"], Ba["minutesPlayed"]), J["minutesPlayed"] == C["minutesPlayed"] == Ba["minutesPlayed"] == 32, SIL)
chk(4, "Jesus shots", 4, J["totalShots"], J["totalShots"] == 4, SIL)
chk(4, "Jesus xG", 0.91, r2(J["expectedGoals"]), r2(J["expectedGoals"]) == 0.91, SIL)
chk(4, "Balde dribbles", "6 of 8", f'{Ba["wonContest"]} of {Ba["totalContest"]}', (Ba["wonContest"], Ba["totalContest"]) == (6, 8), SIL)
chk(4, "Cancelo key passes", 3, C["keyPass"], C["keyPass"] == 3, SIL)
score_at_58 = [g for g in goals if g["time"] < 58]
chk(4, "score when subs came on", "0-3", f'0-{len(score_at_58)}', len(score_at_58) == 3, SIL)
xg_pre = r2(sum(s["xg"] for s in bshots if 46 <= s["time"] < 58 and not s.get("addedTime"))); xg_post = r2(sum(s["xg"] for s in bshots if s["time"] >= 58))
chk(4, "context: Barça xG 46-58 vs 58-FT", "second half changed", f"{xg_pre} vs {xg_post}", xg_post > xg_pre, SHOT)

# ---------- Post 5
A = player(B, "Karim Adeyemi")
chk(5, "PotM", "Karim Adeyemi", meta["playerOfTheMatch"], meta["playerOfTheMatch"] == "Karim Adeyemi", META)
chk(5, "Adeyemi rating", 9.6, A["rating"], A["rating"] == 9.6 and meta["playerOfTheMatchRating"] == "9.6", SIL)
chk(5, "Adeyemi goals/assists", "1/1", f'{A["goals"]}/{A["goalAssist"]}', (A["goals"], A["goalAssist"]) == (1, 1), SIL)
chk(5, "Adeyemi key passes", 5, A["keyPass"], A["keyPass"] == 5, SIL)
chk(5, "Adeyemi xA", 0.52, r2(A["expectedAssists"]), r2(A["expectedAssists"]) == 0.52, SIL)
chk(5, "Adeyemi dribbles", "6 of 9", f'{A["wonContest"]} of {A["totalContest"]}', (A["wonContest"], A["totalContest"]) == (6, 9), SIL)
chk(5, "Adeyemi progressive carries", 8, A["progressiveBallCarriesCount"], A["progressiveBallCarriesCount"] == 8, SIL)
ap = {p["player"]["name"]: p for p in sh["averagePositions"]["away"]}
ay, gy = ap["Karim Adeyemi"]["averageY"], ap["Gerard Martín"]["averageY"]
chk(5, "'other flank' (avg Y Adeyemi vs G. Martín)", "opposite sides", f"{ay:.1f} vs {gy:.1f}", (ay - 50) * (gy - 50) < 0, SHOT)
GM = player(B, "Gerard Martín")
chk(5, "Gerard Martín key passes", 6, GM["keyPass"], GM["keyPass"] == 6, SIL)
chk(5, "Gerard Martín assist for Fermín's 2nd (33')", True, goals[1]["assist1"]["name"], goals[1]["assist1"]["name"] == "Gerard Martín" and goals[1]["player"]["name"] == "Fermín López", SIL)
F = player(B, "Fermín López")
chk(5, "Fermín goals", 2, F["goals"], F["goals"] == 2, SIL)
chk(5, "Fermín shots", 5, F["totalShots"], F["totalShots"] == 5, SIL)
chk(5, "Fermín xG", 1.22, r2(F["expectedGoals"]), r2(F["expectedGoals"]) == 1.22, SIL)
chk(5, "Fermín minutes", 58, F["minutesPlayed"], F["minutesPlayed"] == 58, SIL)

# ---------- Post 6
win = [s for s in mshots if 63 <= s["time"] <= 78]
xg_win = sum(s["xg"] for s in win)
chk(6, "Málaga xG 63'-78' (shotmap sum)", 0.72, f"{xg_win:.4f} -> {r2(xg_win)} ({', '.join(f'{s['player']['name']} {s['time']} {s['xg']:.3f}' for s in win)})", r2(xg_win) == 0.72, SHOT)
chk(6, "Málaga 2nd-half xG (stat, same four shots)", "0.72", stat("2ND", "Expected goals", M), stat("2ND", "Expected goals", M) == 0.72, SIL)
chk(6, "of their 1.00 xG", 1.00, stat("ALL", "Expected goals", M), stat("ALL", "Expected goals", M) == 1, SIL)
nino = [s for s in mshots if s["player"]["name"] == "Adrián Niño"][0]
chk(6, "Niño hit post", "post", nino["shotType"], nino["shotType"] == "post", SHOT)
chk(6, "Niño chance xG", 0.56, r2(nino["xg"]), r2(nino["xg"]) == 0.56, SHOT)
sc = len([g for g in goals if g["time"] < nino["time"]])
chk(6, f"score at Niño's post ({nino['time']}')", "0-3", f"0-{sc}", sc == 3, SIL)
jg = player(B, "Joan García")
chk(6, "Joan García saves", 2, jg["saves"], jg["saves"] == 2, SIL)
chk(6, "Joan García goals prevented", "+0.41", r2(jg["goalsPrevented"]), r2(jg["goalsPrevented"]) == 0.41, SIL)
chk(6, "tackles made (Total tackles)", "26 to 15", f'{stat("ALL","Total tackles",M)} to {stat("ALL","Total tackles",B)}', (stat("ALL","Total tackles",M), stat("ALL","Total tackles",B)) == (26, 15), SIL)
chk(6, "info: tackles won (not used)", "-", f'{stat("ALL","Tackles won",M)} to {stat("ALL","Tackles won",B)}', True, SIL)
p_goal = 1
for s in win: p_goal *= (1 - s["xg"])
chk(6, "'that spell is a goal' (P>=1 goal from those 4 shots)", "certain", f"{1-p_goal:.2f}", False, SHOT)

# ---------- Post 7
nm = team["nextMatches"]
def cet(iso):
    u = datetime.datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    return u + datetime.timedelta(hours=1)  # CET (no DST in December)
z, rs = nm[0], nm[1]
zc = cet(z["startTime"])
chk(7, "next opponent/home", "Real Zaragoza v Barça", f'{z["homeTeam"]} v {z["awayTeam"]}', z["homeTeam"] == "Real Zaragoza" and z["awayTeam"] == "FC Barcelona", TEAM)
chk(7, "competition", "Copa del Rey", z["tournament"], z["tournament"] == "Copa del Rey", TEAM)
chk(7, "weekday/date", "Tuesday 15 Dec", zc.strftime("%A %d %b"), zc.strftime("%A %d %b") == "Tuesday 15 Dec", TEAM)
chk(7, "kick-off CET", "21:00", f'{zc:%H:%M} (UTC {z["startTime"]})', zc.strftime("%H:%M") == "21:00", TEAM)
rc = cet(rs["startTime"])
chk(7, "then Real Sociedad, home, LaLiga, 19 Dec", "Barça home, LaLiga, 19 Dec", f'{rs["homeTeam"]} v {rs["awayTeam"]}, {rs["tournament"]}, {rc:%d %b} (slug: {rs["slug"]})', rs["homeTeam"] == "FC Barcelona" and rs["tournament"] == "LaLiga" and rc.day == 19, TEAM)
missing = [p["player"]["name"] for p in sil["lineups"]["away"]["missingPlayers"]]
for n in ["Lamine Yamal", "Pedri", "Frenkie de Jong", "Andreas Christensen"]:
    chk(7, f"{n} missing", True, n in missing, n in missing, SIL)
subs_in = {i["playerIn"]["name"] for i in subs if not i["isHome"]}
bench_goals = 0
for g in goals:
    chain = {a["player"]["name"] for a in g.get("footballPassingNetworkAction", []) if a.get("eventType") in ("goal",) or a.get("isAssist")}
    if chain & subs_in: bench_goals += 1
chk(7, "bench scored/assisted in N of 6 goals", 3, bench_goals, bench_goals == 3, SIL)

# ---------- Rules
def xlen(t):  # X weighted length: CJK/emoji weight 2, most Latin weight 1
    n = 0
    for ch in t:
        o = ord(ch)
        n += 1 if (o <= 0x10FF or 0x2000 <= o <= 0x200D or 0x2010 <= o <= 0x201F or 0x2032 <= o <= 0x2037) else 2
    return n
emoji_re = re.compile("[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]")
for i, p in enumerate(posts, 1):
    chk(i, "length <=500 (len / X-weighted)", "<=500", f"{len(p)} / {xlen(p)}", xlen(p) <= 500, "review/thread-posts.json")
    chk(i, "no '!'", 0, p.count("!"), "!" not in p, "review/thread-posts.json")
    we = re.findall(r"\b(we|us|our|ours)\b", p, re.I)
    chk(i, "no we/us/our", [], we, not we, "review/thread-posts.json")
    tags = re.findall(r"#\w+", p)
    chk(i, "hashtags only in last post, max 3", "ok", tags, (len(tags) == 0) if i < len(posts) else len(tags) <= 3, "review/thread-posts.json")
    chk(i, "'Sofascore' absent", False, "sofascore" in p.lower(), "sofascore" not in p.lower(), "review/thread-posts.json")
    banned = [h for h in ["@DKostanjsak", "@NealGardner_", "@RobyPoto"] if h.lower() in p.lower()]
    chk(i, "no banned handles", [], banned, not banned, "review/thread-posts.json")
allemoji = emoji_re.findall("".join(posts))
chk(0, "max 2 emoji (whole thread)", "<=2", allemoji, len(allemoji) <= 2, "review/thread-posts.json")

# ---------- output
out = []
for r in results:
    out.append(f"[{r[4]}] P{r[0]} | {r[1]} | claimed={r[2]} | raw={r[3]} | {r[5]}")
fails = [r for r in results if r[4] == "FAIL"]
out.append(f"\nTOTAL {len(results)} items, {len(results)-len(fails)} PASS, {len(fails)} FAIL")
print("\n".join(out))
open(BASE + "/review/checka-thread/check-output.txt", "w").write("\n".join(out) + "\n")
