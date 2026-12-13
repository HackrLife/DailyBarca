"""Build every chart for the Málaga 0-6 Barcelona review (LaLiga 26/27 R16, event 16462535)
from raw/review/*.json only (zen-studio/sofascore-scraper run bYm9G31CNDFZwEn5J, dataset 5QADQNf14ZkvBOaPG).
Run: python3 review/chart-lib/build_charts.py [NN ...]

Barcelona were the AWAY team in the raw data. The chart library (mc.py, adapted from the City
review lib) draws its "home" slot in Barça colours, so this script feeds Barcelona into that slot:
  lib "home"  = Barcelona = raw "away" (isHome False)
  lib "away"  = Málaga    = raw "home" (isHome True)
Momentum graphPoints are positive for the raw home team (Málaga), so values are negated.
Each chart writes review/charts/NN-*.png and review/chart-data/NN.json; thread renders go to
review/charts-x/ at 12 x 6.75 in, 300 dpi = 3600 x 2025 px.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc as cc

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw", "review")
OUT = os.path.join(M, "review", "charts")
OUTX = os.path.join(M, "review", "charts-x")
DAT = os.path.join(M, "review", "chart-data")
X_SIZE = (12, 6.75)
F1 = "raw/review/statistics-incidents-lineups.json"
F2 = "raw/review/shotmap-momentum-averagePositions-bestPlayers.json"


def item(f):
    return json.load(open(os.path.join(RAW, f)))["items"][0]


meta = item("meta.json")
A = item("statistics-incidents-lineups.json")
B = item("shotmap-momentum-averagePositions-bestPlayers.json")
stats, lu, inc = A["statistics"], A["lineups"], A["incidents"]
shots, mom, avg = B["shotmap"], B["momentum"], B["averagePositions"]
ONLY = set(sys.argv[1:])


def S(key, period="ALL"):
    for p in stats:
        if p["period"] != period:
            continue
        for g in p["groups"]:
            for s in g["statisticsItems"]:
                if s["key"] == key:
                    return s
    raise KeyError(key)


def SV(key, period="ALL"):
    """(Barcelona, Málaga) = (raw away, raw home)"""
    s = S(key, period)
    return s["awayValue"], s["homeValue"]


def ST(key, period="ALL"):
    s = S(key, period)
    return s["awayTotal"], s["homeTotal"]


def src_stat(key, period="ALL"):
    return f"{F1}:statistics[period={period}].statisticsItems[key={key}].awayValue(Barcelona)/homeValue(Málaga)"


PL = {}
for side in ("home", "away"):
    for x in lu[side]["players"]:
        st = x.get("statistics", {})
        PL[x["player"]["name"]] = dict(side=side, st=st, shirt=x.get("shirtNumber"), sub=x.get("substitute", False),
                                       mins=st.get("minutesPlayed", 0) or 0, pos=x.get("position"))


def ps(name, k, default=0):
    v = PL[name]["st"].get(k)
    return default if v is None else v


def src_pl(name, k):
    return f"{F1}:lineups.{PL[name]['side']}.players[name={name}].statistics.{k}"


BARCA_PLAYED = [n for n, p in PL.items() if p["side"] == "away" and p["mins"] > 0]
BARCA_OUT = [n for n in BARCA_PLAYED if PL[n]["pos"] != "G"]

SHORT = {"Fermín López": "Fermín", "Eric García": "Eric García", "Joan García": "Joan García",
         "Gabriel Jesus": "Jesus", "Gerard Martín": "G. Martín", "Anthony Gordon": "Gordon",
         "Karim Adeyemi": "Adeyemi", "Jules Koundé": "Koundé", "Pau Cubarsí": "Cubarsí", "Dani Olmo": "Olmo",
         "Marc Bernal": "Bernal", "Alejandro Balde": "Balde", "João Cancelo": "Cancelo",
         "Alfonso Herrero": "Herrero", "Carlos Puga": "Puga", "Ángel Recio": "Recio", "Juan Berrocal": "Berrocal",
         "Óscar González": "Ó. González", "Juan Cruz": "J. Cruz", "Rafa Rodríguez": "Rafa R.", "Pablo Martínez": "P. Martínez",
         "Dani Lorenzo": "Lorenzo", "Adrián Niño": "Niño", "Joaquín Muñoz": "Muñoz", "David Larrubia": "Larrubia",
         "Jens-Lys Cajuste": "Cajuste", "Eneko Jauregi": "Jauregi", "Izan Merino": "Merino"}


def short(n):
    return SHORT.get(n, n)


def run(nn):
    return not ONLY or nn in ONLY


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}.json")


def lib_team(is_home_raw):
    return "away" if is_home_raw else "home"


goals_inc = sorted([i for i in inc if i["incidentType"] == "goal"], key=lambda i: (i["time"], i.get("addedTime", 0)))
subs_inc = sorted([i for i in inc if i["incidentType"] == "substitution"], key=lambda i: (i["time"], i["isHome"]))


def shot_for(goal):
    for s in shots:
        # incident minute and shotmap minute can differ by one (Jesus: incident 76', shotmap 77', timeSeconds 4560 = 76:00)
        if s["shotType"] == "goal" and s["player"]["name"] == goal["player"]["name"] and abs(s["time"] - goal["time"]) <= 1:
            return s
    raise KeyError(goal["player"]["name"])


# ── goal cards ───────────────────────────────────────────────────────────────
def card_data(g, flip):
    acts = g["footballPassingNetworkAction"]

    def f(c):
        if c is None:
            return None
        return (100 - c["x"], 100 - c["y"]) if flip else (c["x"], c["y"])
    actions = []
    for a in acts[:-1]:
        et = a["eventType"]
        p0 = f(a["playerCoordinates"])
        if et in ("pass", "cross"):
            p1 = f(a.get("passEndCoordinates"))
            actions.append(("pass", p0[0], p0[1], p1[0], p1[1], a["player"]["name"], bool(a.get("isAssist"))))
        elif et == "ball-movement":
            pass  # the ball's travel between two events; drawn by the following pass/cross arrow, not as a carry
        elif et == "miss":
            actions.append(("miss", p0[0], p0[1], None, None, a["player"]["name"], False))
    last = acts[-1]
    shot = f(last["playerCoordinates"])
    gk = f(last.get("gkCoordinates")) if last.get("gkCoordinates") else None
    shot_m = math.hypot((100 - shot[0]) * 1.05, (shot[1] - 50) * 0.68)
    s = shot_for(g)
    gm = s["goalMouthCoordinates"]
    gx = (55.38 - gm["y"]) / (55.38 - 44.62) * 7.32
    gz = min(gm["z"] / 40.0 * 2.44, 2.6)
    return dict(actions=actions, shot=shot, gk=gk, shot_m=shot_m, carry_m=0, xg=s["xg"], xgot=s["xgot"],
                goal_mouth=(gx, gz), body=s["bodyPart"], situation=s["situation"], gm_raw=gm,
                goal_mouth_location=s["goalMouthLocation"], n_actions=len(acts), timeSeconds=s["timeSeconds"],
                event_types=[a["eventType"] for a in acts])


CARDS = {}
for g in goals_inc:
    CARDS[(g["player"]["name"], g["time"])] = card_data(g, flip=not g["isHome"])


def card(nn, slug, key, l1, l2, minute_label, score, how, fact, edit):
    c = dict(CARDS[key])
    if c["situation"] == "penalty":
        c["shot_m"] = 11.0   # penalty spot; raw coordinates put the kick at ~12 m (x=11.5), the spot is 11 m by law
    c.update(minute_label=minute_label, scorer=key[0], score=score, how=how, fact=fact, edit=edit, gk_label="Herrero")
    png, dj = P(nn, slug)
    data = {k: v for k, v in c.items()}
    data["source"] = (f"{F1}:incidents[incidentType=goal,time={key[1]}].footballPassingNetworkAction[]; "
                      f"xG/xGOT/goalMouthCoordinates/goalMouthLocation from {F2}:shotmap[player={key[0]},time={key[1]}]")
    data["note"] = ("coordinates flipped (100-x, 100-y) because Barcelona were the away side; metres: x*1.05, y*0.68 on a 105x68 pitch; "
                    "shot distance = straight line from the shot point to the centre of the goal; a 'miss' event before the goal is drawn as a cross mark "
                    "(the attempt the scorer followed up); goal-mouth height assumes the bar at z=40 units (approximate; the location label is authoritative)")
    cc.goal_card(c, png, l1, l2, data=data, data_path=dj, team_col=cc.BARCA)
    return c


def acts_of(t):
    return next(g for g in goals_inc if g["time"] == t)["footballPassingNetworkAction"]


if run("06"):
    card("06", "goal-fermin-15", ("Fermín López", 15), "GOAL 1 · FERMÍN LÓPEZ 15'", "Martín's cross, Raphinha's header across goal, Fermín first to it",
         "15'", "0-1", "Right foot · assisted by Raphinha",
         "Rodri, Koundé and Rodri again moved it across the edge of the box, Gerard Martín crossed from the left, and Raphinha's "
         "header went across goal instead of on target. Fermín was there from about eight metres.",
         "The first of seven big chances Barça made. They scored six of them.")
if run("07"):
    card("07", "goal-fermin-33", ("Fermín López", 33), "GOAL 2 · FERMÍN LÓPEZ 33'", "Olmo and Koundé on the right, Rodri's switch, Martín's ball back across",
         "33'", "0-2", "Header · assisted by Gerard Martín",
         "Olmo and Koundé worked it on the right, Rodri switched it to Gerard Martín on the left, and Martín's pass from the left of the "
         "box found Fermín's head about five metres out.",
         "His two goals carried 1.07 xG between them. Fermín was off in the 58th minute.")
if run("08"):
    card("08", "goal-raphinha-pen", ("Raphinha", 45), "GOAL 3 · RAPHINHA 45+4' (PEN)", "A penalty in first-half stoppage time",
         "45+4'", "0-3", "Penalty · left foot",
         "Herrero was booked in the second minute of stoppage time. Two minutes later Raphinha sent the penalty in low.",
         "0-3 at half-time, from 2.38 xG to Málaga's 0.29.")
if run("09"):
    card("09", "goal-jesus-76", ("Gabriel Jesus", 76), "GOAL 4 · GABRIEL JESUS 76'", "Cancelo's cross from the left, Jesus at the far post",
         "76'", "0-4", "Right foot · assisted by João Cancelo",
         "Cubarsí, Koundé and Gerard Martín moved it across the back, Balde played Cancelo in down the left, and Cancelo crossed for "
         "Jesus to finish from about eight metres.",
         "Balde, Cancelo and Jesus all came on in the 58th minute. All three touched this goal.")
if run("10"):
    card("10", "goal-jesus-80", ("Gabriel Jesus", 80), "GOAL 5 · GABRIEL JESUS 80'", "Bernal, Olmo, Adeyemi down the right, a square ball for Jesus",
         "80'", "0-5", "Right foot · assisted by Karim Adeyemi",
         "Bernal found Olmo, Olmo released Adeyemi on the right, and Adeyemi ran in and squared it for Jesus about nine metres out.",
         "Four minutes after his first. Jesus had four shots in 32 minutes.")
if run("11"):
    card("11", "goal-adeyemi-85", ("Karim Adeyemi", 85), "GOAL 6 · KARIM ADEYEMI 85'", "Balde from the left, Adeyemi's left foot",
         "85'", "0-6", "Left foot · assisted by Alejandro Balde",
         "Cubarsí, Gerard Martín, Balde and Cancelo worked the left side. Balde's pass found Adeyemi, who finished from about 14 metres.",
         "Adeyemi's goal came two minutes after a 0.65 xG chance of his was blocked off the line.")

# ── 02 xG race ───────────────────────────────────────────────────────────────
def race_inputs():
    hs, as_ = [], []
    for s in sorted(shots, key=lambda s: s["timeSeconds"]):
        t = s["timeSeconds"] / 60.0
        if s.get("addedTime"):   # stoppage time placed at its clock minute (45 or 90), as the caption says
            t = 44.9 if s["time"] <= 45 else s["time"] + 0.3   # first-half stoppage drawn just before the HT line
        rec = dict(t=round(t, 2), xg=s["xg"], goal=s["shotType"] == "goal", player=s["player"]["name"],
                   minute=s["time"], addedTime=s.get("addedTime"))
        (as_ if s["isHome"] else hs).append(rec)
    return hs, as_


if run("02"):
    hs, as_ = race_inputs()
    png, dj = P("02", "xg-race")
    data = {"chart": "Cumulative xG race", "source": f"{F2}:shotmap[].timeSeconds, .xg, .shotType, .isHome (Barcelona = isHome false)",
            "barcelona": hs, "malaga": as_, "barcelona_total": round(sum(s["xg"] for s in hs), 4), "malaga_total": round(sum(s["xg"] for s in as_), 4),
            "barcelona_first_half": round(sum(s["xg"] for s in hs if s["minute"] <= 45), 4),
            "malaga_first_half": round(sum(s["xg"] for s in as_ if s["minute"] <= 45), 4),
            "malaga_55_to_78": round(sum(s["xg"] for s in as_ if 55 <= s["minute"] <= 78), 4),
            "end_labels_official": list(SV("expectedGoals")), "end_labels_src": src_stat("expectedGoals")}
    cap = "Each step is one shot. End labels are the official team totals; stoppage time placed at its clock minute."
    l1, l2 = "CUMULATIVE xG RACE", "Barça's line climbed all night; Málaga's moved most between the 63rd and 78th minutes"
    cc.xg_race(hs, as_, png, l1, l2, data=data, data_path=dj, end_labels=SV("expectedGoals"), caption=cap, ymax=5.0)
    cc.xg_race(hs, as_, os.path.join(OUTX, "x-02-xg-race.png"), l1, l2, size=X_SIZE, end_labels=SV("expectedGoals"), caption=cap, ymax=5.0)

# ── 04 momentum ──────────────────────────────────────────────────────────────
if run("04"):
    raw_pts = mom["graphPoints"]
    pts_ = [dict(minute=p["minute"], value=-p["value"]) for p in raw_pts]
    gl = [dict(minute=g["time"] + (0.5 if g.get("addedTime") else 0), team=lib_team(g["isHome"]),
               label=short(g["player"]["name"]) + (f" {g['time']}+{g['addedTime']}'" if g.get("addedTime") else f" {g['time']}'")) for g in goals_inc]
    # stagger labels for close goals (77', 80', 85')
    for g in gl:   # stack the three late goals (76', 80', 85') so their labels do not collide
        if g["label"].startswith("Jesus 80"):
            g["level"] = 1
    sl = [dict(minute=58, team="home", label="58' Cancelo, Balde, Jesus", y=66),
          dict(minute=55, team="away", label="55' Larrubia, Cajuste", y=-66)]
    w = lambda a, b: [p for p in pts_ if a <= p["minute"] <= b]
    data = {"chart": "Momentum", "source": f"{F2}:momentum.graphPoints[] (minute,value; raw positive = Málaga, the home side; plotted negated so positive = Barcelona); goals and subs from {F1}:incidents",
            "points_plotted": pts_, "goals": gl, "subs_marked": sl,
            "derived": {"n_points": len(pts_), "positive_barca": sum(1 for p in pts_ if p["value"] > 0),
                        "first_half_points": len(w(0, 45.5)), "first_half_positive": sum(1 for p in w(0, 45.5) if p["value"] > 0),
                        "m55_70_points": len(w(55, 70)), "m55_70_negative": sum(1 for p in w(55, 70) if p["value"] < 0),
                        "peak_malaga": min(pts_, key=lambda p: p["value"]), "peak_barca": max(pts_, key=lambda p: p["value"])}}
    png, dj = P("04", "momentum")
    l1, l2 = "MATCH MOMENTUM", "Barça's for most of the night, Málaga's for a spell after the hour"
    cc.momentum(pts_, gl, png, l1, l2, data=data, data_path=dj, subs=sl)
    cc.momentum(pts_, gl, os.path.join(OUTX, "x-04-momentum.png"), l1, l2, subs=sl, size=X_SIZE)

# ── 05 goal timeline with subs ───────────────────────────────────────────────
if run("05"):
    gl = [dict(minute=g["time"], mlabel=(f"{g['time']}+{g['addedTime']}" if g.get("addedTime") else str(g["time"])), team=lib_team(g["isHome"]), scorer=short(g["player"]["name"])) for g in goals_inc]
    sl, byk = [], {}
    for s in subs_inc:
        byk.setdefault((s["time"], s["isHome"]), []).append(s)
    for (t, home), ss in sorted(byk.items()):
        names = ", ".join(short(x["playerIn"]["name"]) for x in ss)
        sl.append(dict(minute=t, team=lib_team(home), label=f"{t}' {names}"))
    png, dj = P("05", "goal-timeline")
    data = {"chart": "Goal timeline", "source": f"{F1}:incidents[incidentType=goal|substitution].time,addedTime,isHome,player/playerIn/playerOut",
            "goals": gl, "note": "Raphinha's penalty (45+4') is placed at minute 45",
            "subs": [dict(minute=s["time"], team="Málaga" if s["isHome"] else "Barcelona", on=s["playerIn"]["name"], off=s["playerOut"]["name"]) for s in subs_inc]}
    cc.goal_timeline(gl, sl, png, "GOAL TIMELINE", "Three before half-time, three in the last 15 minutes", data=data, data_path=dj, ymax=8)

# ── 12 average positions ─────────────────────────────────────────────────────
FORCED_OFF = {}
if run("12"):
    def norm(side):
        res = []
        for p in avg[side]:
            n = p["player"]["name"]
            res.append(dict(name=n, label=short(n), x=p["averageX"], y=p["averageY"], starter=not PL[n]["sub"],
                            shirt=PL[n]["shirt"], points=p.get("pointsCount")))
        return res
    h, a = norm("away"), norm("home")
    png, dj = P("12", "average-positions")
    cc.avg_positions(h, a, png, "AVERAGE POSITIONS", "Adeyemi held the right touchline; Gordon, then Cancelo, the left",
                     data={"chart": "Average positions", "source": f"{F2}:averagePositions.{{away=Barcelona,home=Málaga}}[].averageX/averageY/pointsCount; starter flag and shirt from {F1}:lineups",
                           "barcelona": h, "malaga": a}, data_path=dj)

# ── 13 match statistics ──────────────────────────────────────────────────────
if run("13"):
    keys = [("Possession %", "ballPossession", "{:g}"), ("xG", "expectedGoals", "{:.2f}"), ("Big chances", "bigChanceCreated", "{:g}"),
            ("Total shots", "totalShotsOnGoal", "{:g}"), ("Shots on target", "shotsOnGoal", "{:g}"), ("GK saves", "goalkeeperSaves", "{:g}"),
            ("Passes", "passes", "{:g}"), ("Touches in box", "touchesInOppBox", "{:g}"), ("Tackles", "totalTackle", "{:g}"), ("Fouls", "fouls", "{:g}")]
    rows = [(l, *SV(k), f) for l, k, f in keys]
    png, dj = P("13", "match-statistics")
    cc.paired_bars(rows, png, "MATCH STATISTICS COMPARISON", "897 passes to 214, 41 touches in the box to 14",
                   labels=("Barcelona", "Málaga"),
                   data={"chart": "Match statistics", "rows": [dict(label=l, barcelona=a, malaga=b, src=src_stat(k)) for (l, k, f), (_, a, b, _) in zip(keys, rows)]},
                   data_path=dj, size=(11, 10.8))

# ── 01 xG comparison card ────────────────────────────────────────────────────
if run("01"):
    rows = [("xG", *SV("expectedGoals"), "{:.2f}"), ("xG on target", *SV("expectedGoalsOnTarget"), "{:.2f}"),
            ("Big chances", *SV("bigChanceCreated"), "{:g}"), ("Big chances missed", *SV("bigChanceMissed"), "{:g}"),
            ("Shots", *SV("totalShotsOnGoal"), "{:g}"), ("Shots on target", *SV("shotsOnGoal"), "{:g}"),
            ("Shots inside box", *SV("totalShotsInsideBox"), "{:g}"), ("Hit woodwork", *SV("hitWoodwork"), "{:g}")]
    b1, m1 = SV("expectedGoals", "1ST"); b2, m2 = SV("expectedGoals", "2ND")
    gb, gm_ = meta["awayScore"], meta["homeScore"]
    xb, xm = SV("expectedGoals")
    halves = [("xG first half", cc.hu("{:.2f}", b1), cc.hu("{:.2f}", m1)), ("xG second half", cc.hu("{:.2f}", b2), cc.hu("{:.2f}", m2)),
              ("Goals minus xG", cc.hu("{:+.2f}", gb - xb), cc.hu("{:+.2f}", gm_ - xm))]
    png, dj = P("01", "xg-card")
    l1, l2 = "xG COMPARISON", "Six goals from 4.41 xG; Málaga's 1.00 xG and three big chances brought nothing"
    cc.xg_card({"rows": rows, "halves": halves}, png, l1, l2,
               data={"chart": "xG card", "rows": [dict(label=r[0], barcelona=r[1], malaga=r[2]) for r in rows], "halves": halves,
                     "source": f"{F1} statistics periods ALL/1ST/2ND keys expectedGoals, expectedGoalsOnTarget, bigChanceCreated, bigChanceMissed, totalShotsOnGoal, shotsOnGoal, totalShotsInsideBox, hitWoodwork (Barcelona = awayValue); goals from raw/review/meta.json",
                     "formula": "goals minus xG = score - expectedGoals (ALL)"}, data_path=dj)

# ── 03 shot map ──────────────────────────────────────────────────────────────
LABEL_OFF = {("Fermín López", 15): (-21, -11), ("Fermín López", 33): (-7, -21), ("Raphinha", 45): (-24, 2),
             ("Gabriel Jesus", 76): (-15, -25), ("Gabriel Jesus", 80): (-21, 13), ("Karim Adeyemi", 85): (-9, 22)}


def shotmap_inputs():
    out = []
    for s in shots:
        x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
        barca = not s["isHome"]
        if barca:
            X, Y = (100 - x) * 1.05, (100 - y) * 0.68
        else:
            X, Y = x * 1.05, y * 0.68
        nm = s["player"]["name"]
        mn = s["time"]
        if s["shotType"] == "goal":   # use the official incident minute for goal labels
            mn = next(g["time"] for g in goals_inc if g["player"]["name"] == nm and abs(g["time"] - s["time"]) <= 1)
        out.append(dict(team="home" if barca else "away", player=nm, minute=s["time"], X=round(X, 2), Y=round(Y, 2), xg=s["xg"],
                        goal=s["shotType"] == "goal", shotType=s["shotType"], label=f"{short(nm)} {mn}" + (f"+{s['addedTime']}'" if s.get("addedTime") else "'"),
                        off=LABEL_OFF.get((nm, mn)) if s["shotType"] == "goal" else None))
    return out


if run("03"):
    sm = shotmap_inputs()
    png, dj = P("03", "shot-map")
    data = {"chart": "Shot map", "source": f"{F2}:shotmap[].playerCoordinates, xg, shotType, isHome",
            "transform": "Barcelona (isHome false): X=(100-x)*1.05, Y=(100-y)*0.68 ; Málaga: X=x*1.05, Y=y*0.68 (Barcelona attack right)", "shots": sm,
            "barcelona_shots": sum(1 for s in sm if s["team"] == "home"), "malaga_shots": sum(1 for s in sm if s["team"] == "away")}
    l1, l2 = "SHOT MAP · BOTH TEAMS", "21 shots to 7; all six goals from inside the box"
    cc.shot_map(sm, png, l1, l2, data=data, data_path=dj, label_goals=False)  # six goals within a few metres: labels collide, the goal cards identify them
    cc.shot_map(sm, os.path.join(OUTX, "x-03-shot-map.png"), l1, l2, size=X_SIZE, label_goals=False)

# ── 14 team radar ────────────────────────────────────────────────────────────
if run("14"):
    pa_b = round(100 * S("accuratePasses")["awayValue"] / S("passes")["awayValue"], 1)
    pa_m = round(100 * S("accuratePasses")["homeValue"] / S("passes")["homeValue"], 1)
    axes = [("Possession %", *SV("ballPossession")), ("Shots on Target", *SV("shotsOnGoal")), ("xG", *SV("expectedGoals")),
            ("Final Third\nEntries", *SV("finalThirdEntries")), ("Tackles", *SV("totalTackle")), ("Duel Win %", *SV("duelWonPercent")),
            ("Pass\nAccuracy %", pa_b, pa_m)]
    png, dj = P("14", "team-radar")
    cc.team_radar(axes, png, "TEAM PERFORMANCE RADAR", "Barça led on every axis but one: Málaga made 26 tackles to 15",
                  data={"chart": "Team radar", "axes": [dict(label=a[0].replace("\n", " "), barcelona=a[1], malaga=a[2]) for a in axes],
                        "source": f"{F1} statistics ALL: ballPossession, shotsOnGoal, expectedGoals, finalThirdEntries, totalTackle, duelWonPercent; pass accuracy = accuratePasses/passes*100 (Barcelona = awayValue)"},
                  data_path=dj)

# ── 15 Adeyemi pizza ─────────────────────────────────────────────────────────
def xgot_by_player():
    out = {}
    for s in shots:
        if not s["isHome"]:
            out[s["player"]["name"]] = out.get(s["player"]["name"], 0) + (s.get("xgot") or 0)
    return out


if run("15"):
    xgot = xgot_by_player()

    def pct(metric_vals, v):
        below = sum(1 for x in metric_vals if x < v)
        eq = sum(1 for x in metric_vals if x == v)
        return round(100 * (below + 0.5 * eq) / len(metric_vals))
    defs = [
        ("Goals + assists", lambda n: ps(n, "goals") + ps(n, "goalAssist"), "{:g}"),
        ("xA", lambda n: ps(n, "expectedAssists"), "{:.2f}"),
        ("Key passes", lambda n: ps(n, "keyPass"), "{:g}"),
        ("Dribbles\ncompleted", lambda n: ps(n, "wonContest"), "{:g}"),
        ("Progressive\ncarries", lambda n: ps(n, "progressiveBallCarriesCount"), "{:g}"),
        ("Duels won", lambda n: ps(n, "duelWon"), "{:g}"),
        ("xG", lambda n: ps(n, "expectedGoals"), "{:.2f}"),
        ("Big chances\ncreated", lambda n: ps(n, "bigChanceCreated"), "{:g}"),
        ("Match rating", lambda n: ps(n, "rating"), "{:.1f}"),
    ]
    rows, table = [], {}
    for lbl, fn, fmt in defs:
        vals = [fn(n) for n in BARCA_OUT]
        v = fn("Karim Adeyemi")
        p = pct(vals, v)
        rows.append((lbl, cc.hu(fmt, v), p))
        table[lbl.replace("\n", " ")] = {"adeyemi": v, "percentile": p, "squad_values": dict(zip(BARCA_OUT, vals))}
    png, dj = P("15", "adeyemi-pizza")
    data = {"chart": "Adeyemi pizza", "set": f"Barcelona outfield players who played (n={len(BARCA_OUT)}), raw match totals, not per 90",
            "percentile_formula": "(players below + 0.5*players equal, including Adeyemi) / n * 100",
            "source": f"{F1}:lineups.away.players[].statistics.{{goals,goalAssist,expectedAssists,keyPass,wonContest,progressiveBallCarriesCount,duelWon,expectedGoals,bigChanceCreated,rating}}",
            "metrics": table}
    cc.pizza(rows, png, "KARIM ADEYEMI · 90 MINUTES", "A goal, an assist, five key passes and six dribbles",
             data=data, data_path=dj, centre=cc.hu("{:.1f}", ps("Karim Adeyemi", "rating")),
             note=f"Percentile rank among Barcelona's {len(BARCA_OUT)} outfield players who played · raw match totals")

# ── 16 creators ──────────────────────────────────────────────────────────────
if run("16"):
    cand = [n for n in BARCA_PLAYED if ps(n, "keyPass") > 0 or ps(n, "expectedAssists") >= 0.05 or ps(n, "bigChanceCreated") > 0]
    cand.sort(key=lambda n: -ps(n, "expectedAssists"))
    g1 = {short(n): ps(n, "expectedAssists") for n in cand}
    g2 = {short(n): ps(n, "keyPass") for n in cand}
    g3 = {short(n): ps(n, "bigChanceCreated") for n in cand}
    png, dj = P("16", "creators")
    tot = sum(ps(n, "expectedAssists") for n in BARCA_PLAYED)
    data = {"chart": "Creators", "source": f"{F1}:lineups.away.players[].statistics.{{expectedAssists,keyPass,bigChanceCreated}}",
            "rule": "players with a key pass, a big chance created, or xA >= 0.05", "xA": g1, "keyPasses": g2, "bigChancesCreated": g3,
            "team_xA_sum": round(tot, 4), "team_keyPass_sum": sum(ps(n, "keyPass") for n in BARCA_PLAYED),
            "adeyemi_martin_share_of_team_xA": round((ps("Karim Adeyemi", "expectedAssists") + ps("Gerard Martín", "expectedAssists")) / tot, 4)}
    cc.hbar_groups([("Expected assists (xA)", g1, "{:.2f}"), ("Key passes", g2, "{:g}"), ("Big chances created", g3, "{:g}")],
                   png, "WHO CREATED FOR BARÇA", "Adeyemi from the right, Gerard Martín from the left: 11 key passes between them",
                   data=data, data_path=dj, size=(12, 8.4))

# ── 17 creator v finisher ────────────────────────────────────────────────────
if run("17"):
    pl = [dict(name=n, team=lib_team(PL[n]["side"] == "home"), xa=ps(n, "expectedAssists"), xg=ps(n, "expectedGoals"), mins=PL[n]["mins"])
          for n in PL if PL[n]["mins"] > 0 and PL[n]["pos"] != "G"]
    png, dj = P("17", "creator-finisher")
    lab = ("Fermín López", "Karim Adeyemi", "Raphinha", "Gabriel Jesus", "Gerard Martín", "Dani Olmo", "Adrián Niño", "Chupete")
    cc.scatter_cf(pl, png, "CREATOR VS FINISHER", "Fermín top left, Adeyemi out on his own to the right and high",
                  data={"chart": "Creator vs finisher", "source": f"{F1}:lineups.{{away,home}}.players[].statistics.{{expectedAssists,expectedGoals}}", "players": pl},
                  data_path=dj, label=lab, xlim=(-0.03, 0.62), ylim=(-0.06, 1.36))

# ── 18 bench impact (Barcelona) ──────────────────────────────────────────────
def xgxa(n):
    return ps(n, "expectedGoals") + ps(n, "expectedAssists")


if run("18"):
    pairs, rec = [], []
    order = [s for s in subs_inc if not s["isHome"]]
    for s in order:
        off, on = s["playerOut"]["name"], s["playerIn"]["name"]
        pairs.append((f"{short(off)} ({PL[off]['mins']}')", xgxa(off), f"{short(on)} ({PL[on]['mins']}')", xgxa(on)))
        rec.append(dict(minute=s["time"], off=off, off_mins=PL[off]["mins"], off_xg=ps(off, "expectedGoals"), off_xa=ps(off, "expectedAssists"),
                        on=on, on_mins=PL[on]["mins"], on_xg=ps(on, "expectedGoals"), on_xa=ps(on, "expectedAssists"),
                        on_goals=ps(on, "goals"), on_assists=ps(on, "goalAssist"), on_rating=ps(on, "rating", None)))
    png, dj = P("18", "bench-impact")
    data = {"chart": "Bench impact", "source": f"subs from {F1}:incidents[incidentType=substitution,isHome=false]; minutes/xG/xA/goals/assists from {F1}:lineups.away.players[].statistics",
            "formula": "value = expectedGoals + expectedAssists (missing = 0)", "pairs": rec,
            "subs_goals": sum(r["on_goals"] for r in rec), "subs_assists": sum(r["on_assists"] for r in rec),
            "subs_on_sum": round(sum(r["on_xg"] + r["on_xa"] for r in rec), 4)}
    note = "Raw totals for the minutes each man played (minutes in brackets)"
    cc.bench_impact(pairs, png, "WHAT CAME OFF, WHAT CAME ON", "The 58th-minute triple change: two goals and two assists from the bench",
                    data=data, data_path=dj, note=note, size=(12, 8.2))

# ── 19 midfield per-90 matrix ────────────────────────────────────────────────
if run("19"):
    mids = ["Rodri", "Marc Bernal", "Dani Olmo", "Fermín López", "Gavi"]
    cols = [("Passes\np90", lambda n: ps(n, "totalPass"), "{:.0f}", True), ("Pass\nacc. %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.0f}", False),
            ("Opp-half\npasses p90", lambda n: ps(n, "totalOppositionHalfPasses"), "{:.0f}", True),
            ("Recoveries\np90", lambda n: ps(n, "ballRecovery"), "{:.1f}", True), ("Tackles\np90", lambda n: ps(n, "totalTackle"), "{:.1f}", True),
            ("Duels won\np90", lambda n: ps(n, "duelWon"), "{:.1f}", True), ("Shots\np90", lambda n: ps(n, "totalShots"), "{:.1f}", True),
            ("xA\np90", lambda n: ps(n, "expectedAssists"), "{:.2f}", True), ("Poss. lost\np90", lambda n: ps(n, "possessionLostCtrl"), "{:.1f}", True)]
    vals, disp, rec = [], [], {}
    for n in mids:
        m = PL[n]["mins"]
        row, drow = [], []
        rec[n] = {"minutes": m}
        for lbl, fn, fmt, per90 in cols:
            v = fn(n) * 90 / m if per90 else fn(n)
            row.append(v); drow.append(cc.hu(fmt, v))
            rec[n][lbl.replace("\n", " ")] = {"raw": fn(n), "value": round(v, 3)}
        vals.append(row); disp.append(drow)
    png, dj = P("19", "midfield-matrix")
    cc.matrix([f"{short(n) if n not in ('Rodri', 'Gavi') else n} ({PL[n]['mins']}')" for n in mids], [c[0] for c in cols], vals, disp, png,
              "THE MIDFIELD, PER 90", "Olmo the constant: 116 passes, three tackles, five shots",
              data={"chart": "Midfield per-90 matrix", "source": f"{F1}:lineups.away.players[].statistics",
                    "formula": "per90 = raw * 90 / minutesPlayed (pass accuracy is raw accuratePass/totalPass*100)", "players": rec}, data_path=dj,
              note="Per 90 minutes; minutes played in brackets. Gavi's 16 minutes are a small sample: per-90 figures inflate them. Shading is per column.")

# ── 20 score card ────────────────────────────────────────────────────────────
if run("20"):
    xb = S("expectedGoals")["awayValue"]
    d = {"title": "MÁLAGA 0-6 BARCELONA", "line2": "Fermín twice, Raphinha from the spot, Jesus twice, Adeyemi",
         "venue_line": f"{meta['venue']}  |  Half-time {meta['homeScoreHalftime']}-{meta['awayScoreHalftime']}  |  Fermín 15', 33' · Raphinha 45+4' (pen) · Jesus 76', 80' · Adeyemi 85'",
         "score": f"{meta['homeScore']}-{meta['awayScore']}",
         "stats": [(cc.hu("{:.2f}", xb), "Barcelona xG"), (str(S('totalShotsOnGoal')['awayValue']), "Shots"),
                   (str(S('bigChanceCreated')['awayValue']), "Big chances"), (str(S('ballPossession')['awayValue']) + "%", "Possession")]}
    png, dj = P("20", "score-card")
    data = dict(d, source=f"raw/review/meta.json (score, half-time, venue); goals {F1} incidents; {F1} statistics ALL expectedGoals, totalShotsOnGoal, bigChanceCreated, ballPossession (awayValue = Barcelona)")
    cc.score_card(d, png, data=data, data_path=dj)
    cc.score_card(d, os.path.join(OUTX, "x-20-score-card.png"), size=X_SIZE)

print("done")
