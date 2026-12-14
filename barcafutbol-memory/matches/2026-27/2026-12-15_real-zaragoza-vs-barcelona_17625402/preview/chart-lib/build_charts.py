"""Build every chart for the Real Zaragoza v Barcelona preview (Copa del Rey 26/27, round of 32, event 17625402).
Run: python3 preview/chart-lib/build_charts.py [NN ...]
Writes preview/charts/NN-*.png, preview/chart-data/NN-*.json and the 16:9 X versions in preview/charts-x/.
Every derived number (per 90, per game, sums, percentiles) is computed here; the formula is stored in the chart-data JSON.
Adapted from the Málaga v Barcelona preview's build_charts.py.

Data cautions honoured here:
  - Zaragoza season xG is NOT used (seasonStatistics 14.77 v standings 29.48 for the same 16 games).
  - The Copa R2 v Burgos (17619885) is used only for score, half-time score, formation and match xG from the
    core file (not the hand-transcribed [T] file).
  - Primera Federación per 90 is not LaLiga per 90: every cross-team player chart says so.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import preview_charts as pc
import zar_charts as zc
from pv import BARCA, BARCA_TXT, TEXT, DIM, GOLD, hu

M = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(M, "raw")
OUT = os.path.join(M, "preview", "charts")
OUTX = os.path.join(M, "preview", "charts-x")
DAT = os.path.join(M, "preview", "chart-data")
ONLY = set(sys.argv[1:])
X169 = (12, 6.75)   # 3600 x 2025 at 300 dpi
ZAR_ID, BAR_ID = 2815, 2817
SUBM = "Real Zaragoza v FC Barcelona · Copa del Rey 26/27 · round of 32 · 15 Dec 2026"
PFED = "Primera Federación 26/27"
LEAGUES = "Zaragoza: Primera Federación (third tier) · Barça: LaLiga · per 90 across different leagues is not like for like"


def run(nn):
    return not ONLY or nn in ONLY


def items(f):
    return json.load(open(os.path.join(RAW, f)))["items"]


def P(nn, slug):
    return os.path.join(OUT, f"{nn}-{slug}.png"), os.path.join(DAT, f"{nn}-{slug}.json")


# ── raw loads ────────────────────────────────────────────────────────────────
TEAMS = {t["id"]: t for t in items("teams-standings-lastMatches.json")}
TS = {ZAR_ID: items("team-2815-seasonStatistics-squad.json")[0],
      BAR_ID: items("team-2817-seasonStatistics-squad.json")[0]}
MATCH = items("match-h2h-pregameForm-managers-teamStreaks-lineups.json")[0]
PF = {}
for f in ("players-profile-attributes-characteristics-seasonStatistics-offset0-9.json",
          "players-profile-attributes-characteristics-seasonStatistics-offset9-8.json"):
    for it in items(f):
        PF[it["id"]] = (it["name"], it["seasonStatistics"]["statistics"], f)
SUBSET_F = "zaragoza-extra-players-seasonStatistics-subset.json"
for it in items(SUBSET_F):
    s = {k.split(".")[-1]: v for k, v in it.items() if k.startswith("seasonStatistics.statistics.")}
    PF[it["id"]] = (it["name"], s, SUBSET_F)
IDS = dict(urena=1134431, sans=1469468, herrera=82474, saidu=2058724, westerveld=1050825, diez=904135,
           pinilla=2165565, cuenca=1164676, espiau=943253, delgado=1384639, jardi=966558, gonzalez=1010352,
           olmo=789071, jesus=794839, gordon=914902, rodri=827606, balde=997035, szczesny=50490, gavi=1103693,
           gmartin=1094827, cancelo=138892, ericg=876214, bernal=1526618)


def st(pid):
    return PF[pid][1]


def nm(pid):
    return PF[pid][0]


def p90(pid, key):
    s = st(pid)
    return (s.get(key) or 0) / s["minutesPlayed"] * 90


def srcp(pid, key=""):
    f = PF[pid][2]
    if f == SUBSET_F:
        return f"raw/{f}:items[id={pid}].seasonStatistics.statistics." + (key or "*")
    return f"raw/{f}:items[id={pid}].seasonStatistics.statistics" + (f".{key}" if key else "")


SHORT = {"FC Barcelona": "Barça", "Real Zaragoza": "Zaragoza", "Atlético Madrid": "Atlético", "Deportivo de A Coruña": "Deportivo",
         "Deportivo Alavés": "Alavés", "Manchester City": "Man City", "Málaga CF": "Málaga", "Paris Saint-Germain": "PSG",
         "Real Madrid Castilla U21": "RM Castilla", "Burgos Club de Fútbol": "Burgos", "CDA Águilas FC": "Águilas",
         "Villarreal B U23": "Villarreal B", "Atlético Madrileño": "At. Madrileño", "CD Tudelano": "Tudelano",
         "Rayo Majadahonda": "R. Majadahonda", "CE Europa": "CE Europa", "Real Jaén": "Real Jaén", "AD Alcorcón": "Alcorcón",
         "FC Cartagena": "Cartagena", "Villarreal B U23 ": "Villarreal B", "Real Betis": "Betis", "Real Sociedad": "Real Sociedad",
         "Celta Vigo": "Celta", "Sabah FK": "Sabah", "Aston Villa": "Aston Villa", "UD Ibiza": "Ibiza", "Real Murcia": "Real Murcia"}
COMP = {"LaLiga": "LaLiga", "UEFA Champions League": "Champions League", "Copa del Rey": "Copa del Rey",
        "Primera Federación": "Primera Federación"}
MON = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dmy(iso, year=False):
    y, m, d = iso[:10].split("-")
    return f"{int(d)} {MON[int(m)]}" + (f" {y}" if year else "")


def ordn(v):
    return zc.pv_ord(v)


# ── 01 two tables ────────────────────────────────────────────────────────────
if run("01"):
    def tab(tid, name_contains):
        for tb in TEAMS[tid]["standings"]["tables"]:
            if name_contains in tb["name"] and tb["type"] == "total":
                return tb
        raise KeyError(name_contains)
    tl, tz = tab(BAR_ID, "LaLiga"), tab(ZAR_ID, "Group 2")
    def rows6(tb):
        out = []
        for r in tb["rows"][:6]:
            tid = r["team"]["id"]
            out.append(dict(pos=r["position"], team=SHORT.get(r["team"]["name"], r["team"]["name"]), p=r["matches"], w=r["wins"],
                            d=r["draws"], l=r["losses"], gf=r["scoresFor"], ga=r["scoresAgainst"], pts=r["points"],
                            promotion=(r.get("promotion") or {}).get("text"),
                            hl="barca" if tid == BAR_ID else ("opp" if tid == ZAR_ID else None)))
        return out
    rl, rz = rows6(tl), rows6(tz)
    derived = {"barca_lead_over_2nd": rl[0]["pts"] - rl[1]["pts"], "zaragoza_lead_over_2nd": rz[0]["pts"] - rz[1]["pts"],
               "barca_goals_per_game": rl[0]["gf"] / rl[0]["p"], "zaragoza_goals_per_game": rz[0]["gf"] / rz[0]["p"],
               "formula": "lead = points difference to 2nd; goals per game = scoresFor / matches"}
    data = {"chart": "League tables before the tie: LaLiga 26/27 top six; Primera Federación 26/27 Group 2 top six",
            "source": "raw/teams-standings-lastMatches.json:items[id=2817].standings.tables[name='LaLiga 26/27',type=total].rows[0:6]; items[id=2815].standings.tables[name='Primera Federacion 26/27, Group 2',type=total].rows[0:6]",
            "laliga": rl, "primera_federacion_group2": rz, "derived": derived,
            "not_shown": "xG / xGA columns deliberately omitted: Zaragoza's standings xG (29.48) conflicts with its seasonStatistics xG (14.77)"}
    png, dj = P("01", "two-tables")
    zc.two_tables([("LALIGA 26/27 · TOP SIX", BARCA_TXT, rl), ("PRIMERA FEDERACIÓN 26/27 · GROUP 2 · TOP SIX", zc.ZAR_TXT, rz)],
                  png, "TWO LEADERS, TWO LEAGUES APART",
                  f"Barça {derived['barca_lead_over_2nd']} points clear in LaLiga; Zaragoza {derived['zaragoza_lead_over_2nd']} clear in the third tier",
                  "League tables before the Copa del Rey 26/27 round of 32 · Zaragoza v Barça, 15 Dec 2026",
                  data=data, data_path=dj, note="Top six of each table. Primera Federación is the third tier, played in two groups of 20.")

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
            comp = COMP.get(m["uniqueTournament"], m["uniqueTournament"])
            comp = {"Primera Federación": "Primera Fed.", "Champions League": "Champions Lg."}.get(comp, comp)
            out.append(dict(eventId=m["id"], date=dmy(m["startTime"]), res=res, score=f"{mine}-{theirs}",
                            opp=("v " if home else "at ") + SHORT.get(opp, opp), comp=comp, mine=mine, theirs=theirs))
        return out
    b, z = last10(BAR_ID), last10(ZAR_ID)
    def summ(g):
        return (sum(x["res"] == "W" for x in g), sum(x["res"] == "D" for x in g), sum(x["res"] == "L" for x in g),
                sum(x["mine"] for x in g), sum(x["theirs"] for x in g))
    bw, bd, bl, bgf, bga = summ(b); zw, zd, zl, zgf, zga = summ(z)
    streaks = MATCH["teamStreaks"]["general"]
    data = {"chart": "Last 10 finished matches, all competitions, oldest to newest",
            "source": "raw/teams-standings-lastMatches.json:items[id].lastMatches[] (statusType=finished, sorted by startTimestamp, last 10); score = homeScoreDetail/awayScoreDetail.display; result from winnerCode",
            "barcelona": b, "zaragoza": z,
            "teamStreaks_general": streaks,
            "derived": {"barcelona_WDL_GF_GA": [bw, bd, bl, bgf, bga], "zaragoza_WDL_GF_GA": [zw, zd, zl, zgf, zga],
                        "zaragoza_clean_sheets_last10": sum(x["theirs"] == 0 for x in z),
                        "barca_clean_sheets_last10": sum(x["theirs"] == 0 for x in b),
                        "formula": "counts of res over the 10 games; GF/GA = sums of display scores; clean sheets = games with theirs == 0"}}
    png, dj = P("02", "form")
    pc.form_strips([("FC BARCELONA", BARCA_TXT, b, f"Last 10: {bw} won, {bd} drawn, {bl} lost · goals {bgf}-{bga}"),
                    ("REAL ZARAGOZA", zc.ZAR_TXT, z, f"Last 10: {zw} won, {zd} drawn, {zl} lost · goals {zgf}-{zga}")],
                   png, "TEN GAMES EACH", f"Barça have won ten in a row; Zaragoza have not lost in ten, with {data['derived']['zaragoza_clean_sheets_last10']} clean sheets",
                   "All competitions · last 10 finished matches before the Copa del Rey 26/27 round of 32, oldest left", data=data, data_path=dj)

# ── 03 Zaragoza rank profile ─────────────────────────────────────────────────
ZS = TS[ZAR_ID]["seasonStatistics"]
if run("03"):
    s, r = ZS["statistics"], ZS["ranks"]
    n = s["matches"]
    def pg(k, fmt="{:.1f}"):
        return hu(fmt, s[k] / n) + " per game"
    with_ball = [("Possession", "averageBallPossession", hu("{:.1f}", s["averageBallPossession"]) + "%"),
                 ("Passes completed", "accuratePasses", pg("accuratePasses", "{:.0f}")),
                 ("Shots", "shots", pg("shots")),
                 ("Shots on target", "shotsOnTarget", pg("shotsOnTarget")),
                 ("Key passes", "keyPasses", pg("keyPasses")),
                 ("Corners", "corners", pg("corners")),
                 ("Goals scored", "goalsScored", f"{s['goalsScored']} in {n}")]
    without = [("Goals conceded (fewest)", "goalsConceded", f"{s['goalsConceded']} in {n}"),
               ("Clean sheets", "cleanSheets", f"{s['cleanSheets']} in {n}"),
               ("Interceptions", "interceptions", pg("interceptions")),
               ("Tackles", "tackles", pg("tackles")),
               ("Clearances", "clearances", pg("clearances")),
               ("Defensive contributions", "defensiveContributions", pg("defensiveContributions"))]
    groups = [("WITH THE BALL", [(a, r[k]["rank"], v) for a, k, v in with_ball]),
              ("WITHOUT IT", [(a, r[k]["rank"], v) for a, k, v in without])]
    drows = [dict(label=a, key=k, rank=r[k]["rank"], of=r[k]["of"], value=s[k], per_game=s[k] / n, display=v)
             for a, k, v in with_ball + without]
    assert all(r[k]["of"] == 40 for _, k, _ in with_ball + without)
    data = {"chart": "Real Zaragoza's Primera Federación 26/27 ranks (of 40 teams, both groups)",
            "source": "raw/team-2815-seasonStatistics-squad.json:items[0].seasonStatistics.statistics / .ranks (rank, value, matches=16, of=40)",
            "matches": n, "rows": drows,
            "formula": "bar length = (41 - rank) / 40; per game = season total / 16",
            "not_used": "expectedGoals rank (1st, 14.77) not shown: Zaragoza season xG conflicts with the standings figure (29.48)"}
    png, dj = P("03", "zaragoza-ranks")
    l1 = "ZARAGOZA DEFEND BY HAVING THE BALL"
    l2 = "First of 40 for possession, shots and key passes; 34th for clearances, 36th for defensive contributions"
    sub = f"Real Zaragoza · {PFED} · ranks among all 40 teams in both groups · {n} games"
    note = "Rank 1 = most (for goals conceded: fewest). Low defensive counts partly follow from having the ball: fewer chances to tackle."
    zc.ranks_chart(groups, png, l1, l2, sub, data=data, data_path=dj, note=note)
    zc.ranks_chart(groups, os.path.join(OUTX, "x-03-zaragoza-ranks.png"), l1, "Top three of 40 on every attacking measure shown; 34th for clearances, 36th for defensive contributions", sub, note=note, size=X169)

# ── 04 goal timing ───────────────────────────────────────────────────────────
GT = {}
for tid in (BAR_ID, ZAR_ID):
    g = [x for x in TS[tid]["seasonStatistics"]["goalDistributions"] if x["type"] == "overall"][0]
    GT[tid] = (g, [dict(minutes=f"{x['periodStart']}-{x['periodEnd']}", scored=x["scoredGoals"], conceded=x["concededGoals"]) for x in g["periods"]])
if run("04"):
    B, Z = GT[BAR_ID][1], GT[ZAR_ID][1]
    derived = {"zaragoza_scored_76_90": Z[-1]["scored"], "zaragoza_scored_total": GT[ZAR_ID][0]["scoredGoals"],
               "zaragoza_scored_second_half": sum(x["scored"] for x in Z[3:]),
               "zaragoza_conceded_1_15": Z[0]["conceded"], "zaragoza_conceded_total": GT[ZAR_ID][0]["concededGoals"],
               "zaragoza_conceded_first_half": sum(x["conceded"] for x in Z[:3]),
               "barca_scored_1_15": B[0]["scored"], "barca_scored_first_half": sum(x["scored"] for x in B[:3]),
               "barca_scored_total": GT[BAR_ID][0]["scoredGoals"],
               "barca_conceded_76_90": B[-1]["conceded"], "barca_conceded_total": GT[BAR_ID][0]["concededGoals"],
               "barca_matches": GT[BAR_ID][0]["matches"], "zaragoza_matches": GT[ZAR_ID][0]["matches"],
               "formula": "sums of the listed 15-minute blocks (the 46-60 to 76-90 blocks = second half)"}
    data = {"chart": "Goals scored and conceded by 15-minute block, each team's own league 26/27",
            "source": "raw/team-2817-seasonStatistics-squad.json:items[0].seasonStatistics.goalDistributions[type=overall] (LaLiga 26/27); raw/team-2815-seasonStatistics-squad.json:items[0].seasonStatistics.goalDistributions[type=overall] (Primera Federación 26/27)",
            "barcelona": B, "zaragoza": Z, "derived": derived}
    png, dj = P("04", "goal-timing")
    l1 = "WHEN THE GOALS COME"
    l2 = f"Zaragoza score {derived['zaragoza_scored_76_90']} of their {derived['zaragoza_scored_total']} after the 75th minute; Barça concede {derived['barca_conceded_76_90']} of {derived['barca_conceded_total']} there"
    sub = f"Barça: LaLiga 26/27, {derived['barca_matches']} games · Zaragoza: {PFED}, {derived['zaragoza_matches']} games · goals by 15-minute block"
    panels = [("Barça · LaLiga", BARCA, B), ("Zaragoza · Primera Federación", zc.ZAR, Z)]
    pc.goal_timing(panels, png, l1, l2, sub, data=data, data_path=dj, ylim=(-9.5, 19.5))
    pc.goal_timing(panels, os.path.join(OUTX, "x-04-goal-timing.png"), l1, l2, sub, size=X169, ylim=(-9.5, 19.5))

# ── Zaragoza last three ──────────────────────────────────────────────────────
L3 = ["17619885", "16599873", "16599841"]   # chronological: Burgos (Copa R2), Águilas, Castilla


def zm(mid):
    if mid == "17619885":
        return items("zaragoza-match-17619885-core-details-statistics.json")[0]
    return items(f"zaragoza-match-{mid}-details-statistics-incidents-shotmap-momentum.json")[0]


def lu(mid):
    return items(f"zaragoza-match-{mid}-lineups-averagePositions.json")[0]


def stat(mid, key):
    for p in zm(mid)["statistics"]:
        if p["period"] != "ALL":
            continue
        for g in p["groups"]:
            for s_ in g["statisticsItems"]:
                if s_["key"] == key:
                    return s_
    return None


def zar_home(mid):
    d = zm(mid)
    return d.get("homeTeamId", ZAR_ID if d["homeTeam"] == "Real Zaragoza" else None) == ZAR_ID


if run("05"):
    games = []
    for mid in L3:
        d = zm(mid); h = zar_home(mid)
        pick = lambda s_: None if s_ is None else ((s_["homeValue"], s_["awayValue"]) if h else (s_["awayValue"], s_["homeValue"]))
        zx, ox = pick(stat(mid, "expectedGoals"))
        poss = pick(stat(mid, "ballPossession")); shots = pick(stat(mid, "totalShotsOnGoal")); big = pick(stat(mid, "bigChanceCreated"))
        opp = d["awayTeam"] if h else d["homeTeam"]
        zs, os_ = (d["homeScore"], d["awayScore"]) if h else (d["awayScore"], d["homeScore"])
        form = d["homeFormation"] if h else d["awayFormation"]
        comp = "Copa R2" if d["uniqueTournament"] == "Copa del Rey" else f"Prim. Fed. R{d['round']}"
        extra = f"poss. {poss[0]}% · shots {shots[0]}-{shots[1]}" if poss else "no possession or shot data"
        games.append(dict(eventId=int(mid), date=d["date"], competition=d["uniqueTournament"], opp=opp, venue="H" if h else "A",
                          mal_xg=zx, opp_xg=ox, zar_possession=poss and poss[0], zar_shots=shots and shots[0], opp_shots=shots and shots[1],
                          zar_big=big and big[0], opp_big=big and big[1], score=f"{zs}-{os_}", formation=form,
                          label=f"{'v' if h else 'at'} {SHORT.get(opp, opp)}, {dmy(d['date'])}\n{comp} · won {zs}-{os_} · {form}\n{extra}"))
    tot = dict(zar_xg=round(sum(g["mal_xg"] for g in games), 2), opp_xg=round(sum(g["opp_xg"] for g in games), 2),
               zar_goals=sum(int(g["score"].split("-")[0]) for g in games), opp_goals=sum(int(g["score"].split("-")[1]) for g in games))
    data = {"chart": "Real Zaragoza's last three matches: xG for and against",
            "source": "raw/zaragoza-match-16599873|16599841-details-statistics-incidents-shotmap-momentum.json:items[0].statistics[period=ALL] (expectedGoals, ballPossession, totalShotsOnGoal = total shots, bigChanceCreated), homeScore/awayScore, home/awayFormation; raw/zaragoza-match-17619885-core-details-statistics.json:items[0] (score, formation, expectedGoals only)",
            "games": [{k: v for k, v in g.items() if k != "label"} | {"zar_xg": g["mal_xg"]} for g in games], "totals": tot,
            "formula": "totals = sums over the three games",
            "caution": "Burgos (Copa R2) has match xG only; no shot, possession or player data"}
    png, dj = P("05", "zaragoza-last3-xg")
    l1 = "ZARAGOZA'S LAST THREE"
    l2 = f"Three wins, {tot['zar_goals']} scored, {tot['opp_goals']} conceded · xG {hu('{:.2f}', tot['zar_xg'])} for, {hu('{:.2f}', tot['opp_xg'])} against"
    sub = "Copa del Rey 26/27 round 2 and Primera Federación 26/27 rounds 15-16 · 3-12 Dec 2026"
    zc.last3_xg(games, png, l1, l2, sub, data=data, data_path=dj, team_label="Zaragoza xG")
    zc.last3_xg(games, os.path.join(OUTX, "x-05-zaragoza-last3-xg.png"), l1, l2, sub, size=X169, team_label="Zaragoza xG")

if run("06"):
    LAB = {"Sem Westerveld": "Westerveld", "Marco Sangalli": "Sangalli", "Rubén Iranzo": "Iranzo", "Diego González": "D. González",
           "Sergio Escudero": "Escudero", "Lucas Terrer": "Terrer", "Peter Ademo": "Ademo", "Jaume Jardí": "Jardí",
           "Rubén Díez": "R. Díez", "Pau Sans": "Pau Sans", "Oscar Ureña": "Ureña", "Hugo Barrachina": "Barrachina",
           "Ander Herrera": "Herrera", "Joaquin Delgado": "Delgado"}
    panels, dpan = [], []
    for mid in ("16599873", "16599841"):
        d = zm(mid); h = zar_home(mid); side = "home" if h else "away"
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
        zs, os_ = (d["homeScore"], d["awayScore"]) if h else (d["awayScore"], d["homeScore"])
        poss = stat(mid, "ballPossession")
        zp = poss["homeValue"] if h else poss["awayValue"]
        ttl = f"{form} · {'v' if h else 'at'} {SHORT.get(opp, opp)}, {dmy(d['date'])}\nZaragoza {zs}-{os_} · {zp}% possession"
        panels.append((ttl, pts))
        dpan.append(dict(eventId=int(mid), formation=form, side=side, possession=zp, players=pts))
    data = {"chart": "Zaragoza starters' average positions, last two league matches",
            "source": "raw/zaragoza-match-<id>-lineups-averagePositions.json:items[0].averagePositions.<side>[] (averageX, averageY, pointsCount); starters and shirtNumber from items[0].lineups.<side>.players[] (substitute=false); formation from items[0].lineups.<side>.formation; possession from raw/zaragoza-match-<id>-details-...json statistics[period=ALL] ballPossession",
            "panels": dpan, "transform": "across = (100 - averageY) * 68 / 100; along = averageX * 105 / 100; attacking upward (Sangalli, the right-back, plots on the right)"}
    png, dj = P("06", "zaragoza-shapes")
    zc.shapes_triple(panels, png, "THE SAME 4-2-3-1, WITH MORE AND LESS OF THE BALL", "71% possession against Águilas, 46% at Castilla; Jardí wide right in both",
                     f"Zaragoza starters' average positions · {PFED} · rounds 15-16 · 7 and 12 Dec 2026", data=data, data_path=dj,
                     note="Starters only · average position from touches · shirt-number key under each pitch · overlapping markers nudged apart · attacking upward",
                     size=(11.5, 10.6))

# ── Zaragoza player set (10 outfield players with 300+ league minutes) ────────
ZSET = ["jardi", "sans", "urena", "espiau", "diez", "delgado", "saidu", "herrera", "cuenca", "gonzalez"]
for k in ZSET:
    assert st(IDS[k])["minutesPlayed"] >= 300, k
assert st(IDS["pinilla"])["minutesPlayed"] < 300

if run("07"):
    spec = [("Goals", "goals"), ("xG", "expectedGoals"), ("Shots", "totalShots"), ("Assists", "assists"), ("xA", "expectedAssists"),
            ("Key\npasses", "keyPasses"), ("Big chances\ncreated", "bigChancesCreated"), ("Goals\nminus xG", None)]
    vals = {k: {lbl: ((p90(IDS[k], "goals") - p90(IDS[k], "expectedGoals")) if key is None else p90(IDS[k], key)) for lbl, key in spec} for k in ZSET}
    metrics, drows = [], []
    for lbl, key in spec:
        v = vals["jardi"][lbl]
        others = [vals[k][lbl] for k in ZSET if k != "jardi"]
        pct = (sum(o < v for o in others) + 0.5 * sum(o == v for o in others)) / len(others) * 100
        metrics.append((lbl, hu("{:+.2f}", v) if key is None else hu("{:.2f}", v), round(pct)))
        drows.append(dict(metric=lbl.replace("\n", " "), key=key or "goals - expectedGoals", jardi_p90=v, percentile=pct,
                          set_values={nm(IDS[k]): vals[k][lbl] for k in ZSET}))
    s = st(IDS["jardi"])
    data = {"chart": "Jaume Jardí percentile pizza within a stated set",
            "comparison_set": "the ten Real Zaragoza outfield players pulled for this preview with 300+ Primera Federación 26/27 minutes: Jardí, Pau Sans, Ureña, Espiau, Rubén Díez, Delgado, Saidu, Ander Herrera, Cuenca, Diego González (Hugo Pinilla, 11 min, excluded)",
            "minutes": {nm(IDS[k]): st(IDS[k])["minutesPlayed"] for k in ZSET},
            "source": "raw/players-profile-attributes-characteristics-seasonStatistics-offset*.json and raw/zaragoza-extra-players-seasonStatistics-subset.json (Jardí's own figures come from the subset file)",
            "formula": "per90 = total / minutesPlayed * 90; percentile = (others below + 0.5 * others equal) / 9 * 100",
            "penalties": {"jardi_penalty_goals": s["penaltyGoals"]}, "rows": drows}
    png, dj = P("07", "jardi-pizza")
    zc.pizza(metrics, png, "JAUME JARDÍ", f"{s['goals']} goals and {s['assists']} assists in {s['minutesPlayed']:,} minutes, {s['matchesStarted']} starts",
             f"{PFED} · per 90 · percentile within 10 Zaragoza outfield players (300+ min)", data=data, data_path=dj,
             centre=f"{s['minutesPlayed']:,}'",
             note=f"Set: 10 Zaragoza outfield players pulled for this preview · a team-internal ranking, not a league one · {s['penaltyGoals']} of his goals are penalties")

if run("08"):
    keys = ["jardi", "sans", "urena", "espiau", "diez", "delgado", "saidu", "cuenca"]
    cols = [("Goals\np90", "goals", "{:.2f}"), ("xG\np90", "expectedGoals", "{:.2f}"), ("Shots\np90", "totalShots", "{:.2f}"),
            ("Assists\np90", "assists", "{:.2f}"), ("xA\np90", "expectedAssists", "{:.2f}"), ("Key passes\np90", "keyPasses", "{:.2f}"),
            ("Big chances\ncreated p90", "bigChancesCreated", "{:.2f}")]
    rows, vals, disp, drows = [], [], [], []
    for k in keys:
        pid = IDS[k]; s = st(pid)
        rows.append(f"{nm(pid)} ({s['minutesPlayed']}')")
        vr = [p90(pid, c[1]) for c in cols]
        vals.append(vr); disp.append([hu(c[2], v) for c, v in zip(cols, vr)])
        drows.append(dict(player=nm(pid), minutes=s["minutesPlayed"], raw={c[1]: s.get(c[1]) for c in cols},
                          per90=dict(zip([c[1] for c in cols], vr)), source=srcp(pid)))
    data = {"chart": "Zaragoza attackers per 90, Primera Federación 26/27", "formula": "per90 = season total / minutesPlayed * 90", "rows": drows,
            "goal_share": {"listed_players_goals": sum(st(IDS[k])["goals"] for k in keys), "team_goals": ZS["statistics"]["goalsScored"]}}
    png, dj = P("08", "zaragoza-matrix")
    pc.matrix(rows, [c[0] for c in cols], vals, disp, png, "EIGHT ZARAGOZA ATTACKERS, PER 90",
              "Pau Sans and Espiau finish, Jardí does both, Rubén Díez makes the passes",
              f"Real Zaragoza · {PFED} · per 90, league minutes in brackets", data=data, data_path=dj,
              note="Shading is per column, brighter = higher. Third-tier figures: not comparable with LaLiga per-90 numbers.", size=(13, 8.6))

# ── 09 Barça rotation candidates ─────────────────────────────────────────────
if run("09"):
    keys = ["jesus", "gordon", "olmo", "gavi", "bernal", "rodri"]
    cols = [("Goals\np90", "goals", "{:.2f}"), ("xG\np90", "expectedGoals", "{:.2f}"), ("Assists\np90", "assists", "{:.2f}"),
            ("xA\np90", "expectedAssists", "{:.2f}"), ("Key passes\np90", "keyPasses", "{:.2f}"),
            ("Shots on\ntarget p90", "shotsOnTarget", "{:.2f}"), ("Box touches\np90", "touchesInOppBox", "{:.1f}")]
    rows, vals, disp, drows = [], [], [], []
    for k in keys:
        pid = IDS[k]; s = st(pid)
        rows.append(f"{nm(pid)} ({s['minutesPlayed']}')")
        vr = [p90(pid, c[1]) for c in cols]
        vals.append(vr); disp.append([hu(c[2], v) for c, v in zip(cols, vr)])
        drows.append(dict(player=nm(pid), minutes=s["minutesPlayed"], appearances=s["appearances"], starts=s["matchesStarted"],
                          raw={c[1]: s.get(c[1]) for c in cols}, per90=dict(zip([c[1] for c in cols], vr)), source=srcp(pid)))
    data = {"chart": "Barça rotation candidates per 90, LaLiga 26/27", "formula": "per90 = season total / minutesPlayed * 90", "rows": drows}
    png, dj = P("09", "barca-rotation-matrix")
    pc.matrix(rows, [c[0] for c in cols], vals, disp, png, "THE COPA CANDIDATES, PER 90",
              "Gabriel Jesus has five league goals in 340 minutes; Olmo leads the passing",
              "FC Barcelona · LaLiga 26/27 · per 90, minutes in brackets", data=data, data_path=dj,
              note="Shading is per column, brighter = higher. Gabriel Jesus (340') and Gavi (277') are small samples.", size=(13, 7.4))

# ── 10 who could start ───────────────────────────────────────────────────────
if run("10"):
    squad = TS[BAR_ID]["squad"]
    miss = {m["player"]["id"]: m for m in MATCH["lineups"]["away"]["missingPlayers"]}
    pulled = {IDS[k]: k for k in ("olmo", "jesus", "gordon", "rodri", "balde", "szczesny", "gavi", "gmartin", "cancelo", "ericg", "bernal")}
    POS = {"G": "GOALKEEPERS", "D": "DEFENDERS", "M": "MIDFIELDERS", "F": "FORWARDS"}
    SHORTN = {"Wojciech Szczęsny": "Szczęsny", "Dominik Livaković": "Livaković", "Andreas Christensen": "Christensen",
              "Frenkie de Jong": "De Jong", "Hamza Abdelkarim": "Abdelkarim", "Roony Bardghji": "Bardghji",
              "Alejandro Balde": "Balde", "Jules Koundé": "Koundé", "Pau Cubarsí": "Cubarsí", "João Cancelo": "Cancelo",
              "Anthony Gordon": "Gordon", "Karim Adeyemi": "Adeyemi", "Fermín López": "Fermín", "Dani Olmo": "Olmo",
              "Marc Bernal": "Bernal", "Gerard Martín": "Gerard Martín", "Eric García": "Eric García", "Jordi Pesquer": "Pesquer",
              "Jesse Bisiwu": "Bisiwu", "Brian Fariñas": "Fariñas", "Orian Goren": "Goren", "Òscar Gistau": "Gistau",
              "Àlex Campos": "Àlex Campos", "Guillem Víctor": "Guillem Víctor", "Xavi Espart": "Espart"}
    cols, drows = [], []
    for code in ("G", "D", "M", "F"):
        rows = []
        for sp in squad:
            p = sp["player"]
            if p.get("position") != code:
                continue
            pid, name = p["id"], p["name"]
            sn = SHORTN.get(name, name)
            if pid in miss:
                rows.append((sn, "out", miss[pid]["description"].lower(), 2))
                drows.append(dict(id=pid, name=name, position=code, status="out", reason=miss[pid]["description"],
                                  squad_injury=(p.get("injury") or {}).get("reason")))
            elif pid in pulled:
                mins = st(pid)["minutesPlayed"]
                rows.append((sn, "pulled", f"{mins:,} LaLiga min", 0, -mins))
                drows.append(dict(id=pid, name=name, position=code, status="no injury flag", laliga_minutes=mins, source=srcp(pid, "minutesPlayed")))
            else:
                rows.append((sn, "listed", "in squad list", 1))
                drows.append(dict(id=pid, name=name, position=code, status="no injury flag, no season figures pulled"))
        rows.sort(key=lambda r: (r[3], r[4] if len(r) > 4 else 0, r[0]))
        cols.append((POS[code], [r[:3] for r in rows]))
    out_n = sum(d["status"] == "out" for d in drows)
    assert out_n == len(miss) == 7
    # cross-check: squad injury flags name the same seven players
    flagged = {sp["player"]["id"] for sp in squad if sp["player"].get("injury")}
    assert flagged == set(miss), (flagged, set(miss))
    data = {"chart": "Barça squad availability for Zaragoza",
            "source": "raw/team-2817-seasonStatistics-squad.json:items[0].squad[] (position, injury); raw/match-h2h-pregameForm-managers-teamStreaks-lineups.json:items[0].lineups.away.missingPlayers[] (type=missing, description); minutes from players-profile files",
            "players": drows, "derived": {"out": out_n, "squad_size": len(drows)},
            "check": "squad injury flags and match missingPlayers name the same seven players",
            "not_shown": "expectedEndDate values (not used)"}
    png, dj = P("10", "who-could-start")
    l1, l2 = "WHO COULD START", f"{out_n} out, including Lamine Yamal, Pedri and De Jong; no injury flag for the rest of the {len(drows)}-man list"
    sub = "FC Barcelona squad list before the Copa del Rey 26/27 round of 32 at Real Zaragoza · 15 Dec 2026"
    note = "No line-ups published. Minutes shown only for the 11 rotation candidates pulled for this preview."
    zc.depth_chart(cols, png, l1, l2, sub, data=data, data_path=dj, note=note, size=(13, 10.2))

# ── 11 head to head ──────────────────────────────────────────────────────────
if run("11"):
    allm = [m for m in MATCH["headToHeadMatches"] if m["statusType"] == "finished" and m.get("homeScoreDetail")]
    def res(m):
        return "Draw" if m["winnerCode"] == 3 else ("Barça" if (m["homeTeamId"] == BAR_ID) == (m["winnerCode"] == 1) else "Zaragoza")
    fin = sorted(allm, key=lambda m: m["startTimestamp"])[-10:]
    games = []
    for m in fin:
        hs, as_ = m["homeScoreDetail"]["display"], m["awayScoreDetail"]["display"]
        games.append(dict(eventId=m["id"], date=dmy(m["startTime"], True), home=SHORT.get(m["homeTeam"], m["homeTeam"]),
                          away=SHORT.get(m["awayTeam"], m["awayTeam"]), score=f"{hs}-{as_}", res=res(m),
                          comp=COMP.get(m["uniqueTournament"], m["uniqueTournament"]),
                          barca_goals=hs if m["homeTeamId"] == BAR_ID else as_, zaragoza_goals=as_ if m["homeTeamId"] == BAR_ID else hs))
    bw = sum(g["res"] == "Barça" for g in games); zw = sum(g["res"] == "Zaragoza" for g in games); dr = sum(g["res"] == "Draw" for g in games)
    bg = sum(g["barca_goals"] for g in games); zg = sum(g["zaragoza_goals"] for g in games)
    allr = [res(m) for m in allm]
    tot = dict(n=len(allm), barca=allr.count("Barça"), draws=allr.count("Draw"), zaragoza=allr.count("Zaragoza"),
               first=min(m["startTime"] for m in allm)[:10])
    copa = [dict(eventId=m["id"], date=m["startTime"][:10], round=m.get("roundName"), home=m["homeTeam"], away=m["awayTeam"],
                 score=f"{m['homeScoreDetail']['display']}-{m['awayScoreDetail']['display']}")
            for m in sorted(allm, key=lambda m: m["startTimestamp"]) if m["uniqueTournament"] == "Copa del Rey"]
    td = MATCH["headToHead"]["teamDuel"]
    assert (bw, dr, zw) == (td["awayWins"], td["draws"], td["homeWins"])
    data = {"chart": "Last ten meetings", "source": "raw/match-h2h-pregameForm-managers-teamStreaks-lineups.json:items[0].headToHeadMatches[] (statusType=finished, sorted by startTimestamp); teamDuel from items[0].headToHead.teamDuel",
            "games": games, "teamDuel": td,
            "derived": dict(barca_wins=bw, draws=dr, zaragoza_wins=zw, barca_goals=bg, zaragoza_goals=zg, all_listed=tot, copa_legs=copa,
                            copa_ties=["2005/06 QF: Zaragoza 4-2 Barça, Barça 2-1 Zaragoza -> Zaragoza through 5-4 on aggregate",
                                       "2006/07 QF: Barça 0-1 Zaragoza, Zaragoza 1-2 Barça -> 2-2 on aggregate, Barça through on away goals (2 v 1)"]),
            "formula": "counts and goal sums over the listed games (display scores); aggregates = sums of the two legs"}
    png, dj = P("11", "head-to-head")
    zc.h2h_strip(games, [(f"Last ten meetings: Barça {bw} wins, Zaragoza {zw}, draws {dr} · goals {bg}-{zg}", TEXT),
                         (f"All {tot['n']} listed meetings since 1969: Barça {tot['barca']} wins, {tot['draws']} draws, Zaragoza {tot['zaragoza']}", DIM)],
                 png, "TEN STRAIGHT BARÇA WINS, THEN THIRTEEN YEARS APART",
                 "All ten in LaLiga, 2007 to 2013; the last Copa tie was the 2006/07 quarter-final",
                 "Every finished meeting listed before the Copa del Rey 26/27 round of 32, 15 Dec 2026 · last ten shown, oldest left", data=data, data_path=dj)

# ── 12 Pau Sans v Gerard Martín ──────────────────────────────────────────────
if run("12"):
    a_, b_ = IDS["sans"], IDS["gmartin"]
    sa, sb = st(a_), st(b_)
    def aer(s):
        return s["aerialDuelsWon"], s["aerialDuelsWon"] + s["aerialLost"], s["aerialDuelsWonPercentage"]
    aa, an, ap = aer(sa); ba, bn, bp = aer(sb)
    arows = [("Goals p90", p90(a_, "goals"), "{:.2f}"), ("Shots p90", p90(a_, "totalShots"), "{:.2f}"),
             ("Shots on target p90", p90(a_, "shotsOnTarget"), "{:.2f}"), ("Box touches p90", p90(a_, "touchesInOppBox"), "{:.2f}"),
             ("Fouls won p90", p90(a_, "wasFouled"), "{:.2f}")]
    brows = [("Clearances p90", p90(b_, "clearances"), "{:.2f}"), ("Recoveries p90", p90(b_, "ballRecovery"), "{:.2f}"),
             ("Tackles p90", p90(b_, "tackles"), "{:.2f}"), ("Interceptions p90", p90(b_, "interceptions"), "{:.2f}"),
             ("Aerials won p90", p90(b_, "aerialDuelsWon"), "{:.2f}")]
    apct = f"Aerial duels won: {aa} of {an} ({hu('{:.1f}', ap)}%)"
    bpct = f"Aerial duels won: {ba} of {bn} ({hu('{:.1f}', bp)}%)"
    data = {"chart": "Pau Sans (Primera Federación) and Gerard Martín (LaLiga), each in his own role",
            "minutes": {"sans": sa["minutesPlayed"], "gerard_martin": sb["minutesPlayed"]},
            "sans": [dict(label=a, value=b) for a, b, _ in arows] + [dict(label="aerial win %", value=ap, won=aa, contested=an)],
            "gerard_martin": [dict(label=a, value=b) for a, b, _ in brows] + [dict(label="aerial win %", value=bp, won=ba, contested=bn)],
            "raw": {"sans": {k: sa[k] for k in ("goals", "penaltyGoals", "totalShots", "shotsOnTarget", "touchesInOppBox", "wasFouled", "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "expectedGoals")},
                    "gerard_martin": {k: sb[k] for k in ("clearances", "ballRecovery", "tackles", "interceptions", "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "dribbledPast")}},
            "source": f"{srcp(a_)} and {srcp(b_)}",
            "formula": "per90 = total / minutesPlayed * 90; aerial contested = aerialDuelsWon + aerialLost; win % as given",
            "caution": "different leagues: Primera Federación per 90 is not LaLiga per 90"}
    png, dj = P("12", "sans-martin")
    l1, l2 = "PAU SANS v GERARD MARTÍN", "A third-tier finisher against a LaLiga defender, each in his own role"
    sub = f"Sans: {PFED}, {sa['minutesPlayed']} min · Gerard Martín: LaLiga 26/27, {sb['minutesPlayed']:,} min · per 90"
    note = "Different leagues and different jobs: read each panel on its own. Per-90 bars scaled within each panel."
    panels = [("PAU SANS · Zaragoza forward", pc.CITY_DK, arows, apct), ("GERARD MARTÍN · Barça defender", BARCA, brows, bpct)]
    pc.twin_profiles(panels, png, l1, l2, sub, data=data, data_path=dj, note=note)

# ── 13 Rubén Díez v Gavi ─────────────────────────────────────────────────────
if run("13"):
    r_, p_ = IDS["diez"], IDS["gavi"]
    spec = [("Key passes", "keyPasses", "{:.2f}"), ("xA", "expectedAssists", "{:.2f}"), ("Crosses completed", "accurateCrosses", "{:.2f}"),
            ("Final-third passes", "accurateFinalThirdPasses", "{:.1f}"), ("Passes completed", "accuratePasses", "{:.1f}"),
            ("Recoveries", "ballRecovery", "{:.2f}"), ("Tackles", "tackles", "{:.2f}"), ("Possession lost", "possessionLost", "{:.1f}")]
    rows, drows = [], []
    for lbl, k, fmt in spec:
        a, b = p90(r_, k), p90(p_, k)
        rows.append((lbl, a, b, fmt))
        drows.append(dict(label=lbl, key=k, diez_raw=st(r_)[k], gavi_raw=st(p_)[k], diez_p90=a, gavi_p90=b))
    mr, mp = st(r_)["minutesPlayed"], st(p_)["minutesPlayed"]
    data = {"chart": "Rubén Díez (Primera Federación) v Gavi (LaLiga) per 90", "minutes": {"diez": mr, "gavi": mp},
            "pass_accuracy_pct": {"diez": st(r_)["accuratePassesPercentage"], "gavi": st(p_)["accuratePassesPercentage"]},
            "crosses": {"diez_total": st(r_)["totalCross"], "diez_accurate": st(r_)["accurateCrosses"]},
            "source": f"{srcp(r_)} and {srcp(p_)}", "formula": "per90 = total / minutesPlayed * 90", "rows": drows,
            "caution": "different leagues; Gavi's 277 minutes are a small sample"}
    png, dj = P("13", "diez-gavi")
    pc.paired(rows, png, "RUBÉN DÍEZ v GAVI", "Zaragoza's chance-maker against a Barça midfielder with 277 league minutes",
              f"Díez: {PFED}, {mr} min · Gavi: LaLiga 26/27, {mp} min · per 90",
              (f"Rubén Díez · {mr} min", f"Gavi · {mp} min"), colors=(pc.CITY_DK, BARCA), vcols=(pc.CITY, BARCA_TXT),
              data=data, data_path=dj, note="Different leagues: third-tier per 90 is not LaLiga per 90. Gavi's 277 minutes are a small sample. Possession lost: lower is better.")

# ── 14 Jardí v Cancelo ───────────────────────────────────────────────────────
if run("14"):
    a_, b_ = IDS["jardi"], IDS["cancelo"]
    sa, sb = st(a_), st(b_)
    arows = [("Goals p90", p90(a_, "goals"), "{:.2f}"), ("Assists p90", p90(a_, "assists"), "{:.2f}"),
             ("Shots p90", p90(a_, "totalShots"), "{:.2f}"), ("Key passes p90", p90(a_, "keyPasses"), "{:.2f}"),
             ("Big chances created p90", p90(a_, "bigChancesCreated"), "{:.2f}")]
    brows = [("Recoveries p90", p90(b_, "ballRecovery"), "{:.2f}"), ("Tackles p90", p90(b_, "tackles"), "{:.2f}"),
             ("Interceptions p90", p90(b_, "interceptions"), "{:.2f}"), ("Clearances p90", p90(b_, "clearances"), "{:.2f}"),
             ("Dribbled past p90 (lower = better)", p90(b_, "dribbledPast"), "{:.2f}")]
    apct = f"{sa['goals']} goals ({sa['penaltyGoals']} penalties) · {sa['assists']} assists"
    bpct = f"Dribbled past {sb['dribbledPast']} times in {sb['minutesPlayed']} min"
    data = {"chart": "Jaume Jardí (Primera Federación) and João Cancelo (LaLiga), each in his own role",
            "minutes": {"jardi": sa["minutesPlayed"], "cancelo": sb["minutesPlayed"], "balde": st(IDS["balde"])["minutesPlayed"]},
            "jardi": [dict(label=a, value=b) for a, b, _ in arows], "cancelo": [dict(label=a, value=b) for a, b, _ in brows],
            "raw": {"jardi": {k: sa.get(k) for k in ("goals", "penaltyGoals", "assists", "totalShots", "keyPasses", "bigChancesCreated", "expectedGoals", "expectedAssists")},
                    "cancelo": {k: sb[k] for k in ("ballRecovery", "tackles", "interceptions", "clearances", "dribbledPast")}},
            "source": f"{srcp(a_)} and {srcp(b_)}", "formula": "per90 = total / minutesPlayed * 90",
            "caution": "different leagues and jobs; Jardí's file is a field subset (no defensive or dribble data); Balde (132 LaLiga min) too few minutes to chart",
            "side": "Jardí's average position is wide right in both league games (chart 06), so he meets Barça's left-back"}
    png, dj = P("14", "jardi-cancelo")
    l1, l2 = "JARDÍ v A BARÇA FULL-BACK", "6 goals (2 penalties) and 5 assists; wide right in his last two league games"
    sub = f"Jardí: {PFED}, {sa['minutesPlayed']:,} min · Cancelo: LaLiga 26/27, {sb['minutesPlayed']} min · per 90"
    note = "Different leagues and different jobs: read each panel on its own. Balde (132 LaLiga min) has too few minutes to chart."
    panels = [("JAUME JARDÍ · Zaragoza winger", pc.CITY_DK, arows, apct), ("JOÃO CANCELO · Barça full-back", BARCA, brows, bpct)]
    pc.twin_profiles(panels, png, l1, l2, sub, data=data, data_path=dj, note=note)
    pc.twin_profiles(panels, os.path.join(OUTX, "x-14-jardi-cancelo.png"), l1, l2, sub, note=note, size=X169)

print("done")
