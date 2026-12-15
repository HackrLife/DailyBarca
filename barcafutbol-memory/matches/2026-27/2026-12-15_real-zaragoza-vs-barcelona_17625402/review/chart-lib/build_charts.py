"""Build every chart for the Real Zaragoza 0-3 Barcelona review (Copa del Rey 26/27 round of 32, event 17625402)
from raw/review/*.json only (zen-studio/sofascore-scraper runs rFCgUMlsKZ2i0mNHA / FKh7kUWvrZUKQdGXC and
B3yDyfdWeeAjwSKRe / U7H8vKa4nBMHQmHzH). Run: python3 review/chart-lib/build_charts.py [NN ...]

Barcelona were the AWAY team in the raw data. The chart library (mc.py) draws its "home" slot in Barça colours:
  lib "home" = Barcelona = raw "away" (isHome False);  lib "away" = Zaragoza = raw "home" (isHome True).
Momentum graphPoints are positive for the raw home team (Zaragoza), so values are negated.
No xG/xGOT/xA exists for this match in the data (hasXg null): no chart uses a model metric.
Each chart writes review/charts/NN-*.png and review/chart-data/NN.json; thread renders go to review/charts-x/.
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
F_ST, F_IN, F_LU = "raw/review/statistics.json", "raw/review/incidents.json", "raw/review/lineups.json"
F_SM, F_MO, F_AP, F_HM, F_DE = "raw/review/shotmap.json", "raw/review/momentum.json", "raw/review/averagePositions.json", "raw/review/heatmaps.json", "raw/review/details.json"


def J(f):
    return json.load(open(os.path.join(M, f)))


meta = J(F_DE)
stats, inc, lu = J(F_ST)["statistics"], J(F_IN)["incidents"], J(F_LU)["lineups"]
shots, mom, avg, hm = J(F_SM)["shotmap"], J(F_MO)["momentum"], J(F_AP)["averagePositions"], J(F_HM)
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
    """(Barcelona, Zaragoza) = (raw away, raw home)"""
    s = S(key, period)
    return s["awayValue"], s["homeValue"]


def src_stat(key, period="ALL"):
    return f"{F_ST}:statistics[period={period}].statisticsItems[key={key}].awayValue(Barcelona)/homeValue(Zaragoza)"


PL = {}
for side in ("home", "away"):
    for x in lu[side]["players"]:
        st = x.get("statistics", {})
        PL[x["player"]["name"]] = dict(side=side, st=st, shirt=x.get("shirtNumber"), sub=x.get("substitute", False),
                                       mins=st.get("minutesPlayed", 0) or 0, pos=x.get("position"))


def ps(name, k, default=0):
    v = PL[name]["st"].get(k)
    return default if v is None else v


BARCA_PLAYED = [n for n, p in PL.items() if p["side"] == "away" and p["mins"] > 0]
BARCA_OUT = [n for n in BARCA_PLAYED if PL[n]["pos"] != "G"]

SHORT = {"Gabriel Jesus": "Jesus", "Karim Adeyemi": "Adeyemi", "João Cancelo": "Cancelo", "Jules Koundé": "Koundé",
         "Eric García": "Eric García", "Joan García": "Joan García", "Brian Fariñas": "Fariñas", "Alejandro Balde": "Balde",
         "Dani Olmo": "Olmo", "Marc Bernal": "Bernal", "Orian Goren": "Goren", "Anthony Gordon": "Gordon",
         "Gerard Martín": "G. Martín", "Àlex Campos": "Campos", "Fermín López": "Fermín",
         "Anartz Peña": "Peña", "Jokin Gabilondo": "Gabilondo", "Rubén Iranzo": "Iranzo", "Diego González": "D. González",
         "Raúl Pereira": "Pereira", "Marcos Cuenca": "Cuenca", "Yussif Saidu": "Saidu", "Peter Ademo": "Ademo",
         "Jaime Tobajas": "Tobajas", "Hugo Pinilla": "Pinilla", "Pau Sans": "Sans", "Diego Monzón": "Monzón",
         "Iker Vadillo": "Vadillo", "Rubén Díez": "R. Díez", "Eduardo Espiau": "Espiau", "Jaume Jardí": "Jardí"}


def short(n):
    return SHORT.get(n, n)


def run(nn):
    return not ONLY or nn in ONLY


# build ids -> article order (file numbers follow the order the charts appear in the review)
ORDER = {"01": "01", "02": "02", "03": "03", "04": "04", "05": "05", "08": "06", "06": "07", "12": "08", "09": "09", "10": "10",
         "11": "11", "13": "12", "07": "13", "14": "14", "15": "15", "16": "16", "17": "17", "18": "18"}


def P(nn, slug):
    nn = ORDER[nn]
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}.json")


def lib_team(is_home_raw):
    return "away" if is_home_raw else "home"


goals_inc = sorted([i for i in inc if i["incidentType"] == "goal"], key=lambda i: (i["time"], i.get("addedTime", 0)))
subs_inc = sorted([i for i in inc if i["incidentType"] == "substitution"], key=lambda i: (i["time"], i["isHome"]))
red_inc = [i for i in inc if i["incidentType"] == "card" and i.get("incidentClass") == "red"]
RED = red_inc[0]


def pct(vals, v):
    below = sum(1 for x in vals if x < v)
    eq = sum(1 for x in vals if x == v)
    return round(100 * (below + 0.5 * eq) / len(vals))


# ── 01 Cancelo pizza ─────────────────────────────────────────────────────────
if run("01"):
    defs = [
        ("Assists", lambda n: ps(n, "goalAssist"), "{:g}"),
        ("Big chances\ncreated", lambda n: ps(n, "bigChanceCreated"), "{:g}"),
        ("Key passes", lambda n: ps(n, "keyPass"), "{:g}"),
        ("Accurate\ncrosses", lambda n: ps(n, "accurateCross"), "{:g}"),
        ("Crosses\nattempted", lambda n: ps(n, "totalCross"), "{:g}"),
        ("Opp-half\npasses", lambda n: ps(n, "accurateOppositionHalfPasses"), "{:g}"),
        ("Touches", lambda n: ps(n, "touches"), "{:g}"),
        ("Ball\nrecoveries", lambda n: ps(n, "ballRecovery"), "{:g}"),
        ("Match rating", lambda n: ps(n, "rating"), "{:.1f}"),
    ]
    pool = [n for n in BARCA_OUT if PL[n]["st"].get("rating") is not None]
    rows, table = [], {}
    for lbl, fn, fmt in defs:
        vals = [fn(n) for n in pool]
        v = fn("João Cancelo")
        p = pct(vals, v)
        rows.append((lbl, cc.hu(fmt, v), p))
        table[lbl.replace("\n", " ")] = {"cancelo": v, "percentile": p, "squad_values": dict(zip(pool, vals))}
    png, dj = P("01", "cancelo-pizza")
    data = {"chart": "Cancelo pizza", "set": f"Barcelona outfield players with a match rating (n={len(pool)}; Fermín López, 7 minutes, has no rating), raw match totals, not per 90",
            "percentile_formula": "(players below + 0.5*players equal, including Cancelo) / n * 100",
            "source": f"{F_LU}:lineups.away.players[].statistics.{{goalAssist,bigChanceCreated,keyPass,accurateCross,totalCross,accurateOppositionHalfPasses,touches,ballRecovery,rating}}",
            "metrics": table, "cancelo_minutes": PL["João Cancelo"]["mins"]}
    cc.pizza(rows, png, "JOÃO CANCELO · 66 MINUTES", "Three assists, three big chances created, ten crosses, then a red card",
             data=data, data_path=dj, centre=cc.hu("{:.1f}", ps("João Cancelo", "rating")),
             note=f"Percentile rank among Barcelona's {len(pool)} rated outfield players · raw match totals, Cancelo played 66 minutes")

# ── 02 creators ──────────────────────────────────────────────────────────────
if run("02"):
    cand = [n for n in BARCA_OUT if ps(n, "keyPass") > 0 or ps(n, "bigChanceCreated") > 0 or ps(n, "totalCross") > 0]
    cand.sort(key=lambda n: (-ps(n, "bigChanceCreated"), -ps(n, "keyPass"), -ps(n, "totalCross")))
    g1 = {short(n): ps(n, "bigChanceCreated") for n in cand}
    g2 = {short(n): ps(n, "keyPass") for n in cand}
    g3 = {short(n): ps(n, "accurateCross") for n in cand}
    g4 = {short(n): ps(n, "totalCross") for n in cand}
    CREATORS = [("Big chances created", g1, "{:g}"), ("Key passes", g2, "{:g}"), ("Accurate crosses", g3, "{:g}"), ("Crosses attempted", g4, "{:g}")]
    png, dj = P("02", "creators")
    data = {"chart": "Creators", "source": f"{F_LU}:lineups.away.players[].statistics.{{bigChanceCreated,keyPass,accurateCross,totalCross}}",
            "rule": "Barcelona outfield players with a key pass, a big chance created or a cross attempted",
            "bigChancesCreated": g1, "keyPasses": g2, "accurateCrosses": g3, "crossesAttempted": g4,
            "team_keyPass_sum": sum(ps(n, "keyPass") for n in BARCA_PLAYED),
            "team_bigChanceCreated_sum": sum(ps(n, "bigChanceCreated") for n in BARCA_PLAYED),
            "team_accurateCross_sum": sum(ps(n, "accurateCross") for n in BARCA_PLAYED),
            "team_totalCross_sum": sum(ps(n, "totalCross") for n in BARCA_PLAYED),
            "team_stat_crosses": S("accurateCross")["awayValue"], "team_stat_crosses_total": S("accurateCross")["awayTotal"],
            "team_stat_big_chances": S("bigChanceCreated")["awayValue"]}
    cc.hbar_groups([("Big chances created", g1, "{:g}"), ("Key passes", g2, "{:g}"), ("Accurate crosses", g3, "{:g}"), ("Crosses attempted", g4, "{:g}")],
                   png, "WHO CREATED FOR BARÇA", "Every big chance and every accurate cross came from Cancelo",
                   data=data, data_path=dj, size=(13, 7.6), note="Raw match totals · Cancelo played 66 minutes")

# ── 03 creator v finisher (counts) ───────────────────────────────────────────
if run("03"):
    pl = [dict(name=n, team=lib_team(PL[n]["side"] == "home"), xa=ps(n, "keyPass"), xg=ps(n, "totalShots"), mins=PL[n]["mins"])
          for n in PL if PL[n]["mins"] > 0 and PL[n]["pos"] != "G"]
    png, dj = P("03", "creator-finisher")
    lab = ("João Cancelo", "Gabriel Jesus", "Anthony Gordon", "Yussif Saidu", "Marcos Cuenca", "Diego Monzón", "Karim Adeyemi")
    jit = {}
    seen = {}
    for p in pl:   # identical (keyPass, shots) pairs: spread the markers a little so each is visible
        k = (p["xa"], p["xg"])
        i = seen.get(k, 0); seen[k] = i + 1
        jit[p["name"]] = ((i % 3 - 1) * 0.09 if i else 0, (i // 3) * 0.09 if i else 0)
    cc.scatter_cf(pl, png, "CREATOR VS FINISHER", "Cancelo made the chances, Jesus took them; Saidu shot most for Zaragoza",
                  data={"chart": "Creator vs finisher (counts)", "x": "keyPass", "y": "totalShots",
                        "source": f"{F_LU}:lineups.{{away,home}}.players[].statistics.{{keyPass,totalShots}}", "players": pl,
                        "jitter_note": "markers that share the same (key passes, shots) pair are offset by up to 0.18 for visibility; labels and data are the raw values"},
                  data_path=dj, label=lab, xlim=(-0.4, 4.8), ylim=(-0.4, 4.8), xlabel="Key passes (raw match total)", ylabel="Shots (raw match total)", jitter=jit)

# ── 04 average positions ─────────────────────────────────────────────────────
if run("04"):
    LBL_OFF = {"Gabriel Jesus": (0, 3.4), "Orian Goren": (4.2, 0)}   # keep these labels clear of Bernal and Koundé

    def norm(side):
        res = []
        for p in avg[side]:
            n = p["player"]["name"]
            res.append(dict(name=n, label=short(n), x=p["averageX"], y=p["averageY"], starter=not PL[n]["sub"],
                            shirt=PL[n]["shirt"], points=p.get("pointsCount"), off=LBL_OFF.get(n)))
        return res
    h, a = norm("away"), norm("home")
    png, dj = P("04", "average-positions")
    cc.avg_positions(h, a, png, "AVERAGE POSITIONS", "Cancelo high on the left beside Balde; Fariñas stepped in from right-back",
                     data={"chart": "Average positions", "source": f"{F_AP}:averagePositions.{{away=Barcelona,home=Zaragoza}}[].averageX/averageY/pointsCount; starter flag and shirt from {F_LU}",
                           "barcelona": h, "zaragoza": a}, data_path=dj)

# ── 05 team heatmaps ─────────────────────────────────────────────────────────
if run("05"):
    hb, ha = hm["awayTeamHeatmap"]["playerPoints"], hm["homeTeamHeatmap"]["playerPoints"]
    png, dj = P("05", "team-heatmaps")
    cc.team_heatmaps(hb, ha, png, "WHERE EACH TEAM HAD THE BALL", "Barça camped in Zaragoza's half; Zaragoza's touches split almost evenly",
                     data={"chart": "Team heatmaps", "source": f"{F_HM}:{{awayTeamHeatmap (Barcelona), homeTeamHeatmap (Zaragoza)}}.playerPoints (outfield, x/y 0-100)",
                           "barcelona_points": len(hb), "zaragoza_points": len(ha),
                           "barcelona_share_in_opp_half": round(sum(1 for p in hb if p["x"] > 50) / len(hb), 4),
                           "zaragoza_share_in_opp_half": round(sum(1 for p in ha if p["x"] > 50) / len(ha), 4)}, data_path=dj)

# ── 06 match statistics ──────────────────────────────────────────────────────
if run("06"):
    keys = [("Possession %", "ballPossession", "{:g}"), ("Big chances", "bigChanceCreated", "{:g}"), ("Total shots", "totalShotsOnGoal", "{:g}"),
            ("Shots on target", "shotsOnGoal", "{:g}"), ("Shots outside box", "totalShotsOutsideBox", "{:g}"), ("Passes", "passes", "{:g}"),
            ("Final-third entries", "finalThirdEntries", "{:g}"), ("Corners", "cornerKicks", "{:g}"), ("Offsides", "offsides", "{:g}"),
            ("Interceptions", "interceptionWon", "{:g}"), ("Clearances", "totalClearance", "{:g}")]
    rows = [(l, *SV(k), f) for l, k, f in keys]
    png, dj = P("06", "match-statistics")
    cc.paired_bars(rows, png, "MATCH STATISTICS COMPARISON", "Zaragoza shot more; Barça made three big chances to one",
                   labels=("Barcelona", "Zaragoza"),
                   data={"chart": "Match statistics", "rows": [dict(label=l, barcelona=a, zaragoza=b, src=src_stat(k)) for (l, k, f), (_, a, b, _) in zip(keys, rows)]},
                   data_path=dj, size=(11, 11.4))

# ── 07 the two halves ────────────────────────────────────────────────────────
if run("07"):
    cols = [("Possession\n%", "ballPossession"), ("Passes", "passes"), ("Final-third\nentries", "finalThirdEntries"), ("Shots", "totalShotsOnGoal"),
            ("On target", "shotsOnGoal"), ("Big\nchances", "bigChanceCreated"), ("Crosses", None), ("Clearances", "totalClearance")]
    rows_l = ["Barça 1st half", "Barça 2nd half", "Zaragoza 1st half", "Zaragoza 2nd half"]
    vals, disp, rec = [], [], {}
    for lbl, (per, side) in zip(rows_l, [("1ST", "awayValue"), ("2ND", "awayValue"), ("1ST", "homeValue"), ("2ND", "homeValue")]):
        row, drow = [], []
        rec[lbl] = {}
        for c, k in cols:
            if k is None:
                s = S("accurateCross", per)
                tot = s["awayTotal"] if side == "awayValue" else s["homeTotal"]
                v = tot
            else:
                v = S(k, per)[side]
            row.append(v); drow.append(f"{v:g}")
            rec[lbl][c.replace("\n", " ")] = v
        vals.append(row); disp.append(drow)
    png, dj = P("07", "two-halves")
    cc.matrix(rows_l, [c for c, _ in cols], vals, disp, png, "THE TWO HALVES", "Three big chances before the break, none after it; Zaragoza's shots came late",
              data={"chart": "Two halves", "source": f"{F_ST}:statistics[period=1ST|2ND] keys ballPossession, passes, finalThirdEntries, totalShotsOnGoal, shotsOnGoal, bigChanceCreated, accurateCross (homeTotal/awayTotal = crosses attempted), totalClearance",
                    "rows": rec}, data_path=dj,
              note="Raw totals per half · Cancelo's red card came in the 66th minute · shading is per column")

# ── 08 team radar ────────────────────────────────────────────────────────────
if run("08"):
    pa_b = round(100 * S("accuratePasses")["awayValue"] / S("passes")["awayValue"], 1)
    pa_z = round(100 * S("accuratePasses")["homeValue"] / S("passes")["homeValue"], 1)
    axes = [("Possession %", *SV("ballPossession")), ("Big Chances", *SV("bigChanceCreated")), ("Shots on Target", *SV("shotsOnGoal")),
            ("Final Third\nEntries", *SV("finalThirdEntries")), ("Tackles", *SV("totalTackle")), ("Interceptions", *SV("interceptionWon")),
            ("Pass\nAccuracy %", pa_b, pa_z), ("Total Shots", *SV("totalShotsOnGoal"))]
    png, dj = P("08", "team-radar")
    cc.team_radar(axes, png, "TEAM PERFORMANCE RADAR", "Barça owned the ball and the chances; Zaragoza won the shot count and the interceptions",
                  data={"chart": "Team radar", "axes": [dict(label=a[0].replace("\n", " "), barcelona=a[1], zaragoza=a[2]) for a in axes],
                        "source": f"{F_ST} statistics ALL: ballPossession, bigChanceCreated, shotsOnGoal, finalThirdEntries, totalTackle, interceptionWon, totalShotsOnGoal; pass accuracy = accuratePasses/passes*100 (Barcelona = awayValue)"},
                  data_path=dj)

# ── goal cards 09-11 ─────────────────────────────────────────────────────────
def shot_for(goal):
    for s in shots:
        if s["shotType"] == "goal" and s["player"]["name"] == goal["player"]["name"] and abs(s["time"] - goal["time"]) <= 1:
            return s
    raise KeyError(goal["player"]["name"])


def card_data(g, flip):
    acts = g["footballPassingNetworkAction"]

    def f(c):
        return None if c is None else ((100 - c["x"], 100 - c["y"]) if flip else (c["x"], c["y"]))
    actions = []
    for a in acts[:-1]:
        et = a["eventType"]
        p0 = f(a["playerCoordinates"])
        if et in ("pass", "cross"):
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
    cross = next(a for a in acts if a.get("isAssist"))
    cr0 = f(cross["playerCoordinates"])
    return dict(actions=actions, shot=shot, gk=gk, shot_m=shot_m, carry_m=0, xg=None, xgot=None,
                goal_mouth=(gx, gz), body=s["bodyPart"], situation=s["situation"], gm_raw=gm,
                goal_mouth_location=s["goalMouthLocation"], n_actions=len(acts), timeSeconds=s["timeSeconds"],
                event_types=[a["eventType"] for a in acts],
                cross_from_m_to_byline=round((100 - cr0[0]) * 1.05, 1), cross_from_y=cr0[1],
                rail_text="No xG is published for this match")


CARDS = {(g["player"]["name"], g["time"]): card_data(g, flip=not g["isHome"]) for g in goals_inc}


def card(nn, slug, key, l1, l2, minute_label, score, how, fact, edit):
    c = dict(CARDS[key])
    c.update(minute_label=minute_label, scorer=key[0], score=score, how=how, fact=fact, edit=edit, gk_label="Peña")
    png, dj = P(nn, slug)
    data = dict(c)
    data["source"] = (f"{F_IN}:incidents[incidentType=goal,time={key[1]}].footballPassingNetworkAction[]; "
                      f"goalMouthCoordinates/goalMouthLocation/situation from {F_SM}:shotmap[player={key[0]},shotType=goal]")
    data["note"] = ("coordinates flipped (100-x, 100-y) because Barcelona were the away side; metres: x*1.05, y*0.68 on a 105x68 pitch; "
                    "shot distance = straight line from the header to the centre of the goal; 'ball-movement' events are not drawn; "
                    "goal-mouth height assumes the bar at z=40 units (approximate; the location label is authoritative)")
    cc.goal_card(c, png, l1, l2, data=data, data_path=dj, team_col=cc.BARCA)
    return c


if run("09"):
    card("09", "goal-jesus-7", ("Gabriel Jesus", 7), "GOAL 1 · GABRIEL JESUS 7'", "Right side to left side in three passes, Cancelo's cross, Jesus's head",
         "7'", "0-1", "Header · assisted by João Cancelo",
         "Fariñas found Adeyemi on the right, Adeyemi and Gavi moved it inside, Bernal swept it out to Cancelo on the left, "
         "and Cancelo crossed from about seven metres short of the byline for Jesus to head in from about five metres.",
         "The first of Barça's three big chances. All three came from Cancelo's crosses.")
if run("10"):
    card("10", "goal-adeyemi-12", ("Karim Adeyemi", 12), "GOAL 2 · KARIM ADEYEMI 12'", "The same switch: Olmo on the right, Gavi across, Cancelo's cross",
         "12'", "0-2", "Header · assisted by João Cancelo",
         "Olmo played it inside from the right touchline, Adeyemi, Bernal and Gavi moved it across, and Cancelo crossed from the left "
         "for Adeyemi to head in from about seven metres.",
         "Five minutes after the first goal, the same route from right to left.")
if run("11"):
    card("11", "goal-jesus-42", ("Gabriel Jesus", 42), "GOAL 3 · GABRIEL JESUS 42'", "A set piece from the right, Cancelo's delivery, Jesus again",
         "42'", "0-3", "Header · set piece · assisted by João Cancelo",
         "Cancelo delivered from a set piece on the right, about 27 metres from the byline, and Jesus headed in from about eight metres.",
         "Cancelo's third assist of the night. Jesus's second header.")

# ── 12 goal timeline with subs and the red card ──────────────────────────────
if run("12"):
    gl = [dict(minute=g["time"], mlabel=str(g["time"]), team=lib_team(g["isHome"]), scorer=short(g["player"]["name"])) for g in goals_inc]
    sl, byk = [], {}
    for s in subs_inc:
        byk.setdefault((s["time"], s["isHome"]), []).append(s)
    for (t, home), ss in sorted(byk.items()):
        names = ", ".join(short(x["playerIn"]["name"]) for x in ss)
        sl.append(dict(minute=t, team=lib_team(home), label=f"{t}' {names}"))
    reds = [dict(minute=RED["time"], label=f"{RED['time']}' Cancelo sent off")]
    png, dj = P("12", "goal-timeline")
    data = {"chart": "Goal timeline", "source": f"{F_IN}:incidents[incidentType=goal|substitution|card].time,isHome,player/playerIn/playerOut,incidentClass",
            "goals": gl, "red_card": dict(minute=RED["time"], player=RED["player"]["name"], reason=RED.get("reason")),
            "subs": [dict(minute=s["time"], team="Zaragoza" if s["isHome"] else "Barcelona", on=s["playerIn"]["name"], off=s["playerOut"]["name"]) for s in subs_inc]}
    cc.goal_timeline(gl, sl, png, "GOAL TIMELINE", "Three goals by the 42nd minute, ten men from the 66th", data=data, data_path=dj, ymax=5, reds=reds)

# ── 13 momentum ──────────────────────────────────────────────────────────────
if run("13"):
    pts_ = [dict(minute=p["minute"], value=-p["value"]) for p in mom["graphPoints"]]
    gl = [dict(minute=g["time"], team=lib_team(g["isHome"]), label=short(g["player"]["name"]) + f" {g['time']}'") for g in goals_inc]
    sl = [dict(minute=RED["time"], team="home", label=f"{RED['time']}' Cancelo red card", y=95, color=cc.RED, ls="-", lw=1.6)]
    w = lambda a, b: [p for p in pts_ if a <= p["minute"] <= b]
    data = {"chart": "Momentum", "source": f"{F_MO}:momentum.graphPoints[] (minute,value; raw positive = Zaragoza, the home side; plotted negated so positive = Barcelona); goals and red card from {F_IN}",
            "points_plotted": pts_, "goals": gl,
            "derived": {"n_points": len(pts_), "positive_barca": sum(1 for p in pts_ if p["value"] > 0),
                        "first_half_points": len(w(0, 45.5)), "first_half_positive_barca": sum(1 for p in w(0, 45.5) if p["value"] > 0),
                        "m63_87_points": len(w(63, 87)), "m63_87_positive_zaragoza": sum(1 for p in w(63, 87) if p["value"] < 0),
                        "m46_62_points": len(w(46, 62)), "m46_62_positive_barca": sum(1 for p in w(46, 62) if p["value"] > 0),
                        "peak_zaragoza": min(pts_, key=lambda p: p["value"]), "peak_barca": max(pts_, key=lambda p: p["value"])}}
    png, dj = P("13", "momentum")
    l1, l2 = "MATCH MOMENTUM", "Mostly Barça's until the hour; Zaragoza's in every minute from the 63rd to the 87th"
    for g in gl:
        if g["label"].startswith("Adeyemi"):
            g["level"] = 1
    cc.momentum(pts_, gl, png, l1, l2, data=data, data_path=dj, subs=sl)
    cc.momentum(pts_, gl, os.path.join(OUTX, "x-13-momentum.png"), l1, l2, subs=sl, size=X_SIZE)

# ── 14 shot map ──────────────────────────────────────────────────────────────
if run("14"):
    out = []
    for s in shots:
        x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
        barca = not s["isHome"]
        X, Y = ((100 - x) * 1.05, (100 - y) * 0.68) if barca else (x * 1.05, y * 0.68)
        out.append(dict(team="home" if barca else "away", player=s["player"]["name"], minute=s["time"], addedTime=s.get("addedTime"),
                        X=round(X, 2), Y=round(Y, 2), xg=None, goal=s["shotType"] == "goal", shotType=s["shotType"],
                        situation=s["situation"], bodyPart=s["bodyPart"], label=f"{short(s['player']['name'])} {s['time']}'", off=None))
    png, dj = P("14", "shot-map")
    zb = [s for s in out if s["team"] == "away"]
    data = {"chart": "Shot map", "source": f"{F_SM}:shotmap[].playerCoordinates, shotType, situation, bodyPart, isHome (no xG in the data)",
            "transform": "Barcelona (isHome false): X=(100-x)*1.05, Y=(100-y)*0.68 ; Zaragoza: X=x*1.05, Y=y*0.68 (Barcelona attack right)", "shots": out,
            "barcelona_shots": sum(1 for s in out if s["team"] == "home"), "zaragoza_shots": len(zb),
            "zaragoza_shots_after_66": sum(1 for s in zb if s["minute"] >= 66), "zaragoza_shots_2nd_half": sum(1 for s in zb if s["minute"] > 45),
            "zaragoza_headers": sum(1 for s in zb if s["bodyPart"] == "head"),
            "barcelona_headers": sum(1 for s in out if s["team"] == "home" and s["bodyPart"] == "head")}
    l1, l2 = "SHOT MAP · BOTH TEAMS", "Barça scored three headers from close in; Zaragoza had 14 shots, eight from outside the box"
    cap = "Every shot, equal size (no xG is published for this match) · filled with gold ring = goal · open = no goal"
    cc.shot_map(out, png, l1, l2, data=data, data_path=dj, label_goals=False, caption=cap)
    cc.shot_map(out, os.path.join(OUTX, "x-14-shot-map.png"), l1, l2, size=X_SIZE, label_goals=False, caption=cap)

# ── 15 player ratings ────────────────────────────────────────────────────────
if run("15"):
    rated = [n for n in BARCA_PLAYED if PL[n]["st"].get("rating") is not None]
    rated.sort(key=lambda n: -ps(n, "rating"))
    g1 = {f"{short(n)} ({PL[n]['mins']}')": ps(n, "rating") for n in rated}
    g2 = {f"{short(n)} ({PL[n]['mins']}')": ps(n, "goals") + ps(n, "goalAssist") for n in rated}
    g3 = {f"{short(n)} ({PL[n]['mins']}')": ps(n, "touches") for n in rated}
    png, dj = P("15", "ratings")
    data = {"chart": "Barcelona ratings", "source": f"{F_LU}:lineups.away.players[].statistics.{{rating,goals,goalAssist,touches,minutesPlayed}}",
            "ratings": g1, "goals_plus_assists": g2, "touches": g3, "unrated": [n for n in BARCA_PLAYED if PL[n]["st"].get("rating") is None]}
    cc.hbar_groups([("Match rating", g1, "{:.1f}"), ("Goals + assists", g2, "{:g}"), ("Touches", g3, "{:g}")], png,
                   "BARÇA'S PLAYER RATINGS", "Jesus 8.8, Cancelo 8.5, Eric García 8.2; Fariñas had the most touches",
                   data=data, data_path=dj, size=(12, 8.6), note="Minutes played in brackets · Fermín López (7 minutes) has no rating")

# ── 16 the back line ─────────────────────────────────────────────────────────
if run("16"):
    defs_ = ["Eric García", "Jules Koundé", "Brian Fariñas", "Alejandro Balde", "Joan García"]
    cols = [("Minutes", lambda n: PL[n]["mins"], "{:g}"), ("Clearances", lambda n: ps(n, "totalClearance"), "{:g}"),
            ("Interceptions", lambda n: ps(n, "interceptionWon"), "{:g}"), ("Tackles", lambda n: ps(n, "totalTackle"), "{:g}"),
            ("Duels\nwon-lost", lambda n: ps(n, "duelWon"), None), ("Recoveries", lambda n: ps(n, "ballRecovery"), "{:g}"),
            ("Passes\ncompleted", lambda n: ps(n, "accuratePass"), "{:g}"), ("Pass\nacc. %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.0f}"),
            ("Saves", lambda n: ps(n, "saves"), "{:g}"), ("Rating", lambda n: ps(n, "rating"), "{:.1f}")]
    vals, disp, rec = [], [], {}
    for n in defs_:
        row, drow = [], []
        rec[n] = {}
        for lbl, fn, fmt in cols:
            v = fn(n)
            row.append(v)
            drow.append(f"{ps(n, 'duelWon')}-{ps(n, 'duelLost')}" if fmt is None else cc.hu(fmt, v))
            rec[n][lbl.replace("\n", " ")] = v if fmt is not None else {"won": ps(n, "duelWon"), "lost": ps(n, "duelLost")}
        vals.append(row); disp.append(drow)
    png, dj = P("16", "back-line")
    cc.matrix([short(n) for n in defs_], [c[0] for c in cols], vals, disp, png, "THE BACK LINE AND THE GOALKEEPER",
              "Eric García's eight clearances; Fariñas completed 92 of 94 passes from right-back",
              data={"chart": "Back line matrix", "source": f"{F_LU}:lineups.away.players[].statistics.{{minutesPlayed,totalClearance,interceptionWon,totalTackle,duelWon,duelLost,ballRecovery,accuratePass,totalPass,saves,rating}}",
                    "formula": "pass acc. % = accuratePass/totalPass*100; all other columns raw match totals", "players": rec}, data_path=dj,
              note="Raw match totals · shading is per column (duels shaded by duels won)")

# ── 17 the midfield ──────────────────────────────────────────────────────────
if run("17"):
    mids = ["Marc Bernal", "Gavi", "Dani Olmo", "Orian Goren"]
    cols = [("Minutes", lambda n: PL[n]["mins"], "{:g}"), ("Passes\ncompleted", lambda n: ps(n, "accuratePass"), "{:g}"),
            ("Pass\nacc. %", lambda n: 100 * ps(n, "accuratePass") / ps(n, "totalPass"), "{:.0f}"),
            ("Opp-half\npasses", lambda n: ps(n, "accurateOppositionHalfPasses"), "{:g}"), ("Key\npasses", lambda n: ps(n, "keyPass"), "{:g}"),
            ("Duels\nwon-lost", lambda n: ps(n, "duelWon"), None), ("Tackles", lambda n: ps(n, "totalTackle"), "{:g}"),
            ("Poss.\nlost", lambda n: ps(n, "possessionLostCtrl"), "{:g}"), ("Rating", lambda n: ps(n, "rating"), "{:.1f}")]
    vals, disp, rec = [], [], {}
    for n in mids:
        row, drow = [], []
        rec[n] = {}
        for lbl, fn, fmt in cols:
            v = fn(n)
            row.append(v)
            drow.append(f"{ps(n, 'duelWon')}-{ps(n, 'duelLost')}" if fmt is None else cc.hu(fmt, v))
            rec[n][lbl.replace("\n", " ")] = v if fmt is not None else {"won": ps(n, "duelWon"), "lost": ps(n, "duelLost")}
        vals.append(row); disp.append(drow)
    png, dj = P("17", "midfield")
    cc.matrix([short(n) if n != "Gavi" else n for n in mids], [c[0] for c in cols], vals, disp, png, "THE MIDFIELD",
              "Bernal and Gavi kept the ball moving but won only three of their ten duels",
              data={"chart": "Midfield matrix", "source": f"{F_LU}:lineups.away.players[].statistics.{{minutesPlayed,accuratePass,totalPass,accurateOppositionHalfPasses,keyPass,duelWon,duelLost,totalTackle,possessionLostCtrl,rating}}",
                    "formula": "pass acc. % = accuratePass/totalPass*100; all other columns raw match totals (not per 90: Olmo and Goren played 45 minutes each)", "players": rec}, data_path=dj,
              note="Raw match totals, not per 90 · Olmo played the first half, Goren the second · shading is per column")

# ── 18 score card ────────────────────────────────────────────────────────────
if run("18"):
    d = {"title": "REAL ZARAGOZA 0-3 BARCELONA", "line2": "Jesus twice and Adeyemi, all headers, all from Cancelo's deliveries",
         "venue_line": f"{meta['venue']}  |  Half-time 0-3  |  Jesus 7', 42' · Adeyemi 12' · Cancelo sent off 66'",
         "score": f"{meta['homeScore']}-{meta['awayScore']}",
         "stats": [(str(S('ballPossession')['awayValue']) + "%", "Barcelona possession"), (str(S('bigChanceCreated')['awayValue']), "Barcelona big chances"),
                   (str(S('totalShotsOnGoal')['awayValue']), "Barcelona shots"), (str(S('totalShotsOnGoal')['homeValue']), "Zaragoza shots")]}
    png, dj = P("18", "score-card")
    data = dict(d, source=f"{F_DE} (score, venue, half-time from homeScorePeriods/awayScorePeriods.period1); goals and red card {F_IN}; {F_ST} statistics ALL ballPossession, bigChanceCreated, totalShotsOnGoal")
    cc.score_card(d, png, data=data, data_path=dj)
    cc.score_card(d, os.path.join(OUTX, "x-18-score-card.png"), size=X_SIZE)

print("done")

# ── thread render of 02 (creators) at 16:9 ───────────────────────────────────
if run("02"):
    cc.hbar_groups(CREATORS,
                   os.path.join(OUTX, "x-02-creators.png"), "WHO CREATED FOR BARÇA", "Every big chance and every accurate cross came from Cancelo",
                   size=X_SIZE, note="Raw match totals · Cancelo played 66 minutes")
