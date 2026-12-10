"""Build every chart for the Málaga v Barcelona preview (LaLiga 26/27, round 16) from raw/*.json.
Run: python3 preview/chart-lib/build_charts.py [NN ...]
Writes preview/charts/NN-*.png, preview/chart-data/NN-*.json and the 16:9 X versions in preview/charts-x/.
Every derived number (per 90, per game, sums, percentiles) is computed here; the formula is stored in the chart-data JSON.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import preview_charts as pc
import mal_charts as mc
from pv import BARCA, BARCA_TXT, TEXT, DIM, GOLD, hu

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw")
OUT = os.path.join(M, "preview", "charts")
OUTX = os.path.join(M, "preview", "charts-x")
DAT = os.path.join(M, "preview", "chart-data")
ONLY = set(sys.argv[1:])
X169 = (12, 6.75)   # 3600 x 2025 at 300 dpi
MAL_ID, BAR_ID = 2830, 2817
SUBM = "Málaga CF v FC Barcelona · LaLiga 26/27 · round 16 · 12 Dec 2026"


def run(nn):
    return not ONLY or nn in ONLY


def items(f):
    return json.load(open(os.path.join(RAW, f)))["items"]


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}-{slug}.json")


# ── raw loads ────────────────────────────────────────────────────────────────
TEAMS = {t["id"]: t for t in items("teams-standings-lastMatches.json")}
TS = {MAL_ID: items("team-2830-seasonStatistics-squad.json")[0]["seasonStatistics"],
      BAR_ID: items("team-2817-seasonStatistics-squad.json")[0]["seasonStatistics"]}
H2HF = items("headToHead-matches-matchContext.json")[0]
REF = items("refresh-2026-12-11-lineups.json")[0]["lineups"]
PF = {}
for f in ("players-profile-attributes-characteristics-seasonStatistics-offset0-9.json",
          "players-profile-attributes-characteristics-seasonStatistics-offset9-8.json"):
    for it in items(f):
        PF[it["id"]] = (it, f)
IDS = dict(nino=1402927, chupete=1913386, larrubia=1002405, pablo=927066, cajuste=857671,
           raphinha=831005, fermin=1153270, gordon=914902, adeyemi=940054, jesus=794839,
           rodri=827606, cubarsi=1402913, ericg=876214, gavi=1103693, kounde=827212, balde=997035, joan=930267)


def st(pid):
    return PF[pid][0]["seasonStatistics"]["statistics"]


def nm(pid):
    return PF[pid][0]["name"]


def p90(pid, key):
    s = st(pid)
    return (s.get(key) or 0) / s["minutesPlayed"] * 90


def srcp(pid, key=""):
    return f"raw/{PF[pid][1]}:items[id={pid}].seasonStatistics.statistics" + (f".{key}" if key else "")


SHORT = {"FC Barcelona": "Barça", "Málaga CF": "Málaga", "Atlético Madrid": "Atlético", "Deportivo de A Coruña": "Deportivo",
         "Deportivo Alavés": "Alavés", "Manchester City": "Man City", "Real Racing Club": "Racing", "Athletic Club": "Athletic",
         "Sporting de Alcázar CF": "Sp. Alcázar", "Real Madrid": "Real Madrid", "Real Sociedad": "Real Sociedad",
         "Levante UD": "Levante", "Aston Villa": "Aston Villa"}
COMP = {"LaLiga": "LaLiga", "UEFA Champions League": "Champions League", "Copa del Rey": "Copa del Rey"}
MON = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dmy(iso, year=False):
    y, m, d = iso[:10].split("-")
    return f"{int(d)} {MON[int(m)]}" + (f" {y}" if year else "")


def ordn(v):
    return f"{v}{'st' if v % 10 == 1 and v != 11 else 'nd' if v % 10 == 2 and v != 12 else 'rd' if v % 10 == 3 and v != 13 else 'th'}"


# ── 01 LaLiga table ──────────────────────────────────────────────────────────
if run("01"):
    tb = [t for t in TEAMS[MAL_ID]["standings"]["tables"] if t["type"] == "total"][0]
    rows = []
    first_rel = None
    for r in tb["rows"]:
        tid = r["team"]["id"]
        rel = (r.get("promotion") or {}).get("text") == "Relegation"
        zt = rel and first_rel is None
        if zt:
            first_rel = r["position"]
        rows.append(dict(pos=r["position"], team=SHORT.get(r["team"]["name"], r["team"]["name"]), p=r["matches"], w=r["wins"],
                         d=r["draws"], l=r["losses"], gf=r["scoresFor"], ga=r["scoresAgainst"], gd=r["scoreDiffFormatted"],
                         pts=r["points"], xg=r["expectedGoals"], xga=r["expectedGoalsAgainst"],
                         promotion=(r.get("promotion") or {}).get("text"),
                         hl="barca" if tid == BAR_ID else ("malaga" if tid == MAL_ID else None), zone_top=zt))
    bar = [r for r in rows if r["hl"] == "barca"][0]; mal = [r for r in rows if r["hl"] == "malaga"][0]
    second = rows[1]; safe = [r for r in rows if r["pos"] == first_rel - 1][0]; nineteenth = rows[18]
    derived = {"barca_lead_over_2nd": bar["pts"] - second["pts"], "malaga_gap_to_17th": safe["pts"] - mal["pts"],
               "malaga_gap_to_19th": nineteenth["pts"] - mal["pts"], "points_gap_top_bottom": bar["pts"] - mal["pts"],
               "formula": "differences of points as listed"}
    data = {"chart": "LaLiga 26/27 table before round 16",
            "source": "raw/teams-standings-lastMatches.json:items[id=2830].standings.tables[type=total].rows[] (position, matches, wins, draws, losses, scoresFor, scoresAgainst, scoreDiffFormatted, points, expectedGoals, expectedGoalsAgainst, promotion.text)",
            "rows": rows, "derived": derived, "note": "promotion.text 'Relegation' marks positions 18-20; dashed red line drawn above the first of them"}
    png, dj = P("01", "laliga-table")
    mc.league_table(rows, png, "FIRST AGAINST LAST",
                    f"Barça {derived['barca_lead_over_2nd']} points clear at the top; Málaga {derived['malaga_gap_to_17th']} from safety with no win",
                    "LaLiga 26/27 · table before round 16 · Barça have played one game more", data=data, data_path=dj,
                    note="Dashed red line: relegation places (18-20). xG and xGA are season totals.")

# ── 02 form strips ───────────────────────────────────────────────────────────
if run("02"):
    def last10(tid):
        lm = [m for m in TEAMS[tid]["lastMatches"] if m["statusType"] == "finished"]
        lm = sorted(lm, key=lambda m: m["startTimestamp"])[-10:]
        out = []
        for m in lm:
            home = m["homeTeamId"] == tid
            hs, as_ = m["homeScoreDetail"]["display"], m["awayScoreDetail"]["display"]
            mine, theirs = (hs, as_) if home else (as_, hs)
            res = "D" if m["winnerCode"] == 3 else ("W" if (m["winnerCode"] == 1) == home else "L")
            opp = m["awayTeam"] if home else m["homeTeam"]
            out.append(dict(eventId=m["id"], date=dmy(m["startTime"]), res=res, score=f"{mine}-{theirs}",
                            opp=("v " if home else "at ") + SHORT.get(opp, opp), comp=COMP.get(m["uniqueTournament"], m["uniqueTournament"]),
                            mine=mine, theirs=theirs))
        return out
    b, mm = last10(BAR_ID), last10(MAL_ID)
    def summ(g):
        return (sum(x["res"] == "W" for x in g), sum(x["res"] == "D" for x in g), sum(x["res"] == "L" for x in g),
                sum(x["mine"] for x in g), sum(x["theirs"] for x in g))
    bw, bd, bl, bgf, bga = summ(b); mw, md, ml, mgf, mga = summ(mm)
    mal_lg = [x for x in mm if x["comp"] == "LaLiga"]
    data = {"chart": "Last 10 finished matches, all competitions, oldest to newest",
            "source": "raw/teams-standings-lastMatches.json:items[id].lastMatches[] (statusType=finished, sorted by startTimestamp, last 10); score = homeScoreDetail/awayScoreDetail.display; result from winnerCode",
            "barcelona": b, "malaga": mm,
            "derived": {"barcelona_WDL_GF_GA": [bw, bd, bl, bgf, bga], "malaga_WDL_GF_GA": [mw, md, ml, mgf, mga],
                        "malaga_laliga_in_last10_WDL": [sum(x['res'] == 'W' for x in mal_lg), sum(x['res'] == 'D' for x in mal_lg), sum(x['res'] == 'L' for x in mal_lg)],
                        "formula": "counts of res over the 10 games; GF/GA = sums of display scores"}}
    png, dj = P("02", "form")
    pc.form_strips([("FC BARCELONA", BARCA_TXT, b, f"Last 10: {bw} won, {bd} drawn, {bl} lost · goals {bgf}-{bga}"),
                    ("MÁLAGA CF", mc.MAL_TXT, mm, f"Last 10: {mw} won, {md} drawn, {ml} lost · goals {mgf}-{mga}")],
                   png, "TEN GAMES EACH", "Barça have won nine in a row; Málaga's two wins both came in the Copa",
                   "All competitions · last 10 finished matches, oldest left, newest right", data=data, data_path=dj)

# ── 03 season profile ────────────────────────────────────────────────────────
if run("03"):
    b, m_ = TS[BAR_ID]["statistics"], TS[MAL_ID]["statistics"]
    rb, rm = TS[BAR_ID]["ranks"], TS[MAL_ID]["ranks"]
    nb, nm_ = b["matches"], m_["matches"]
    spec = [("Goals per game", "goalsScored", "{:.2f}", True, True), ("xG per game", "expectedGoals", "{:.2f}", True, True),
            ("Shots per game", "shots", "{:.1f}", True, True), ("Big chances per game", "bigChances", "{:.2f}", True, True),
            ("Dribbles per game", "successfulDribbles", "{:.1f}", True, True),
            ("Possession %", "averageBallPossession", "{:.1f}", False, True),
            ("Goals conceded per game", "goalsConceded", "{:.2f}", True, False), ("Shots faced per game", "shotsAgainst", "{:.1f}", True, False),
            ("Big chances faced per game", "bigChancesAgainst", "{:.2f}", True, False)]
    rows, drows = [], []
    for lbl, k, fmt, pg, show_rank in spec:
        a = b[k] / nb if pg else b[k]
        c = m_[k] / nm_ if pg else m_[k]
        ra = ordn(rb[k]["rank"]) if (show_rank and k in rb) else ""
        rc = ordn(rm[k]["rank"]) if (show_rank and k in rm) else ""
        rows.append((lbl, a, c, fmt, ra, rc))
        drows.append(dict(label=lbl, key=k, barca=a, malaga=c, per_game=pg, barca_raw=b[k], malaga_raw=m_[k],
                          barca_rank=rb.get(k, {}).get("rank"), malaga_rank=rm.get(k, {}).get("rank"),
                          formula=f"{k} / matches" if pg else f"{k} as given"))
    data = {"chart": "LaLiga 26/27 season profile, per game", "barca_matches": nb, "malaga_matches": nm_,
            "source": "raw/team-2817-seasonStatistics-squad.json:items[0].seasonStatistics.statistics/.ranks; raw/team-2830-seasonStatistics-squad.json:items[0].seasonStatistics.statistics/.ranks",
            "rows": drows, "note": "ranks of 20 (1 = highest value) shown for the attacking rows only; conceded ranks omitted on the chart"}
    png, dj = P("03", "season-profiles")
    pc.butterfly(rows, png, "THE SAME LEAGUE, TWO DIFFERENT SEASONS", "Málaga keep half the ball and dribble well, then create almost nothing",
                 f"LaLiga 26/27 · per game · Barça {nb} games, Málaga {nm_} games",
                 "BARÇA", "MÁLAGA", data=data, data_path=dj,
                 note="Small grey text: LaLiga rank of 20 (Barça · Málaga). Bars normalised to the higher value in each row.")

# ── 04 goal timing ───────────────────────────────────────────────────────────
GT = {}
for tid in (BAR_ID, MAL_ID):
    g = [x for x in TS[tid]["goalDistributions"] if x["type"] == "overall"][0]
    GT[tid] = (g, [dict(minutes=f"{x['periodStart']}-{x['periodEnd']}", scored=x["scoredGoals"], conceded=x["concededGoals"]) for x in g["periods"]])
if run("04"):
    B, Mx = GT[BAR_ID][1], GT[MAL_ID][1]
    mal_16_45 = sum(x["conceded"] for x in Mx[1:3])
    derived = {"malaga_conceded_16_45": mal_16_45, "malaga_conceded_total": GT[MAL_ID][0]["concededGoals"],
               "malaga_conceded_first_half": sum(x["conceded"] for x in Mx[:3]),
               "barca_scored_first_half": sum(x["scored"] for x in B[:3]), "barca_scored_16_45": sum(x["scored"] for x in B[1:3]),
               "barca_conceded_76_90": B[-1]["conceded"], "barca_conceded_total": GT[BAR_ID][0]["concededGoals"],
               "malaga_scored_first_half": sum(x["scored"] for x in Mx[:3]),
               "formula": "sums of the listed 15-minute blocks"}
    data = {"chart": "Goals scored and conceded by 15-minute block, LaLiga 26/27",
            "source": "raw/team-2817-seasonStatistics-squad.json:items[0].seasonStatistics.goalDistributions[type=overall]; raw/team-2830-seasonStatistics-squad.json:items[0].seasonStatistics.goalDistributions[type=overall]",
            "barcelona": B, "malaga": Mx, "derived": derived}
    png, dj = P("04", "goal-timing")
    l1 = "WHEN THE GOALS COME"
    l2 = f"Málaga concede {mal_16_45} of their {derived['malaga_conceded_total']} between the 16th and 45th minutes"
    sub = "LaLiga 26/27 · goals by 15-minute block · Barça 16 games, Málaga 15"
    panels = [("Barça", BARCA, B), ("Málaga", mc.MAL, Mx)]
    pc.goal_timing(panels, png, l1, l2, sub, data=data, data_path=dj)
    pc.goal_timing(panels, os.path.join(OUTX, "x-04-goal-timing.png"), l1, l2, sub, size=X169)

# ── Málaga last three ────────────────────────────────────────────────────────
L3 = ["16421117", "16421128", "16462511"]   # chronological


def mm_(mid):
    return items(f"malaga-match-{mid}-details-statistics-incidents-shotmap-momentum.json")[0]


def lu(mid):
    return items(f"malaga-match-{mid}-lineups-averagePositions.json")[0]


def stat(mid, key):
    for p in mm_(mid)["statistics"]:
        if p["period"] != "ALL":
            continue
        for g in p["groups"]:
            for s in g["statisticsItems"]:
                if s["key"] == key:
                    return s
    raise KeyError(key)


def mal_home(mid):
    return mm_(mid)["homeTeamId"] == MAL_ID


if run("05"):
    games = []
    for mid in L3:
        d = mm_(mid); h = mal_home(mid)
        pick = lambda s: (s["homeValue"], s["awayValue"]) if h else (s["awayValue"], s["homeValue"])
        mx, ox = pick(stat(mid, "expectedGoals")); mp, op = pick(stat(mid, "ballPossession")); mb, ob = pick(stat(mid, "bigChanceCreated"))
        opp = d["awayTeam"] if h else d["homeTeam"]
        ms, os_ = (d["homeScore"], d["awayScore"]) if h else (d["awayScore"], d["homeScore"])
        form = d["homeFormation"] if h else d["awayFormation"]
        games.append(dict(eventId=int(mid), date=d["date"], opp=opp, venue="H" if h else "A", mal_xg=mx, opp_xg=ox,
                          mal_poss=mp, mal_big=mb, opp_big=ob, score=f"{ms}-{os_}", formation=form,
                          label=f"{'v' if h else 'at'} {SHORT.get(opp, opp)}, {dmy(d['date'])}\nMálaga {ms}-{os_} · {form}\nbig chances {mb} v {ob}"))
    tot = dict(mal_xg=round(sum(g["mal_xg"] for g in games), 2), opp_xg=round(sum(g["opp_xg"] for g in games), 2),
               mal_big=sum(g["mal_big"] for g in games), opp_big=sum(g["opp_big"] for g in games),
               mal_goals=sum(int(g["score"].split("-")[0]) for g in games), opp_goals=sum(int(g["score"].split("-")[1]) for g in games))
    data = {"chart": "Málaga's last three LaLiga matches: xG for and against",
            "source": "raw/malaga-match-<id>-details-statistics-incidents-shotmap-momentum.json:items[0].statistics[period=ALL].groups[].statisticsItems[key=expectedGoals|ballPossession|bigChanceCreated].homeValue/awayValue; homeScore/awayScore, homeFormation/awayFormation, homeTeamId",
            "games": games, "totals": tot, "formula": "totals = sums over the three games (goals include Kike Salas's own goal for Málaga at Sevilla)"}
    png, dj = P("05", "malaga-last3-xg")
    l1 = "MÁLAGA'S LAST THREE"
    l2 = f"xG {hu('{:.2f}', tot['mal_xg'])} for, {hu('{:.2f}', tot['opp_xg'])} against · big chances {tot['mal_big']} v {tot['opp_big']} · three shapes"
    sub = "LaLiga 26/27 · rounds 13-15 · 22 Nov - 7 Dec 2026"
    mc.last3_xg(games, png, l1, l2, sub, data=data, data_path=dj)
    mc.last3_xg(games, os.path.join(OUTX, "x-05-malaga-last3-xg.png"), l1, l2, sub, size=X169)

if run("06"):
    LAB = {"Alfonso Herrero": "Herrero", "Carlos Puga": "Puga", "Diego Murillo": "Murillo", "Ángel Recio": "Recio",
           "David Larrubia": "Larrubia", "Jens-Lys Cajuste": "Cajuste", "Izan Merino": "Merino", "Pablo Martínez": "P. Martínez",
           "Joaquín Muñoz": "J. Muñoz", "Adrián Niño": "Niño", "Jose Salinas": "Salinas", "Dani Lorenzo": "D. Lorenzo",
           "Álex Pastor": "Pastor", "Rafa Rodríguez": "Rafa Rodríguez", "Carlos Dotor": "Dotor", "Chupete": "Chupete"}
    panels, dpan = [], []
    for mid in L3:
        d = mm_(mid); h = mal_home(mid); side = "home" if h else "away"
        Lu = lu(mid)
        starters = {p["player"]["id"]: p for p in Lu["lineups"][side]["players"] if not p.get("substitute", False)}
        pts = []
        for a in Lu["averagePositions"][side]:
            pid = a["player"]["id"]
            if pid not in starters:
                continue
            n_ = a["player"]["name"]
            pts.append(dict(name=n_, label=LAB.get(n_, n_), x=a["averageX"], y=a["averageY"], shirt=starters[pid].get("shirtNumber"),
                            starter=True, points=a.get("pointsCount")))
        form = Lu["lineups"][side]["formation"]
        opp = d["awayTeam"] if h else d["homeTeam"]
        ms, os_ = (d["homeScore"], d["awayScore"]) if h else (d["awayScore"], d["homeScore"])
        ttl = f"{form} · {'v' if h else 'at'} {SHORT.get(opp, opp)}, {dmy(d['date'])}\nMálaga {ms}-{os_}"
        panels.append((ttl, pts))
        dpan.append(dict(eventId=int(mid), formation=form, side=side, players=pts))
    data = {"chart": "Málaga starters' average positions, last three LaLiga matches",
            "source": "raw/malaga-match-<id>-lineups-averagePositions.json:items[0].averagePositions.<side>[] (averageX, averageY, pointsCount); starters and shirtNumber from items[0].lineups.<side>.players[] (substitute=false); formation from items[0].lineups.<side>.formation",
            "panels": dpan, "transform": "across = (100 - averageY) * 68 / 100; along = averageX * 105 / 100; attacking upward"}
    png, dj = P("06", "malaga-shapes")
    mc.shapes_triple(panels, png, "THREE GAMES, THREE SHAPES", "4-4-2 at Osasuna, 4-2-3-1 against Athletic, a back three at Sevilla",
                     "Málaga starters' average positions · LaLiga 26/27 · rounds 13-15", data=data, data_path=dj,
                     note="Starters only · average position from touches · shirt-number key under each pitch · overlapping markers nudged apart · attacking upward")

if run("07"):
    mine, conc = [], []
    skipped = []
    for mid in L3:
        h = mal_home(mid)
        for s in mm_(mid)["shotmap"]:
            if s.get("xg") is None:
                skipped.append(dict(eventId=int(mid), player=s["player"]["name"], shotType=s["shotType"], isHome=s["isHome"]))
                continue
            x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
            rec = dict(eventId=int(mid), player=s["player"]["name"], minute=s["time"], xg=s["xg"], goal=s["shotType"] == "goal",
                       situation=s["situation"], X=round(y * 0.68, 2), Y=round(105 - x * 1.05, 2), x_raw=x, y_raw=y)
            (mine if s["isHome"] == h else conc).append(rec)
    def agg(sh):
        return dict(shots=len(sh), xg_sum=round(sum(s["xg"] for s in sh), 4), goals=sum(s["goal"] for s in sh))
    am, ac = agg(mine), agg(conc)
    # Box counts come from the printed match statistics (period ALL), not from shot-map coordinates (ruling r1).
    box = dict(malaga=dict(inside=0, outside=0, total=0), opponents=dict(inside=0, outside=0, total=0), per_match=[])
    for mid in L3:
        h = mal_home(mid)
        pick = lambda st_: (st_["homeValue"], st_["awayValue"]) if h else (st_["awayValue"], st_["homeValue"])
        mi, oi = pick(stat(mid, "totalShotsInsideBox")); mo, oo = pick(stat(mid, "totalShotsOutsideBox"))
        mt, ot = pick(stat(mid, "totalShotsOnGoal"))
        box["per_match"].append(dict(eventId=int(mid), malaga_inside=mi, malaga_outside=mo, malaga_total=mt,
                                     opp_inside=oi, opp_outside=oo, opp_total=ot))
        for k, a, b, t in (("malaga", mi, mo, mt), ("opponents", oi, oo, ot)):
            box[k]["inside"] += a; box[k]["outside"] += b; box[k]["total"] += t
    assert box["malaga"]["total"] == am["shots"] and box["opponents"]["total"] == ac["shots"]
    # Goals conceded by shot location (for alt text): six-yard box = x <= 5.24 (5.5 m), penalty spot depth = x <= 10.48 (11 m), central = 20.35 <= y <= 79.65
    cg = [s for s in conc if s["goal"]]
    conc_goal_loc = dict(goals=len(cg), inside_six_yard=sum(1 for s in cg if s["x_raw"] <= 5.24 and 36.5 <= s["y_raw"] <= 63.5),
                         central_within_12_6m=sum(1 for s in cg if s["x_raw"] <= 12.0 and 20.35 <= s["y_raw"] <= 79.65))
    nino = [s for s in mine if s["player"] == "Adrián Niño"]
    an = agg(nino)
    data = {"chart": "Málaga shots taken and conceded, last three LaLiga matches",
            "source": "raw/malaga-match-<id>-details-statistics-incidents-shotmap-momentum.json:items[0].shotmap[] (Málaga side: isHome equals Málaga's venue); X = y*0.68, Y = 105 - x*1.05 (attacking up)",
            "taken": mine, "conceded": conc, "totals": {"taken": am, "conceded": ac, "nino": an},
            "box_from_match_statistics": box, "conceded_goal_locations": conc_goal_loc,
            "skipped_no_xg": skipped,
            "formula": "xg_sum = sum of shot-level xG (differs from the official match xG in 05). Inside/outside box = sum over the three matches of statistics[period=ALL] totalShotsInsideBox / totalShotsOutsideBox (Málaga side by venue); the shot map is used for location only. conceded_goal_locations: x_raw <= 5.24 and 36.5 <= y_raw <= 63.5 (six-yard box); x_raw <= 12.0 (12.6 m) and 20.35 <= y_raw <= 79.65 (central)"}
    png, dj = P("07", "malaga-shotmaps")
    mc.shots_two([(f"MÁLAGA'S SHOTS\n{am['shots']} shots · {am['goals']} goals", mc.MAL, mc.MAL_TXT, mine),
                  (f"SHOTS MÁLAGA CONCEDED\n{ac['shots']} shots · {ac['goals']} goals", "#c9d1da", TEXT, conc)],
                 png, "WHERE THE SHOTS CAME FROM", f"{box['malaga']['inside']} of Málaga's {box['malaga']['total']} shots came from inside the box; {box['opponents']['inside']} of the {box['opponents']['total']} they faced did",
                 "Osasuna, Athletic, Sevilla · LaLiga 26/27 · rounds 13-15 · 22 Nov - 7 Dec 2026", data=data, data_path=dj,
                 note="Circle area = xG of the shot · location only; box counts from the match statistics · attacking upward · Sevilla own goal (13') not shown, no shot xG")

# ── 08 Niño pizza ────────────────────────────────────────────────────────────
SET9 = ["nino", "chupete", "larrubia", "pablo", "raphinha", "fermin", "gordon", "adeyemi", "jesus"]
if run("08"):
    spec = [("Goals", "goals"), ("xG", "expectedGoals"), ("Shots", "totalShots"), ("Shots on\ntarget", "shotsOnTarget"),
            ("Box\ntouches", "touchesInOppBox"), ("Aerials\nwon", "aerialDuelsWon"), ("Key\npasses", "keyPasses"),
            ("Dribbles", "successfulDribbles"), ("Goals\nminus xG", None)]
    pidn = IDS["nino"]
    vals = {}
    for k in SET9:
        pid = IDS[k]
        vals[k] = {}
        for lbl, key in spec:
            vals[k][lbl] = (p90(pid, "goals") - p90(pid, "expectedGoals")) if key is None else p90(pid, key)
    metrics, drows = [], []
    for lbl, key in spec:
        v = vals["nino"][lbl]
        others = [vals[k][lbl] for k in SET9 if k != "nino"]
        pct = (sum(o < v for o in others) + 0.5 * sum(o == v for o in others)) / len(others) * 100
        disp = hu("{:+.2f}", v) if key is None else hu("{:.2f}", v)
        metrics.append((lbl, disp, round(pct)))
        drows.append(dict(metric=lbl.replace("\n", " "), key=key or "goals - expectedGoals", nino_p90=v, percentile=pct,
                          set_values={nm(IDS[k]): vals[k][lbl] for k in SET9}))
    mins = {nm(IDS[k]): st(IDS[k])["minutesPlayed"] for k in SET9}
    data = {"chart": "Adrián Niño percentile pizza within a stated set",
            "comparison_set": "the nine attacking players pulled for this preview with 300+ LaLiga 26/27 minutes: Niño, Chupete, Larrubia, Pablo Martínez (Málaga); Raphinha, Fermín López, Anthony Gordon, Karim Adeyemi, Gabriel Jesus (Barça)",
            "minutes": mins, "source": "raw/players-profile-attributes-characteristics-seasonStatistics-offset*.json:items[id].seasonStatistics.statistics",
            "formula": "per90 = total / minutesPlayed * 90; percentile = (others below + 0.5 * others equal) / 8 * 100; goals minus xG per 90 = (goals - expectedGoals) / minutesPlayed * 90",
            "rows": drows}
    png, dj = P("08", "nino-pizza")
    s = st(pidn)
    mc.pizza(metrics, png, "ADRIÁN NIÑO", f"{s['goals']} goals in {s['minutesPlayed']} minutes from {hu('{:.2f}', s['expectedGoals'])} xG",
             f"LaLiga 26/27 · per 90 · percentile within the 9 attacking players in this preview (300+ min)", data=data, data_path=dj,
             centre=f"{s['minutesPlayed']}'", note="Set: Niño, Chupete, Larrubia, P. Martínez, Raphinha, Fermín, Gordon, Adeyemi, G. Jesus · values per 90 · 9 players is a small set")

# ── 09 Málaga matrix ─────────────────────────────────────────────────────────
if run("09"):
    keys = ["nino", "chupete", "larrubia", "pablo"]
    cols = [("Goals\np90", "goals", "{:.2f}"), ("xG\np90", "expectedGoals", "{:.2f}"), ("Shots on\ntarget p90", "shotsOnTarget", "{:.2f}"),
            ("Box touches\np90", "touchesInOppBox", "{:.1f}"), ("Key passes\np90", "keyPasses", "{:.2f}"), ("xA\np90", "expectedAssists", "{:.2f}"),
            ("Dribbles\np90", "successfulDribbles", "{:.2f}"), ("Tackles\np90", "tackles", "{:.2f}"), ("Aerials won\np90", "aerialDuelsWon", "{:.2f}")]
    rows, vals, disp, drows = [], [], [], []
    for k in keys:
        pid = IDS[k]; s = st(pid)
        rows.append(f"{nm(pid)} ({s['minutesPlayed']}')")
        vr = [p90(pid, c[1]) for c in cols]
        vals.append(vr); disp.append([hu(c[2], v) for c, v in zip(cols, vr)])
        drows.append(dict(player=nm(pid), minutes=s["minutesPlayed"], raw={c[1]: s.get(c[1]) for c in cols},
                          per90=dict(zip([c[1] for c in cols], vr)), source=srcp(pid)))
    data = {"chart": "Málaga attackers per 90, LaLiga 26/27", "formula": "per90 = season total / minutesPlayed * 90", "rows": drows}
    png, dj = P("09", "malaga-matrix")
    pc.matrix(rows, [c[0] for c in cols], vals, disp, png, "FOUR MÁLAGA ATTACKERS, PER 90", "Niño finishes; Larrubia carries and tackles; Pablo Martínez makes the passes",
              "LaLiga 26/27 · per 90, minutes in brackets", data=data, data_path=dj,
              note="Shading is per column, darkest = lowest of the four. Cajuste (170 min) left out: too few minutes.")

# ── 10 Barça matrix ──────────────────────────────────────────────────────────
if run("10"):
    keys = ["raphinha", "fermin", "gordon", "adeyemi", "jesus"]
    cols = [("Goals\np90", "goals", "{:.2f}"), ("xG\np90", "expectedGoals", "{:.2f}"), ("xA\np90", "expectedAssists", "{:.2f}"),
            ("Key passes\np90", "keyPasses", "{:.2f}"), ("Shots on\ntarget p90", "shotsOnTarget", "{:.2f}"),
            ("Box touches\np90", "touchesInOppBox", "{:.1f}"), ("Dribbles\np90", "successfulDribbles", "{:.2f}"),
            ("Big chances\nmissed p90", "bigChancesMissed", "{:.2f}")]
    rows, vals, disp, drows = [], [], [], []
    for k in keys:
        pid = IDS[k]; s = st(pid)
        rows.append(f"{nm(pid)} ({s['minutesPlayed']}')")
        vr = [p90(pid, c[1]) for c in cols]
        vals.append(vr); disp.append([hu(c[2], v) for c, v in zip(cols, vr)])
        drows.append(dict(player=nm(pid), minutes=s["minutesPlayed"], raw={c[1]: s.get(c[1]) for c in cols},
                          per90=dict(zip([c[1] for c in cols], vr)), source=srcp(pid)))
    data = {"chart": "Barça attackers per 90, LaLiga 26/27", "formula": "per90 = season total / minutesPlayed * 90", "rows": drows}
    png, dj = P("10", "barca-matrix")
    pc.matrix(rows, [c[0] for c in cols], vals, disp, png, "WHO IS LEFT TO SCORE, PER 90", "No Lamine, no Pedri: Raphinha carries the goals, Adeyemi the misses",
              "LaLiga 26/27 · per 90, minutes in brackets", data=data, data_path=dj,
              note="Shading is per column (big chances missed: darker = fewer). Gabriel Jesus: 308 minutes, a small sample.")

# ── 11 head to head ──────────────────────────────────────────────────────────
if run("11"):
    fin = [m for m in H2HF["headToHeadMatches"] if m["statusType"] == "finished" and m.get("homeScoreDetail")]
    fin = sorted(fin, key=lambda m: m["startTimestamp"])[-10:]
    games = []
    for m in fin:
        hs, as_ = m["homeScoreDetail"]["display"], m["awayScoreDetail"]["display"]
        res = "Draw" if m["winnerCode"] == 3 else ("Barça" if (m["homeTeamId"] == BAR_ID) == (m["winnerCode"] == 1) else "Málaga")
        games.append(dict(eventId=m["id"], date=dmy(m["startTime"], True), home=SHORT.get(m["homeTeam"], m["homeTeam"]),
                          away=SHORT.get(m["awayTeam"], m["awayTeam"]), score=f"{hs}-{as_}", res=res,
                          comp=COMP.get(m["uniqueTournament"], m["uniqueTournament"]),
                          barca_goals=hs if m["homeTeamId"] == BAR_ID else as_, malaga_goals=as_ if m["homeTeamId"] == BAR_ID else hs,
                          at_rosaleda=m["homeTeamId"] == MAL_ID))
    bw = sum(g["res"] == "Barça" for g in games); mw = sum(g["res"] == "Málaga" for g in games); dr = sum(g["res"] == "Draw" for g in games)
    bg = sum(g["barca_goals"] for g in games); mg = sum(g["malaga_goals"] for g in games)
    ros = [g for g in games if g["at_rosaleda"]]
    td = H2HF["headToHead"]["teamDuel"]
    data = {"chart": "Last ten meetings", "source": "raw/headToHead-matches-matchContext.json:items[0].headToHeadMatches[] (statusType=finished, sorted by startTimestamp, last 10); teamDuel from items[0].headToHead.teamDuel",
            "games": games, "teamDuel": td,
            "derived": dict(barca_wins=bw, draws=dr, malaga_wins=mw, barca_goals=bg, malaga_goals=mg,
                            at_rosaleda=dict(n=len(ros), barca_wins=sum(g['res'] == 'Barça' for g in ros), draws=sum(g['res'] == 'Draw' for g in ros),
                                             malaga_wins=sum(g['res'] == 'Málaga' for g in ros), barca_goals=sum(g['barca_goals'] for g in ros), malaga_goals=sum(g['malaga_goals'] for g in ros))),
            "check": f"derived W/D/L {bw}/{dr}/{mw} v teamDuel awayWins/draws/homeWins {td['awayWins']}/{td['draws']}/{td['homeWins']}",
            "formula": "counts and goal sums over the ten games (display scores)"}
    assert (bw, dr, mw) == (td["awayWins"], td["draws"], td["homeWins"])
    png, dj = P("11", "head-to-head")
    mc.h2h_strip(games, [(f"Last ten meetings: Barça {bw} wins, Málaga {mw}, draws {dr} · goals {bg}-{mg}", TEXT)],
                 png, "THE LAST TEN MEETINGS", "All in LaLiga, 2013 to 2018; the last one was in March 2018",
                 "Every finished meeting since August 2013, oldest left", data=data, data_path=dj)

# ── 12 Niño v Cubarsí ────────────────────────────────────────────────────────
if run("12"):
    n_, c_ = IDS["nino"], IDS["cubarsi"]
    sn, sc = st(n_), st(c_)
    def aer(s):
        return s["aerialDuelsWon"], s["aerialDuelsWon"] + s["aerialLost"], s["aerialDuelsWonPercentage"]
    na, nn, np_ = aer(sn); ca, cn, cp = aer(sc)
    nrows = [("Goals p90", p90(n_, "goals"), "{:.2f}"), ("Shots on target p90", p90(n_, "shotsOnTarget"), "{:.2f}"),
             ("Box touches p90", p90(n_, "touchesInOppBox"), "{:.2f}"), ("xG p90", p90(n_, "expectedGoals"), "{:.2f}"),
             ("Aerials won p90 *", p90(n_, "aerialDuelsWon"), "{:.2f}")]
    crows = [("Interceptions p90", p90(c_, "interceptions"), "{:.2f}"), ("Tackles p90", p90(c_, "tackles"), "{:.2f}"),
             ("Clearances p90", p90(c_, "clearances"), "{:.2f}"), ("Recoveries p90", p90(c_, "ballRecovery"), "{:.2f}"),
             ("Aerials won p90 *", p90(c_, "aerialDuelsWon"), "{:.2f}")]
    npct = f"* Aerial duels won: {na} of {nn} ({hu('{:.1f}', np_)}%)"
    cpct = f"* Aerial duels won: {ca} of {cn} ({hu('{:.1f}', cp)}%)"
    data = {"chart": "Niño and Cubarsí, each in his own role, LaLiga 26/27",
            "minutes": {"nino": sn["minutesPlayed"], "cubarsi": sc["minutesPlayed"]},
            "nino": [dict(label=a, value=b) for a, b, _ in nrows] + [dict(label="aerial win %", value=np_, won=na, contested=nn)],
            "cubarsi": [dict(label=a, value=b) for a, b, _ in crows] + [dict(label="aerial win %", value=cp, won=ca, contested=cn)],
            "raw": {"nino": {k: sn[k] for k in ("goals", "shotsOnTarget", "touchesInOppBox", "expectedGoals", "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "headedGoals")},
                    "cubarsi": {k: sc[k] for k in ("interceptions", "tackles", "clearances", "ballRecovery", "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "dribbledPast")}},
            "source": f"{srcp(n_)} and {srcp(c_)}",
            "formula": "per90 = total / minutesPlayed * 90; aerial contested = aerialDuelsWon + aerialLost; win % as given"}
    png, dj = P("12", "nino-cubarsi")
    l1, l2 = "NIÑO v CUBARSÍ: TWO DIFFERENT JOBS", "Each in his own role; aerial duels are the measure they share"
    sub = f"LaLiga 26/27 · per 90 · Niño {sn['minutesPlayed']} min, Cubarsí {sc['minutesPlayed']} min"
    note = "Per-90 bars scaled within each panel. * The shared measures: aerials won per 90 and aerial win rate (as text)."
    panels = [("ADRIÁN NIÑO · striker", pc.CITY_DK, nrows, npct), ("PAU CUBARSÍ · centre-back", BARCA, crows, cpct)]
    pc.twin_profiles(panels, png, l1, l2, sub, data=data, data_path=dj, note=note)
    pc.twin_profiles(panels, os.path.join(OUTX, "x-12-nino-cubarsi.png"), l1, l2, sub, note=note, size=X169)

# ── 13 Rodri v Pablo Martínez ────────────────────────────────────────────────
if run("13"):
    r_, p_ = IDS["rodri"], IDS["pablo"]
    spec = [("Key passes", "keyPasses", "{:.2f}"), ("xA", "expectedAssists", "{:.2f}"), ("Final-third passes", "accurateFinalThirdPasses", "{:.1f}"),
            ("Passes completed", "accuratePasses", "{:.1f}"), ("Recoveries", "ballRecovery", "{:.2f}"), ("Tackles", "tackles", "{:.2f}"),
            ("Interceptions", "interceptions", "{:.2f}"), ("Possession lost", "possessionLost", "{:.1f}")]
    rows, drows = [], []
    for lbl, k, fmt in spec:
        a, b = p90(r_, k), p90(p_, k)
        rows.append((lbl, a, b, fmt))
        drows.append(dict(label=lbl, key=k, rodri_raw=st(r_)[k], pablo_raw=st(p_)[k], rodri_p90=a, pablo_p90=b))
    mr, mp = st(r_)["minutesPlayed"], st(p_)["minutesPlayed"]
    data = {"chart": "Rodri v Pablo Martínez per 90, LaLiga 26/27", "minutes": {"rodri": mr, "pablo_martinez": mp},
            "pass_accuracy_pct": {"rodri": st(r_)["accuratePassesPercentage"], "pablo_martinez": st(p_)["accuratePassesPercentage"]},
            "source": f"{srcp(r_)} and {srcp(p_)}", "formula": "per90 = total / minutesPlayed * 90", "rows": drows}
    png, dj = P("13", "rodri-pablo")
    pc.paired(rows, png, "THE MIDDLE OF THE PITCH", "Pablo Martínez makes Málaga's chances; Rodri wins the ball back and keeps it",
              f"LaLiga 26/27 · per 90 · Rodri {mr} min, Pablo Martínez {mp} min",
              (f"Rodri · {mr} min", f"Pablo Martínez · {mp} min"), colors=(BARCA, pc.CITY_DK), vcols=(BARCA_TXT, pc.CITY),
              data=data, data_path=dj, note="Bars normalised to the higher value in each row. Possession lost: lower is better.")

# ── 14 predicted XIs ─────────────────────────────────────────────────────────
if run("14"):
    def short(n_):
        return {"Joan García": "Joan García", "Eric García": "Eric García", "Pau Cubarsí": "Cubarsí", "Gerard Martín": "G. Martín",
                "João Cancelo": "Cancelo", "Dani Olmo": "Olmo", "Marc Bernal": "Bernal", "Karim Adeyemi": "Adeyemi",
                "Anthony Gordon": "Gordon", "Alfonso Herrero": "Herrero", "Carlos Puga": "Puga", "Ángel Recio": "Recio",
                "Diego Murillo": "Murillo", "Joaquín Muñoz": "J. Muñoz", "Izan Merino": "Merino", "Jens-Lys Cajuste": "Cajuste",
                "Jose Salinas": "Salinas", "David Larrubia": "Larrubia", "Pablo Martínez": "P. Martínez", "Adrián Niño": "Niño"}.get(n_, n_)
    bp = [short(p["player"]["name"]) for p in REF["away"]["players"]]
    mp_ = [short(p["player"]["name"]) for p in REF["home"]["players"]]
    assert REF["away"]["formation"] == "4-3-3" and REF["home"]["formation"] == "3-4-2-1" and not REF["confirmed"]
    bx = [(6, 34), (20, 9), (20, 25), (20, 43), (20, 59), (31, 14), (31, 34), (31, 54), (42, 10), (44, 34, "up"), (42, 58)]
    mx = [(99, 34), (86, 55), (86, 34), (86, 13), (75, 63), (75, 44), (75, 24), (75, 5), (65, 46), (65, 22), (58, 34, "up")]
    home = [(n_,) + c for n_, c in zip(bp, bx)]
    away = [(n_,) + c for n_, c in zip(mp_, mx)]
    data = {"chart": "Predicted line-ups, not confirmed",
            "source": "raw/refresh-2026-12-11-lineups.json:items[0].lineups (confirmed=false; home = Málaga 3-4-2-1, away = Barça 4-3-3; players[] in listed order)",
            "barca": bp, "malaga": mp_, "drawing": "players placed in listed order, right to left across each line; flanks not confirmed"}
    png, dj = P("14", "predicted-xis")
    l1, l2 = "PREDICTED LINE-UPS", "Not confirmed · Barça 4-3-3, Málaga 3-4-2-1"
    note = "Predicted, not official. Players drawn in the order listed, right to left across each line; exact flanks not confirmed."
    kw = dict(home_label="Barça  →", away_label="←  Málaga")
    pc.predicted_xis(home, away, png, l1, l2, SUBM, data=data, data_path=dj, note=note, **kw)
    pc.predicted_xis(home, away, os.path.join(OUTX, "x-14-predicted-xis.png"), l1, l2, SUBM, size=X169, note=note, **kw)

print("done")
