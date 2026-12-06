"""Build every chart for the Barcelona 4-1 Celta Vigo review from raw/*.json.
Run: python3 review/chart-lib/build_charts.py   (from the match folder or anywhere)
Each chart writes review/charts/NN-*.png and review/chart-data/NN.json.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import celta_charts as cc

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw")
OUT = os.path.join(M, "review", "charts")
OUTX = os.path.join(M, "review", "charts-x")
DAT = os.path.join(M, "review", "chart-data")


def item(f):
    return json.load(open(os.path.join(RAW, f)))["items"][0]


stats = item("statistics.json")["statistics"]
lu = item("lineups.json")["lineups"]
inc = item("incidents.json")["incidents"]
shots = item("shotmap.json")["shotmap"]
mom = item("momentum.json")["momentum"]
avg = item("averagePositions.json")["averagePositions"]
th = item("teamHeatmaps.json")
season = item("team-2817-standings+seasonStatistics+squad.json")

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


def run(nn):
    return not ONLY or nn in ONLY


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}.json")


# goals with build-up, chronological
goals_inc = sorted([i for i in inc if i["incidentType"] == "goal"], key=lambda i: i["time"])
subs_inc = sorted([i for i in inc if i["incidentType"] == "substitution"], key=lambda i: i["time"])


def shot_for(goal):
    for s in shots:
        if s["shotType"] == "goal" and s["player"]["name"] == goal["player"]["name"] and s["time"] == goal["time"]:
            return s
    raise KeyError(goal["player"]["name"])


# ── 01 average positions ─────────────────────────────────────────────────────
if run("01"):
    def pts(side):
        out = []
        for p in avg[side]:
            n = p["player"]["name"] if isinstance(p.get("player"), dict) else p["player"]
            out.append(dict(name=n, label=n.split(" ")[-1] if n not in ("Fermín López", "Eric García", "Joan García", "Gabriel Jesus", "Gerard Martín", "Hugo Álvarez", "Hugo Burcio", "Iago Aspas", "Javi Galán", "Javi Rodríguez", "Marcos Alonso", "Pablo Durán", "Álvaro Núñez", "Sergio Carreira") else n,
                            x=p["averageX"], y=p["averageY"], starter=not PL[n]["sub"], shirt=PL[n]["shirt"],
                            points=p.get("pointsCount")))
        return out
    raw_avg = item("averagePositions.json")["averagePositions"]
    # normalise raw structure
    def norm(side):
        res = []
        for p in raw_avg[side]:
            n = p["player"]["name"]
            short = {"Fermín López": "Fermín", "Eric García": "Eric García", "Joan García": "Joan García",
                     "Gabriel Jesus": "G. Jesus", "Gerard Martín": "G. Martín", "Anthony Gordon": "Gordon",
                     "Karim Adeyemi": "Adeyemi", "João Cancelo": "Cancelo", "Jules Koundé": "Koundé",
                     "Pau Cubarsí": "Cubarsí", "Dani Olmo": "Olmo", "Brian Fariñas": "Fariñas",
                     "Ionuț Radu": "Radu", "Javi Rodríguez": "J. Rodríguez", "Sebastián Cáceres": "Cáceres",
                     "Marcos Alonso": "M. Alonso", "Álvaro Núñez": "Á. Núñez", "Andrés Antañón": "Antañón",
                     "Ilaix Moriba": "Moriba", "Sergio Carreira": "Carreira", "Javier Rueda": "Rueda",
                     "Pablo Durán": "Durán", "Couhaib Driouech": "Driouech", "Javi Galán": "Galán",
                     "Hugo Álvarez": "H. Álvarez", "Williot Swedberg": "Swedberg", "Hugo Burcio": "Burcio",
                     "Iago Aspas": "Aspas"}.get(n, n)
            res.append(dict(name=n, label=short, x=p["averageX"], y=p["averageY"], starter=not PL[n]["sub"],
                            shirt=PL[n]["shirt"], points=p.get("pointsCount")))
        return res
    h, a = norm("home"), norm("away")
    png, dj = P("01", "average-positions")
    cc.avg_positions(h, a, png, "AVERAGE POSITIONS", "Rodri holds the middle, Adeyemi takes Lamine's touchline",
                     data={"chart": "Average positions", "source": "raw/averagePositions.json:averagePositions.{home,away}[].averageX/averageY/pointsCount; starter flag and shirt from raw/lineups.json",
                           "home": h, "away": a}, data_path=dj)

# ── 02 momentum ──────────────────────────────────────────────────────────────
if run("02"):
    pts_ = mom["graphPoints"]
    gl = [dict(minute=g["time"], team="home" if g["isHome"] else "away",
               label=g["player"]["name"].split(" ")[-1] if g["player"]["name"] != "Raphinha" else "Raphinha") for g in goals_inc]
    png, dj = P("02", "momentum")
    first = [p for p in pts_ if p["minute"] <= 45.5]
    data = {"chart": "Momentum", "source": "raw/momentum.json:momentum.graphPoints[] (minute,value; positive = Barcelona)",
            "points": pts_, "goals": gl,
            "derived": {"first_half_minutes_positive": sum(1 for p in first if p["value"] > 0),
                        "first_half_points": len(first),
                        "first_half_minutes_negative": sum(1 for p in first if p["value"] < 0)}}
    cc.momentum(pts_, gl, png, "MATCH MOMENTUM", "Barça leaned on Celta for 42 minutes before the door gave", data=data, data_path=dj)

# ── 03 xG race ───────────────────────────────────────────────────────────────
def race_inputs():
    hs, as_ = [], []
    for s in sorted(shots, key=lambda s: s["timeSeconds"]):
        t = s["timeSeconds"] / 60.0
        rec = dict(t=round(t, 2), xg=s["xg"], goal=s["shotType"] == "goal", player=s["player"]["name"], minute=s["time"], addedTime=s.get("addedTime"))
        (hs if s["isHome"] else as_).append(rec)
    return hs, as_


if run("03"):
    hs, as_ = race_inputs()
    png, dj = P("03", "xg-race")
    data = {"chart": "Cumulative xG race", "source": "raw/shotmap.json:shotmap[].timeSeconds, .xg, .shotType, .isHome",
            "home": hs, "away": as_, "home_total": round(sum(s["xg"] for s in hs), 4), "away_total": round(sum(s["xg"] for s in as_), 4),
            "home_first_half": round(sum(s["xg"] for s in hs if s["minute"] <= 45), 4),
            "away_first_half": round(sum(s["xg"] for s in as_ if s["minute"] <= 45), 4)}
    cap = "Each step is one shot. End labels are the official team totals; Celta's shot values sum to %.2f by rounding." % data["away_total"]
    data["end_labels_official"] = list(SV("expectedGoals")); data["end_labels_src"] = src_stat("expectedGoals")
    cc.xg_race(hs, as_, png, "CUMULATIVE xG RACE", "A steady climb, then the second half pulled away", data=data, data_path=dj,
               end_labels=SV("expectedGoals"), caption=cap)
    cc.xg_race(hs, as_, os.path.join(OUTX, "x-03-xg-race.png"), "CUMULATIVE xG RACE",
               "A steady climb, then the second half pulled away", size=(12, 6.75), end_labels=SV("expectedGoals"), caption=cap)

# ── goal cards ───────────────────────────────────────────────────────────────

def card_data(g, flip=False):
    acts = g["footballPassingNetworkAction"]
    def f(c):
        if c is None:
            return None
        return (100 - c["x"], 100 - c["y"]) if flip else (c["x"], c["y"])
    actions = []
    carry_m = 0
    for i, a in enumerate(acts):
        et = a["eventType"]
        p0 = f(a["playerCoordinates"])
        if et == "pass":
            p1 = f(a.get("passEndCoordinates"))
            actions.append(("pass", p0[0], p0[1], p1[0], p1[1], a["player"]["name"], bool(a.get("isAssist"))))
        elif et == "ball-movement":
            nxt = next((b for b in acts[i + 1:] if b["player"]["name"] == a["player"]["name"]), None)
            if nxt:
                p1 = f(nxt["playerCoordinates"])
                d = math.hypot((p1[0] - p0[0]) * 1.05, (p1[1] - p0[1]) * 0.68)
                carry_m = max(carry_m, d)
                actions.append(("carry", p0[0], p0[1], p1[0], p1[1], a["player"]["name"], round(d, 1)))
        elif et in ("miss", "save") and a.get("isAssist"):
            # a shot that became the assist: draw it as the assisting ball
            actions.append(("pass", p0[0], p0[1], f(acts[i + 1]["playerCoordinates"])[0], f(acts[i + 1]["playerCoordinates"])[1],
                            a["player"]["name"] + " (shot)", True))
        elif et == "save":
            actions.append(("save", p0[0], p0[1], None, None, a["player"]["name"], False))
    last = acts[-1]
    shot = f(last["playerCoordinates"])
    gk = f(last.get("gkCoordinates")) if last.get("gkCoordinates") else None
    shot_m = math.hypot((100 - shot[0]) * 1.05, (shot[1] - 50) * 0.68)
    s = shot_for(g)
    gm = s["goalMouthCoordinates"]
    # goal-mouth: y<50 = shooter's right; posts at 44.62/55.38 of pitch width, bar taken at z=40 units (low/high split in the data falls between z 19.6 and 21.5) (sofascore scale)
    gx = (55.38 - gm["y"]) / (55.38 - 44.62) * 7.32
    gz = min(gm["z"] / 40.0 * 2.44, 2.6)
    return dict(actions=actions, shot=shot, gk=gk, shot_m=shot_m, carry_m=carry_m, xg=s["xg"], xgot=s["xgot"],
                goal_mouth=(gx, gz), body=s["bodyPart"], situation=s["situation"], gm_raw=gm, n_actions=len(acts))


CARDS = {}
for g in goals_inc:
    CARDS[(g["player"]["name"], g["time"])] = card_data(g, flip=not g["isHome"])


def card(nn, slug, key, l1, l2, minute_label, score, how, fact, edit, gk_label="Radu", flip=False):
    c = dict(CARDS[key])
    c.update(minute_label=minute_label, scorer=key[0], score=score, how=how, fact=fact, edit=edit, gk_label=gk_label)
    png, dj = P(nn, slug)
    data = {k: v for k, v in c.items()}
    data["source"] = f"raw/incidents.json:incidents[incidentType=goal,time={key[1]}].footballPassingNetworkAction[]; xG/xGOT/goalMouthCoordinates from raw/shotmap.json:shotmap[player={key[0]},time={key[1]}]"
    data["note"] = "metres: x*1.05, y*0.68 on a 105x68 pitch; carry = straight-line distance between the carrier's ball-movement point and his next action"
    cc.goal_card(c, png, l1, l2, data=data, data_path=dj, team_col=cc.BARCA if not flip else cc.OPP)


if run("04"):
    card("04", "goal-gavi", ("Gavi", 42), "GOAL 1 · GAVI 42'", "No build-up, no assist: one strike from outside the box",
         "42'", "1-0", "Right foot · open play, unassisted",
         "The move data holds a single action: Gavi's shot from about 22 metres. Álvaro Núñez is charged with an error leading to a goal, and this was the only goal of his 45 minutes.",
         "Forty-one minutes of patient circulation, settled by the least patient player on the pitch.")

if run("06"):
    card("06", "goal-gordon", ("Anthony Gordon", 57), "GOAL 2 · ANTHONY GORDON 57'", "Five passes from the back, one run, one finish",
         "57'", "2-0", "Right foot · assisted by João Cancelo",
         "Cubarsí to Joan García, García to Rodri, Rodri to Eric García, then Cancelo's long ball down the left for Gordon to run onto, cut in and finish.",
         "A goal built entirely by the rotated XI, one minute after the stars came on.")

if run("07"):
    card("07", "goal-raphinha-1", ("Raphinha", 68), "GOAL 3 · RAPHINHA 68'", "He starts it, Fermín returns it, he finishes it",
         "68'", "3-0", "Left foot · assisted by Fermín López",
         "Raphinha's pass into the right channel, Fermín's ball back across the edge of the box, a first-time finish from about 15 metres.",
         "Twelve minutes on the pitch. Three touches in the move. One goal.")

if run("08"):
    card("08", "goal-raphinha-2", ("Raphinha", 81), "GOAL 4 · RAPHINHA 81'", "Adeyemi gets beyond Radu, Raphinha is on the line",
         "81'", "4-0", "Right foot · assisted by Karim Adeyemi",
         "Pedri, Fariñas, Cubarsí, Gerard Martín's long pass to Adeyemi on the left. Radu came out; Adeyemi carried past him and his shot across goal found Raphinha under two metres from the line.",
         "The xG of 0.997 belongs to Raphinha. The goal mostly belongs to Adeyemi.")

if run("19"):
    card("19", "goal-swedberg", ("Williot Swedberg", 89), "CELTA'S GOAL · SWEDBERG 89'", "A rebound after Joan García's save from Rueda",
         "89'", "4-1", "Right foot · rebound, unassisted",
         "Javi Rodríguez and Moriba moved it through midfield, Swedberg carried and released Rueda on the right, Joan García saved, Swedberg followed in.",
         "Celta's goal came from a 0.10 xG rebound, not from any of their three big chances.", gk_label="Joan García", flip=True)

# ── 05 goal timeline with subs ───────────────────────────────────────────────
if run("05"):
    gl = [dict(minute=g["time"], team="home" if g["isHome"] else "away", scorer=g["player"]["name"]) for g in goals_inc]
    sl = []
    byk = {}
    for s in subs_inc:
        byk.setdefault((s["time"], s["isHome"]), []).append(s)
    for (t, home), ss in sorted(byk.items()):
        names = ", ".join(x["playerIn"]["name"].split(" ")[-1] if x["playerIn"]["name"] not in ("Pedri", "Raphinha", "Gavi") else x["playerIn"]["name"] for x in ss)
        sl.append(dict(minute=t, team="home" if home else "away", label=f"{t}' {names}"))
    png, dj = P("05", "goal-timeline")
    data = {"chart": "Goal timeline", "source": "raw/incidents.json:incidents[incidentType=goal|substitution].time,isHome,player/playerIn/playerOut",
            "goals": gl, "subs": [dict(minute=s["time"], team="home" if s["isHome"] else "away", on=s["playerIn"]["name"], off=s["playerOut"]["name"]) for s in subs_inc]}
    cc.goal_timeline(gl, sl, png, "GOAL TIMELINE", "Three goals in the 34 minutes after the double change", data=data, data_path=dj)

# ── 09 Raphinha pizza (squad percentile, raw match totals) ───────────────────
def xgot_by_player():
    out = {}
    for s in shots:
        if s["isHome"]:
            out[s["player"]["name"]] = out.get(s["player"]["name"], 0) + (s.get("xgot") or 0)
    return out


if run("09"):
    xgot = xgot_by_player()
    def pct(metric_vals, v):
        others = list(metric_vals)
        below = sum(1 for x in others if x < v)
        eq = sum(1 for x in others if x == v)
        return round(100 * (below + 0.5 * eq) / len(others))
    defs = [
        ("Goals", lambda n: ps(n, "goals"), "{:g}"),
        ("xG", lambda n: ps(n, "expectedGoals"), "{:.2f}"),
        ("xG on target", lambda n: xgot.get(n, 0), "{:.2f}"),
        ("Shots on\ntarget", lambda n: ps(n, "onTargetScoringAttempt"), "{:g}"),
        ("Match rating", lambda n: ps(n, "rating"), "{:.1f}"),
        ("Pass\naccuracy %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass") if ps(n, "totalPass") else 0, "{:.0f}"),
        ("Touches", lambda n: ps(n, "touches"), "{:g}"),
        ("Key passes", lambda n: ps(n, "keyPass"), "{:g}"),
        ("Minutes", lambda n: PL[n]["mins"], "{:g}"),
    ]
    rows, table = [], {}
    for lbl, fn, fmt in defs:
        vals = [fn(n) for n in BARCA_OUT]
        v = fn("Raphinha")
        p = pct(vals, v)
        rows.append((lbl, cc.hu(fmt, v), p))
        table[lbl.replace("\n", " ")] = {"raphinha": v, "percentile": p, "squad_values": dict(zip(BARCA_OUT, vals))}
    png, dj = P("09", "raphinha-pizza")
    data = {"chart": "Raphinha pizza", "set": f"Barcelona outfield players who played (n={len(BARCA_OUT)}), raw match totals, not per 90",
            "percentile_formula": "(players below + 0.5*players equal, including Raphinha) / n * 100",
            "source": "raw/lineups.json:lineups.home.players[].statistics.{goals,expectedGoals,onTargetScoringAttempt,rating,accuratePass,totalPass,touches,keyPass,minutesPlayed}; xGOT summed from raw/shotmap.json:shotmap[isHome].xgot",
            "metrics": table}
    cc.pizza(rows, png, "RAPHINHA · PLAYER OF THE MATCH", "The most dangerous 34 minutes in the squad, on 17 touches",
             data=data, data_path=dj, centre="8.4",
             note=f"Percentile rank among Barcelona's {len(BARCA_OUT)} outfield players who played · raw match totals, not per 90")

# ── 10 bench impact ──────────────────────────────────────────────────────────
def xgxa(n):
    return ps(n, "expectedGoals") + ps(n, "expectedAssists")


if run("10"):
    pairs, rec = [], []
    for s in [x for x in subs_inc if x["isHome"]]:
        off, on = s["playerOut"]["name"], s["playerIn"]["name"]
        pairs.append((f"{off} ({PL[off]['mins']}')", xgxa(off), f"{on} ({PL[on]['mins']}')", xgxa(on)))
        rec.append(dict(minute=s["time"], off=off, off_mins=PL[off]["mins"], off_xg=ps(off, "expectedGoals"), off_xa=ps(off, "expectedAssists"),
                        off_goals=ps(off, "goals"), off_assists=ps(off, "goalAssist"),
                        on=on, on_mins=PL[on]["mins"], on_xg=ps(on, "expectedGoals"), on_xa=ps(on, "expectedAssists"),
                        on_goals=ps(on, "goals"), on_assists=ps(on, "goalAssist")))
    png, dj = P("10", "bench-impact")
    data = {"chart": "Bench impact", "source": "subs from raw/incidents.json:incidents[incidentType=substitution,isHome=true]; minutes/xG/xA from raw/lineups.json:lineups.home.players[].statistics.{minutesPlayed,expectedGoals,expectedAssists}",
            "formula": "value = expectedGoals + expectedAssists (missing = 0)", "pairs": rec}
    note = "Raw totals for the minutes each man played (minutes in brackets) · xG and xA as recorded per player"
    cc.bench_impact(pairs, png, "WHAT CAME OFF, WHAT CAME ON", "Raphinha's 34 minutes outweighed everything around them",
                    data=data, data_path=dj, note=note)
    cc.bench_impact(pairs, os.path.join(OUTX, "x-10-bench-impact.png"), "WHAT CAME OFF, WHAT CAME ON",
                    "Raphinha's 34 minutes outweighed everything around them", size=(12, 6.75), note=note)

# ── 11 Adeyemi versus ────────────────────────────────────────────────────────
if run("11"):
    defs = [("Key passes", "keyPass", "{:g}"), ("Big chances created", "bigChanceCreated", "{:g}"),
            ("Expected assists (xA)", "expectedAssists", "{:.2f}"), ("Expected goals (xG)", "expectedGoals", "{:.2f}"),
            ("Shots", "totalShots", "{:g}"), ("Progressive carries", "progressiveBallCarriesCount", "{:g}"),
            ("Carry distance (m)", "totalBallCarriesDistance", "{:.0f}"), ("Dribbles completed", "wonContest", "{:g}"),
            ("Big chances missed", "bigChanceMissed", "{:g}"), ("Possession lost", "possessionLostCtrl", "{:g}")]
    rows, rec = [], []
    for lbl, k, fmt in defs:
        others = [(ps(n, k), n) for n in BARCA_OUT if n != "Karim Adeyemi"]
        bv, bn = max(others)
        ties = [n for v, n in others if v == bv]
        bname = " / ".join(sorted(ties)) if len(ties) <= 2 else f"{len(ties)} players"
        rows.append((lbl, ps("Karim Adeyemi", k), bv, bname, fmt))
        rec.append(dict(metric=lbl, key=k, adeyemi=ps("Karim Adeyemi", k), next_best=bv, next_best_players=ties,
                        src=src_pl("Karim Adeyemi", k)))
    png, dj = P("11", "adeyemi")
    cc.versus_bars(rows, png, "KARIM ADEYEMI · 90 MINUTES", "Lamine's touchline, and almost everything else except a goal",
                   "Karim Adeyemi", data={"chart": "Adeyemi vs next best", "source": "raw/lineups.json:lineups.home.players[].statistics", "rows": rec},
                   data_path=dj, note="Each metric: Adeyemi against the best figure from any other Barcelona outfield player in this match")

# ── 12 creators ──────────────────────────────────────────────────────────────
if run("12"):
    cand = [n for n in BARCA_PLAYED if ps(n, "keyPass") > 0 or ps(n, "expectedAssists") >= 0.1 or ps(n, "bigChanceCreated") > 0]
    cand.sort(key=lambda n: -ps(n, "expectedAssists"))
    g1 = {n: ps(n, "expectedAssists") for n in cand}
    g2 = {n: ps(n, "keyPass") for n in cand}
    g3 = {n: ps(n, "bigChanceCreated") for n in cand}
    png, dj = P("12", "creators")
    data = {"chart": "Creators", "source": "raw/lineups.json:lineups.home.players[].statistics.{expectedAssists,keyPass,bigChanceCreated}",
            "rule": "players with a key pass, a big chance created, or xA >= 0.10", "xA": g1, "keyPasses": g2, "bigChancesCreated": g3,
            "team_bigChanceCreated_sum": sum(ps(n, 'bigChanceCreated') for n in BARCA_PLAYED)}
    cc.hbar_groups([("Expected assists (xA)", g1, "{:.2f}"), ("Key passes", g2, "{:g}"), ("Big chances created", g3, "{:g}")],
                   png, "WHO CREATED FOR BARÇA", "Adeyemi first on every count; Joan García made a big chance too",
                   data=data, data_path=dj, size=(12, 7.6))

# ── 13 creator v finisher ────────────────────────────────────────────────────
if run("13"):
    pl = [dict(name=n, team=PL[n]["side"], xa=ps(n, "expectedAssists"), xg=ps(n, "expectedGoals"), mins=PL[n]["mins"])
          for n in PL if PL[n]["mins"] > 0 and PL[n]["pos"] != "G"]
    png, dj = P("13", "creator-finisher")
    lab = ("Karim Adeyemi", "Raphinha", "Anthony Gordon", "Fermín López", "Rodri", "Gavi", "Ilaix Moriba", "Javier Rueda",
           "Williot Swedberg", "Sergio Carreira")
    cc.scatter_cf(pl, png, "CREATOR VS FINISHER", "Adeyemi alone in the top-right corner",
                  data={"chart": "Creator vs finisher", "source": "raw/lineups.json:lineups.{home,away}.players[].statistics.{expectedAssists,expectedGoals}", "players": pl},
                  data_path=dj, label=lab)

# ── 14 match statistics (spec 4.1) ───────────────────────────────────────────
if run("14"):
    keys = [("Possession %", "ballPossession", "{:g}"), ("xG", "expectedGoals", "{:.2f}"), ("Big Chances", "bigChanceCreated", "{:g}"),
            ("Total Shots", "totalShotsOnGoal", "{:g}"), ("Shots on Target", "shotsOnGoal", "{:g}"), ("GK Saves", "goalkeeperSaves", "{:g}"),
            ("Corners", "cornerKicks", "{:g}"), ("Fouls", "fouls", "{:g}")]
    rows = [(l, *SV(k), f) for l, k, f in keys]
    png, dj = P("14", "match-statistics")
    cc.paired_bars(rows, png, "MATCH STATISTICS COMPARISON", "Barça had the ball, the shots and the chances; the fouls finished level",
                   data={"chart": "Match statistics", "rows": [dict(label=l, home=a, away=b, src=src_stat(k)) for (l, k, f), (_, a, b, _) in zip(keys, rows)]},
                   data_path=dj)

# ── 15 team radar (spec 4.6) ─────────────────────────────────────────────────
if run("15"):
    pa_h = round(100 * S("accuratePasses")["homeValue"] / S("passes")["homeValue"], 1)
    pa_a = round(100 * S("accuratePasses")["awayValue"] / S("passes")["awayValue"], 1)
    axes = [("Possession %", *SV("ballPossession")), ("Shots on Target", *SV("shotsOnGoal")), ("xG", *SV("expectedGoals")),
            ("Final Third\nEntries", *SV("finalThirdEntries")), ("Tackles", *SV("totalTackle")), ("Duel Win %", *SV("duelWonPercent")),
            ("Pass\nAccuracy %", pa_h, pa_a)]
    png, dj = P("15", "team-radar")
    cc.team_radar(axes, png, "TEAM PERFORMANCE RADAR", "Barça owned the ball; Celta won the fights and the entries",
                  data={"chart": "Team radar", "axes": [dict(label=a[0].replace("\n", " "), home=a[1], away=a[2]) for a in axes],
                        "source": "raw/statistics.json ALL: ballPossession, shotsOnGoal, expectedGoals, finalThirdEntries, totalTackle, duelWonPercent; pass accuracy = accuratePasses/passes*100"},
                  data_path=dj)

# ── 16 team heatmaps ─────────────────────────────────────────────────────────
if run("16"):
    hp, ap = th["homeTeamHeatmap"]["playerPoints"], th["awayTeamHeatmap"]["playerPoints"]
    fin = lambda pts: round(100 * sum(1 for p in pts if p["x"] > 200 / 3) / len(pts), 1)
    own = lambda pts: round(100 * sum(1 for p in pts if p["x"] < 100 / 3) / len(pts), 1)
    png, dj = P("16", "team-heatmaps")
    cc.team_heatmaps(hp, ap, png, "TEAM HEATMAPS", "Barça lived down their left; Celta came down their right",
                     data={"chart": "Team heatmaps", "source": "raw/teamHeatmaps.json:items[0].{homeTeamHeatmap,awayTeamHeatmap}.playerPoints[]",
                           "home_points": len(hp), "away_points": len(ap), "home_final_third_pct": fin(hp), "away_final_third_pct": fin(ap),
                           "home_own_third_pct": own(hp), "away_own_third_pct": own(ap),
                           "formula": "share of playerPoints with x > 200/3 (final third) / x < 100/3 (own third)"},
                     data_path=dj)

# ── 17 shot map ──────────────────────────────────────────────────────────────
# label offsets (metres) for goal labels, with leader lines: keeps each label beside its own marker
LABEL_OFF = {("Anthony Gordon", 57): (-6, 9), ("Raphinha", 68): (-18, 3), ("Raphinha", 81): (-2, -14),
             ("Gavi", 42): (-3, -10), ("Williot Swedberg", 89): (8, 7)}


def shotmap_inputs():
    out = []
    for s in shots:
        x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
        if s["isHome"]:
            X, Y = cc.L - x * 1.05, (100 - y) * 0.68
            # shotmap y is mirrored relative to the build-up frame for the home side
            Y = (100 - (100 - y)) * 0.68 if False else (100 - y) * 0.68
            hx, hy = 100 - x, 100 - y   # home frame
            X, Y = hx * 1.05, hy * 0.68
        else:
            X, Y = x * 1.05, y * 0.68
        nm = s["player"]["name"]
        out.append(dict(team="home" if s["isHome"] else "away", player=nm, minute=s["time"], X=round(X, 2), Y=round(Y, 2), xg=s["xg"],
                        goal=s["shotType"] == "goal", label=f"{nm.split(' ')[-1] if nm != 'Raphinha' else nm} {s['time']}'",
                        off=LABEL_OFF.get((nm, s["time"])) if s["shotType"] == "goal" else None))
    return out


if run("17"):
    sm = shotmap_inputs()
    png, dj = P("17", "shot-map")
    data = {"chart": "Shot map", "source": "raw/shotmap.json:shotmap[].playerCoordinates, xg, shotType, isHome",
            "transform": "home: X=(100-x)*1.05, Y=(100-y)*0.68 ; away: X=x*1.05, Y=y*0.68 (Barcelona attack right)", "shots": sm,
            "home_shots": sum(1 for s in sm if s["team"] == "home"), "away_shots": sum(1 for s in sm if s["team"] == "away")}
    cc.shot_map(sm, png, "SHOT MAP · BOTH TEAMS", "21 shots to 8; four of Barça's five best chances fell to Adeyemi and Gordon", data=data, data_path=dj)
    cc.shot_map(sm, os.path.join(OUTX, "x-17-shot-map.png"), "SHOT MAP · BOTH TEAMS",
                "21 shots to 8; four of Barça's five best chances fell to Adeyemi and Gordon", size=(12, 6.75))

# ── 18 xG comparison card ────────────────────────────────────────────────────
if run("18"):
    rows = [("xG", *SV("expectedGoals"), "{:.2f}"), ("xG on target", *SV("expectedGoalsOnTarget"), "{:.2f}"),
            ("Big chances", *SV("bigChanceCreated"), "{:g}"), ("Big chances missed", *SV("bigChanceMissed"), "{:g}"),
            ("Shots", *SV("totalShotsOnGoal"), "{:g}"), ("Shots on target", *SV("shotsOnGoal"), "{:g}"),
            ("Shots inside box", *SV("totalShotsInsideBox"), "{:g}"), ("Touches in box", *SV("touchesInOppBox"), "{:g}")]
    h1, a1 = SV("expectedGoals", "1ST"); h2, a2 = SV("expectedGoals", "2ND")
    gh, ga = 4, 1
    xh, xa = SV("expectedGoals")
    halves = [("xG first half", cc.hu("{:.2f}", h1), cc.hu("{:.2f}", a1)), ("xG second half", cc.hu("{:.2f}", h2), cc.hu("{:.2f}", a2)),
              ("Goals minus xG", cc.hu("{:+.2f}", gh - xh), cc.hu("{:+.2f}", ga - xa))]
    png, dj = P("18", "xg-card")
    cc.xg_card({"rows": rows, "halves": halves}, png, "xG COMPARISON", "Three big chances each side missed; Barça made two more and scored two",
               data={"chart": "xG card", "rows": [dict(label=r[0], home=r[1], away=r[2]) for r in rows], "halves": halves,
                     "source": "raw/statistics.json periods ALL/1ST/2ND keys expectedGoals, expectedGoalsOnTarget, bigChanceCreated, bigChanceMissed, totalShotsOnGoal, shotsOnGoal, totalShotsInsideBox, touchesInOppBox; goals from raw/meta.json homeScore/awayScore",
                     "formula": "goals minus xG = score - expectedGoals"}, data_path=dj)

# ── 20 midfield per-90 matrix ────────────────────────────────────────────────
if run("20"):
    mids = ["Rodri", "Gavi", "Fermín López", "Pedri", "Dani Olmo"]
    cols = [("Passes\np90", lambda n: ps(n, "totalPass"), "{:.0f}", True), ("Pass\nacc. %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.0f}", False),
            ("Opp-half\npasses p90", lambda n: ps(n, "totalOppositionHalfPasses"), "{:.0f}", True),
            ("Progression\nm p90", lambda n: ps(n, "totalProgression"), "{:.0f}", True),
            ("Recoveries\np90", lambda n: ps(n, "ballRecovery"), "{:.1f}", True), ("Tackles\np90", lambda n: ps(n, "totalTackle"), "{:.1f}", True),
            ("Duels won\np90", lambda n: ps(n, "duelWon"), "{:.1f}", True), ("Key passes\np90", lambda n: ps(n, "keyPass"), "{:.1f}", True),
            ("xA\np90", lambda n: ps(n, "expectedAssists"), "{:.2f}", True)]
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
    png, dj = P("20", "midfield-matrix")
    cc.matrix([f"{n} ({PL[n]['mins']}')" for n in mids], [c[0] for c in cols], vals, disp, png,
              "THE MIDFIELD, PER 90", "Rodri ran the circulation; Pedri's 34 minutes were spent deep",
              data={"chart": "Midfield per-90 matrix", "source": "raw/lineups.json:lineups.home.players[].statistics", "formula": "per90 = raw * 90 / minutesPlayed (pass accuracy is raw accuratePass/totalPass)",
                    "players": rec}, data_path=dj,
              note="Per 90 minutes; minutes played in brackets. Olmo (18') and Pedri (34') are small samples: per-90 figures inflate them. Shading is per column.")

# ── 21 season norm ───────────────────────────────────────────────────────────
if run("21"):
    ssn = season["seasonStatistics"] if "seasonStatistics" in season else None
    # locate LaLiga season stats block
    def find_ss(o):
        if isinstance(o, dict):
            if "expectedGoals" in o and "matches" in o and "bigChancesAgainst" in o:
                return o
            for v in o.values():
                r = find_ss(v)
                if r: return r
        elif isinstance(o, list):
            for v in o:
                r = find_ss(v)
                if r: return r
    ss = find_ss(season)
    n = ss["matches"]
    acc_h = 100 * S("accuratePasses")["homeValue"] / S("passes")["homeValue"]
    rows = [("Goals", 4, ss["goalsScored"] / n, "{:.2f}"), ("xG", S("expectedGoals")["homeValue"], ss["expectedGoals"] / n, "{:.2f}"),
            ("Shots", S("totalShotsOnGoal")["homeValue"], ss["shots"] / n, "{:.1f}"),
            ("Big chances", S("bigChanceCreated")["homeValue"], ss["bigChances"] / n, "{:.1f}"),
            ("Possession %", S("ballPossession")["homeValue"], ss["averageBallPossession"], "{:.1f}"),
            ("Pass accuracy %", acc_h, ss["accuratePassesPercentage"], "{:.1f}"),
            ("Shots against", S("totalShotsOnGoal")["awayValue"], ss["shotsAgainst"] / n, "{:.1f}"),
            ("Big chances against", S("bigChanceCreated")["awayValue"], ss["bigChancesAgainst"] / n, "{:.1f}"),
            ("Goals against", 1, ss["goalsConceded"] / n, "{:.2f}")]
    png, dj = P("21", "season-norm")
    cc.paired_bars([(l, a, b, f) for l, a, b, f in rows], png, "THE ROTATED XI VS THE SEASON",
                   "Without Pedri, Raphinha or Lamine from the start, against the LaLiga average",
                   labels=("This match", f"LaLiga 26/27 average ({n} matches)"), colors=(cc.BARCA, "#55606e"),
                   value_colors=(cc.BARCA_TXT, cc.DIM), size=(11, 10.2),
                   data={"chart": "Season norm", "season_block": "raw/team-2817-standings+seasonStatistics+squad.json: seasonStatistics (LaLiga, matches=%d)" % n,
                         "rows": [dict(label=l, match=a, season_avg=round(b, 3)) for l, a, b, f in rows],
                         "formula": "season per-match = season total / matches; possession and pass accuracy are season averages as given; match pass accuracy = accuratePasses/passes*100",
                         "season_raw": {k: ss[k] for k in ("goalsScored", "expectedGoals", "shots", "bigChances", "averageBallPossession", "accuratePassesPercentage", "shotsAgainst", "bigChancesAgainst", "goalsConceded", "matches")}},
                   data_path=dj)

# ── 22 score card ────────────────────────────────────────────────────────────
if run("22"):
    meta = item("meta.json")
    xh = S("expectedGoals")["homeValue"]
    d = {"title": "BARCELONA 4–1 CELTA VIGO", "line2": "Pedri and Raphinha on the bench, Lamine out, four goals anyway",
         "venue_line": f"{meta['venue']}  |  Half-time {meta['homeScoreHalftime']}–{meta['awayScoreHalftime']}",
         "score": f"{meta['homeScore']} – {meta['awayScore']}",
         "stats": [(cc.hu("{:.2f}", xh), "Barcelona xG"), (str(S('totalShotsOnGoal')['homeValue']), "Shots"),
                   (str(S('bigChanceCreated')['homeValue']), "Big chances"), (str(S('cornerKicks')['homeValue']), "Corners")]}
    png, dj = P("22", "score-card")
    data = dict(d, source="raw/meta.json (score, half-time, venue); raw/statistics.json ALL expectedGoals, totalShotsOnGoal, bigChanceCreated, cornerKicks (home)")
    cc.score_card(d, png, data=data, data_path=dj)
    cc.score_card(d, os.path.join(OUTX, "x-22-score-card.png"), size=(12, 6.75))

print("done")
