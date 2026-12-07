"""Build every chart for the Barcelona v Manchester City preview from raw/*.json.
Run: python3 preview/chart-lib/build_charts.py [NN ...]
Writes preview/charts/NN-*.png, preview/chart-data/NN.json and the 16:9 X versions in preview/charts-x/.
Every derived number (per 90, shares, sums) is computed here; the formula is stored in the chart-data JSON.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import preview_charts as pc
from pv import BARCA, BARCA_TXT, TEXT, DIM, GOLD

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw")
OUT = os.path.join(M, "preview", "charts")
OUTX = os.path.join(M, "preview", "charts-x")
DAT = os.path.join(M, "preview", "chart-data")
ONLY = set(sys.argv[1:])
X169 = (12, 6.75)   # 3600 x 2025 at 300 dpi


def run(nn):
    return not ONLY or nn in ONLY


def items(f):
    return json.load(open(os.path.join(RAW, f)))["items"]


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}.json")


def r2(v, n=2):
    return round(v + 0.0, n)


# ── raw loads ────────────────────────────────────────────────────────────────
UCL = items("tournament-7-standings.json")[0]["standings"]
TEAMS = {t["id"]: t for t in items("teams-standings-lastMatches-nextMatches.json")}
H2H = items("headToHeadMatches.json")[0]["headToHeadMatches"]
H2HD = items("headToHead.json")[0]["headToHead"]
TS = {2817: items("team-2817-seasonStatistics.json")[0]["seasonStatistics"],
      17: items("team-17-seasonStatistics.json")[0]["seasonStatistics"]}
PLG = {it["id"]: it for it in items("players-profile-attributes-characteristics-seasonStatistics.json")}
PUC = {it["id"]: it for it in items("players-seasonStatistics-ucl-96518.json")}
F_LG = "raw/players-profile-attributes-characteristics-seasonStatistics.json"
F_UC = "raw/players-seasonStatistics-ucl-96518.json"
IDS = dict(haaland=839956, enzo=974505, doku=934386, ndiaye=914309, semenyo=934354,
           raphinha=831005, fermin=1153270, rodri=827606, cubarsi=1402913, gordon=914902)


def st(pid, comp="lg"):
    return (PLG if comp == "lg" else PUC)[pid]["seasonStatistics"]["statistics"]


def p90(pid, key, comp="lg"):
    s = st(pid, comp)
    return (s.get(key) or 0) / s["minutesPlayed"] * 90


def srcp(pid, key, comp="lg"):
    return f"{F_LG if comp == 'lg' else F_UC}:items[id={pid}].seasonStatistics.statistics.{key}"


SHORT = {"FC Barcelona": "Barça", "Manchester City": "Man City", "Atlético Madrid": "Atlético", "Deportivo de A Coruña": "Deportivo",
         "Deportivo Alavés": "Alavés", "Paris Saint-Germain": "PSG", "Brighton & Hove Albion": "Brighton", "Nottingham Forest": "Nott'm Forest",
         "SSC Napoli": "Napoli", "Leeds United": "Leeds", "Aston Villa": "Aston Villa", "Celta Vigo": "Celta Vigo",
         "Liverpool FC": "Liverpool", "Borussia Dortmund": "Dortmund", "Real Betis": "Real Betis", "Club Brugge KV": "Club Brugge"}
COMP = {"LaLiga": "LaLiga", "UEFA Champions League": "Champions League", "Premier League": "Premier League", "EFL Cup": "EFL Cup"}
MON = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dmy(iso):
    y, m, d = iso[:10].split("-")
    return f"{int(d)} {MON[int(m)]}"


# ── 01 UCL table ─────────────────────────────────────────────────────────────
if run("01"):
    tot = [s for s in UCL if s["type"] == "total"][0]
    rows = []
    for r in tot["rows"][:12]:
        tid = r["team"]["id"]
        rows.append(dict(pos=r["position"], team=SHORT.get(r["team"]["name"], r["team"]["name"]), p=r["matches"], w=r["wins"], d=r["draws"],
                         l=r["losses"], gf=r["scoresFor"], ga=r["scoresAgainst"], gd=r["scoreDiffFormatted"], pts=r["points"],
                         promotion=(r.get("promotion") or {}).get("text"),
                         hl="barca" if tid == 2817 else ("city" if tid == 17 else None)))
    data = {"chart": "UCL league-phase table, top 12, before round 6",
            "source": "raw/tournament-7-standings.json:items[0].standings[type=total].rows[0:12] (position, matches, wins, draws, losses, scoresFor, scoresAgainst, scoreDiffFormatted, points, promotion.text)",
            "rows": rows, "note": "promotion.text: 'Playoffs' for positions 1-8 (round of 16), 'Qualification Playoffs' for 9-24"}
    png, dj = P("01", "ucl-table")
    l1, l2 = "THE TOP OF THE LEAGUE PHASE", "Barça fourth, City eighth, and three clubs on 10 points"
    sub = "Champions League 26/27 league phase · table before round 6"
    note = "Dashed line: positions 1-8 go straight to the round of 16; 9-24 go to the knockout play-off"
    pc.ucl_table(rows, png, l1, l2, sub, data=data, data_path=dj, note=note)
    pc.ucl_table(rows, os.path.join(OUTX, "x-01-ucl-table.png"), l1, l2, sub, size=X169, note=note)

# ── 02 form strips ───────────────────────────────────────────────────────────
if run("02"):
    def last10(tid):
        lm = [m for m in TEAMS[tid]["lastMatches"] if m["statusType"] == "finished"]
        lm = sorted(lm, key=lambda m: m["startTimestamp"])[-10:]
        out = []
        for m in lm:
            home = m["homeTeamId"] == tid
            hs, as_ = m["homeScoreDetail"]["display"], m["awayScoreDetail"]["display"]
            pens = m["homeScoreDetail"].get("penalties")
            mine, theirs = (hs, as_) if home else (as_, hs)
            if m["winnerCode"] == 3:
                res = "D"
            else:
                res = "W" if (m["winnerCode"] == 1) == home else "L"
            if pens is not None:
                pm, pt = (m["homeScoreDetail"]["penalties"], m["awayScoreDetail"]["penalties"]) if home else (m["awayScoreDetail"]["penalties"], m["homeScoreDetail"]["penalties"])
                score = f"{mine}-{theirs} ({pm}-{pt}p)"
            else:
                score = f"{mine}-{theirs}"
            opp = m["awayTeam"] if home else m["homeTeam"]
            out.append(dict(eventId=m["id"], date=dmy(m["startTime"]), res=res, score=score,
                            opp=("v " if home else "at ") + SHORT.get(opp, opp), comp=COMP.get(m["uniqueTournament"], m["uniqueTournament"]),
                            mine=mine, theirs=theirs, pens=pens is not None))
        return out
    b, c = last10(2817), last10(17)
    def summ(g):
        w = sum(x["res"] == "W" for x in g); d = sum(x["res"] == "D" for x in g); l = sum(x["res"] == "L" for x in g)
        gf = sum(x["mine"] for x in g); ga = sum(x["theirs"] for x in g)
        return w, d, l, gf, ga
    bw, bd, bl, bgf, bga = summ(b); cw, cd, cl, cgf, cga = summ(c)
    data = {"chart": "Last 10 finished matches, all competitions, oldest to newest",
            "source": "raw/teams-standings-lastMatches-nextMatches.json:items[id].lastMatches[] (statusType=finished, sorted by startTimestamp, last 10); score = homeScoreDetail/awayScoreDetail.display (excludes shoot-out); result from winnerCode",
            "barcelona": b, "man_city": c,
            "derived": {"barcelona_WDL_GF_GA": [bw, bd, bl, bgf, bga], "man_city_WDL_GF_GA": [cw, cd, cl, cgf, cga],
                        "formula": "counts of res over the 10 games; GF/GA = sum of display scores (shoot-outs excluded)",
                        "note": "City's EFL Cup tie v Brighton was 2-2 after 90 minutes, won 4-3 on penalties; counted as W by winnerCode"}}
    png, dj = P("02", "form")
    pc.form_strips([("FC BARCELONA", BARCA_TXT, b, f"Last 10: {bw} won, {bd} drawn, {bl} lost · goals {bgf}-{bga}"),
                    ("MANCHESTER CITY", pc.CITY, c, f"Last 10: {cw} won, {cd} drawn, {cl} lost · goals {cgf}-{cga} (shoot-out excluded)")],
                   png, "TEN GAMES EACH", "Barça have won eight in a row; City have won one of their last five",
                   "All competitions · last 10 finished matches, oldest left, newest right", data=data, data_path=dj,
                   note="EFL Cup v Brighton: 2-2 after 90 minutes, City won 4-3 on penalties")

# ── 03 domestic season card ──────────────────────────────────────────────────
if run("03"):
    b, c = TS[2817]["statistics"], TS[17]["statistics"]
    rb, rc = TS[2817]["ranks"], TS[17]["ranks"]
    nb, nc = b["matches"], c["matches"]
    def ordn(k, R):
        if k not in R:
            return ""
        v = R[k]["rank"] if isinstance(R[k], dict) else R[k]
        return f"{v}{'st' if v % 10 == 1 and v != 11 else 'nd' if v % 10 == 2 and v != 12 else 'rd' if v % 10 == 3 and v != 13 else 'th'}"
    spec = [("Goals per game", "goalsScored", "{:.2f}", True), ("xG per game", "expectedGoals", "{:.2f}", True),
            ("Shots per game", "shots", "{:.1f}", True), ("Big chances per game", "bigChances", "{:.2f}", True),
            ("Possession %", "averageBallPossession", "{:.1f}", False), ("Pass accuracy %", "accuratePassesPercentage", "{:.1f}", False),
            ("Goals conceded per game", "goalsConceded", "{:.2f}", True), ("Shots faced per game", "shotsAgainst", "{:.1f}", True),
            ("Big chances faced per game", "bigChancesAgainst", "{:.2f}", True), ("Sprints per game", "numberOfSprints", "{:.0f}", True)]
    rows, drows = [], []
    for lbl, k, fmt, pg in spec:
        a = b[k] / nb if pg else b[k]
        cc = c[k] / nc if pg else c[k]
        rkb = ordn(k, rb) if k != "goalsConceded" else ""; rkc = ordn(k, rc) if k != "goalsConceded" else ""
        rows.append((lbl, a, cc, fmt, f"{rkb} LaLiga" if rkb else "", f"{rkc} PL" if rkc else ""))
        drows.append(dict(label=lbl, key=k, barca=a, city=cc, per_game=pg, barca_rank=rb.get(k), city_rank=rc.get(k),
                          formula=f"{k} / matches" if pg else f"{k} as given"))
    data = {"chart": "Domestic league season profile, per game", "barca_matches": nb, "city_matches": nc,
            "source": "raw/team-2817-seasonStatistics.json:items[0].seasonStatistics.statistics/.ranks (LaLiga 26/27); raw/team-17-seasonStatistics.json:items[0].seasonStatistics.statistics/.ranks (Premier League 26/27)",
            "rows": drows, "caveat": "Different leagues; ranks are within each team's own league of 20"}
    png, dj = P("03", "league-profiles")
    pc.butterfly(rows, png, "TWO LEAGUE SEASONS, PER GAME", "Both keep the ball; Barça shoot and sprint far more",
                 f"Barça: LaLiga 26/27, {nb} games · City: Premier League 26/27, {nc} games · different leagues",
                 "BARÇA · LaLiga", "CITY · Premier League", data=data, data_path=dj,
                 note="Small grey text: rank within each team's own 20-team league (Barça · City). Bars normalised to the higher value in each row.")

# ── 04 goal timing ───────────────────────────────────────────────────────────
if run("04"):
    gb = TS[2817]["goalDistributions"][0]; gc = TS[17]["goalDistributions"][0]
    def norm(g):
        assert g["type"] == "overall"
        return [dict(minutes=f"{x['periodStart']}-{x['periodEnd']}", scored=x["scoredGoals"], conceded=x["concededGoals"]) for x in g["periods"]]
    B, C = norm(gb), norm(gc)
    first30 = lambda X: (sum(x["scored"] for x in X[:2]), sum(x["conceded"] for x in X[:2]))
    data = {"chart": "Goals scored and conceded by 15-minute block, domestic league",
            "source": "raw/team-2817-seasonStatistics.json:items[0].seasonStatistics.goalDistributions[0]; raw/team-17-seasonStatistics.json:items[0].seasonStatistics.goalDistributions[0]",
            "barcelona_laliga": B, "man_city_pl": C,
            "derived": {"barca_first30_scored_conceded": first30(B), "city_first30_scored_conceded": first30(C),
                        "barca_last15_conceded": B[-1]["conceded"], "barca_first_half_scored": sum(x["scored"] for x in B[:3]),
                        "formula": "sums of the listed blocks"}}
    png, dj = P("04", "goal-timing")
    pc.goal_timing([("Barça · LaLiga 26/27", BARCA, B), ("City · Premier League 26/27", pc.CITY_DK, C)], png,
                   "WHEN THE GOALS COME", "City concede 8 of their 17 in the first half hour; Barça concede 6 of 18 in the last 15",
                   "Goals by 15-minute block · domestic league only, different leagues", data=data, data_path=dj)

# ── City last three ──────────────────────────────────────────────────────────
L3 = ["16363664", "16363689", "16363700"]   # chronological
DET = {str(it["id"]): it for it in items("city-matches-details.json")}


def cm(mid):
    return items(f"city-match-{mid}-statistics-incidents-shotmap-momentum.json")[0]


def lu(mid):
    return items(f"city-match-{mid}-lineups-averagePositions.json")[0]


def stat(mid, key):
    for p in cm(mid)["statistics"]:
        if p["period"] != "ALL":
            continue
        for g in p["groups"]:
            for s in g["statisticsItems"]:
                if s["key"] == key:
                    return s
    raise KeyError(key)


if run("05"):
    games = []
    for mid in L3:
        d = DET[mid]
        city_home = d["homeTeamId"] == 17
        xg = stat(mid, "expectedGoals"); pos = stat(mid, "ballPossession"); bc = stat(mid, "bigChanceCreated")
        cx, ox = (xg["homeValue"], xg["awayValue"]) if city_home else (xg["awayValue"], xg["homeValue"])
        cp, op = (pos["homeValue"], pos["awayValue"]) if city_home else (pos["awayValue"], pos["homeValue"])
        cb, ob = (bc["homeValue"], bc["awayValue"]) if city_home else (bc["awayValue"], bc["homeValue"])
        opp = d["awayTeam"] if city_home else d["homeTeam"]
        cs, os_ = (d["homeScore"], d["awayScore"]) if city_home else (d["awayScore"], d["homeScore"])
        games.append(dict(eventId=int(mid), date=d["date"], opp=opp, venue="H" if city_home else "A", city_xg=cx, opp_xg=ox,
                          city_poss=cp, opp_poss=op, city_big=cb, opp_big=ob, score=f"{cs}-{os_}",
                          label=f"{'v' if city_home else 'at'} {SHORT.get(opp, opp)}, {dmy(d['date'])}\nCity {cs}-{os_} · possession {cp}%\nbig chances {cb} v {ob}"))
    tot = dict(city_xg=round(sum(g["city_xg"] for g in games), 2), opp_xg=round(sum(g["opp_xg"] for g in games), 2),
               city_big=sum(g["city_big"] for g in games), opp_big=sum(g["opp_big"] for g in games),
               mean_poss=round(sum(g["city_poss"] for g in games) / 3, 1))
    data = {"chart": "City's last three matches: xG for and against",
            "source": "raw/city-match-<id>-statistics-incidents-shotmap-momentum.json:items[0].statistics[period=ALL].groups[].statisticsItems[key=expectedGoals|ballPossession|bigChanceCreated].homeValue/awayValue; scores and venue from raw/city-matches-details.json",
            "games": games, "totals": tot, "formula": "totals = sums over the three games; mean_poss = mean of City possession"}
    png, dj = P("05", "city-last3-xg")
    l1, l2 = "CITY'S LAST THREE", f"xG {tot['city_xg']:.2f} for, {tot['opp_xg']:.2f} against · big chances {tot['city_big']} v {tot['opp_big']}"
    sub = "Premier League 26/27 · rounds 12-14 · 29 Nov - 5 Dec 2026"
    pc.last3_xg(games, png, l1, l2, sub, data=data, data_path=dj)
    pc.last3_xg(games, os.path.join(OUTX, "x-05-city-last3-xg.png"), l1, l2, sub, size=X169)

if run("06"):
    mid = "16363700"
    L = lu(mid)
    side = "away"
    players = {p["player"]["id"]: p for p in L["lineups"][side]["players"]}
    pts = []
    for a in L["averagePositions"][side]:
        pid = a["player"]["id"]; p = players[pid]
        nm = a["player"]["name"]
        lab = {"Enzo Fernández": "E. Fernández", "Gianluigi Donnarumma": "Donnarumma", "Matheus Nunes": "Nunes", "Rúben Dias": "Dias",
               "Marc Guéhi": "Guéhi", "Nico O'Reilly": "O'Reilly", "Elliot Anderson": "Anderson", "Mateo Kovačić": "Kovačić",
               "Iliman Ndiaye": "Ndiaye", "Antoine Semenyo": "Semenyo", "Erling Haaland": "Haaland", "Ayyoub Bouaddi": "Bouaddi",
               "Joško Gvardiol": "Gvardiol", "Rayan Cherki": "Cherki", "Jérémy Doku": "Doku", "Phil Foden": "Foden"}.get(nm, nm)
        pts.append(dict(name=nm, label=lab, x=a["averageX"], y=a["averageY"], starter=not p.get("substitute", False),
                        shirt=p.get("shirtNumber"), points=a.get("pointsCount"),
                        minutes=(p.get("statistics") or {}).get("minutesPlayed")))
    data = {"chart": "City average positions at Brentford", "eventId": int(mid), "formation": L["lineups"][side]["formation"],
            "source": f"raw/city-match-{mid}-lineups-averagePositions.json:items[0].averagePositions.away[] (averageX, averageY, pointsCount); substitute/shirtNumber from items[0].lineups.away.players[]",
            "players": pts}
    png, dj = P("06", "city-shape")
    pc.avg_shape(pts, png, "CITY'S SHAPE AT BRENTFORD", f"Listed {L['lineups'][side]['formation']}: two deep, Enzo Fernández pushed up ahead of Haaland",
                 "Brentford 1-1 Manchester City · Premier League 26/27 · 5 Dec 2026", data=data, data_path=dj,
                 note="Average positions from each player's touches · filled = starter, ring = substitute · overlapping markers nudged apart · attacking upward")

if run("07"):
    shots = []
    for mid in L3:
        d = DET[mid]; city_home = d["homeTeamId"] == 17
        for s in cm(mid)["shotmap"]:
            if s["isHome"] != city_home:
                continue
            nm = s["player"]["name"]
            grp = "haaland" if nm == "Erling Haaland" else ("enzo" if nm == "Enzo Fernández" else "other")
            x, y = s["playerCoordinates"]["x"], s["playerCoordinates"]["y"]
            shots.append(dict(eventId=int(mid), player=nm, minute=s["time"], xg=s["xg"], goal=s["shotType"] == "goal",
                              situation=s["situation"], X=round(y * 0.68, 2), Y=round(105 - x * 1.05, 2), group=grp))
    agg = {}
    for s in shots:
        a = agg.setdefault(s["player"], dict(shots=0, xg=0.0, goals=0))
        a["shots"] += 1; a["xg"] += s["xg"]; a["goals"] += int(s["goal"])
    tot_xg = sum(s["xg"] for s in shots)
    for k in agg:
        agg[k]["xg"] = round(agg[k]["xg"], 4); agg[k]["xg_share_pct"] = round(agg[k]["xg"] / tot_xg * 100, 1)
    hz = agg["Erling Haaland"]; ez = agg["Enzo Fernández"]
    derived = {"haaland_enzo_shots": hz["shots"] + ez["shots"], "haaland_enzo_xg": round(hz["xg"] + ez["xg"], 4),
               "haaland_enzo_xg_share_pct": round((hz["xg"] + ez["xg"]) / tot_xg * 100, 1),
               "formula": "(Haaland xG sum + Enzo Fernández xG sum) / all City shot xG sum * 100"}
    data = {"chart": "City shots, last three Premier League matches", "source": "raw/city-match-<id>-statistics-incidents-shotmap-momentum.json:items[0].shotmap[] (City side: isHome matches City's venue); X = y*0.68, Y = 105 - x*1.05 (attacking up)",
            "shots": shots, "per_player": agg, "total_shots": len(shots), "total_xg_sum": round(tot_xg, 4), "derived": derived,
            "formula": "xg_share_pct = player xG sum / all City shot xG sum * 100 (shot-level xG sums; match totals in 05 are the official rounded figures)"}
    png, dj = P("07", "city-shotmap")
    pc.shots_half(shots, {"haaland": (GOLD, f"Haaland: {hz['shots']} shots, {hz['goals']} goals"),
                          "enzo": (pc.CITY, f"Enzo Fernández: {ez['shots']} shots, {ez['goals']} goals"),
                          "other": ("#8a97a6", "Everyone else")},
                  png, "WHERE CITY SHOOT FROM", f"{len(shots)} shots in three games; Haaland took {hz['shots']}, Enzo Fernández {ez['shots']}",
                  "Arsenal, Leeds, Brentford · Premier League 26/27 · 29 Nov - 5 Dec 2026", data=data, data_path=dj,
                  note="Circle area = xG of the shot · filled = goal · City attacking upward")

# ── 08 Haaland per 90 ────────────────────────────────────────────────────────
if run("08"):
    h = IDS["haaland"]
    spec = [("Goals", "goals", "{:.2f}"), ("xG", "expectedGoals", "{:.2f}"), ("Shots", "totalShots", "{:.2f}"),
            ("Shots on target", "shotsOnTarget", "{:.2f}"), ("Touches in the box", "touchesInOppBox", "{:.1f}"),
            ("Big chances missed", "bigChancesMissed", "{:.2f}"), ("Aerial duels won", "aerialDuelsWon", "{:.2f}"),
            ("Passes completed", "accuratePasses", "{:.1f}")]
    rows, drows = [], []
    for lbl, k, fmt in spec:
        a, b = p90(h, k, "lg"), p90(h, k, "uc")
        rows.append((lbl, a, b, fmt))
        drows.append(dict(label=lbl, key=k, pl_raw=st(h, "lg").get(k), ucl_raw=st(h, "uc").get(k), pl_p90=a, ucl_p90=b,
                          src_pl=srcp(h, k, "lg"), src_ucl=srcp(h, k, "uc")))
    mpl, muc = st(h, "lg")["minutesPlayed"], st(h, "uc")["minutesPlayed"]
    data = {"chart": "Haaland per 90, Premier League v Champions League 26/27", "minutes": {"pl": mpl, "ucl": muc},
            "formula": "per90 = raw season total / minutesPlayed * 90", "rows": drows}
    png, dj = P("08", "haaland-per90")
    pc.paired(rows, png, "ERLING HAALAND, PER 90", "More shots and box touches in Europe, and more big chances missed",
              f"Premier League 26/27 ({mpl} min) v Champions League 26/27 ({muc} min) · per 90, minutes shown",
              (f"Premier League · {mpl} min", f"Champions League · {muc} min"), colors=(pc.CITY_DK, "#6b5a1e"), vcols=(pc.CITY, GOLD),
              data=data, data_path=dj, note="Bars normalised to the higher value in each row. 360 Champions League minutes is a small sample.")

# ── 09 City creators v finishers ─────────────────────────────────────────────
if run("09"):
    pl = []
    for key in ("haaland", "enzo", "doku", "ndiaye", "semenyo"):
        pid = IDS[key]; s = st(pid, "lg")
        nm = PLG[pid]["name"]
        pl.append(dict(name=nm, mins=s["minutesPlayed"], xg90=p90(pid, "expectedGoals"), xa90=p90(pid, "expectedAssists"),
                       goals=s["goals"], assists=s["assists"], xg=s["expectedGoals"], xa=s["expectedAssists"],
                       label=f"{nm} ({s['minutesPlayed']}')", src_xg=srcp(pid, "expectedGoals"), src_xa=srcp(pid, "expectedAssists")))
    data = {"chart": "City attackers: xG per 90 v xA per 90", "formula": "per90 = season total / minutesPlayed * 90", "players": pl}
    png, dj = P("09", "city-creators")
    pc.scatter_xg_xa(pl, png, "WHO MAKES CITY'S CHANCES", "Haaland finishes; Doku and Semenyo create; Enzo Fernández does some of both",
                     "Premier League 26/27 · per 90, minutes in brackets", data=data, data_path=dj,
                     note="Marker size grows with minutes played")

# ── 10 Barça matrix ──────────────────────────────────────────────────────────
if run("10"):
    keys = [("raphinha", "Raphinha"), ("fermin", "Fermín López"), ("gordon", "Anthony Gordon"), ("rodri", "Rodri"), ("cubarsi", "Pau Cubarsí")]
    cols = [("Goals\np90", "goals", "{:.2f}"), ("xG\np90", "expectedGoals", "{:.2f}"), ("xA\np90", "expectedAssists", "{:.2f}"),
            ("Key passes\np90", "keyPasses", "{:.1f}"), ("Box touches\np90", "touchesInOppBox", "{:.1f}"),
            ("Final-third\npasses p90", "accurateFinalThirdPasses", "{:.1f}"), ("Recoveries\np90", "ballRecovery", "{:.1f}"),
            ("Def. contrib.\np90", "defensiveContributions", "{:.1f}"), ("Pass\nacc. %", "accuratePassesPercentage", "pct")]
    rows, vals, disp, drows = [], [], [], []
    for k, nm in keys:
        pid = IDS[k]; s = st(pid)
        rows.append(f"{nm} ({s['minutesPlayed']}')")
        vr, dr = [], []
        for lbl, key, fmt in cols:
            v = s[key] if fmt == "pct" else p90(pid, key)
            vr.append(v); dr.append(pc.hu("{:.1f}", v) if fmt == "pct" else pc.hu(fmt, v))
        vals.append(vr); disp.append(dr)
        drows.append(dict(player=nm, minutes=s["minutesPlayed"], values=dict(zip([c[1] for c in cols], vr)), source=f"{F_LG}:items[id={pid}].seasonStatistics.statistics"))
    data = {"chart": "Barça key players per 90, LaLiga 26/27", "formula": "per90 = season total / minutesPlayed * 90; pass accuracy as given",
            "rows": drows}
    png, dj = P("10", "barca-matrix")
    pc.matrix(rows, [c[0] for c in cols], vals, disp, png, "BARÇA'S SURVIVORS, PER 90", "With Lamine and Pedri out, this is who is left",
              "LaLiga 26/27 · per 90, minutes in brackets", data=data, data_path=dj,
              note="Shading is per column. Def. contrib. = defensive contributions, the data provider's own count.")

# ── 11 head to head ──────────────────────────────────────────────────────────
if run("11"):
    games = []
    for m in sorted(H2H[1:], key=lambda m: m["startTimestamp"]):
        hs, as_ = m["homeScoreDetail"]["display"], m["awayScoreDetail"]["display"]
        pens = m["homeScoreDetail"].get("penalties")
        fr = m["uniqueTournament"] != "UEFA Champions League"
        if m["winnerCode"] == 3:
            res = "Draw"
        else:
            winner_home = m["winnerCode"] == 1
            res = "Barça" if (m["homeTeamId"] == 2817) == winner_home else "City"
        score = f"{hs}-{as_}" + (f"\n({m['homeScoreDetail']['penalties']}-{m['awayScoreDetail']['penalties']} pens)" if pens is not None else "")
        games.append(dict(eventId=m["id"], date=f"{dmy(m['startTime'])} {m['startTime'][:4]}", home=SHORT.get(m["homeTeam"], m["homeTeam"]),
                          away=SHORT.get(m["awayTeam"], m["awayTeam"]), score=score, res=res, friendly=fr,
                          comp="Friendly" if fr else ("UCL " + (m.get("roundName") or "group stage")).replace("Round of 16", "last 16"),
                          barca_goals=hs if m["homeTeamId"] == 2817 else as_, city_goals=as_ if m["homeTeamId"] == 2817 else hs))
    ucl = [g for g in games if not g["friendly"]]
    uw = sum(g["res"] == "Barça" for g in ucl); ul = sum(g["res"] == "City" for g in ucl); ud = sum(g["res"] == "Draw" for g in ucl)
    ubg = sum(g["barca_goals"] for g in ucl); ucg = sum(g["city_goals"] for g in ucl)
    td = H2HD["teamDuel"]
    data = {"chart": "Head to head", "source": "raw/headToHeadMatches.json:items[0].headToHeadMatches[1:] (index 0 is this fixture); totals raw/headToHead.json:items[0].headToHead.teamDuel",
            "games": games, "teamDuel_all": td,
            "ucl_only": dict(barca_wins=uw, draws=ud, city_wins=ul, barca_goals=ubg, city_goals=ucg),
            "formula": "UCL-only counts and goal sums over the six non-friendly meetings (display scores)",
            "note": "teamDuel counts the 2024 friendly (2-2, Barça won on penalties) as a Barça win"}
    for g in games:
        g["comp"] = g["comp"].replace("UCL group stage", "UCL group")
    png, dj = P("11", "head-to-head")
    pc.h2h_strip(games, [(f"Champions League only: Barça {uw} wins, City {ul}, draws {ud} · goals {ubg}-{ucg}", TEXT),
                         (f"All {sum(td.values())} listed meetings incl. two friendlies: Barça {td['homeWins']}, draws {td['draws']}, City {td['awayWins']}", DIM)],
                 png, "EIGHT MEETINGS, SIX THAT COUNTED", "City's only win came in the second of the 2016 group games",
                 "Every listed meeting, oldest left · dashed = friendly", data=data, data_path=dj,
                 note="The 2024 friendly finished 2-2 and was settled on penalties; the all-meetings total counts it as a Barça win")

# ── 12 Haaland v Cubarsí ─────────────────────────────────────────────────────
if run("12"):
    h, c = IDS["haaland"], IDS["cubarsi"]
    sh, sc = st(h, "uc"), st(c, "uc")
    def aer(s):
        return s["aerialDuelsWon"], s["aerialDuelsWon"] + s["aerialLost"], s["aerialDuelsWonPercentage"]
    ha, hn, hp = aer(sh); ca, cn, cp = aer(sc)
    hrows = [("Shots p90", p90(h, "totalShots", "uc"), "{:.1f}"), ("Box touches p90", p90(h, "touchesInOppBox", "uc"), "{:.1f}"),
             ("Goals p90", p90(h, "goals", "uc"), "{:.2f}"), ("Big chances missed p90", p90(h, "bigChancesMissed", "uc"), "{:.2f}"),
             ("Aerials won p90 *", p90(h, "aerialDuelsWon", "uc"), "{:.2f}")]
    crows = [("Def. contributions p90", p90(c, "defensiveContributions", "uc"), "{:.2f}"), ("Clearances p90", p90(c, "clearances", "uc"), "{:.2f}"),
             ("Recoveries p90", p90(c, "ballRecovery", "uc"), "{:.2f}"),
             ("Tackles + interceptions p90", (sc["tackles"] + sc["interceptions"]) / sc["minutesPlayed"] * 90, "{:.2f}"),
             ("Aerials won p90 *", p90(c, "aerialDuelsWon", "uc"), "{:.2f}")]
    hpct = f"* Aerial duels won: {ha} of {hn} ({pc.hu('{:.1f}', hp)}%)"
    cpct = f"* Aerial duels won: {ca} of {cn} ({pc.hu('{:.1f}', cp)}%)"
    data = {"chart": "Haaland and Cubarsí, each in his own role, Champions League 26/27",
            "minutes": {"haaland": sh["minutesPlayed"], "cubarsi": sc["minutesPlayed"]},
            "haaland": [dict(label=a, value=b) for a, b, _ in hrows] + [dict(label="aerial win %", value=hp, won=ha, contested=hn)],
            "cubarsi": [dict(label=a, value=b) for a, b, _ in crows] + [dict(label="aerial win %", value=cp, won=ca, contested=cn)],
            "raw": {"haaland": {k: sh[k] for k in ("totalShots", "touchesInOppBox", "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "goals", "bigChancesMissed", "headedGoals")},
                    "cubarsi": {k: sc[k] for k in ("defensiveContributions", "clearances", "ballRecovery", "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "tackles", "interceptions")}},
            "source": f"{F_UC}:items[id={h}] and items[id={c}].seasonStatistics.statistics",
            "formula": "per90 = total / minutesPlayed * 90; aerial win % as given (aerialDuelsWonPercentage)"}
    png, dj = P("12", "haaland-cubarsi")
    l1, l2 = "HAALAND v CUBARSÍ: TWO DIFFERENT JOBS", "Each in his own role; aerial duels are the measure they share"
    sub = f"Champions League 26/27 · per 90 · Haaland {sh['minutesPlayed']} min, Cubarsí {sc['minutesPlayed']} min"
    note = "Per-90 bars scaled within each panel. * The two shared measures: aerials won per 90 and aerial win rate (as text). Four games each: a small sample."
    pc.twin_profiles([("ERLING HAALAND · striker", pc.CITY_DK, hrows, hpct), ("PAU CUBARSÍ · centre-back", BARCA, crows, cpct)],
                     png, l1, l2, sub, data=data, data_path=dj, note=note)
    pc.twin_profiles([("ERLING HAALAND · striker", pc.CITY_DK, hrows, hpct), ("PAU CUBARSÍ · centre-back", BARCA, crows, cpct)],
                     os.path.join(OUTX, "x-12-haaland-cubarsi.png"), l1, l2, sub, note=note, size=X169)

# ── 13 Fermín v Enzo ─────────────────────────────────────────────────────────
if run("13"):
    f_, e = IDS["fermin"], IDS["enzo"]
    spec = [("Key passes", "keyPasses", "{:.2f}"), ("xA", "expectedAssists", "{:.2f}"), ("xG", "expectedGoals", "{:.2f}"),
            ("Shots", "totalShots", "{:.2f}"), ("Box touches", "touchesInOppBox", "{:.2f}"), ("Final-third passes", "accurateFinalThirdPasses", "{:.1f}"),
            ("Recoveries", "ballRecovery", "{:.2f}"), ("Tackles", "tackles", "{:.2f}"), ("Possession lost", "possessionLost", "{:.1f}")]
    rows, drows = [], []
    for lbl, k, fmt in spec:
        a, b = p90(f_, k, "uc"), p90(e, k, "uc")
        rows.append((lbl, a, b, fmt))
        drows.append(dict(label=lbl, key=k, fermin_raw=st(f_, "uc")[k], enzo_raw=st(e, "uc")[k], fermin_p90=a, enzo_p90=b))
    mf, me = st(f_, "uc")["minutesPlayed"], st(e, "uc")["minutesPlayed"]
    data = {"chart": "Fermín López v Enzo Fernández per 90, Champions League 26/27", "minutes": {"fermin": mf, "enzo": me},
            "source": f"{F_UC}:items[id={f_}] and items[id={e}].seasonStatistics.statistics", "formula": "per90 = total / minutesPlayed * 90", "rows": drows}
    png, dj = P("13", "fermin-enzo")
    pc.paired(rows, png, "THE TWO No.10s", "Enzo Fernández makes more; Fermín López shoots and tackles more",
              f"Champions League 26/27 · per 90 · Fermín {mf} min, Enzo Fernández {me} min",
              (f"Fermín López · {mf} min", f"Enzo Fernández · {me} min"), colors=(BARCA, pc.CITY_DK), vcols=(BARCA_TXT, pc.CITY),
              data=data, data_path=dj, note="Bars normalised to the higher value in each row. Possession lost: lower is better.")

# ── 14 predicted XIs ─────────────────────────────────────────────────────────
if run("14"):
    # Sports Mole predicted XIs (preview/sweep.md items 10 and 26), drawn 4-2-3-1 in the order listed (right to left across each line)
    home = [("Joan García", 6, 34, "in_r"), ("Koundé", 21, 9), ("Cubarsí", 21, 25), ("Eric García", 21, 43), ("Balde", 21, 59),
            ("Gavi", 30, 24), ("Rodri", 30, 44), ("Adeyemi", 39, 9), ("Fermín", 39, 34), ("Gordon", 39, 59), ("Raphinha", 45, 34, "up")]
    away = [("Donnarumma", 99, 34, "in_l"), ("Nunes", 84, 59), ("Guéhi", 84, 43), ("Gvardiol", 84, 25), ("O'Reilly", 84, 9),
            ("Anderson", 75, 44), ("Bouaddi", 75, 24), ("Semenyo", 66, 59), ("E. Fernández", 66, 34), ("Doku", 66, 9), ("Haaland", 60, 34, "up")]
    data = {"chart": "Predicted XIs, not confirmed", "outlet": "Sports Mole",
            "barca_source": "https://www.sportsmole.co.uk/football/barcelona/champions-league/predicted-lineups/raphinha-cancelo-pedri-decisions-predicted-barcelona-xi-vs-man-city_610627.html (sweep item 10, SNIPPET)",
            "city_source": "https://www.sportsmole.co.uk/football/barcelona/champions-league/preview/barcelona-vs-man-city-prediction-team-news-lineups_610623.html (sweep item 26, SNIPPET)",
            "barca": [h[0] for h in home], "city": [a[0] for a in away], "shape": "4-2-3-1 both, as predicted"}
    png, dj = P("14", "predicted-xis")
    l1, l2 = "PREDICTED XIs - SPORTS MOLE", "Not confirmed: no line-ups have been published"
    sub = "FC Barcelona v Manchester City · Champions League 26/27 · 8 Dec 2026 · both 4-2-3-1"
    note = "Predicted XI - Sports Mole, for both sides. Players drawn in the order the outlet listed them."
    kw = dict(home_label="Barça  →", away_label="←  City")
    pc.predicted_xis(home, away, png, l1, l2, sub, data=data, data_path=dj, note=note, **kw)
    pc.predicted_xis(home, away, os.path.join(OUTX, "x-14-predicted-xis.png"), l1, l2, sub, size=X169, note=note, **kw)

print("done")
