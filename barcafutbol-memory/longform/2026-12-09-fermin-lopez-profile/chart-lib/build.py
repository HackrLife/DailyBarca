"""Fermín López profile: derived figures + charts.

Every number is read from raw/ (Sofascore pulls via Apify, saved as returned).
Formulas:
  per90(x)      = x / minutesPlayed * 90
  share         = sum(count of heatmap points in zone) / sum(count of all points) * 100
  percentile    = (others below + 0.5 * others tied) / (n - 1) * 100, within the named set
  over/under    = goals - expectedGoals ; assists - expectedAssists
Writes ../derived.json and one JSON per chart in ../chart-data/.
"""
import json, os, sys
from datetime import datetime, timezone
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "raw")
sys.path.insert(0, HERE)
import fl_charts as fc  # noqa: E402
import matplotlib  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

def j(name):
    with open(os.path.join(RAW, name), encoding="utf-8") as fh:
        return json.load(fh)

scr = j("season-career-ratings.json")["items"][0]
ihr = j("identity-heatmap-rest.json")["items"][0]
prof = j("profile.json")["items"][0]
squad = j("barca-squad-season-stats.json")["items"]
alv = j("match-16421091-incidents.json")["items"][0]

S = scr["seasonStatistics"]["statistics"]
HOME = scr["seasonStatistics"]["splits"]["home"]
AWAY = scr["seasonStatistics"]["splits"]["away"]

def p90(v, m):
    return v / m * 90

def r(v, n=2):
    return round(v, n)

D = {}
# ── LaLiga 26/27 season ──────────────────────────────────────────────────────
m = S["minutesPlayed"]
D["laliga2627"] = {k: S[k] for k in ["appearances", "matchesStarted", "minutesPlayed", "goals", "assists",
                                      "expectedGoals", "expectedAssists", "goalsAssistsSum", "keyPasses",
                                      "bigChancesCreated", "totalShots", "shotsOnTarget", "touchesInOppBox",
                                      "successfulDribbles", "possessionLost", "accuratePassesPercentage",
                                      "rating", "totwAppearances", "yellowCards", "directRedCards",
                                      "totalDuelsWonPercentage", "groundDuelsWonPercentage", "fouls",
                                      "dispossessed", "goalConversionPercentage", "scoringFrequency",
                                      "tackles", "ballRecovery", "possessionWonAttThird", "bigChancesMissed",
                                      "goalsFromInsideTheBox", "leftFootGoals", "rightFootGoals",
                                      "accurateFinalThirdPasses", "interceptions", "dribbledPast", "errorLeadToGoal"]}
D["laliga2627_per90"] = {k: r(p90(S[k], m), 3) for k in ["goals", "assists", "goalsAssistsSum", "expectedGoals",
                                                          "expectedAssists", "keyPasses", "bigChancesCreated",
                                                          "totalShots", "touchesInOppBox", "possessionLost", "fouls",
                                                          "successfulDribbles", "tackles", "ballRecovery"]}
D["laliga2627_per90"]["xg_plus_xa"] = r(p90(S["expectedGoals"] + S["expectedAssists"], m), 3)
D["laliga2627_minutes_per_app"] = r(m / S["appearances"], 1)
D["goals_minus_xg"] = r(S["goals"] - S["expectedGoals"], 2)
D["assists_minus_xa"] = r(S["assists"] - S["expectedAssists"], 2)
D["shots_on_target_share"] = r(S["shotsOnTarget"] / S["totalShots"] * 100, 1)

# ── career by competition (Barcelona) ────────────────────────────────────────
career = {}
for c in scr["careerStatistics"]:
    key = f'{c["year"]}|{c["uniqueTournament"]["name"]}|{c["team"]["name"]}'
    st = c["statistics"]
    career[key] = {k: st.get(k) for k in ["appearances", "matchesStarted", "minutesPlayed", "goals", "assists",
                                          "expectedGoals", "expectedAssists", "rating", "totalShots",
                                          "goalConversionPercentage", "keyPasses", "bigChancesCreated"]}
D["career"] = career
seasons = ["23/24", "24/25", "25/26", "26/27"]
four = []
for s in seasons:
    c = career[f"{s}|LaLiga|FC Barcelona"]
    mm = c["minutesPlayed"]
    four.append({"season": s, "minutes": mm, "goals": c["goals"], "assists": c["assists"],
                 "xG": c["expectedGoals"], "xA": c["expectedAssists"],
                 "ga_per90": r(p90(c["goals"] + c["assists"], mm), 3),
                 "xgxa_per90": r(p90(c["expectedGoals"] + c["expectedAssists"], mm), 3),
                 "g_minus_xg": r(c["goals"] - c["expectedGoals"], 2),
                 "a_minus_xa": r(c["assists"] - c["expectedAssists"], 2),
                 "conversion": r(c["goalConversionPercentage"], 1), "shots": c["totalShots"],
                 "rating": c["rating"]})
D["laliga_four_seasons"] = four
comps = [("LaLiga", "FC Barcelona"), ("UEFA Champions League", "FC Barcelona"), ("UEFA Nations League", "Spain")]
D["comps2627"] = []
for t, team in comps:
    c = career[f"26/27|{t}|{team}"]
    D["comps2627"].append({"competition": t, "team": team, **c})
tot_club = [career[f"26/27|{t}|FC Barcelona"] for t in ("LaLiga", "UEFA Champions League")]
D["club2627_totals"] = {k: sum(x[k] for x in tot_club) for k in ["appearances", "minutesPlayed", "goals", "assists"]}

# ── home / away ──────────────────────────────────────────────────────────────
D["splits"] = {}
for nm, sp in (("home", HOME), ("away", AWAY)):
    mm = sp["minutesPlayed"]
    D["splits"][nm] = {"appearances": sp["appearances"], "minutes": mm, "goals": sp["goals"], "assists": sp["assists"],
                       "rating": r(sp["rating"], 2), "keyPasses": sp["keyPasses"],
                       "ga_per90": r(p90(sp["goals"] + sp["assists"], mm), 3),
                       "keyPasses_per90": r(p90(sp["keyPasses"], mm), 3),
                       "shots_per90": r(p90(sp["totalShots"], mm), 3),
                       "accuratePassesPercentage": r(sp["accuratePassesPercentage"], 1),
                       "accurateLongBallsPercentage": r(sp["accurateLongBallsPercentage"], 1)}

# ── ratings form line ────────────────────────────────────────────────────────
rat = []
for x in sorted(scr["seasonRatings"], key=lambda q: q["startTimestamp"]):
    e = x["event"]
    rat.append({"eventId": e["id"], "date": datetime.fromtimestamp(x["startTimestamp"], timezone.utc).strftime("%Y-%m-%d"),
                "round": e["roundInfo"]["round"], "opponent": x["opponent"]["name"], "home": x["isHome"],
                "score": f'{e["homeTeam"]["name"]} {e["homeScore"]["current"]}-{e["awayScore"]["current"]} {e["awayTeam"]["name"]}',
                "rating": x["rating"]})
D["ratings"] = rat
D["ratings_mean"] = r(sum(x["rating"] for x in rat) / len(rat), 3)
D["ratings_ge8"] = [x for x in rat if x["rating"] >= 8]
D["ratings_lt7"] = [x for x in rat if x["rating"] < 7]

# ── heatmap ──────────────────────────────────────────────────────────────────
hm = ihr["seasonHeatmap"]
pts = hm["points"]
tot = sum(p["count"] for p in pts)
def share(f):
    return r(sum(p["count"] for p in pts if f(p)) / tot * 100, 1)
D["heatmap"] = {"matches": hm["matches"], "points": len(pts), "weight": tot,
                "own_half_x_lt_50": share(lambda p: p["x"] < 50),
                "middle_third": share(lambda p: 100 / 3 <= p["x"] < 200 / 3),
                "final_third_x_ge_66.7": share(lambda p: p["x"] >= 200 / 3),
                "defensive_third": share(lambda p: p["x"] < 100 / 3),
                "right_lane_y_lt_33.3": share(lambda p: p["y"] < 100 / 3),
                "central_lane": share(lambda p: 100 / 3 <= p["y"] < 200 / 3),
                "left_lane_y_ge_66.7": share(lambda p: p["y"] >= 200 / 3),
                "right_half_space_final_third": share(lambda p: p["x"] >= 200 / 3 and p["y"] < 100 / 3),
                "convention": "x 0-100 own goal to opponent goal; low y = Barcelona's right (checked against a right winger's season heatmap, run FfkgLV2tizWsb5tbY)"}

# ── comparison set (Barça squad, LaLiga 26/27, >=450 min) ────────────────────
def sv(it, k):
    return it[f"seasonStatistics.statistics.{k}"]
METRICS = [("Goals", "goals", True), ("xG", "expectedGoals", True), ("Assists", "assists", True),
           ("xA", "expectedAssists", True), ("Key passes", "keyPasses", True),
           ("Big chances\ncreated", "bigChancesCreated", True), ("Shots", "totalShots", True),
           ("Touches in\nopp. box", "touchesInOppBox", True), ("Dribbles\ncompleted", "successfulDribbles", True),
           ("Final-third\npasses", "accurateFinalThirdPasses", True), ("Ball\nrecoveries", "ballRecovery", True),
           ("Tackles", "tackles", True), ("Possession won\nin att. third", "possessionWonAttThird", True)]
pool = [it for it in squad if sv(it, "minutesPlayed") >= 450]
excluded = [(it["name"], sv(it, "minutesPlayed")) for it in squad if sv(it, "minutesPlayed") < 450]
P90 = {}
for it in pool:
    mm = sv(it, "minutesPlayed")
    P90[it["name"]] = {k: p90(sv(it, k), mm) for _, k, _ in METRICS}
    P90[it["name"]]["possessionLost"] = p90(sv(it, "possessionLost"), mm)
    P90[it["name"]]["passPct"] = sv(it, "accuratePassesPercentage")
    P90[it["name"]]["minutes"] = mm
    P90[it["name"]]["rating"] = sv(it, "rating")
def pct(name, key, higher=True):
    me = P90[name][key]
    others = [P90[n][key] for n in P90 if n != name]
    below = sum(1 for o in others if (o < me if higher else o > me))
    tied = sum(1 for o in others if o == me)
    return r((below + 0.5 * tied) / len(others) * 100, 1)
def rank(name, key, higher=True):
    vals = sorted(P90, key=lambda n: P90[n][key], reverse=higher)
    return vals.index(name) + 1
FL = "Fermín López"
D["set"] = {"members": [(it["name"], sv(it, "minutesPlayed")) for it in pool], "excluded_under_450": excluded,
            "n": len(pool)}
D["pizza"] = [{"metric": lbl.replace("\n", " "), "key": k, "per90": r(P90[FL][k], 2), "percentile": pct(FL, k),
               "rank": rank(FL, k)} for lbl, k, _ in METRICS]
D["set_per90"] = {n: {k: r(v, 3) for k, v in P90[n].items()} for n in P90}
D["fermin_rank_possessionLost_most"] = rank(FL, "possessionLost", True)
D["fermin_rank_passPct_highest"] = rank(FL, "passPct", True)
D["fermin_rank_rating_highest"] = rank(FL, "rating", True)

# ── Alavés 31 Oct 2026, event 16421091 ───────────────────────────────────────
ev = []
for inc in alv["incidents"]:
    if inc["incidentType"] != "goal":
        continue
    acts = inc.get("footballPassingNetworkAction", [])
    fl_acts = [a for a in acts if a["player"]["id"] == 1153270]
    ev.append({"minute": inc["time"], "addedTime": inc.get("addedTime"), "scorer": inc["player"]["name"],
               "assist": inc.get("assist1", {}).get("name"), "score": f'{inc["homeScore"]}-{inc["awayScore"]}',
               "fermin_actions": [{"type": a["eventType"], "isAssist": a.get("isAssist", False),
                                   "from": a["playerCoordinates"], "to": a.get("passEndCoordinates")} for a in fl_acts],
               "shot_xg": [a.get("xg") for a in acts if a["eventType"] == "goal"][0]})
D["alaves"] = {"eventId": alv["id"], "date": alv["date"], "score": f'{alv["homeTeam"]} {alv["homeScore"]}-{alv["awayScore"]} {alv["awayTeam"]}',
               "rating": [x["rating"] for x in rat if x["eventId"] == 16421091][0], "goals": sorted(ev, key=lambda g: g["minute"])}

# ── attributes ───────────────────────────────────────────────────────────────
D["attributes"] = {"player": prof["attributes"]["playerAttributeOverviews"],
                   "average_midfielder": prof["attributes"]["averageAttributeOverviews"]}
D["identity"] = {k: prof[k] for k in ["name", "positions", "dateOfBirth", "age", "height", "preferredFoot",
                                       "contractUntil", "marketValue", "shirtNumber", "strengths"]}

# ── matches list (his last 30) ───────────────────────────────────────────────
D["lastMatches_after_villarreal"] = [(x["id"], x["startTime"][:10], x["uniqueTournament"], x["homeTeam"], x["homeScore"], x["awayScore"], x["awayTeam"])
                                     for x in sorted(ihr["lastMatches"], key=lambda q: q["startTimestamp"]) if x["startTimestamp"] > 1795352400]

with open(os.path.join(ROOT, "derived.json"), "w", encoding="utf-8") as fh:
    json.dump(D, fh, indent=1, ensure_ascii=False)

if "--no-charts" in sys.argv:
    sys.exit(0)

# ═════════════════════════════════════════════════════════════════════════════
CH = os.path.join(ROOT, "charts")
CD = os.path.join(ROOT, "chart-data")
def out(n, name):
    return os.path.join(CH, f"{n:02d}-{name}.png"), os.path.join(CD, f"{n:02d}-{name}.json")

GREEN = "#00B04A"   # Fermín's fixed player colour
SUBL = "LaLiga 26/27 · 13 appearances, 934 minutes · data to 5 Dec 2026"

# 01 season form line ─────────────────────────────────────────────────────────
def chart01():
    p, dp = out(1, "season-form")
    fig = fc.new_fig(12, 6.8)
    top = fc.header(fig, "FERMÍN LÓPEZ — MATCH RATINGS, MATCH BY MATCH", "Every LaLiga appearance this season, in date order", sub=SUBL)
    ax = fig.add_axes([0.07, 0.2, 0.9, top - 0.26])
    fc.style_ax(ax, grid_axis="y")
    xs = np.arange(len(rat)); ys = [x["rating"] for x in rat]
    mean = D["ratings_mean"]
    ax.axhline(mean, color=fc.DIM, lw=1, ls="--")
    ax.text(len(rat) - 0.5, 5.75, f"dashed line: season average {fc.hu('{:.2f}', mean)}", ha="right", va="bottom", fontsize=9, color=fc.DIM)
    ax.plot(xs, ys, color=GREEN, lw=2.2, zorder=3)
    ax.scatter(xs, ys, s=[110 if y >= 8 else 55 for y in ys], color=[GREEN if y >= 8 else "#7fd6a3" for y in ys], edgecolor="white", lw=0.8, zorder=4)
    for x, y in zip(xs, ys):
        ax.text(x, y + 0.14, f"{y:.1f}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=fc.TEXT)
    ax.set_xticks(xs)
    ax.set_xticklabels([f'{x["opponent"].replace("Deportivo ", "").replace("Atlético Madrid", "Atlético").replace("Rayo Vallecano", "Rayo").replace("Athletic Club", "Athletic").replace("Real Betis", "Betis").replace("Real Madrid", "R. Madrid").replace("Levante UD", "Levante").replace("Celta Vigo", "Celta")}\n{"H" if x["home"] else "A"} · {datetime.strptime(x["date"], "%Y-%m-%d").strftime("%d %b")}' for x in rat], fontsize=8.2, color=fc.DIM)
    ax.set_ylim(5.6, 10.2); ax.set_xlim(-0.6, len(rat) - 0.4)
    ax.set_ylabel("Match rating", fontsize=10, color=fc.DIM)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "season form", "source": "raw/season-career-ratings.json:items[0].seasonRatings", "season_average": mean, "matches": rat}, dp)

# 02 heatmap ──────────────────────────────────────────────────────────────────
def chart02():
    p, dp = out(2, "heatmap")
    from matplotlib.colors import LinearSegmentedColormap
    fig = fc.new_fig(10, 11.6)
    top = fc.header(fig, "WHERE FERMÍN LIVES", "Season heatmap, every LaLiga minute · Barcelona attack upward", sub=SUBL)
    ax = fig.add_axes([0.08, 0.09, 0.62, top - 0.14])
    ax.set_facecolor(fc.BG_A)
    W, L = fc.W, fc.L
    X = np.array([(100 - q["y"]) * W / 100 for q in pts]); Y = np.array([q["x"] * L / 100 for q in pts])
    wts = np.array([q["count"] for q in pts], dtype=float)
    gx, gy = np.mgrid[0:W:136j, 0:L:210j]
    bw = 5.0
    z = np.zeros_like(gx)
    for xx, yy, ww in zip(X, Y, wts):
        z += ww * np.exp(-((gx - xx) ** 2 + (gy - yy) ** 2) / (2 * bw ** 2))
    cmap = LinearSegmentedColormap.from_list("t", [fc.BG_A, "#0b5e33", GREEN, "#e9fff1"])
    ax.contourf(gx, gy, z, levels=14, cmap=cmap, alpha=.95, zorder=1)
    fc.pitch_v(ax, lc="#4a5870", pad=3)
    ax.text(W + 1.5, L / 2, "attack ↑", rotation=90, ha="left", va="center", fontsize=8.5, color=fc.DIM)
    ax.set_xlim(-3, W + 5)
    H = D["heatmap"]
    side = fig.add_axes([0.73, 0.18, 0.25, top - 0.3]); side.axis("off")
    rows = [("By depth", None), ("Final third", H["final_third_x_ge_66.7"]), ("Middle third", H["middle_third"]),
            ("Defensive third", H["defensive_third"]), ("", None), ("By lane", None),
            ("Right lane", H["right_lane_y_lt_33.3"]), ("Centre lane", H["central_lane"]), ("Left lane", H["left_lane_y_ge_66.7"]),
            ("", None), ("Right lane,\nfinal third", H["right_half_space_final_third"])]
    y = 0.98
    for lbl, v in rows:
        if v is None:
            side.text(0, y, lbl, fontsize=11, fontweight="bold", color=fc.TEXT, va="top", transform=side.transAxes)
            y -= 0.07 if lbl else 0.03
            continue
        side.text(0, y, lbl, fontsize=10, color=fc.DIM, va="top", transform=side.transAxes)
        side.text(1, y, f"{v:.1f}%", fontsize=12, fontweight="bold", color=GREEN, va="top", ha="right", transform=side.transAxes)
        y -= 0.1 if "\n" in lbl else 0.075
    fig.text(0.5, 0.05, f"{H['points']} touch locations, weight {H['weight']}, across {H['matches']} LaLiga matches · shares by weight · lanes split the pitch width in thirds",
             ha="center", fontsize=8.6, color=fc.DIM)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "season heatmap", "source": "raw/identity-heatmap-rest.json:items[0].seasonHeatmap.points", "summary": H,
                     "transform": "X=(100-y)*68/100, Y=x*105/100; gaussian smoothing bw 5 m"}, dp)

# 03 competitions ─────────────────────────────────────────────────────────────
def chart03():
    p, dp = out(3, "competitions")
    cs = D["comps2627"]
    names = ["LaLiga", "Champions League", "Nations League (Spain)"]
    groups = [("Minutes", {n: c["minutesPlayed"] for n, c in zip(names, cs)}, "{:g}"),
              ("Appearances (starts)", {n: c["appearances"] for n, c in zip(names, cs)}, "{:g}"),
              ("Goals", {n: c["goals"] for n, c in zip(names, cs)}, "{:g}"),
              ("Assists", {n: c["assists"] for n, c in zip(names, cs)}, "{:g}"),
              ("Average rating", {n: c["rating"] for n, c in zip(names, cs)}, "{:.2f}")]
    fig = fc.new_fig(13, 5.6)
    top = fc.header(fig, "THE SEASON SO FAR, BY COMPETITION", "2026/27 to 5 December · club and country", sub="LaLiga 26/27 · Champions League 26/27 · Nations League 26/27")
    k = len(groups); left0, gap = 0.2, 0.03
    wpan = (0.97 - left0 - gap * (k - 1)) / k
    for gi, (ttl, vals, fmt) in enumerate(groups):
        ax = fig.add_axes([left0 + gi * (wpan + gap), 0.12, wpan, top - 0.22])
        fc.style_ax(ax, grid_axis=None)
        ysx = np.arange(len(names))[::-1]
        v = [vals[n] for n in names]
        mx = max(v) or 1
        ax.barh(ysx, v, color=[GREEN, "#2f7d55", "#3c4a5c"], height=0.6)
        for yy, x, n in zip(ysx, v, names):
            lab = fc.hu(fmt, x)
            if ttl.startswith("Appearances"):
                c = cs[names.index(n)]; lab = f'{c["appearances"]} ({c["matchesStarted"]})'
            ax.text(x + mx * 0.04, yy, lab, va="center", fontsize=10.5, fontweight="bold", color=fc.TEXT)
        ax.set_xlim(0, mx * 1.6 if mx else 1); ax.set_ylim(-0.6, len(names) - 0.4)
        ax.set_yticks(ysx if gi == 0 else []);
        if gi == 0:
            ax.set_yticklabels(names, fontsize=10.5, color=fc.TEXT)
        ax.tick_params(axis="y", length=0); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
        ax.set_title(ttl, fontsize=10.5, fontweight="bold", color=fc.TEXT, pad=6)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "by competition", "source": "raw/season-career-ratings.json:items[0].careerStatistics (26/27 rows)", "rows": cs}, dp)

# 04 four seasons per 90 ──────────────────────────────────────────────────────
def chart04():
    p, dp = out(4, "four-seasons")
    fig = fc.new_fig(12, 7)
    top = fc.header(fig, "OUTPUT HAS JUMPED. THE CHANCES, LESS SO", "Goals + assists per 90 against expected goals + expected assists per 90",
                    sub="LaLiga only · 23/24 to 26/27 (26/27 to 5 Dec 2026)")
    ax = fig.add_axes([0.08, 0.14, 0.88, top - 0.22])
    fc.style_ax(ax, grid_axis="y")
    x = np.arange(len(four))
    a = [s["ga_per90"] for s in four]; b = [s["xgxa_per90"] for s in four]
    ax.bar(x - 0.19, a, 0.36, color=GREEN, label="Goals + assists per 90")
    ax.bar(x + 0.19, b, 0.36, color="#3c4a5c", label="xG + xA per 90")
    for xx, v in zip(x, a):
        ax.text(xx - 0.19, v + 0.02, fc.hu("{:.2f}", v), ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=fc.TEXT)
    for xx, v in zip(x, b):
        ax.text(xx + 0.19, v + 0.02, fc.hu("{:.2f}", v), ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=fc.DIM)
    ax.set_xticks(x); ax.set_xticklabels([f'{s["season"]}\n{s["minutes"]} min' for s in four], fontsize=10, color=fc.DIM)
    ax.set_ylim(0, 1.65); ax.set_yticks([0, 0.5, 1.0, 1.5])
    fc.legend(ax, [("Goals + assists per 90", GREEN), ("xG + xA per 90", "#3c4a5c")], loc="upper left")
    fc.footer(fig)
    fc.save(fig, p, {"chart": "four LaLiga seasons per 90", "source": "raw/season-career-ratings.json:careerStatistics (LaLiga, FC Barcelona)",
                     "formula": "per90 = value / minutesPlayed * 90", "rows": four}, dp)

# 05 finishing audit ──────────────────────────────────────────────────────────
def chart05():
    p, dp = out(5, "finishing-audit")
    fig = fc.new_fig(12, 6.8)
    top = fc.header(fig, "HOW FAR AHEAD OF THE MODEL?", "Actual minus expected, goals and assists, per LaLiga season",
                    sub="LaLiga only · 23/24 to 26/27 (26/27 to 5 Dec 2026) · bars above zero = beating the expected figure")
    ax = fig.add_axes([0.08, 0.14, 0.88, top - 0.22])
    fc.style_ax(ax, grid_axis="y")
    x = np.arange(len(four))
    a = [s["g_minus_xg"] for s in four]; b = [s["a_minus_xa"] for s in four]
    ax.axhline(0, color=fc.DIM, lw=1)
    ax.bar(x - 0.19, a, 0.36, color=GREEN)
    ax.bar(x + 0.19, b, 0.36, color="#5aa0e0")
    for xx, v in zip(x, a):
        ax.text(xx - 0.19, v + (0.08 if v >= 0 else -0.08), fc.hu("{:+.2f}", v), ha="center", va="bottom" if v >= 0 else "top", fontsize=10.5, fontweight="bold", color=fc.TEXT)
    for xx, v in zip(x, b):
        ax.text(xx + 0.19, v + (0.08 if v >= 0 else -0.08), fc.hu("{:+.2f}", v), ha="center", va="bottom" if v >= 0 else "top", fontsize=10.5, fontweight="bold", color=fc.TEXT)
    ax.set_xticks(x); ax.set_xticklabels([f'{s["season"]}\n{s["goals"]} G / {s["assists"]} A' for s in four], fontsize=10, color=fc.DIM)
    ax.set_ylim(-1.9, 5.3)
    fc.legend(ax, [("Goals minus xG", GREEN), ("Assists minus xA", "#5aa0e0")], loc="upper left")
    fc.footer(fig)
    fc.save(fig, p, {"chart": "finishing audit", "source": "raw/season-career-ratings.json:careerStatistics (LaLiga, FC Barcelona)",
                     "formula": "goals - expectedGoals ; assists - expectedAssists", "rows": four}, dp)

# 06 pizza ────────────────────────────────────────────────────────────────────
def chart06():
    p, dp = out(6, "pizza")
    met = [(lbl, fc.hu("{:.2f}", P90[FL][k]), pct(FL, k)) for lbl, k, _ in METRICS]
    note = "Set: Lamine, Raphinha, Pedri, Gordon, Rodri, Adeyemi, Olmo, Bernal · percentile = share of the other eight he beats"
    fc.pizza(met, p, "FERMÍN LÓPEZ — PER 90, AGAINST HIS OWN DRESSING ROOM",
             "Percentile among nine Barça attacking and central players, 450+ LaLiga min", data={
                 "chart": "pizza", "source": "raw/barca-squad-season-stats.json", "set": D["set"],
                 "formula": "per90 = stat/minutes*90; percentile = (others below + 0.5*ties)/(n-1)*100",
                 "metrics": D["pizza"]}, data_path=dp, centre="", note=note)

# 07 Fermín vs Olmo ───────────────────────────────────────────────────────────
def chart07():
    p, dp = out(7, "fermin-vs-olmo")
    keys = [("Goals", "goals", "{:.2f}"), ("Assists", "assists", "{:.2f}"), ("xG", "expectedGoals", "{:.2f}"),
            ("xA", "expectedAssists", "{:.2f}"), ("Shots", "totalShots", "{:.2f}"), ("Key passes", "keyPasses", "{:.2f}"),
            ("Big chances created", "bigChancesCreated", "{:.2f}"), ("Touches in opp. box", "touchesInOppBox", "{:.2f}"),
            ("Final-third passes", "accurateFinalThirdPasses", "{:.2f}"), ("Tackles", "tackles", "{:.2f}")]
    rows = [(lbl, P90[FL][k], P90["Dani Olmo"][k], "Olmo", fmt) for lbl, k, fmt in keys]
    fig = fc.new_fig(12, 8.6)
    top = fc.header(fig, "THE No. 10 QUESTION: FERMÍN v OLMO", "Per 90 minutes, LaLiga 26/27",
                    sub=f"Fermín {P90[FL]['minutes']} min · Olmo {P90['Dani Olmo']['minutes']} min · data to 5 Dec 2026")
    ax = fig.add_axes([0.24, 0.1, 0.72, top - 0.16])
    fc.style_ax(ax, grid_axis=None)
    n = len(rows)
    for i, (lbl, a, b, bn, fmt) in enumerate(rows):
        y = n - i; mm = max(a, b) or 1
        ax.barh(y + .18, a / mm * 100, height=.32, color=GREEN)
        ax.barh(y - .18, b / mm * 100, height=.32, color="#55606e")
        ax.text(a / mm * 100 + 1.2, y + .18, fc.hu(fmt, a), va="center", fontsize=10.5, fontweight="bold", color=GREEN)
        ax.text(b / mm * 100 + 1.2, y - .18, fc.hu(fmt, b), va="center", fontsize=10, color=fc.DIM)
        ax.text(-2, y, lbl, ha="right", va="center", fontsize=10.5, color=fc.TEXT)
    ax.set_xlim(0, 120); ax.set_ylim(0.35, n + 1.5); ax.set_yticks([]); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    fc.legend(ax, [("Fermín López", GREEN), ("Dani Olmo", "#55606e")], loc="upper right", fontsize=9.5)
    fig.text(0.5, 0.055, "Bar length normalised to the higher value in each row", ha="center", fontsize=9.5, color=fc.DIM)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "Fermín v Olmo per 90", "source": "raw/barca-squad-season-stats.json", "formula": "stat/minutes*90",
                     "rows": [{"metric": a, "fermin": r(b, 3), "olmo": r(c, 3)} for a, b, c, _, _ in rows]}, dp)

# 08 Alavés actions ───────────────────────────────────────────────────────────
def chart08():
    p, dp = out(8, "alaves-actions")
    fig = fc.new_fig(12, 8.4)
    top = fc.header(fig, "ONE GOAL, TWO ASSISTS, ONE STEAL", "Fermín's hand in Barcelona's first three goals, and the pass before the fourth",
                    sub="Barcelona 6-1 Alavés · LaLiga 26/27, round 11 · 31 Oct 2026 · match rating 9.6")
    ax = fig.add_axes([0.04, 0.1, 0.92, top - 0.15])
    ax.set_facecolor(fc.BG_A)
    L, W = fc.L, fc.W
    fc.pitch_h(ax)
    def P(c):
        return c["x"] * L / 100, c["y"] * W / 100   # attack right: low y = right flank = bottom edge
    rows = []
    cols = {8: "#5aa0e0", 23: GREEN, 41: fc.GOLD, 45: "#c9a0ff"}
    for g in D["alaves"]["goals"]:
        if not g["fermin_actions"] and g["scorer"] != FL:
            continue
        minute = g["minute"]; col = cols.get(minute, fc.DIM)
        lab = f"{minute}'" + (f"+{g['addedTime']}" if g["addedTime"] else "")
        for a in g["fermin_actions"]:
            x0, y0 = P(a["from"])
            if a["type"] == "pass" and a["to"]:
                x1, y1 = P(a["to"])
                ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2.4, mutation_scale=16), zorder=5)
                ax.scatter([x0], [y0], s=70, color=col, edgecolor="white", zorder=6)
            elif a["type"] == "interception":
                ax.scatter([x0], [y0], s=150, marker="X", color=col, edgecolor="white", zorder=6)
            elif a["type"] == "goal":
                ax.scatter([x0], [y0], s=260, marker="*", color=col, edgecolor="white", zorder=7)
                ax.annotate("", xy=(L, W / 2), xytext=(x0, y0), arrowprops=dict(arrowstyle="-", color=col, lw=1.6, ls="--"), zorder=4)
            rows.append({"minute": lab, "action": a["type"] + (" (assist)" if a["isAssist"] else ""), "from": a["from"], "to": a["to"]})
    leg = [(f"8' pass, Raphinha scores 1-0", "#5aa0e0"), ("23' Fermín scores 2-0 (from Lamine)", GREEN),
           ("41' interception, then pass, Raphinha 3-0", fc.GOLD), ("45+1' pass to Cancelo, Lamine 4-0", "#c9a0ff")]
    fc.legend(ax, leg, loc="lower left", fontsize=9, ncol=2, bbox_to_anchor=(0.0, -0.07))
    ax.text(L - 1, W + 1.4, "Barcelona attack →", ha="right", va="bottom", fontsize=9, color=fc.DIM)
    ax.set_ylim(-11, W + 4)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "Alavés actions", "eventId": 16421091, "source": "raw/match-16421091-incidents.json:incidents[].footballPassingNetworkAction (player id 1153270)",
                     "transform": "X=x*105/100, Y=y*68/100 (attack right; low y = right flank = bottom of the drawing)", "actions": rows,
                     "goals": D["alaves"]["goals"], "rating": D["alaves"]["rating"]}, dp)

# 09 home / away ──────────────────────────────────────────────────────────────
def chart09():
    p, dp = out(9, "home-away")
    h, a = D["splits"]["home"], D["splits"]["away"]
    rows = [("Goals + assists per 90", h["ga_per90"], a["ga_per90"], "{:.2f}"),
            ("Key passes per 90", h["keyPasses_per90"], a["keyPasses_per90"], "{:.2f}"),
            ("Shots per 90", h["shots_per90"], a["shots_per90"], "{:.2f}"),
            ("Average rating", h["rating"], a["rating"], "{:.2f}"),
            ("Pass accuracy %", h["accuratePassesPercentage"], a["accuratePassesPercentage"], "{:.1f}"),
            ("Long-ball accuracy %", h["accurateLongBallsPercentage"], a["accurateLongBallsPercentage"], "{:.1f}")]
    fc.paired_bars(rows, p, "HOME AND AWAY: THE SAME PLAYER, MOSTLY",
                   f"Home {h['appearances']} games, {h['minutes']} min · away {a['appearances']} games, {a['minutes']} min",
                   labels=("Home", "Away"), colors=(GREEN, "#5aa0e0"), size=(11, 8.2),
                   caption="Bar length normalised to the higher value in each row",
                   value_colors=(GREEN, "#5aa0e0"),
                   data={"chart": "home/away", "source": "raw/season-career-ratings.json:items[0].seasonStatistics.splits",
                         "formula": "per90 = value/minutes*90", "home": h, "away": a}, data_path=dp)

# 10 audit ranks ──────────────────────────────────────────────────────────────
def chart10():
    p, dp = out(10, "the-cost")
    order = sorted(P90, key=lambda n: P90[n]["possessionLost"], reverse=True)
    def short(n):
        return {"Fermín López": "Fermín", "Lamine Yamal": "Lamine", "Anthony Gordon": "Gordon", "Karim Adeyemi": "Adeyemi",
                "Dani Olmo": "Olmo", "Marc Bernal": "Bernal"}.get(n, n)
    groups = [("Possession lost per 90", {short(n): P90[n]["possessionLost"] for n in order}, "{:.1f}"),
              ("Pass accuracy %", {short(n): P90[n]["passPct"] for n in order}, "{:.1f}"),
              ("Ball recoveries per 90", {short(n): P90[n]["ballRecovery"] for n in order}, "{:.2f}")]
    fig = fc.new_fig(12.5, 7.6)
    top = fc.header(fig, "THE PRICE OF THE RISK", "Ball losses, pass accuracy and recoveries · nine Barça attacking and central players, 450+ min",
                    sub="LaLiga 26/27 · data to 5 Dec 2026 · sorted by possession lost per 90")
    k = len(groups); left0, gap = 0.12, 0.04
    wpan = (0.97 - left0 - gap * (k - 1)) / k
    names = [short(n) for n in order]
    for gi, (ttl, vals, fmt) in enumerate(groups):
        ax = fig.add_axes([left0 + gi * (wpan + gap), 0.1, wpan, top - 0.18])
        fc.style_ax(ax, grid_axis=None)
        ysx = np.arange(len(names))[::-1]
        v = [vals[n] for n in names]; mx = max(v)
        lo = 70 if "accuracy" in ttl else 0
        ax.barh(ysx, [x - lo for x in v], left=lo, color=[GREEN if n == "Fermín" else "#3c4a5c" for n in names], height=0.62)
        for yy, x, n in zip(ysx, v, names):
            ax.text(x + (mx - lo) * 0.03, yy, fc.hu(fmt, x), va="center", fontsize=9.5, fontweight="bold", color=GREEN if n == "Fermín" else fc.DIM)
        ax.set_xlim(lo, lo + (mx - lo) * 1.3); ax.set_ylim(-0.6, len(names) - 0.4)
        ax.set_yticks(ysx if gi == 0 else [])
        if gi == 0:
            ax.set_yticklabels(names, fontsize=10, color=fc.TEXT)
        ax.tick_params(axis="y", length=0); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
        ax.set_title(ttl + (" (axis from 70)" if lo else ""), fontsize=10, fontweight="bold", color=fc.TEXT, pad=6)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "the cost", "source": "raw/barca-squad-season-stats.json", "formula": "per90 = stat/minutes*90",
                     "rows": {n: {"possessionLost_per90": r(P90[n]["possessionLost"], 3), "passPct": r(P90[n]["passPct"], 2),
                                  "ballRecovery_per90": r(P90[n]["ballRecovery"], 3), "minutes": P90[n]["minutes"]} for n in order}}, dp)

# 11 attributes ───────────────────────────────────────────────────────────────
def chart11():
    p, dp = out(11, "attributes")
    pl = {o["yearShift"]: o for o in D["attributes"]["player"]}
    avg = D["attributes"]["average_midfielder"][0]
    axes_ = ["attacking", "technical", "tactical", "defending", "creativity"]
    fig = fc.new_fig(12, 6.8)
    top = fc.header(fig, "FIVE ATTRIBUTE SCORES, THREE YEARS", "Scores out of 100 against the average midfielder",
                    sub="Current score and the two previous yearly scores · as of 8 Dec 2026")
    ax = fig.add_axes([0.07, 0.14, 0.9, top - 0.22])
    fc.style_ax(ax, grid_axis="y")
    x = np.arange(len(axes_)); w = 0.2
    series = [("Two years ago", pl[2], "#2c4a3a"), ("Last year", pl[1], "#2f7d55"), ("Now", pl[0], GREEN), ("Average midfielder", avg, "#55606e")]
    for i, (lbl, o, c) in enumerate(series):
        vals = [o[a] for a in axes_]
        ax.bar(x + (i - 1.5) * w, vals, w * 0.92, color=c)
        for xx, v in zip(x + (i - 1.5) * w, vals):
            ax.text(xx, v + 1, str(v), ha="center", va="bottom", fontsize=8.6, fontweight="bold", color=fc.TEXT if c == GREEN else fc.DIM)
    ax.set_xticks(x); ax.set_xticklabels([a.capitalize() for a in axes_], fontsize=11, color=fc.TEXT)
    ax.set_ylim(0, 100)
    fc.legend(ax, [(s[0], s[2]) for s in series], loc="upper left", ncol=4, fontsize=9)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "attributes", "source": "raw/profile.json:items[0].attributes", "player": D["attributes"]["player"], "average": avg}, dp)

# 12 creator vs finisher scatter ─────────────────────────────────────────────
def chart12():
    p, dp = out(12, "creator-finisher")
    fig = fc.new_fig(11.5, 9.2)
    top = fc.header(fig, "WHERE HE SITS IN BARÇA'S ATTACK AND MIDFIELD", "Expected goals per 90 against expected assists per 90",
                    sub="Nine Barça attacking and central players with 450+ LaLiga minutes · LaLiga 26/27 · data to 5 Dec 2026")
    ax = fig.add_axes([0.1, 0.1, 0.86, top - 0.16])
    fc.style_ax(ax, grid_axis="both")
    ax.spines["left"].set_visible(True); ax.spines["left"].set_color(fc.BORDER)
    fixed = {"Fermín López": GREEN}
    items = []
    for n in P90:
        xa, xg = P90[n]["expectedAssists"], P90[n]["expectedGoals"]
        c = fixed.get(n, "#8a8a8a"); on = n == FL
        ax.scatter([xa], [xg], s=220 if on else 110, color=c, edgecolor="white", lw=1.2 if on else 0.6, zorder=5 if on else 4)
        items.append((xa, xg, n.replace("Anthony ", "").replace("Karim ", "").replace("Dani ", "").replace("Marc ", ""), GREEN if on else fc.TEXT))
    fc.place_labels(ax, items, fontsize=9.5, avoid_pts=[(i[0], i[1]) for i in items], r_px=fig.dpi * 0.08,
                    offsets=[(0.012, 0), (-0.012, 0), (0, 0.05), (0, -0.05), (0.012, 0.05), (-0.012, -0.05), (0.02, -0.06), (-0.02, 0.06)])
    ax.set_xlim(0, 0.55); ax.set_ylim(-0.05, 1.45)
    ax.set_xlabel("xA per 90", fontsize=11, color=fc.DIM); ax.set_ylabel("xG per 90", fontsize=11, color=fc.DIM)
    fc.legend(ax, [("Fermín López", GREEN), ("Other players in the set", "#8a8a8a")], loc="upper right", marker=True, fontsize=9.5)
    fc.footer(fig)
    fc.save(fig, p, {"chart": "xG v xA per 90", "source": "raw/barca-squad-season-stats.json", "formula": "stat/minutes*90",
                     "points": {n: {"xG_per90": r(P90[n]["expectedGoals"], 3), "xA_per90": r(P90[n]["expectedAssists"], 3), "minutes": P90[n]["minutes"]} for n in P90}}, dp)

todo = [a for a in sys.argv[1:] if a.isdigit()]
for i, f in enumerate([chart01, chart02, chart03, chart04, chart05, chart06, chart07, chart08, chart09, chart10, chart11, chart12], 1):
    if todo and str(i) not in todo:
        continue
    f(); print("ok", i)
