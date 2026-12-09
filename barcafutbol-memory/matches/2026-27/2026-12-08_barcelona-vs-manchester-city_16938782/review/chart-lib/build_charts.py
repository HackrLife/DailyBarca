"""Build every chart for the Barcelona 2-1 Manchester City review (UCL 26/27 league phase R6,
event 16938782) from raw/*.json only.
Run: python3 review/chart-lib/build_charts.py [NN ...]
Each chart writes review/charts/NN-*.png and review/chart-data/NN.json; thread renders go to
review/charts-x/ at 12 x 6.75 in, 300 dpi = 3600 x 2025 px.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import city_charts as cc

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw")
OUT = os.path.join(M, "review", "charts")
OUTX = os.path.join(M, "review", "charts-x")
DAT = os.path.join(M, "review", "chart-data")
X_SIZE = (12, 6.75)


def item(f):
    return json.load(open(os.path.join(RAW, f)))["items"][0]


meta = item("meta.json")
stats = item("statistics.json")["statistics"]
lu = item("lineups.json")["lineups"]
inc = item("incidents.json")["incidents"]
shots = item("shotmap.json")["shotmap"]
mom = item("momentum.json")["momentum"]
avg = item("averagePositions.json")["averagePositions"]
th = item("teamHeatmaps.json")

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
    s = S(key, period)
    return s["homeValue"], s["awayValue"]


def ST(key, period="ALL"):
    s = S(key, period)
    return s["homeTotal"], s["awayTotal"]


def src_stat(key, period="ALL"):
    return f"raw/statistics.json:statistics[period={period}].statisticsItems[key={key}].homeValue/awayValue"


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
    return f"raw/lineups.json:lineups.{PL[name]['side']}.players[name={name}].statistics.{k}"


BARCA_PLAYED = [n for n, p in PL.items() if p["side"] == "home" and p["mins"] > 0]
BARCA_OUT = [n for n in BARCA_PLAYED if PL[n]["pos"] != "G"]

SHORT = {"Fermín López": "Fermín", "Eric García": "Eric García", "Joan García": "Joan García",
         "Gabriel Jesus": "G. Jesus", "Gerard Martín": "G. Martín", "Anthony Gordon": "Gordon",
         "Karim Adeyemi": "Adeyemi", "Jules Koundé": "Koundé", "Pau Cubarsí": "Cubarsí", "Dani Olmo": "Olmo",
         "Marc Bernal": "Bernal", "Alejandro Balde": "Balde", "Gianluigi Donnarumma": "Donnarumma",
         "Matheus Nunes": "Nunes", "Marc Guéhi": "Guéhi", "Abdukodir Khusanov": "Khusanov",
         "Joško Gvardiol": "Gvardiol", "Elliot Anderson": "Anderson", "Ayyoub Bouaddi": "Bouaddi",
         "Iliman Ndiaye": "Ndiaye", "Enzo Fernández": "Enzo", "Jérémy Doku": "Doku", "Erling Haaland": "Haaland",
         "Nico O'Reilly": "O'Reilly", "Rico Lewis": "Lewis", "Rayan Cherki": "Cherki", "Antoine Semenyo": "Semenyo"}


def short(n):
    return SHORT.get(n, n)


def run(nn):
    return not ONLY or nn in ONLY


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}.json")


goals_inc = sorted([i for i in inc if i["incidentType"] == "goal"], key=lambda i: i["time"])
subs_inc = sorted([i for i in inc if i["incidentType"] == "substitution"], key=lambda i: (i["time"], not i["isHome"]))


def shot_for(goal):
    for s in shots:
        if s["shotType"] == "goal" and s["player"]["name"] == goal["player"]["name"] and s["time"] == goal["time"]:
            return s
    raise KeyError(goal["player"]["name"])


# ── goal cards ───────────────────────────────────────────────────────────────
def card_data(g, flip=False):
    acts = g["footballPassingNetworkAction"]

    def f(c):
        if c is None:
            return None
        return (100 - c["x"], 100 - c["y"]) if flip else (c["x"], c["y"])
    actions = []
    for i, a in enumerate(acts):
        et = a["eventType"]
        p0 = f(a["playerCoordinates"])
        if et == "pass":
            p1 = f(a.get("passEndCoordinates"))
            actions.append(("pass", p0[0], p0[1], p1[0], p1[1], a["player"]["name"], bool(a.get("isAssist"))))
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
                goal_mouth_location=s["goalMouthLocation"], n_actions=len(acts), timeSeconds=s["timeSeconds"])


CARDS = {}
for g in goals_inc:
    CARDS[(g["player"]["name"], g["time"])] = card_data(g, flip=not g["isHome"])


def card(nn, slug, key, l1, l2, minute_label, score, how, fact, edit, gk_label="Donnarumma", flip=False, xpath=None):
    c = dict(CARDS[key])
    c.update(minute_label=minute_label, scorer=key[0], score=score, how=how, fact=fact, edit=edit, gk_label=gk_label)
    png, dj = P(nn, slug)
    data = {k: v for k, v in c.items()}
    data["source"] = (f"raw/incidents.json:incidents[incidentType=goal,time={key[1]}].footballPassingNetworkAction[]; "
                      f"xG/xGOT/goalMouthCoordinates/goalMouthLocation from raw/shotmap.json:shotmap[player={key[0]},time={key[1]}]")
    data["note"] = ("metres: x*1.05, y*0.68 on a 105x68 pitch; shot distance = straight line from the shot point to the centre "
                    "of the goal; goal-mouth height assumes the bar at z=40 units (approximate; the location label is authoritative)")
    cc.goal_card(c, png, l1, l2, data=data, data_path=dj, team_col=cc.BARCA if not flip else cc.OPP)


# Raphinha's winner: derived distance between his touchline pass and his shot
_r = next(g for g in goals_inc if g["time"] == 78)["footballPassingNetworkAction"]
_rp = next(a for a in _r if a["player"]["name"] == "Raphinha" and a["eventType"] == "pass")["playerCoordinates"]
_rs = _r[-1]["playerCoordinates"]
RAPH_RUN_M = math.hypot((_rs["x"] - _rp["x"]) * 1.05, (_rs["y"] - _rp["y"]) * 0.68)
GAP_S = CARDS[("Raphinha", 78)]["timeSeconds"] - CARDS[("Erling Haaland", 73)]["timeSeconds"]

if run("01"):
    card("01", "goal-raphinha", ("Raphinha", 78), "THE WINNER · RAPHINHA 78'", "Six actions from Rodri's pass to Raphinha's left foot",
         "78'", "2-1", "Left foot · assisted by Dani Olmo",
         f"Rodri found Adeyemi on the right. Adeyemi and Raphinha exchanged passes on the touchline, Adeyemi came inside "
         f"and found Olmo, and Olmo's pass put Raphinha in. Raphinha's touchline pass and his shot are "
         f"{cc.hu('{:.0f}', RAPH_RUN_M)} metres apart.",
         f"{GAP_S // 60} minutes {GAP_S % 60} seconds after Haaland's equaliser, by the match clock.")
    d = json.load(open(os.path.join(DAT, "01.json")))
    d["derived"] = {"raphinha_pass_to_shot_m": round(RAPH_RUN_M, 2),
                    "formula_run": "hypot((shot.x - pass.x)*1.05, (shot.y - pass.y)*0.68), coordinates from footballPassingNetworkAction",
                    "seconds_after_equaliser": GAP_S,
                    "formula_gap": "shotmap timeSeconds Raphinha 78' goal (4651) - Haaland 73' goal (4353)"}
    json.dump(d, open(os.path.join(DAT, "01.json"), "w"), indent=2, ensure_ascii=False)

if run("05"):
    card("05", "goal-fermin", ("Fermín López", 34), "GOAL 1 · FERMÍN LÓPEZ 34'", "One action in the data: a header from just outside the six-yard box",
         "34'", "1-0", "Header · open play, no assist recorded",
         "The build-up data holds a single action, Fermín's header from about seven metres. No assist is credited. "
         "The finish was placed high, and the xG on target rose from 0.28 to 0.96.",
         "Eight Barça shots in the first 34 minutes. The eighth went in.")

if run("06"):
    card("06", "goal-haaland", ("Erling Haaland", 73), "CITY'S GOAL · HAALAND 73'", "A set-piece header from five metres out",
         "73'", "1-1", "Header · set piece, no assist recorded",
         "One action in the data: Haaland's header from about five metres, placed low to the left of goal. No assist is credited. "
         "It came seven minutes after Maresca's triple change.",
         "City won 8 of the match's 10 aerial duels. This was the one that counted.", gk_label="Joan García", flip=True)

# ── 02 momentum ──────────────────────────────────────────────────────────────
if run("02"):
    pts_ = mom["graphPoints"]
    gl = [dict(minute=g["time"], team="home" if g["isHome"] else "away", label=short(g["player"]["name"]) + f" {g['time']}'") for g in goals_inc]
    sl = [dict(minute=66, team="away", label="66' Semenyo, Lewis, Cherki", y=-72),
          dict(minute=70, team="home", label="70' Bernal", y=112)]
    w = lambda a, b: [p for p in pts_ if a <= p["minute"] <= b]
    data = {"chart": "Momentum", "source": "raw/momentum.json:momentum.graphPoints[] (minute,value; positive = Barcelona); goals and subs from raw/incidents.json",
            "points": pts_, "goals": gl, "subs_marked": sl,
            "derived": {"first_half_points": len(w(0, 45.5)), "first_half_positive": sum(1 for p in w(0, 45.5) if p["value"] > 0),
                        "m73_78_points": len(w(73, 78)), "m73_78_negative": sum(1 for p in w(73, 78) if p["value"] < 0),
                        "m46_65_points": len(w(46, 65)), "m46_65_positive": sum(1 for p in w(46, 65) if p["value"] > 0),
                        "peak_city": min(pts_, key=lambda p: p["value"]), "peak_barca": max(pts_, key=lambda p: p["value"]),
                        "m79_value": next(p["value"] for p in pts_ if p["minute"] == 79)}}
    png, dj = P("02", "momentum")
    l1, l2 = "MATCH MOMENTUM", "Every reading from 73' to 78' was City's. Raphinha scored at the end of it"
    cc.momentum(pts_, gl, png, l1, l2, data=data, data_path=dj, subs=sl)
    cc.momentum(pts_, gl, os.path.join(OUTX, "x-02-momentum.png"), l1, l2, subs=sl, size=X_SIZE)

# ── 03 goal timeline with subs ───────────────────────────────────────────────
if run("03"):
    gl = [dict(minute=g["time"], team="home" if g["isHome"] else "away", scorer=short(g["player"]["name"])) for g in goals_inc]
    sl, byk = [], {}
    for s in subs_inc:
        byk.setdefault((s["time"], s["isHome"]), []).append(s)
    for (t, home), ss in sorted(byk.items()):
        names = ", ".join(short(x["playerIn"]["name"]) for x in ss)
        sl.append(dict(minute=t, team="home" if home else "away", label=f"{t}' {names}"))
    png, dj = P("03", "goal-timeline")
    data = {"chart": "Goal timeline", "source": "raw/incidents.json:incidents[incidentType=goal|substitution].time,isHome,player/playerIn/playerOut",
            "goals": gl, "subs": [dict(minute=s["time"], team="home" if s["isHome"] else "away", on=s["playerIn"]["name"], off=s["playerOut"]["name"]) for s in subs_inc]}
    cc.goal_timeline(gl, sl, png, "GOAL TIMELINE", "Thirty-nine minutes at 1-0, then two goals in five", data=data, data_path=dj, ymax=3)

# ── 04 xG race ───────────────────────────────────────────────────────────────
def race_inputs():
    hs, as_ = [], []
    for s in sorted(shots, key=lambda s: s["timeSeconds"]):
        rec = dict(t=round(s["timeSeconds"] / 60.0, 2), xg=s["xg"], goal=s["shotType"] == "goal", player=s["player"]["name"],
                   minute=s["time"], addedTime=s.get("addedTime"))
        (hs if s["isHome"] else as_).append(rec)
    return hs, as_


if run("04"):
    hs, as_ = race_inputs()
    png, dj = P("04", "xg-race")
    data = {"chart": "Cumulative xG race", "source": "raw/shotmap.json:shotmap[].timeSeconds, .xg, .shotType, .isHome",
            "home": hs, "away": as_, "home_total": round(sum(s["xg"] for s in hs), 4), "away_total": round(sum(s["xg"] for s in as_), 4),
            "home_first_half": round(sum(s["xg"] for s in hs if s["minute"] <= 45), 4),
            "away_first_half": round(sum(s["xg"] for s in as_ if s["minute"] <= 45), 4),
            "home_from_46": round(sum(s["xg"] for s in hs if s["minute"] >= 46), 4),
            "away_from_46": round(sum(s["xg"] for s in as_ if s["minute"] >= 46), 4),
            "away_from_66": round(sum(s["xg"] for s in as_ if s["minute"] >= 66), 4),
            "home_from_66": round(sum(s["xg"] for s in hs if s["minute"] >= 66), 4),
            "end_labels_official": list(SV("expectedGoals")), "end_labels_src": src_stat("expectedGoals")}
    cap = "Each step is one shot. End labels are the official team totals; stoppage time placed at its clock minute."
    l1, l2 = "CUMULATIVE xG RACE", "Barça built their lead before half-time; the second half was close to level"
    cc.xg_race(hs, as_, png, l1, l2, data=data, data_path=dj, end_labels=SV("expectedGoals"), caption=cap, ymax=1.6)
    cc.xg_race(hs, as_, os.path.join(OUTX, "x-04-xg-race.png"), l1, l2, size=X_SIZE, end_labels=SV("expectedGoals"), caption=cap, ymax=1.6)

# ── 07 average positions ─────────────────────────────────────────────────────
FORCED_OFF = {"Matheus Nunes": (2.8, 0), "Iliman Ndiaye": (2.8, 0)}  # labels right of their own markers (7 and 27 sit close)
if run("07"):
    def norm(side):
        res = []
        for p in avg[side]:
            n = p["player"]["name"]
            res.append(dict(name=n, label=short(n), x=p["averageX"], y=p["averageY"], starter=not PL[n]["sub"],
                            shirt=PL[n]["shirt"], points=p.get("pointsCount"), off=FORCED_OFF.get(n)))
        return res
    h, a = norm("home"), norm("away")
    for side_pts in (h, a):
        for q in side_pts:
            if q["off"] is None: q.pop("off")
    png, dj = P("07", "average-positions")
    cc.avg_positions(h, a, png, "AVERAGE POSITIONS", "Rodri the deepest starting midfielder; Adeyemi right, Gordon left, Raphinha between",
                     data={"chart": "Average positions", "source": "raw/averagePositions.json:averagePositions.{home,away}[].averageX/averageY/pointsCount; starter flag and shirt from raw/lineups.json",
                           "home": h, "away": a}, data_path=dj)

# ── 08 team heatmaps ─────────────────────────────────────────────────────────
if run("08"):
    hp, ap = th["homeTeamHeatmap"]["playerPoints"], th["awayTeamHeatmap"]["playerPoints"]
    fin = lambda pts: round(100 * sum(1 for p in pts if p["x"] > 200 / 3) / len(pts), 1)
    own = lambda pts: round(100 * sum(1 for p in pts if p["x"] < 100 / 3) / len(pts), 1)
    png, dj = P("08", "team-heatmaps")
    cc.team_heatmaps(hp, ap, png, "TEAM HEATMAPS", "The same share of heatmap points in the final third: 22.6% and 22.4%",
                     data={"chart": "Team heatmaps", "source": "raw/teamHeatmaps.json:items[0].{homeTeamHeatmap,awayTeamHeatmap}.playerPoints[]",
                           "home_points": len(hp), "away_points": len(ap), "home_final_third_pct": fin(hp), "away_final_third_pct": fin(ap),
                           "home_own_third_pct": own(hp), "away_own_third_pct": own(ap),
                           "formula": "share of playerPoints with x > 200/3 (final third) / x < 100/3 (own third)"},
                     data_path=dj)

# ── 09 match statistics ──────────────────────────────────────────────────────
if run("09"):
    keys = [("Possession %", "ballPossession", "{:g}"), ("xG", "expectedGoals", "{:.2f}"), ("Big Chances", "bigChanceCreated", "{:g}"),
            ("Total Shots", "totalShotsOnGoal", "{:g}"), ("Shots on Target", "shotsOnGoal", "{:g}"), ("GK Saves", "goalkeeperSaves", "{:g}"),
            ("Passes", "passes", "{:g}"), ("Corners", "cornerKicks", "{:g}"), ("Fouls", "fouls", "{:g}")]
    rows = [(l, *SV(k), f) for l, k, f in keys]
    png, dj = P("09", "match-statistics")
    cc.paired_bars(rows, png, "MATCH STATISTICS COMPARISON", "Twice the shots, the same number on target: six each",
                   labels=("Barcelona", "Manchester City"),
                   data={"chart": "Match statistics", "rows": [dict(label=l, home=a, away=b, src=src_stat(k)) for (l, k, f), (_, a, b, _) in zip(keys, rows)]},
                   data_path=dj, size=(11, 10.2))

# ── 10 the fights ────────────────────────────────────────────────────────────
if run("10"):
    rows = [("Aerial duels won", *SV("aerialDuelsPercentage"), "{:g}"), ("Ground duels won", *SV("groundDuelsPercentage"), "{:g}"),
            ("Duels won %", *SV("duelWonPercent"), "{:g}"), ("Tackles", *SV("totalTackle"), "{:g}"),
            ("Dribbles completed", *SV("dribblesPercentage"), "{:g}"), ("Interceptions", *SV("interceptionWon"), "{:g}"),
            ("Recoveries", *SV("ballRecovery"), "{:g}"), ("Clearances", *SV("totalClearance"), "{:g}"),
            ("Accurate long balls", *SV("accurateLongBalls"), "{:g}")]
    keys = ["aerialDuelsPercentage", "groundDuelsPercentage", "duelWonPercent", "totalTackle", "dribblesPercentage", "interceptionWon",
            "ballRecovery", "totalClearance", "accurateLongBalls"]
    png, dj = P("10", "duels")
    cc.paired_bars(rows, png, "THE FIGHTS", "City won 8 of 10 in the air; on the ground it was 44 to 41",
                   labels=("Barcelona", "Manchester City"),
                   data={"chart": "Duels and defending", "rows": [dict(label=r[0], home=r[1], away=r[2], src=src_stat(k),
                                                                       totals=(list(ST(k)) if "homeTotal" in S(k) else None)) for r, k in zip(rows, keys)]},
                   data_path=dj, size=(11, 10.2))

# ── 11 xG comparison card ────────────────────────────────────────────────────
if run("11"):
    rows = [("xG", *SV("expectedGoals"), "{:.2f}"), ("xG on target", *SV("expectedGoalsOnTarget"), "{:.2f}"),
            ("Big chances", *SV("bigChanceCreated"), "{:g}"), ("Big chances missed", *SV("bigChanceMissed"), "{:g}"),
            ("Shots", *SV("totalShotsOnGoal"), "{:g}"), ("Shots on target", *SV("shotsOnGoal"), "{:g}"),
            ("Shots inside box", *SV("totalShotsInsideBox"), "{:g}"), ("Touches in box", *SV("touchesInOppBox"), "{:g}")]
    h1, a1 = SV("expectedGoals", "1ST"); h2, a2 = SV("expectedGoals", "2ND")
    gh, ga = meta["homeScore"], meta["awayScore"]
    xh, xa = SV("expectedGoals")
    halves = [("xG first half", cc.hu("{:.2f}", h1), cc.hu("{:.2f}", a1)), ("xG second half", cc.hu("{:.2f}", h2), cc.hu("{:.2f}", a2)),
              ("Goals minus xG", cc.hu("{:+.2f}", gh - xh), cc.hu("{:+.2f}", ga - xa))]
    png, dj = P("11", "xg-card")
    cc.xg_card({"rows": rows, "halves": halves}, png, "xG COMPARISON", "0.79 to 0.13 before the break, 0.55 to 0.69 after it",
               data={"chart": "xG card", "rows": [dict(label=r[0], home=r[1], away=r[2]) for r in rows], "halves": halves,
                     "source": "raw/statistics.json periods ALL/1ST/2ND keys expectedGoals, expectedGoalsOnTarget, bigChanceCreated, bigChanceMissed, totalShotsOnGoal, shotsOnGoal, totalShotsInsideBox, touchesInOppBox; goals from raw/meta.json homeScore/awayScore",
                     "formula": "goals minus xG = score - expectedGoals (ALL)"}, data_path=dj)

# ── 12 shot map ──────────────────────────────────────────────────────────────
LABEL_OFF = {("Fermín López", 34): (2, 13), ("Raphinha", 78): (2, -13), ("Erling Haaland", 73): (6, 9)}


def shotmap_inputs():
    out = []
    for s in shots:
        x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
        if s["isHome"]:
            X, Y = (100 - x) * 1.05, (100 - y) * 0.68
        else:
            X, Y = x * 1.05, y * 0.68
        nm = s["player"]["name"]
        out.append(dict(team="home" if s["isHome"] else "away", player=nm, minute=s["time"], X=round(X, 2), Y=round(Y, 2), xg=s["xg"],
                        goal=s["shotType"] == "goal", label=f"{short(nm)} {s['time']}'",
                        off=LABEL_OFF.get((nm, s["time"])) if s["shotType"] == "goal" else None))
    return out


if run("12"):
    sm = shotmap_inputs()
    png, dj = P("12", "shot-map")
    data = {"chart": "Shot map", "source": "raw/shotmap.json:shotmap[].playerCoordinates, xg, shotType, isHome",
            "transform": "home: X=(100-x)*1.05, Y=(100-y)*0.68 ; away: X=x*1.05, Y=y*0.68 (Barcelona attack right)", "shots": sm,
            "home_shots": sum(1 for s in sm if s["team"] == "home"), "away_shots": sum(1 for s in sm if s["team"] == "away")}
    l1, l2 = "SHOT MAP · BOTH TEAMS", "16 shots to 8; all three goals came from inside the box"
    cc.shot_map(sm, png, l1, l2, data=data, data_path=dj)
    cc.shot_map(sm, os.path.join(OUTX, "x-12-shot-map.png"), l1, l2, size=X_SIZE)

# ── 13 team radar ────────────────────────────────────────────────────────────
if run("13"):
    pa_h = round(100 * S("accuratePasses")["homeValue"] / S("passes")["homeValue"], 1)
    pa_a = round(100 * S("accuratePasses")["awayValue"] / S("passes")["awayValue"], 1)
    axes = [("Possession %", *SV("ballPossession")), ("Shots on Target", *SV("shotsOnGoal")), ("xG", *SV("expectedGoals")),
            ("Final Third\nEntries", *SV("finalThirdEntries")), ("Tackles", *SV("totalTackle")), ("Duel Win %", *SV("duelWonPercent")),
            ("Pass\nAccuracy %", pa_h, pa_a)]
    png, dj = P("13", "team-radar")
    cc.team_radar(axes, png, "TEAM PERFORMANCE RADAR", "Barça had the ball and the entries; City tackled more and won more duels",
                  data={"chart": "Team radar", "axes": [dict(label=a[0].replace("\n", " "), home=a[1], away=a[2]) for a in axes],
                        "source": "raw/statistics.json ALL: ballPossession, shotsOnGoal, expectedGoals, finalThirdEntries, totalTackle, duelWonPercent; pass accuracy = accuratePasses/passes*100"},
                  data_path=dj)

# ── 14 Raphinha pizza ────────────────────────────────────────────────────────
def xgot_by_player():
    out = {}
    for s in shots:
        if s["isHome"]:
            out[s["player"]["name"]] = out.get(s["player"]["name"], 0) + (s.get("xgot") or 0)
    return out


if run("14"):
    xgot = xgot_by_player()

    def pct(metric_vals, v):
        below = sum(1 for x in metric_vals if x < v)
        eq = sum(1 for x in metric_vals if x == v)
        return round(100 * (below + 0.5 * eq) / len(metric_vals))
    defs = [
        ("Goals", lambda n: ps(n, "goals"), "{:g}"),
        ("xG", lambda n: ps(n, "expectedGoals"), "{:.2f}"),
        ("xG on target", lambda n: xgot.get(n, 0), "{:.2f}"),
        ("Shots", lambda n: ps(n, "totalShots"), "{:g}"),
        ("xA", lambda n: ps(n, "expectedAssists"), "{:.2f}"),
        ("Big chances\ncreated", lambda n: ps(n, "bigChanceCreated"), "{:g}"),
        ("Match rating", lambda n: ps(n, "rating"), "{:.1f}"),
        ("Pass\naccuracy %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass") if ps(n, "totalPass") else 0, "{:.0f}"),
        ("Shots on\ntarget", lambda n: ps(n, "onTargetScoringAttempt"), "{:g}"),
    ]
    rows, table = [], {}
    for lbl, fn, fmt in defs:
        vals = [fn(n) for n in BARCA_OUT]
        v = fn("Raphinha")
        p = pct(vals, v)
        rows.append((lbl, cc.hu(fmt, v), p))
        table[lbl.replace("\n", " ")] = {"raphinha": v, "percentile": p, "squad_values": dict(zip(BARCA_OUT, vals))}
    png, dj = P("14", "raphinha-pizza")
    data = {"chart": "Raphinha pizza", "set": f"Barcelona outfield players who played (n={len(BARCA_OUT)}), raw match totals, not per 90",
            "percentile_formula": "(players below + 0.5*players equal, including Raphinha) / n * 100",
            "source": "raw/lineups.json:lineups.home.players[].statistics.{goals,expectedGoals,totalShots,expectedAssists,bigChanceCreated,rating,accuratePass,totalPass,onTargetScoringAttempt}; xGOT summed from raw/shotmap.json:shotmap[isHome].xgot",
            "metrics": table}
    cc.pizza(rows, png, "RAPHINHA · 90 MINUTES", "Seven shots, two on target, one winner",
             data=data, data_path=dj, centre="8.0",
             note=f"Percentile rank among Barcelona's {len(BARCA_OUT)} outfield players who played · raw match totals")

# ── 15 creators ──────────────────────────────────────────────────────────────
if run("15"):
    cand = [n for n in BARCA_PLAYED if ps(n, "keyPass") > 0 or ps(n, "expectedAssists") >= 0.05 or ps(n, "bigChanceCreated") > 0]
    cand.sort(key=lambda n: -ps(n, "expectedAssists"))
    g1 = {n: ps(n, "expectedAssists") for n in cand}
    g2 = {n: ps(n, "keyPass") for n in cand}
    g3 = {n: ps(n, "bigChanceCreated") for n in cand}
    png, dj = P("15", "creators")
    data = {"chart": "Creators", "source": "raw/lineups.json:lineups.home.players[].statistics.{expectedAssists,keyPass,bigChanceCreated}",
            "rule": "players with a key pass, a big chance created, or xA >= 0.05", "xA": g1, "keyPasses": g2, "bigChancesCreated": g3,
            "team_xA_sum": round(sum(ps(n, "expectedAssists") for n in BARCA_PLAYED), 4),
            "olmo_share_of_team_xA": round(ps("Dani Olmo", "expectedAssists") / sum(ps(n, "expectedAssists") for n in BARCA_PLAYED), 4)}
    cc.hbar_groups([("Expected assists (xA)", g1, "{:.2f}"), ("Key passes", g2, "{:g}"), ("Big chances created", g3, "{:g}")],
                   png, "WHO CREATED FOR BARÇA", "Olmo's 0.43 xA: 38% of Barça's total and the most on the pitch",
                   data=data, data_path=dj, size=(12, 7.6))

# ── 16 creator v finisher ────────────────────────────────────────────────────
if run("16"):
    pl = [dict(name=n, team=PL[n]["side"], xa=ps(n, "expectedAssists"), xg=ps(n, "expectedGoals"), mins=PL[n]["mins"])
          for n in PL if PL[n]["mins"] > 0 and PL[n]["pos"] != "G"]
    png, dj = P("16", "creator-finisher")
    lab = ("Raphinha", "Dani Olmo", "Fermín López", "Karim Adeyemi", "Erling Haaland", "Antoine Semenyo", "Iliman Ndiaye",
           "Elliot Anderson", "Anthony Gordon")
    cc.scatter_cf(pl, png, "CREATOR VS FINISHER", "Olmo furthest right, Raphinha highest: the winner in two dots",
                  data={"chart": "Creator vs finisher", "source": "raw/lineups.json:lineups.{home,away}.players[].statistics.{expectedAssists,expectedGoals}", "players": pl},
                  data_path=dj, label=lab, xlim=(-0.03, 0.52), ylim=(-0.05, 0.68))

# ── 17 Adeyemi versus ────────────────────────────────────────────────────────
if run("17"):
    defs = [("Progressive carries", "progressiveBallCarriesCount", "{:g}"), ("Carry distance (m)", "totalBallCarriesDistance", "{:.0f}"),
            ("Progressive carry distance (m)", "totalProgressiveBallCarriesDistance", "{:.0f}"),
            ("Dribbles completed", "wonContest", "{:g}"), ("Expected assists (xA)", "expectedAssists", "{:.2f}"), ("Expected goals (xG)", "expectedGoals", "{:.2f}"),
            ("Shots", "totalShots", "{:g}"), ("Duels won", "duelWon", "{:g}"), ("Possession lost", "possessionLostCtrl", "{:g}")]
    rows, rec = [], []
    for lbl, k, fmt in defs:
        others = [(ps(n, k), n) for n in BARCA_OUT if n != "Karim Adeyemi"]
        bv = max(v for v, _ in others)
        ties = [n for v, n in others if v == bv]
        bname = " / ".join(short(t) for t in sorted(ties)) if len(ties) <= 2 else f"{len(ties)} players"
        rows.append((lbl, ps("Karim Adeyemi", k), bv, bname, fmt))
        rec.append(dict(metric=lbl, key=k, adeyemi=ps("Karim Adeyemi", k), next_best=bv, next_best_players=ties, src=src_pl("Karim Adeyemi", k)))
    png, dj = P("17", "adeyemi")
    cc.versus_bars(rows, png, "KARIM ADEYEMI · 84 MINUTES", "The right-sided outlet who carried the ball further than any team-mate",
                   "Karim Adeyemi", data={"chart": "Adeyemi vs next best", "source": "raw/lineups.json:lineups.home.players[].statistics", "rows": rec},
                   data_path=dj, note="Each metric: Adeyemi against the best figure from any other Barcelona outfield player in this match · raw totals")

# ── 18 midfield per-90 matrix ────────────────────────────────────────────────
if run("18"):
    mids = ["Rodri", "Fermín López", "Dani Olmo", "Marc Bernal"]
    cols = [("Passes\np90", lambda n: ps(n, "totalPass"), "{:.0f}", True), ("Pass\nacc. %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.0f}", False),
            ("Opp-half\npasses p90", lambda n: ps(n, "totalOppositionHalfPasses"), "{:.0f}", True),
            ("Recoveries\np90", lambda n: ps(n, "ballRecovery"), "{:.1f}", True), ("Tackles\np90", lambda n: ps(n, "totalTackle"), "{:.1f}", True),
            ("Duels won\np90", lambda n: ps(n, "duelWon"), "{:.1f}", True), ("Key passes\np90", lambda n: ps(n, "keyPass"), "{:.1f}", True),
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
    png, dj = P("18", "midfield-matrix")
    cc.matrix([f"{short(n) if n != 'Rodri' else n} ({PL[n]['mins']}')" for n in mids], [c[0] for c in cols], vals, disp, png,
              "THE MIDFIELD, PER 90", "Rodri recycled, Fermín fought, Olmo created",
              data={"chart": "Midfield per-90 matrix", "source": "raw/lineups.json:lineups.home.players[].statistics",
                    "formula": "per90 = raw * 90 / minutesPlayed (pass accuracy is raw accuratePass/totalPass*100)", "players": rec}, data_path=dj,
              note="Per 90 minutes; minutes played in brackets. Bernal's 20 minutes are a small sample: per-90 figures inflate them. Shading is per column.")

# ── 19 bench impact (both teams) ─────────────────────────────────────────────
def xgxa(n):
    return ps(n, "expectedGoals") + ps(n, "expectedAssists")


if run("19"):
    pairs, rec = [], []
    order = [s for s in subs_inc if not s["isHome"]] + [s for s in subs_inc if s["isHome"]]
    for s in order:
        off, on = s["playerOut"]["name"], s["playerIn"]["name"]
        tag = "BAR" if s["isHome"] else "MCI"
        pairs.append((f"{short(off)} ({tag}, {PL[off]['mins']}')", xgxa(off), f"{short(on)} ({tag}, {PL[on]['mins']}')", xgxa(on)))
        rec.append(dict(team=tag, minute=s["time"], off=off, off_mins=PL[off]["mins"], off_xg=ps(off, "expectedGoals"), off_xa=ps(off, "expectedAssists"),
                        on=on, on_mins=PL[on]["mins"], on_xg=ps(on, "expectedGoals"), on_xa=ps(on, "expectedAssists"),
                        on_rating=ps(on, "rating", None), on_bigChanceCreated=ps(on, "bigChanceCreated")))
    png, dj = P("19", "bench-impact")
    data = {"chart": "Bench impact", "source": "subs from raw/incidents.json:incidents[incidentType=substitution]; minutes/xG/xA from raw/lineups.json:lineups.{home,away}.players[].statistics.{minutesPlayed,expectedGoals,expectedAssists}",
            "formula": "value = expectedGoals + expectedAssists (missing = 0)", "pairs": rec,
            "city_subs_on_sum": round(sum(r["on_xg"] + r["on_xa"] for r in rec if r["team"] == "MCI"), 4),
            "barca_subs_on_sum": round(sum(r["on_xg"] + r["on_xa"] for r in rec if r["team"] == "BAR"), 4)}
    note = "Raw totals for the minutes each man played (minutes in brackets) · MCI = Manchester City, BAR = Barcelona"
    cc.bench_impact(pairs, png, "WHAT CAME OFF, WHAT CAME ON", "City's substitutes added 0.30 xG + xA; Barça's added 0.01",
                    data=data, data_path=dj, note=note, size=(12, 9.2))

# ── 20 score card ────────────────────────────────────────────────────────────
if run("20"):
    xh = S("expectedGoals")["homeValue"]
    d = {"title": "BARCELONA 2-1 MANCHESTER CITY", "line2": "Haaland levelled at 73'. Raphinha answered at 78'",
         "venue_line": f"{meta['venue']}  |  Half-time {meta['homeScoreHalftime']}-{meta['awayScoreHalftime']}  |  Fermín 34' · Haaland 73' · Raphinha 78'",
         "score": f"{meta['homeScore']}-{meta['awayScore']}",
         "stats": [(cc.hu("{:.2f}", xh), "Barcelona xG"), (str(S('totalShotsOnGoal')['homeValue']), "Shots"),
                   (str(S('bigChanceCreated')['homeValue']), "Big chances"), (str(S('ballPossession')['homeValue']) + "%", "Possession")]}
    png, dj = P("20", "score-card")
    data = dict(d, source="raw/meta.json (score, half-time, venue); goals raw/incidents.json; raw/statistics.json ALL expectedGoals, totalShotsOnGoal, bigChanceCreated, ballPossession (home)")
    cc.score_card(d, png, data=data, data_path=dj)
    cc.score_card(d, os.path.join(OUTX, "x-20-score-card.png"), size=X_SIZE)

print("done")
