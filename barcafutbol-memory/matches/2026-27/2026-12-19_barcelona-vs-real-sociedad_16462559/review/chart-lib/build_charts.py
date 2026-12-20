"""Build every chart for the Barcelona 3-0 Real Sociedad review (LaLiga 26/27 R17, event 16462559)
from raw/*.json only (zen-studio/sofascore-scraper run GcrZmtzlxRdybSJY6, dataset SCdqWtZIBdiTBiRDS).
Run: python3 review/chart-lib/build_charts.py [NN ...]

Barcelona were the HOME team in the raw data, which is also the library's Barça-coloured "home"
slot, so there is no side swap: lib "home" = Barcelona = raw home (isHome True); lib "away" =
Real Sociedad = raw away. Momentum graphPoints are positive for the raw home team = Barcelona,
plotted as they are.
Each chart writes review/charts/NN-*.png and review/chart-data/NN.json; thread renders go to
review/charts-x/ at 12 x 6.75 in, 300 dpi = 3600 x 2025 px.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc as cc

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw")
OUT = os.path.join(M, "review", "charts")
OUTX = os.path.join(M, "review", "charts-x")
DAT = os.path.join(M, "review", "chart-data")
X_SIZE = (12, 6.75)
F0 = "raw/details.json"
F1 = "raw/statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json"
F2 = "raw/lineups.json"
OPPN = cc.OPP_NAME


def item(f):
    return json.load(open(os.path.join(RAW, f), encoding="utf-8"))["items"][0]


meta = item("details.json")
B = item("statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json")
lu = item("lineups.json")["lineups"]
stats, inc = B["statistics"], B["incidents"]
shots, mom, avg = B["shotmap"], B["momentum"], B["averagePositions"]
ONLY = set(sys.argv[1:])

RED_MIN = 38
RED_LABEL = "Gerard Martín sent off 38'"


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
    """(Barcelona, Real Sociedad) = (raw home, raw away)"""
    s = S(key, period)
    return s["homeValue"], s["awayValue"]


def src_stat(key, period="ALL"):
    return f"{F1}:statistics[period={period}].groups[].statisticsItems[key={key}].homeValue(Barcelona)/awayValue(Real Sociedad)"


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
    return f"{F2}:items[0].lineups.{PL[name]['side']}.players[name={name}].statistics.{k}"


BARCA_PLAYED = [n for n, p in PL.items() if p["side"] == "home" and p["mins"] > 0]
BARCA_OUT = [n for n in BARCA_PLAYED if PL[n]["pos"] != "G"]
BARCA_OUT45 = [n for n in BARCA_OUT if PL[n]["mins"] >= 45]

SHORT = {"Fermín López": "Fermín", "Eric García": "Eric García", "Joan García": "Joan García",
         "Gabriel Jesus": "Jesus", "Gerard Martín": "G. Martín", "Anthony Gordon": "Gordon",
         "Karim Adeyemi": "Adeyemi", "Jules Koundé": "Koundé", "Pau Cubarsí": "Cubarsí", "Dani Olmo": "Olmo",
         "João Cancelo": "Cancelo", "Dominik Livaković": "Livaković", "Xavi Espart": "Espart",
         "Álex Remiro": "Remiro", "Héctor Fort": "Fort", "Jon Martin": "Jon Martin", "Mamadou Sarr": "Sarr",
         "Sergio Gómez": "S. Gómez", "Takefusa Kubo": "Kubo", "Jon Gorrotxategi": "Gorrotxategi",
         "Beñat Turrientes": "Turrientes", "Gonçalo Guedes": "Guedes", "Luka Sučić": "Sučić",
         "Mikel Oyarzabal": "Oyarzabal", "Yangel Herrera": "Herrera", "Orri Óskarsson": "Óskarsson",
         "Arsen Zakharyan": "Zakharyan", "Dani Díaz": "Dani Díaz", "Jon Aramburu": "Aramburu", "Ibai Aguirre": "Ibai Aguirre"}


def short(n):
    return SHORT.get(n, n)


OFF8 = {"Anthony Gordon": (4.0, 0), "Jon Gorrotxategi": (5.5, 0), "Raphinha": (0, 3.6)}


def run(nn):
    return not ONLY or nn in ONLY


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}.json")


def lib_team(is_home_raw):
    return "home" if is_home_raw else "away"


goals_inc = sorted([i for i in inc if i["incidentType"] == "goal"], key=lambda i: (i["time"], i.get("addedTime", 0)))
subs_inc = sorted([i for i in inc if i["incidentType"] == "substitution"], key=lambda i: (i["time"], not i["isHome"]))
red_inc = [i for i in inc if i["incidentType"] == "card" and i.get("incidentClass") == "red"]
assert len(red_inc) == 1 and red_inc[0]["time"] == RED_MIN and red_inc[0]["player"]["name"] == "Gerard Martín"


def shot_for(goal):
    for s in shots:
        if s["shotType"] == "goal" and s["player"]["name"] == goal["player"]["name"] and abs(s["time"] - goal["time"]) <= 1:
            return s
    raise KeyError(goal["player"]["name"])


def mlabel(t, added=None):
    return f"{t}+{added}'" if added else f"{t}'"


# ── 01 momentum ──────────────────────────────────────────────────────────────
PHASES = [(0.5, RED_MIN - 0.5, "1'-37' · 11 v 11", 0.0),
          (RED_MIN - 0.5, 45.75, "38'-45+5'\nten men", 0.05),
          (45.75, 91, "Second half · ten men", 0.025)]
if run("01"):
    pts_ = [dict(minute=p["minute"], value=p["value"]) for p in mom["graphPoints"]]
    gl = [dict(minute=g["time"], team=lib_team(g["isHome"]), label=short(g["player"]["name"]) + " " + mlabel(g["time"], g.get("addedTime")))
          for g in goals_inc]
    gl[1]["level"] = 1   # 1' and 5' sit four minutes apart: stack the second label lower
    w = lambda a, b: [p for p in pts_ if a <= p["minute"] <= b]
    phase_stats = {}
    for nm, a, b in (("1-37", 1, 37), ("38-45+", 38, 45.5), ("46-90+", 46, 90.5)):
        ww = w(a, b)
        phase_stats[nm] = {"points": len(ww), "barca_positive": sum(1 for p in ww if p["value"] > 0),
                           "opp_negative": sum(1 for p in ww if p["value"] < 0),
                           "mean_value": round(sum(p["value"] for p in ww) / len(ww), 2),
                           "sum_value": sum(p["value"] for p in ww)}
    data = {"chart": "Momentum", "source": f"{F1}:items[0].momentum.graphPoints[] (minute,value; positive = Barcelona, the raw home side; plotted as is). Goals and red card from {F1}:incidents[incidentType=goal|card]",
            "points_plotted": pts_, "goals": gl, "red_card": {"minute": RED_MIN, "player": "Gerard Martín", "src": f"{F1}:incidents[incidentType=card,incidentClass=red].time"},
            "phases": [dict(x0=a, x1=b, label=l) for a, b, l, _ in PHASES],
            "derived": {"n_points": len(pts_), "phase_stats": phase_stats,
                        "peak_opp": min(pts_, key=lambda p: p["value"]), "peak_barca": max(pts_, key=lambda p: p["value"])}}
    png, dj = P("01", "momentum")
    l1, l2 = "MATCH MOMENTUM", "Barça's until the red card; shared after it"
    cc.momentum(pts_, gl, png, l1, l2, data=data, data_path=dj, phases=PHASES, red=(RED_MIN - 0.5, RED_LABEL))
    cc.momentum(pts_, gl, os.path.join(OUTX, "x-01-momentum.png"), l1, l2, size=X_SIZE, phases=PHASES, red=(RED_MIN - 0.5, RED_LABEL))

# ── 02 goal timeline with subs and red card ──────────────────────────────────
if run("02"):
    gl = [dict(minute=g["time"], mlabel=(f"{g['time']}+{g['addedTime']}" if g.get("addedTime") else str(g["time"])),
               team=lib_team(g["isHome"]), scorer=short(g["player"]["name"])) for g in goals_inc]
    sl, byk = [], {}
    for s in subs_inc:
        byk.setdefault((s["time"], s["isHome"]), []).append(s)
    for (t, home), ss in sorted(byk.items(), key=lambda kv: (kv[0][0], not kv[0][1])):
        names = ", ".join(short(x["playerIn"]["name"]) for x in ss)
        sl.append(dict(minute=t, team=lib_team(home), label=f"{t}' {names}"))
    png, dj = P("02", "goal-timeline")
    data = {"chart": "Goal timeline", "source": f"{F1}:incidents[incidentType=goal|substitution|card].time,addedTime,isHome,player/playerIn/playerOut",
            "goals": gl, "red_card": {"minute": RED_MIN, "player": "Gerard Martín", "team": "Barcelona",
                                      "var": "incidents[incidentType=varDecision,incidentClass=cardUpgrade] at minute 37"},
            "subs": [dict(minute=s["time"], team="Barcelona" if s["isHome"] else OPPN, on=s["playerIn"]["name"], off=s["playerOut"]["name"],
                          injury=s.get("injury")) for s in subs_inc]}
    cc.goal_timeline(gl, sl, png, "GOAL TIMELINE", "Two goals in five minutes, a red card at 38', Cancelo's goal with ten men",
                     data=data, data_path=dj, ymax=5, red=(RED_MIN, "Red card: Gerard Martín 38'"))


# ── 03 xG race ───────────────────────────────────────────────────────────────
def race_inputs():
    hs, as_ = [], []
    for s in sorted(shots, key=lambda s: s["timeSeconds"]):
        t = s["timeSeconds"] / 60.0
        if s.get("addedTime"):   # stoppage time placed at its clock minute (45 or 90)
            t = 44.9 if s["time"] <= 45 else s["time"] + 0.3
        rec = dict(t=round(t, 2), xg=s["xg"], goal=s["shotType"] == "goal", player=s["player"]["name"],
                   minute=s["time"], addedTime=s.get("addedTime"), timeSeconds=s["timeSeconds"])
        (hs if s["isHome"] else as_).append(rec)
    return hs, as_


XG_CHECK = {}


def xg_check():
    hs, as_ = race_inputs()
    out = {}
    for nm, lst, idx in (("barcelona", hs, 0), ("real_sociedad", as_, 1)):
        for per, f in (("ALL", lambda s: True), ("1ST", lambda s: s["minute"] <= 45), ("2ND", lambda s: s["minute"] > 45)):
            sm = sum(s["xg"] for s in lst if f(s))
            off = SV("expectedGoals", per)[idx]
            out[f"{nm}_{per}"] = {"shotmap_sum": round(sm, 4), "statistics": off, "diff": round(sm - off, 4)}
        out[f"{nm}_xgot"] = {"shotmap_sum": round(sum((s.get("xgot") or 0) for s in shots if s["isHome"] == (idx == 0)), 4),
                             "statistics": SV("expectedGoalsOnTarget")[idx]}
        out[f"{nm}_shots"] = {"shotmap": len(lst), "statistics": SV("totalShotsOnGoal")[idx]}
    return out


XG_CHECK = xg_check()

if run("03"):
    hs, as_ = race_inputs()
    png, dj = P("03", "xg-race")
    data = {"chart": "Cumulative xG race", "source": f"{F1}:shotmap[].timeSeconds, .xg, .shotType, .isHome (Barcelona = isHome true)",
            "barcelona": hs, "real_sociedad": as_, "check_vs_statistics": XG_CHECK,
            "end_labels_official": list(SV("expectedGoals")), "end_labels_src": src_stat("expectedGoals"),
            "barcelona_before_red": round(sum(s["xg"] for s in hs if s["t"] < RED_MIN - 1), 4),
            "barcelona_38_to_ht": round(sum(s["xg"] for s in hs if s["t"] >= RED_MIN - 1 and s["minute"] <= 45), 4),
            "barcelona_second_half": round(sum(s["xg"] for s in hs if s["minute"] > 45), 4),
            "real_sociedad_before_red": round(sum(s["xg"] for s in as_ if s["t"] < RED_MIN - 1), 4),
            "real_sociedad_after_red": round(sum(s["xg"] for s in as_ if s["t"] >= RED_MIN - 1), 4)}
    cap = "Each step is one shot. End labels are the official team totals; stoppage time placed at its clock minute."
    l1, l2 = "CUMULATIVE xG RACE", "2.53 xG to 0.53 in the first half; 0.32 to 0.38 after it"
    cc.xg_race(hs, as_, png, l1, l2, data=data, data_path=dj, end_labels=SV("expectedGoals"), caption=cap, ymax=3.3,
               red=(RED_MIN, RED_LABEL))

# ── 04 shot map ──────────────────────────────────────────────────────────────
LABEL_OFF = {("Raphinha", 1): (-6, 10), ("Raphinha", 5): (-9, 7), ("João Cancelo", 51): (-9, -10)}


def shotmap_inputs():
    out = []
    for s in shots:
        x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
        barca = s["isHome"]
        if barca:
            X, Y = (100 - x) * 1.05, (100 - y) * 0.68
        else:
            X, Y = x * 1.05, y * 0.68
        nm = s["player"]["name"]
        mn = s["time"]
        out.append(dict(team="home" if barca else "away", player=nm, minute=s["time"], addedTime=s.get("addedTime"),
                        X=round(X, 2), Y=round(Y, 2), xg=s["xg"], xgot=s.get("xgot"),
                        goal=s["shotType"] == "goal", shotType=s["shotType"], situation=s["situation"],
                        label=f"{short(nm)} {mlabel(mn, s.get('addedTime'))}",
                        off=LABEL_OFF.get((nm, mn)) if s["shotType"] == "goal" else None))
    return out


if run("04"):
    sm = shotmap_inputs()
    png, dj = P("04", "shot-map")
    data = {"chart": "Shot map", "source": f"{F1}:shotmap[].playerCoordinates, xg, shotType, isHome",
            "transform": "Barcelona (isHome true): X=(100-x)*1.05, Y=(100-y)*0.68 ; Real Sociedad: X=x*1.05, Y=y*0.68 (Barcelona attack right)",
            "shots": sm, "barcelona_shots": sum(1 for s in sm if s["team"] == "home"), "real_sociedad_shots": sum(1 for s in sm if s["team"] == "away"),
            "barcelona_inside_box_stat": SV("totalShotsInsideBox")[0], "real_sociedad_inside_box_stat": SV("totalShotsInsideBox")[1]}
    l1, l2 = "SHOT MAP · BOTH TEAMS", "20 shots to 11; two of Barça's goals came from outside the box"
    cc.shot_map(sm, png, l1, l2, data=data, data_path=dj)
    cc.shot_map(sm, os.path.join(OUTX, "x-04-shot-map.png"), l1, l2, size=X_SIZE)


# ── 05-07 goal cards ─────────────────────────────────────────────────────────
def card_data(g):
    acts = g["footballPassingNetworkAction"]

    def f(c):
        return None if c is None else (c["x"], c["y"])   # Barcelona home: already attacking x -> 100
    actions = []
    for a in acts[:-1]:
        et = a["eventType"]
        p0 = f(a["playerCoordinates"])
        if et in ("pass", "cross"):
            p1 = f(a.get("passEndCoordinates"))
            actions.append(("pass", p0[0], p0[1], p1[0], p1[1], short(a["player"]["name"]), bool(a.get("isAssist"))))
    last = acts[-1]
    shot = f(last["playerCoordinates"])
    gk = f(last.get("gkCoordinates")) if last.get("gkCoordinates") else None
    shot_m = math.hypot((100 - shot[0]) * 1.05, (shot[1] - 50) * 0.68)
    s = shot_for(g)
    gm = s["goalMouthCoordinates"]
    gx = (55.38 - gm["y"]) / (55.38 - 44.62) * 7.32
    gz = min(gm["z"] / 40.0 * 2.44, 2.6)
    return dict(actions=actions, shot=shot, gk=gk, shot_m=shot_m, carry_m=0, xg=s["xg"], xgot=s["xgot"],
                incident_xg=last.get("xg"), incident_xgot=last.get("xgot"),
                goal_mouth=(gx, gz), body=s["bodyPart"], situation=s["situation"], gm_raw=gm,
                goal_mouth_location=s["goalMouthLocation"], n_actions=len(acts), timeSeconds=s["timeSeconds"],
                event_types=[a["eventType"] for a in acts], players=[a["player"]["name"] for a in acts])


CARDS = {(g["player"]["name"], g["time"]): card_data(g) for g in goals_inc}


def card(nn, slug, key, l1, l2, minute_label, score, how, fact, edit):
    c = dict(CARDS[key])
    c.update(minute_label=minute_label, scorer=key[0], score=score, how=how, fact=fact, edit=edit, gk_label="Remiro")
    png, dj = P(nn, slug)
    data = {k: v for k, v in c.items()}
    data["source"] = (f"{F1}:incidents[incidentType=goal,time={key[1]}].footballPassingNetworkAction[] (pass sequence, shot and gk coordinates); "
                      f"xG/xGOT/goalMouthCoordinates/goalMouthLocation/timeSeconds from {F1}:shotmap[player={key[0]},time={key[1]}]")
    data["note"] = ("Barcelona were the home side: coordinates used as given (attacking towards x=100); metres: x*1.05, y*0.68 on a 105x68 pitch; "
                    "shot distance = straight line from the shot point to the centre of the goal; goal-mouth height assumes the bar at z=40 units "
                    "(approximate; the location label is authoritative)")
    cc.goal_card(c, png, l1, l2, data=data, data_path=dj, team_col=cc.BARCA)
    return c


if run("05"):
    c = CARDS[("Raphinha", 1)]
    card("05", "goal-raphinha-01", ("Raphinha", 1), "GOAL 1 · RAPHINHA 1'", "Left to right in five passes, Rodri squares it from inside the box",
         "1'", "1-0", "Left foot · assisted by Rodri",
         "Olmo, Cubarsí and Koundé moved it from the left across to the right, Koundé found Adeyemi on the touchline, "
         "Adeyemi's pass found Rodri inside the box and Rodri squared it for Raphinha about three metres out.",
         f"Scored {c['timeSeconds']} seconds in. Raphinha's finish carried {cc.hu('{:.2f}', c['xg'])} xG, the biggest chance of the match.")
if run("06"):
    c = CARDS[("Raphinha", 5)]
    mm, ss = divmod(c["timeSeconds"], 60)
    card("06", "goal-raphinha-05", ("Raphinha", 5), "GOAL 2 · RAPHINHA 5'", "A direct free kick from the left, low into the left side of the goal",
         "5'", "2-0", "Direct free kick · left foot",
         f"Raphinha struck the free kick from about {cc.hu('{:.0f}', c['shot_m'])} metres, left of centre, and it went in low to the left of the goal "
         f"past Remiro. A single action: no pass before it.",
         f"{cc.hu('{:.2f}', c['xg'])} xG, {cc.hu('{:.2f}', c['xgot'])} xGOT. Barça were 2-0 up after {mm} minutes {ss} seconds.")
if run("07"):
    c = CARDS[("João Cancelo", 51)]
    card("07", "goal-cancelo-51", ("João Cancelo", 51), "GOAL 3 · JOÃO CANCELO 51'", "Ten men, five minutes into the second half, from distance",
         "51'", "3-0", "Right foot · assist: Raphinha",
         f"Cancelo, on at half-time for Adeyemi, shot from about {cc.hu('{:.0f}', c['shot_m'])} metres, left of centre and outside the box, and put it high "
         "into the right of the goal. Assist: Raphinha. The data hold only the shot for this goal, not the pass.",
         f"{cc.hu('{:.2f}', c['xg'])} xG, {cc.hu('{:.2f}', c['xgot'])} xGOT, scored with ten men.")

# ── 08 average positions ─────────────────────────────────────────────────────
if run("08"):
    def norm(side):
        res = []
        for p in avg[side]:
            n = p["player"]["name"]
            if PL[n]["sub"]:
                continue
            res.append(dict(name=n, label="", off=(0, 0), x=p["averageX"], y=p["averageY"], starter=True,
                            shirt=PL[n]["shirt"], points=p.get("pointsCount"), minutes=PL[n]["mins"]))
        return res
    h, a = norm("home"), norm("away")
    png, dj = P("08", "average-positions")
    def roster(lst):
        return " · ".join(f"{p['shirt']} {short(p['name'])}" for p in sorted(lst, key=lambda p: int(p['shirt'])))
    cap = ("Barcelona: " + roster(h) + "\nReal Sociedad: " + roster(a) + "\n"
           "Starters only, average position of each player's touches over the whole match, including the 52 minutes with ten men. "
           "Gerard Martín's dot covers only his 38 minutes. Both teams attack upward.")
    cc.avg_positions(h, a, png, "AVERAGE POSITIONS · STARTERS", "Rodri level with Eric García, Adeyemi the furthest forward",
                     data={"chart": "Average positions", "source": f"{F1}:averagePositions.{{home=Barcelona,away=Real Sociedad}}[].averageX/averageY/pointsCount; starter flag, shirt and minutes from {F2}:lineups",
                           "barcelona": h, "real_sociedad": a, "note": "substitutes excluded; minutes with ten men = 90 - 38 = 52 (regulation time, stoppage time not counted)"},
                     data_path=dj, caption=cap)

# ── 09 match statistics ──────────────────────────────────────────────────────
if run("09"):
    keys = [("Possession %", "ballPossession", "{:g}"), ("xG", "expectedGoals", "{:.2f}"), ("Shots", "totalShotsOnGoal", "{:g}"),
            ("Shots on target", "shotsOnGoal", "{:g}"), ("Big chances", "bigChanceCreated", "{:g}"),
            ("Touches in box", "touchesInOppBox", "{:g}"), ("Accurate passes", "accuratePasses", "{:g}"),
            ("Final-third entries", "finalThirdEntries", "{:g}"), ("Tackles", "totalTackle", "{:g}"), ("Recoveries", "ballRecovery", "{:g}")]
    rows = [(l, *SV(k), f) for l, k, f in keys]
    png, dj = P("09", "match-statistics")
    cc.paired_bars(rows, png, "MATCH STATISTICS COMPARISON", "61% of the ball over 90 minutes, 59% of it after the break with ten men",
                   labels=("Barcelona", OPPN),
                   data={"chart": "Match statistics", "rows": [dict(label=l, barcelona=a, real_sociedad=b, source=src_stat(k)) for (l, k, f), (_, a, b, _) in zip(keys, rows)]},
                   data_path=dj, size=(11, 10.8))

# ── 10 halves ────────────────────────────────────────────────────────────────
if run("10"):
    keys = [("Possession %", "ballPossession", "{:g}"), ("xG", "expectedGoals", "{:.2f}"), ("Shots", "totalShotsOnGoal", "{:g}"),
            ("Shots on target", "shotsOnGoal", "{:g}"), ("Final-third entries", "finalThirdEntries", "{:g}"),
            ("Passes", "passes", "{:g}"), ("Tackles", "totalTackle", "{:g}")]
    rows = [(l, *SV(k, "1ST"), *SV(k, "2ND"), f) for l, k, f in keys]
    png, dj = P("10", "halves")
    l1, l2 = "FIRST HALF V SECOND HALF", "Against ten men after the break, Real Sociedad's final-third entries rose from 12 to 29"
    note = "Bars normalised per row to the largest of the four values. Gerard Martín was sent off at 38': the first half includes 37 minutes of 11 v 11."
    titles = ("1st half (red card at 38')", "2nd half (ten men throughout)")
    dd = {"chart": "Halves", "rows": [dict(label=l, barcelona_1st=b1, real_sociedad_1st=o1, barcelona_2nd=b2, real_sociedad_2nd=o2,
                                          source=src_stat(k, "1ST") + " ; " + src_stat(k, "2ND"))
                                     for (l, k, f), (_, b1, o1, b2, o2, _) in zip(keys, rows)]}
    cc.halves_bars(rows, png, l1, l2, data=dd, data_path=dj, note=note, panel_titles=titles)
    cc.halves_bars(rows, os.path.join(OUTX, "x-10-halves.png"), l1, l2, size=X_SIZE, note=note, panel_titles=titles)

# ── 11 xG card ───────────────────────────────────────────────────────────────
if run("11"):
    gb, go = meta["homeScore"], meta["awayScore"]
    rows = [("xG", *SV("expectedGoals"), "{:.2f}"), ("xG on target (xGOT)", *SV("expectedGoalsOnTarget"), "{:.2f}"),
            ("Big chances", *SV("bigChanceCreated"), "{:g}"), ("Shots", *SV("totalShotsOnGoal"), "{:g}"),
            ("Shots on target", *SV("shotsOnGoal"), "{:g}"), ("Goals", gb, go, "{:g}")]
    gp_b, gp_o = SV("goalsPrevented")
    b1, o1 = SV("expectedGoals", "1ST"); b2, o2 = SV("expectedGoals", "2ND")
    xb, xo = SV("expectedGoals")
    halves = [("xG first half", cc.hu("{:.2f}", b1), cc.hu("{:.2f}", o1)), ("xG second half", cc.hu("{:.2f}", b2), cc.hu("{:.2f}", o2)),
              ("Goals minus xG", cc.hu("{:+.2f}", gb - xb), cc.hu("{:+.2f}", go - xo)),
              ("Goals prevented (keepers)", cc.hu("{:+.2f}", gp_b), cc.hu("{:+.2f}", gp_o))]
    png, dj = P("11", "xg-card")
    l1, l2 = "xG COMPARISON", "Three goals from 2.85 xG; Real Sociedad's 0.90 xG brought nothing"
    cc.xg_card({"rows": rows, "halves": halves}, png, l1, l2,
               data={"chart": "xG card", "rows": [dict(label=r[0], barcelona=r[1], real_sociedad=r[2]) for r in rows], "halves": halves,
                     "goals_prevented_raw": [gp_b, gp_o],
                     "source": f"{F1} statistics periods ALL/1ST/2ND keys expectedGoals, expectedGoalsOnTarget, bigChanceCreated, totalShotsOnGoal, shotsOnGoal, goalsPrevented (Barcelona = homeValue); goals from {F0} homeScore/awayScore",
                     "formula": "goals minus xG = score - expectedGoals (ALL); goals prevented is the raw statistic (xGOT faced minus goals conceded)"},
               data_path=dj)

# ── 12 team radar ────────────────────────────────────────────────────────────
if run("12"):
    pa_b = round(100 * S("accuratePasses")["homeValue"] / S("passes")["homeValue"], 1)
    pa_o = round(100 * S("accuratePasses")["awayValue"] / S("passes")["awayValue"], 1)
    axes = [("Possession %", *SV("ballPossession")), ("Shots on Target", *SV("shotsOnGoal")), ("xG", *SV("expectedGoals")),
            ("Final Third\nEntries", *SV("finalThirdEntries")), ("Tackles", *SV("totalTackle")), ("Duel Win %", *SV("duelWonPercent")),
            ("Pass\nAccuracy %", pa_b, pa_o)]
    png, dj = P("12", "team-radar")
    cc.team_radar(axes, png, "TEAM PERFORMANCE RADAR", "Barça ahead on five axes; Real Sociedad on tackles (18 to 6) and duels",
                  data={"chart": "Team radar", "axes": [dict(label=a[0].replace("\n", " "), barcelona=a[1], real_sociedad=a[2]) for a in axes],
                        "source": f"{F1} statistics ALL: ballPossession, shotsOnGoal, expectedGoals, finalThirdEntries, totalTackle, duelWonPercent; pass accuracy = accuratePasses/passes*100 (Barcelona = homeValue)"},
                  data_path=dj)


# ── 13 Rodri pizza ───────────────────────────────────────────────────────────
def pct(metric_vals, v):
    below = sum(1 for x in metric_vals if x < v)
    eq = sum(1 for x in metric_vals if x == v)
    return round(100 * (below + 0.5 * eq) / len(metric_vals))


if run("13"):
    defs = [
        ("Accurate\npasses", lambda n: ps(n, "accuratePass"), "{:g}", "accuratePass"),
        ("Pass\naccuracy %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.1f}", "accuratePass/totalPass*100"),
        ("Touches", lambda n: ps(n, "touches"), "{:g}", "touches"),
        ("Key passes", lambda n: ps(n, "keyPass"), "{:g}", "keyPass"),
        ("xA", lambda n: ps(n, "expectedAssists"), "{:.2f}", "expectedAssists"),
        ("Long balls\ncompleted", lambda n: ps(n, "accurateLongBalls"), "{:g}", "accurateLongBalls"),
        ("Opp-half passes\ncompleted", lambda n: ps(n, "accurateOppositionHalfPasses"), "{:g}", "accurateOppositionHalfPasses"),
        ("Recoveries", lambda n: ps(n, "ballRecovery"), "{:g}", "ballRecovery"),
        ("Duels won", lambda n: ps(n, "duelWon"), "{:g}", "duelWon"),
        ("Tackles +\ninterceptions", lambda n: ps(n, "totalTackle") + ps(n, "interceptionWon"), "{:g}", "totalTackle+interceptionWon"),
    ]
    rows, table = [], {}
    for lbl, fn, fmt, key in defs:
        vals = [fn(n) for n in BARCA_OUT45]
        v = fn("Rodri")
        p = pct(vals, v)
        rows.append((lbl, cc.hu(fmt, v), p))
        table[lbl.replace("\n", " ")] = {"rodri": v, "percentile": p, "stat": key,
                                         "source": f"{F2}:items[0].lineups.home.players[].statistics.{key}",
                                         "set_values": dict(zip(BARCA_OUT45, vals))}
    png, dj = P("13", "rodri-pizza")
    data = {"chart": "Rodri pizza",
            "set": f"Barcelona outfield players with 45+ minutes in this match (n={len(BARCA_OUT45)}, Rodri included): " + ", ".join(BARCA_OUT45),
            "excluded": {n: PL[n]["mins"] for n in BARCA_OUT if n not in BARCA_OUT45},
            "basis": "raw match totals, not per 90",
            "percentile_formula": "(players below + 0.5*players equal, including Rodri) / n * 100",
            "rating": ps("Rodri", "rating"), "rating_src": src_pl("Rodri", "rating"), "metrics": table}
    cc.pizza(rows, png, "RODRI · 90 MINUTES · RATING 10", "104 of 108 passes, 120 touches, three key passes and the first assist",
             data=data, data_path=dj, centre=cc.hu("{:g}", ps("Rodri", "rating")),
             note=f"Percentile rank among Barça's {len(BARCA_OUT45)} outfield players with 45+ minutes in this match (Rodri included) · raw match totals")

# ── 14 creators ──────────────────────────────────────────────────────────────
if run("14"):
    cand = [n for n in BARCA_PLAYED if ps(n, "keyPass") > 0 or ps(n, "expectedAssists") >= 0.05 or ps(n, "bigChanceCreated") > 0]
    cand.sort(key=lambda n: (-ps(n, "expectedAssists")))
    g1 = {short(n): ps(n, "expectedAssists") for n in cand}
    g2 = {short(n): ps(n, "keyPass") for n in cand}
    g3 = {short(n): ps(n, "bigChanceCreated") for n in cand}
    png, dj = P("14", "creators")
    tot = sum(ps(n, "expectedAssists") for n in BARCA_PLAYED)
    data = {"chart": "Creators", "source": f"{F2}:items[0].lineups.home.players[].statistics.{{expectedAssists,keyPass,bigChanceCreated}}",
            "rule": "Barça players with a key pass, a big chance created, or xA >= 0.05", "xA": g1, "keyPasses": g2, "bigChancesCreated": g3,
            "minutes": {short(n): PL[n]["mins"] for n in cand},
            "team_xA_sum": round(tot, 4), "team_keyPass_sum": sum(ps(n, "keyPass") for n in BARCA_PLAYED),
            "rodri_share_of_team_xA": round(ps("Rodri", "expectedAssists") / tot, 4)}
    cc.hbar_groups([("Expected assists (xA)", g1, "{:.2f}"), ("Key passes", g2, "{:g}"), ("Big chances created", g3, "{:g}")],
                   png, "WHO CREATED FOR BARÇA", f"Rodri's 0.79 xA was {cc.hu('{:.0f}', 100 * ps('Rodri', 'expectedAssists') / tot)}% of the team's; Raphinha made four key passes",
                   data=data, data_path=dj, size=(12, 8.4), note="Raw match totals · Gerard Martín played 38 minutes, Adeyemi 45")

# ── 15 creator v finisher ────────────────────────────────────────────────────
if run("15"):
    pl = [dict(name=n, team="home", xa=ps(n, "expectedAssists"), xg=ps(n, "expectedGoals"), mins=PL[n]["mins"],
               src=f"{src_pl(n, 'expectedAssists')} ; {src_pl(n, 'expectedGoals')}")
          for n in BARCA_OUT]
    png, dj = P("15", "creator-finisher")
    lab = ("Raphinha", "Rodri", "Karim Adeyemi", "Gerard Martín", "Fermín López", "João Cancelo")
    cc.scatter_cf(pl, png, "CREATOR VS FINISHER · BARÇA", "Raphinha and Adeyemi the finishers, Rodri the creator",
                  data={"chart": "Creator vs finisher", "set": "Barcelona outfield players who played (goalkeepers excluded)",
                        "source": f"{F2}:items[0].lineups.home.players[].statistics.{{expectedAssists,expectedGoals}} (missing expectedGoals = 0)", "players": pl},
                  data_path=dj, label=lab, xlim=(-0.04, 0.9), ylim=(-0.08, 1.38), legend_entries=[("Barcelona player", cc.BARCA)],
                  note="Raw match totals, not per 90 · Adeyemi and Cancelo played 45 minutes each, Gerard Martín 38")

# ── 16 Adeyemi v Raphinha finishing ──────────────────────────────────────────
if run("16"):
    players, rec = [], {}
    for nm in ("Karim Adeyemi", "Raphinha"):
        ss = sorted([s for s in shots if s["player"]["name"] == nm], key=lambda s: s["timeSeconds"])
        sh = [dict(xg=s["xg"], xgot=s.get("xgot"), outcome=s["shotType"], minute=s["time"], situation=s["situation"],
                   minute_label=mlabel(s["time"], s.get("addedTime")) + (" FK" if s["situation"] == "free-kick" else "")) for s in ss]
        xg = sum(s["xg"] for s in sh); gl_ = sum(1 for s in sh if s["outcome"] == "goal")
        players.append(dict(name=short(nm), summary=f"{len(sh)} shots · {cc.hu('{:.2f}', xg)} xG\n{gl_} goals · {PL[nm]['mins']} minutes", shots=sh))
        rec[nm] = {"shots": sh, "n": len(sh), "xg_sum": round(xg, 4), "goals": gl_, "minutes": PL[nm]["mins"],
                   "lineups_expectedGoals": ps(nm, "expectedGoals"), "lineups_totalShots": ps(nm, "totalShots")}
    # label placement: Raphinha 5' FK (0.035) and 33' (0.057) are close: one above, one below
    for p in players:
        for k, s in enumerate(sorted(p["shots"], key=lambda s: s["xg"])):
            s["up"] = (k % 2 == 1)
    png, dj = P("16", "adeyemi-finishing")
    cc.finishing_strip(players, png, "ADEYEMI V RAPHINHA · EVERY SHOT", "Adeyemi: 1.12 xG, no goal in 45 minutes. Raphinha: 1.20 xG, two goals",
                       data={"chart": "Finishing strip", "source": f"{F1}:shotmap[player=Karim Adeyemi|Raphinha].xg, xgot, shotType, time, situation",
                             "players": rec}, data_path=dj, size=(12, 6.4),
                       note="Each marker is one shot, placed by its xG · Adeyemi was replaced at half-time")


# ── 17 bench impact (Barcelona) ──────────────────────────────────────────────
def xgxa(n):
    return ps(n, "expectedGoals") + ps(n, "expectedAssists")


if run("17"):
    pairs, rec = [], []
    order = [s for s in subs_inc if s["isHome"]]
    for s in order:
        off, on = s["playerOut"]["name"], s["playerIn"]["name"]
        extra = []
        if ps(on, "goals"):
            extra.append(f"{ps(on, 'goals')} goal")
        if ps(on, "goalAssist"):
            extra.append(f"{ps(on, 'goalAssist')} assist")
        if PL[on]["pos"] == "G":
            extra.append(f"{ps(on, 'saves')} save" + ("" if ps(on, 'saves') == 1 else "s"))
        off_extra = []
        if ps(off, "goals"):
            off_extra.append(f"{ps(off, 'goals')} goals")
        if ps(off, "goalAssist"):
            off_extra.append(f"{ps(off, 'goalAssist')} assist")
        if PL[off]["pos"] == "G":
            off_extra.append(f"{ps(off, 'saves')} save" + ("" if ps(off, 'saves') == 1 else "s"))
        pairs.append((f"{short(off)} ({PL[off]['mins']}')" + (" · " + ", ".join(off_extra) if off_extra else ""), xgxa(off),
                      f"{s['time']}' {short(on)} ({PL[on]['mins']}')" + (" · " + ", ".join(extra) if extra else ""), xgxa(on)))
        rec.append(dict(minute=s["time"], injury=s.get("injury"), off=off, off_mins=PL[off]["mins"], off_xg=ps(off, "expectedGoals"), off_xa=ps(off, "expectedAssists"),
                        off_goals=ps(off, "goals"), off_assists=ps(off, "goalAssist"), off_saves=ps(off, "saves") if PL[off]["pos"] == "G" else None,
                        on=on, on_mins=PL[on]["mins"], on_xg=ps(on, "expectedGoals"), on_xa=ps(on, "expectedAssists"),
                        on_goals=ps(on, "goals"), on_assists=ps(on, "goalAssist"), on_saves=ps(on, "saves") if PL[on]["pos"] == "G" else None,
                        on_rating=ps(on, "rating", None)))
    png, dj = P("17", "bench-impact")
    data = {"chart": "Bench impact", "source": f"subs from {F1}:incidents[incidentType=substitution,isHome=true]; minutes/xG/xA/goals/assists/saves from {F2}:items[0].lineups.home.players[].statistics",
            "formula": "value = expectedGoals + expectedAssists (missing = 0)", "pairs": rec,
            "subs_goals": sum(r["on_goals"] for r in rec), "subs_assists": sum(r["on_assists"] for r in rec),
            "subs_on_sum": round(sum(r["on_xg"] + r["on_xa"] for r in rec), 4)}
    note = "Raw totals for the minutes each man played (minutes in brackets) · Livaković replaced the injured Joan García"
    cc.bench_impact(pairs, png, "WHAT CAME OFF, WHAT CAME ON", "Cancelo's goal the bench's only direct contribution; Livaković made three saves",
                    data=data, data_path=dj, note=note, size=(12, 8.6))

# ── 18 midfield matrix ───────────────────────────────────────────────────────
if run("18"):
    mids = ["Rodri", "Fermín López", "Dani Olmo", "Pedri", "Eric García"]
    cols = [("Minutes", lambda n: PL[n]["mins"], "{:g}"),
            ("Passes\n(acc./total)", lambda n: ps(n, "accuratePass"), None),
            ("Pass\nacc. %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.0f}"),
            ("Key\npasses", lambda n: ps(n, "keyPass"), "{:g}"),
            ("Recoveries", lambda n: ps(n, "ballRecovery"), "{:g}"),
            ("Duels won", lambda n: ps(n, "duelWon"), "{:g}"),
            ("Touches", lambda n: ps(n, "touches"), "{:g}")]
    vals, disp, rec = [], [], {}
    for n in mids:
        row, drow = [], []
        rec[n] = {"minutes": PL[n]["mins"], "position": PL[n]["pos"]}
        for lbl, fn, fmt in cols:
            v = fn(n)
            row.append(v)
            drow.append(f"{ps(n, 'accuratePass')}/{ps(n, 'totalPass')}" if fmt is None else cc.hu(fmt, v))
            rec[n][lbl.replace("\n", " ")] = round(v, 3)
        rec[n]["source"] = f"{F2}:items[0].lineups.home.players[name={n}].statistics.{{minutesPlayed,accuratePass,totalPass,keyPass,ballRecovery,duelWon,touches}}"
        vals.append(row); disp.append(drow)
    png, dj = P("18", "midfield-matrix")
    rl = [f"{short(n) if n != 'Eric García' else 'Eric García (D)'}" for n in mids]
    cc.matrix(rl, [c[0] for c in cols], vals, disp, png,
              "THE MIDFIELD, MATCH TOTALS", "Rodri: 108 passes, 96% accurate, 120 touches, three key passes",
              data={"chart": "Midfield matrix", "basis": "raw match totals (not per 90)",
                    "formula": "pass accuracy = accuratePass/totalPass*100", "players": rec}, data_path=dj,
              note="Raw match totals · Pedri played 18 minutes · Eric García, a defender, is included for comparison · shading is per column")

# ── 19 score card ────────────────────────────────────────────────────────────
if run("19"):
    xb, xo = SV("expectedGoals")
    d = {"title": "BARCELONA 3-0 REAL SOCIEDAD", "line2": "Raphinha twice in five minutes, Cancelo after the break, ten men from 38'",
         "venue_line": f"{meta['venue']}  |  Half-time {meta['homeScoreHalftime']}-{meta['awayScoreHalftime']}  |  Raphinha 1', 5' (free kick) · Cancelo 51'",
         "red_line": "Red card: Gerard Martín 38' (VAR upgrade)",
         "score": f"{meta['homeScore']}-{meta['awayScore']}",
         "stats": [(cc.hu("{:.2f}", xb), "Barcelona xG"), (cc.hu("{:.2f}", xo), OPPN + " xG"),
                   (str(SV('totalShotsOnGoal')[0]), "Barcelona shots"), (str(SV('ballPossession')[0]) + "%", "Barcelona possession")]}
    png, dj = P("19", "score-card")
    data = dict(d, source=f"{F0} (score, half-time, venue); goals and red card from {F1} incidents (VAR cardUpgrade at 37', red card 38'); "
                          f"{F1} statistics ALL expectedGoals, totalShotsOnGoal, ballPossession (homeValue = Barcelona)")
    cc.score_card(d, png, data=data, data_path=dj)
    cc.score_card(d, os.path.join(OUTX, "x-19-score-card.png"), size=X_SIZE)

print("done")
