"""Build every chart for Espanyol v Barcelona (LaLiga 26/27, round 18, event 16462582) from raw/*.json.
Run: python3 preview/chart-lib/build_charts.py [NN ...]. Every derived number is computed here; formula stored in chart-data."""
import json, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import preview_charts as pc, esp_charts as ec
from pv import BARCA, BARCA_TXT, TEXT, hu
M = os.path.abspath(os.path.join(HERE, "..", "..")); RAW = M + "/raw/"
OUT, OUTX, DAT = (os.path.join(M, "preview", d) for d in ("charts", "charts-x", "chart-data"))
ONLY = set(sys.argv[1:]); X169 = (12, 6.75); E, B = 2814, 2817
run = lambda n: not ONLY or n in ONLY
items = lambda f: json.load(open(RAW + f))["items"]
P = lambda n, s: (f"{OUT}/{n}-{s}.png", f"{DAT}/{n}-{s}.json")
SH = {"FC Barcelona": "Barça", "Atlético Madrid": "Atlético", "Deportivo de A Coruña": "Deportivo", "Deportivo Alavés": "Alavés",
      "Real Racing Club": "Racing", "Athletic Club": "Athletic", "Levante UD": "Levante", "Málaga CF": "Málaga"}
MON = "x Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
def dmy(s, y=False):
    a, b, c = s[:10].split("-"); return f"{int(c)} {MON[int(b)]}" + (f" {a}" if y else "")
SEAS = {t: items(f"team-{t}-seasonStatistics-squad.json")[0]["seasonStatistics"] for t in (E, B)}
PL = {}
for t in (E, B):
    for p in items(f"team-{t}-playerStatistics.json")[0]["playerStatistics"]: PL[p["player"]["name"]] = (p["statistics"], t, p["player"])
S = lambda n: PL[n][0]
p90 = lambda n, k: (S(n).get(k) or 0) * 90 / S(n)["minutesPlayed"]
SRC = "raw/team-2814|2817-playerStatistics.json:items[0].playerStatistics[player.name].statistics"
# all Espanyol finished matches, from raw
MT = {}
for f in sorted(glob.glob(RAW + "match*.json")):
    for i in json.load(open(f))["items"]:
        if i.get("statusType") == "finished" and "statistics" in i and "homeManager" in i and i["season"] != "LaLiga 25/26" and "Espanyol" in (i["homeTeam"], i["awayTeam"]):
            MT[i["id"]] = i
def st(i, k):
    h = i["homeTeam"] == "Espanyol"
    for p in i["statistics"]:
        if p["period"] == "ALL":
            for g in p["groups"]:
                for s in g["statisticsItems"]:
                    if s["key"] == k: return (s["homeValue"], s["awayValue"]) if h else (s["awayValue"], s["homeValue"])
LG = sorted([m for m in MT.values() if m["tournament"] == "LaLiga"], key=lambda m: m["date"]); assert len(LG) == 17
def gl(i): return (i["homeScore"], i["awayScore"]) if i["homeTeam"] == "Espanyol" else (i["awayScore"], i["homeScore"])

if run("01"):
    tb = next(t for t in items("teams-standings-lastMatches.json")[0]["standings"]["tables"] if t["type"] == "total"); rows, fr = [], None
    for r in tb["rows"]:
        rel = (r.get("promotion") or {}).get("text") == "Relegation"; z = rel and fr is None
        if z: fr = r["position"]
        i = r["team"]["id"]
        rows.append(dict(pos=r["position"], team=SH.get(r["team"]["name"], r["team"]["name"]), p=r["matches"], w=r["wins"], d=r["draws"], l=r["losses"], gf=r["scoresFor"], ga=r["scoresAgainst"],
                         gd=r["scoreDiffFormatted"], pts=r["points"], xg=r["expectedGoals"], xga=r["expectedGoalsAgainst"], hl="barca" if i == B else "espanyol" if i == E else None, zone_top=z))
    g = {r["team"]: r for r in rows}; lead = rows[0]["pts"] - rows[1]["pts"]; gap = g["Barça"]["pts"] - g["Espanyol"]["pts"]; saf = g["Espanyol"]["pts"] - rows[fr - 1]["pts"]
    png, dj = P("01", "laliga-table")
    ec.league_table(rows, png, "FIRST AGAINST TENTH", f"Barça lead by {lead}; Espanyol are {saf} points above the relegation places", "LaLiga 26/27 · table before the derby · Barça have played 18 games, Espanyol 17",
        data=dict(source="raw/teams-standings-lastMatches.json standings total", rows=rows, derived=dict(lead=lead, gap=gap, espanyol_above_18th=saf)), data_path=dj, note="Dashed red line: relegation places (18-20). xG and xGA are season totals.")

if run("02"):
    A = [m for m in LG if m["homeManager" if m["homeTeam"] == "Espanyol" else "awayManager"] == "Manolo Gonzalez"]
    Z = [m for m in LG if m["date"] >= "2026-11-07"]; assert (len(A), len(Z)) == (10, 6)
    def agg(ms):
        n = len(ms); s = lambda k, j: sum(st(m, k)[j] for m in ms) / n
        g = [gl(m) for m in ms]; pts = sum(3 if a > b else a == b for a, b in g)
        return dict(n=n, points=pts, ppg=pts / n, gf=sum(a for a, b in g) / n, ga=sum(b for a, b in g) / n, xg=s("expectedGoals", 0), xga=s("expectedGoals", 1), sh=s("totalShotsOnGoal", 0), sha=s("totalShotsOnGoal", 1),
                    pos=s("ballPossession", 0), WDL=[sum(a > b for a, b in g), sum(a == b for a, b in g), sum(a < b for a, b in g)], ids=[m["id"] for m in ms])
    a, z = agg(A), agg(Z)
    rows = [("Points", z["ppg"], a["ppg"], "{:.2f}"), ("Goals scored", z["gf"], a["gf"], "{:.2f}"), ("Goals conceded", z["ga"], a["ga"], "{:.2f}"), ("xG", z["xg"], a["xg"], "{:.2f}"), ("xG conceded", z["xga"], a["xga"], "{:.2f}"),
            ("Shots", z["sh"], a["sh"], "{:.1f}"), ("Shots faced", z["sha"], a["sha"], "{:.1f}"), ("Possession %", z["pos"], a["pos"], "{:.1f}")]
    png, dj = P("02", "before-and-after")
    for path, sz in ((png, (11.5, 9.2)), (OUTX + "/x-02-before-and-after.png", X169)):
        pc.paired(rows, path, "TWO ESPANYOLS IN ONE SEASON", "Goals conceded fell by nearly two thirds; the chances conceded fell by a fifth", "LaLiga 26/27 · per game · González 10 games, Sarabia 6", (f"Eder Sarabia · {z['n']} games", f"Manolo González · {a['n']} games"),
              size=sz, data=dict(gonzalez=a, sarabia=z, formula="sum over match pages / games; Sarabia = 7 Nov onward (suspended v Deportivo, Jon López on the touchline)") if sz != X169 else None, data_path=dj if sz != X169 else None, note="Villarreal away (30 Oct, interim Sergio García) belongs to neither group." if sz != X169 else None)
    print("02", a, z, 1 - z["ga"] / a["ga"], 1 - z["xga"] / a["xga"])

if run("03"):
    games = []
    for m in LG[-7:]:
        h = m["homeTeam"] == "Espanyol"; o = m["awayTeam" if h else "homeTeam"]; x = st(m, "expectedGoals"); a, b = gl(m)
        games.append(dict(eventId=m["id"], esp_xg=x[0], opp_xg=x[1], gf=a, ga=b, label=f"{'v' if h else 'at'} {SH.get(o, o)}\n{dmy(m['date'])}\n{a}-{b}"))
    t = dict(xg=round(sum(g["esp_xg"] for g in games), 2), xga=round(sum(g["opp_xg"] for g in games), 2), gf=sum(g["gf"] for g in games), ga=sum(g["ga"] for g in games), clean=sum(g["ga"] == 0 for g in games))
    png, dj = P("03", "seven-unbeaten")
    ec.last3_xg(games, png, "SEVEN UNBEATEN, ONE GAME AT A TIME", f"{t['ga']} conceded from {t['xga']:.2f} xG · {t['clean']} clean sheets", "Espanyol · LaLiga 26/27 · rounds 11-17 · Espanyol's goals first", data=dict(games=games, totals=t), data_path=dj); print("03", t)

if run("04"):
    pan, dp = [], []
    for mid in (16462485, 16462529, 16462573):
        f = [json.load(open(x))["items"][0] for x in glob.glob(RAW + f"match-{mid}-lineups*")][0]; m = MT[mid]; h = m["homeTeam"] == "Espanyol"; sd = "home" if h else "away"
        stt = {p["player"]["id"]: p for p in f["lineups"][sd]["players"] if not p.get("substitute")}
        LAB = {"Alejandro Santiago Vargas": "Santiago", "Javier Hernández": "J. Hernández", "Roberto Fernández": "Roberto", "Marcos Fernández": "Marcos", "Omar El Hilali": "El Hilali", "Bryan Zaragoza": "Zaragoza"}
        pts = [dict(label=LAB.get(a["player"]["name"], a["player"]["name"].split()[-1]), x=a["averageX"], y=a["averageY"], shirt=stt[a["player"]["id"]]["shirtNumber"], starter=True) for a in f["averagePositions"][sd] if a["player"]["id"] in stt]
        assert len(pts) == 11; o = m["awayTeam" if h else "homeTeam"]; fm = f["lineups"][sd]["formation"]; a, b = gl(m)
        pan.append((f"{fm} · {'v' if h else 'at'} {SH.get(o, o)}, {dmy(m['date'])}\nEspanyol {a}-{b}", pts)); dp.append(dict(eventId=mid, formation=fm, players=pts))
    png, dj = P("04", "sarabia-shapes")
    ec.shapes_triple(pan, png, "THREE AT THE BACK, THREE GAMES RUNNING", "3-5-2 at Alavés, then 3-4-2-1 against Celta and at Valencia", "Espanyol starters' average positions · LaLiga 26/27 · rounds 15-17", data=dict(panels=dp, transform="across=(100-averageY)*.68; along=averageX*1.05"), data_path=dj,
        note="Starters only · average position from touches · overlapping markers nudged apart · attacking upward")

if run("05"):
    G = {t: [dict(minutes=f"{x['periodStart']}-{x['periodEnd']}", scored=x.get("scoredGoals", 0), conceded=x.get("concededGoals", 0)) for x in next(q for q in SEAS[t]["goalDistributions"] if q["type"] == "overall")["periods"]] for t in (E, B)}
    dv = dict(esp_conc_76=G[E][-1]["conceded"], esp_conc=sum(x["conceded"] for x in G[E]), barca_sc_76=G[B][-1]["scored"], barca_sc=sum(x["scored"] for x in G[B]), barca_conc_76=G[B][-1]["conceded"]); assert dv["esp_conc"] == 17 and dv["barca_sc"] == 71
    png, dj = P("05", "goal-timing")
    for path, sz in ((png, (12.5, 7.2)), (OUTX + "/x-05-goal-timing.png", X169)):
        pc.goal_timing([("Espanyol", pc.CITY_DK, G[E]), ("Barça", BARCA, G[B])], path, "WHEN THE GOALS COME", f"Espanyol concede {dv['esp_conc_76']} of {dv['esp_conc']} after the 75th minute; Barça score {dv['barca_sc_76']} of {dv['barca_sc']} there", "LaLiga 26/27 · goals by 15-minute block, added time included · Espanyol 17 games, Barça 18",
            size=sz, data=dict(espanyol=G[E], barca=G[B], derived=dv) if sz != X169 else None, data_path=dj if sz != X169 else None)

D = json.load(open(M + "/data.json")); DP = {p["name"]: p for t in ("espanyol", "barcelona") for p in D["players"][t]}
def pizza(nn, slug, name, spec, l1, l2, grp):
    p = DP[name]; assert p["laliga"]["minutesPlayed"] == S(name)["minutesPlayed"]
    met = [(l, hu("{:.2f}", p90(name, k)), p["percentile"][k]) for l, k in spec]; png, dj = P(nn, slug)
    n = p["percentile_set"].split("n=")[1].split(";")[0]
    ec.pizza(met, png, l1, l2, f"LaLiga 26/27 · per 90 · percentile among {n} {grp} with 600+ minutes", centre=f"{S(name)['minutesPlayed']}'", note="Values are per 90. The length of each slice is the percentile.",
             data=dict(rows=[dict(metric=k, p90=p90(name, k), total=S(name).get(k), percentile=p["percentile"][k]) for l, k in spec], set=p["percentile_set"]), data_path=dj)
if run("06"):
    s = S("Roberto Fernández")
    pizza("06", "roberto-pizza", "Roberto Fernández", [("Goals", "goals"), ("xG", "expectedGoals"), ("Shots", "totalShots"), ("Shots on\ntarget", "shotsOnTarget"), ("Aerials\nwon", "aerialDuelsWon"), ("Clearances", "clearances"), ("Tackles", "tackles"), ("Dribbles", "successfulDribbles"), ("Key\npasses", "keyPasses")],
          "ROBERTO FERNÁNDEZ", f"{s['goals']} of Espanyol's 19 league goals, from {s['expectedGoals']:.2f} xG", "strikers")

def matrix(nn, slug, names, cols, l1, l2, note, lab={}):
    unit = "per 90 unless marked" if any(c[3] for c in cols) else "per 90"
    rows = [f"{lab.get(n, n)} ({S(n)['minutesPlayed']}')" for n in names]; v = [[(S(n).get(k) or 0) if raw else p90(n, k) for _, k, _, raw in cols] for n in names]
    png, dj = P(nn, slug)
    pc.matrix(rows, [c[0] for c in cols], v, [[hu(c[2], x) for c, x in zip(cols, r)] for r in v], png, l1, l2, f"LaLiga 26/27 · {unit}, minutes in brackets", data=dict(rows=[dict(player=n, minutes=S(n)["minutesPlayed"], values=dict(zip([c[1] for c in cols], r)), raw={c[1]: S(n).get(c[1]) for c in cols}) for n, r in zip(names, v)], source=SRC), data_path=dj, note=note)
if run("07"):
    matrix("07", "espanyol-supply", ["Javier Hernández", "Bryan Zaragoza", "Edu Expósito", "Pere Milla"], [("Assists\n(total)", "assists", "{:.0f}", 1), ("Key passes\n(total)", "keyPasses", "{:.0f}", 1), ("Key passes", "keyPasses", "{:.2f}", 0), ("xA", "expectedAssists", "{:.2f}", 0), ("Big chances\ncreated", "bigChancesCreated", "{:.2f}", 0), ("Dribbles", "successfulDribbles", "{:.2f}", 0), ("Fouls\nwon", "wasFouled", "{:.2f}", 0), ("Tackles", "tackles", "{:.2f}", 0)],
           "WHO FEEDS ROBERTO", "Javi Hernández has the assists; Expósito, who had the most key passes, is out", "Shading is per column, darkest = lowest of the four. Pere Milla: 298 minutes, a small sample.", {"Javier Hernández": "Javi Hernández", "Edu Expósito": "Edu Expósito, out"})
if run("08"):
    N = ["Ángel Fortuño", "Joan García"]; f = lambda n, k: p90(n, k)
    rows = [("Save %", *[S(n)["savesPercentage"] for n in N], "{:.1f}"), ("Saves", *[f(n, "saves") for n in N], "{:.2f}"), ("Goals conceded", *[f(n, "goalsConceded") for n in N], "{:.2f}"), ("xG on target faced", *[f(n, "expectedGoalsOnTargetConceded") for n in N], "{:.2f}"), ("Goals prevented", *[f(n, "goalsPrevented") for n in N], "{:.2f}"), ("Runs out", *[f(n, "runsOut") for n in N], "{:.2f}")]
    png, dj = P("08", "goalkeepers"); s = S(N[0])
    for path, sz in ((png, (11.5, 8)), (OUTX + "/x-08-goalkeepers.png", X169)):
        pc.paired(rows, path, "THE GOALKEEPER BEHIND THE RUN", f"Fortuño has let in {s['goalsConceded']} from shots worth {s['expectedGoalsOnTargetConceded']:.1f}", f"LaLiga 26/27 · per 90 except save % · Fortuño {s['minutesPlayed']} min, Joan García {S(N[1])['minutesPlayed']} min", (f"Ángel Fortuño · {s['minutesPlayed']} min", f"Joan García · {S(N[1])['minutesPlayed']} min"),
              colors=(pc.CITY_DK, BARCA), vcols=(pc.CITY, BARCA_TXT), size=sz, data=dict(rows=rows, raw={n: {k: S(n)[k] for k in ("minutesPlayed", "saves", "goalsConceded", "goalsPrevented", "expectedGoalsOnTargetConceded", "savesPercentage", "runsOut")} for n in N}) if sz != X169 else None, data_path=dj if sz != X169 else None, note="Goals prevented: goals expected from the shots on target faced, minus goals conceded." if sz != X169 else None)
if run("09"):
    matrix("09", "barca-attack", ["Raphinha", "Lamine Yamal", "Fermín López", "Karim Adeyemi", "Anthony Gordon", "Dani Olmo"], [("Goals\n(total)", "goals", "{:.0f}", 1), ("Assists\n(total)", "assists", "{:.0f}", 1), ("Goals", "goals", "{:.2f}", 0), ("xG", "expectedGoals", "{:.2f}", 0), ("Shots", "totalShots", "{:.2f}", 0), ("Key passes", "keyPasses", "{:.2f}", 0), ("xA", "expectedAssists", "{:.2f}", 0), ("Dribbles", "successfulDribbles", "{:.2f}", 0)],
           "WHAT COMES BACK WITH LAMINE", "He leads the six in shots, key passes, xA and dribbles per 90; Raphinha has the goals", "Shading is per column, darkest = lowest of the six.")
if run("10"):
    matrix("10", "left-back-options", ["João Cancelo", "Xavi Espart", "Alejandro Balde", "Gerard Martín"], [("Tackles", "tackles", "{:.2f}", 0), ("Intercep-\ntions", "interceptions", "{:.2f}", 0), ("Ground duels\nwon", "groundDuelsWon", "{:.2f}", 0), ("Dribbled\npast", "dribbledPast", "{:.2f}", 0), ("Key passes", "keyPasses", "{:.2f}", 0), ("xA", "expectedAssists", "{:.2f}", 0), ("Final-third\npasses", "accurateFinalThirdPasses", "{:.1f}", 0), ("Possession\nlost", "possessionLost", "{:.1f}", 0)],
           "WHO REPLACES GERARD MARTÍN?", "Espart makes more tackles than Cancelo; Cancelo makes more chances than Espart", "Dribbled past and possession lost: lower is better, shading still marks the higher number. Balde: 132 minutes, too few to judge.", {"Gerard Martín": "G. Martín, banned"})
if run("11"):
    H = items("build-day-match-form-managers-lineups.json"); H = next(x for x in H if x.get("headToHeadMatches"))
    fin = sorted([m for m in H["headToHeadMatches"] if m["statusType"] == "finished" and m.get("homeScoreDetail") and m["uniqueTournament"] == "LaLiga"], key=lambda m: m["startTimestamp"])[-10:]
    gs = []
    for m in fin:
        hs, as_ = m["homeScoreDetail"]["display"], m["awayScoreDetail"]["display"]; bh = m["homeTeamId"] == B; bg, eg = (hs, as_) if bh else (as_, hs)
        gs.append(dict(eventId=m["id"], date=dmy(m["startTime"], True), home=SH.get(m["homeTeam"], m["homeTeam"]), away=SH.get(m["awayTeam"], m["awayTeam"]), score=f"{hs}-{as_}", res="Barça" if bg > eg else "Draw" if bg == eg else "Espanyol", comp="LaLiga", b=bg, e=eg, cornella=not bh))
    w, d, l = (sum(g["res"] == r for g in gs) for r in ("Barça", "Draw", "Espanyol")); c = [g for g in gs if g["cornella"]]
    dv = dict(w=w, d=d, l=l, bg=sum(g["b"] for g in gs), eg=sum(g["e"] for g in gs), cornella=dict(n=len(c), w=sum(g["res"] == "Barça" for g in c), d=sum(g["res"] == "Draw" for g in c), bg=sum(g["b"] for g in c), eg=sum(g["e"] for g in c)), duel=[H["headToHeadHomeWins"], H["headToHeadDraws"], H["headToHeadAwayWins"]]); print("11", dv)
    png, dj = P("11", "head-to-head")
    ec.h2h_strip(gs, [(f"Last ten in LaLiga: Barça {w} wins, {d} draws, Espanyol {l} · goals {dv['bg']}-{dv['eg']}", TEXT)], png, "THE LAST TEN DERBIES", "Barça have won the last five; all three draws came between 2020 and 2022", "LaLiga meetings only, oldest left", data=dict(games=gs, derived=dv), data_path=dj)
def twin(nn, slug, a, b, l1, l2, note, x=False):
    (n1, c1, t1, r1, q1), (n2, c2, t2, r2, q2) = a, b; mk = lambda n, r: [(l, p90(n, k), "{:.2f}") for l, k in r]
    png, dj = P(nn, slug); sub = f"LaLiga 26/27 · per 90 · {t1.split(' · ')[0].title()} {S(n1)['minutesPlayed']} min, {t2.split(' · ')[0].title()} {S(n2)['minutesPlayed']} min"
    pn = [(t1, c1, mk(n1, r1), q1), (t2, c2, mk(n2, r2), q2)]
    pc.twin_profiles(pn, png, l1, l2, sub, note=note, data=dict(a={"player": n1, "rows": pn[0][2], "text": q1, "raw": {k: S(n1).get(k) for _, k in r1}}, b={"player": n2, "rows": pn[1][2], "text": q2, "raw": {k: S(n2).get(k) for _, k in r2}}, source=SRC), data_path=dj)
    if x: pc.twin_profiles(pn, f"{OUTX}/x-{nn}-{slug}.png", l1, l2, sub, note=note, size=X169)
pct = lambda n, k: hu("{:.1f}", S(n)[k])
if run("12"):
    y, h = "Lamine Yamal", "Quilindschy Hartman"
    twin("12", "lamine-hartman", (y, BARCA, "LAMINE YAMAL · right wing", [("Dribbles", "successfulDribbles"), ("Shots", "totalShots"), ("Key passes", "keyPasses"), ("Fouls won", "wasFouled"), ("Ground duels won", "groundDuelsWon")], f"Ground duels won: {pct(y, 'groundDuelsWonPercentage')}%"),
         (h, pc.CITY_DK, "QUILINDSCHY HARTMAN · left side", [("Tackles", "tackles"), ("Interceptions", "interceptions"), ("Dribbled past", "dribbledPast"), ("Fouls made", "fouls"), ("Ground duels won", "groundDuelsWon")], f"Ground duels won: {pct(h, 'groundDuelsWonPercentage')}%"),
         "LAMINE YAMAL v HARTMAN", "Ground duels are the one measure they share", "Bars scaled within each panel, so compare the numbers, not the lengths.", True)
if run("13"):
    r, c = "Roberto Fernández", "Pau Cubarsí"
    twin("13", "roberto-cubarsi", (r, pc.CITY_DK, "ROBERTO FERNÁNDEZ · striker", [("Goals", "goals"), ("xG", "expectedGoals"), ("Shots", "totalShots"), ("Offsides", "offsides"), ("Aerials won", "aerialDuelsWon")], f"Aerial duels won: {S(r)['aerialDuelsWon']} of {S(r)['aerialDuelsWon'] + S(r)['aerialLost']} ({pct(r, 'aerialDuelsWonPercentage')}%)"),
         (c, BARCA, "PAU CUBARSÍ · centre-back", [("Interceptions", "interceptions"), ("Tackles", "tackles"), ("Clearances", "clearances"), ("Dribbled past", "dribbledPast"), ("Aerials won", "aerialDuelsWon")], f"Aerial duels won: {S(c)['aerialDuelsWon']} of {S(c)['aerialDuelsWon'] + S(c)['aerialLost']} ({pct(c, 'aerialDuelsWonPercentage')}%)"),
         "ROBERTO v CUBARSÍ", "The striker contests more in the air; the centre-back wins more of his", "Bars scaled within each panel, so compare the numbers, not the lengths.")
if run("14"):
    Lu = next(x for x in items("build-day-match-form-managers-lineups.json") if x.get("lineups"))["lineups"]; assert not Lu["confirmed"] and Lu["home"]["formation"] == "5-3-2" and Lu["away"]["formation"] == "4-3-3"
    N = {"Alejandro Santiago Vargas": "Santiago", "Javier Hernández": "J. Hernández", "Rafael Bauzà": "Bauzà", "Roberto Fernández": "Roberto", "Bryan Zaragoza": "Zaragoza", "Omar El Hilali": "El Hilali", "Clemens Riedel": "Riedel", "Vanja Drkušić": "Drkušić", "Quilindschy Hartman": "Hartman", "Pol Lozano": "Lozano", "Ángel Fortuño": "Fortuño", "Pau Cubarsí": "Cubarsí", "João Cancelo": "Cancelo", "Jules Koundé": "Koundé", "Fermín López": "Fermín", "Lamine Yamal": "Lamine", "Anthony Gordon": "Gordon"}
    b = {N.get(p["player"]["name"], p["player"]["name"]) for p in Lu["away"]["players"]}; e = {N.get(p["player"]["name"], p["player"]["name"]) for p in Lu["home"]["players"]}
    BX = {"Joan García": (9, 34), "Koundé": (22, 9), "Cubarsí": (20, 25), "Eric García": (20, 43), "Cancelo": (22, 59), "Pedri": (31, 45), "Rodri": (28, 34), "Fermín": (35, 20), "Lamine": (45, 9), "Raphinha": (46, 34, "up"), "Gordon": (45, 59)}
    EX = {"Fortuño": (96, 34), "El Hilali": (82, 61), "Riedel": (86, 49), "Drkušić": (87, 34), "Hartman": (86, 19), "Santiago": (82, 7), "Bauzà": (72, 48), "Lozano": (75, 34), "J. Hernández": (72, 20), "Roberto": (60, 42), "Zaragoza": (60, 22)}
    assert b == set(BX) and e == set(EX), (b ^ set(BX), e ^ set(EX)); png, dj = P("14", "predicted-xis")
    for path, sz in ((png, None), (OUTX + "/x-14-predicted-xis.png", X169)):
        pc.predicted_xis([(n,) + c for n, c in BX.items()], [(n,) + c for n, c in EX.items()], path, "PREDICTED LINE-UPS", "Not confirmed · Barça 4-3-3, Espanyol 5-3-2", "Espanyol v FC Barcelona · LaLiga 26/27 · round 18 · 2 Jan 2027", size=sz, home_label="Barça  →", away_label="←  Espanyol",
            note="Predicted, not official. Left-back and goalkeeper are open for Barça; exact positions are approximate.", data=dict(barca=sorted(b), espanyol=sorted(e), confirmed=False) if not sz else None, data_path=dj if not sz else None)
print("done")
