"""Scout report 11 Dec 2026: charts. Numbers come from derive.py (raw/ only).
Run: python3 chart-lib/build.py   -> charts/NN-*.png + chart-data/NN-*.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import derive as dv  # noqa: E402
import sr_charts as sc  # noqa: E402

D = dv.D
CH = os.path.join(ROOT, "charts")
CD = os.path.join(ROOT, "chart-data")
POOL_SET = ("133 strikers with 600+ league minutes across the Eredivisie, Primeira Liga, Belgian Pro League, "
            "Austrian Bundesliga, Swiss Super League and Danish Superliga, 2026/27")
POOL_SUB = "Pool: 133 strikers, 600+ league minutes · NED, POR, BEL, AUT, SUI, DEN top flights · 2026/27"
VB_SUB = "Thom van Bergen · FC Groningen · Eredivisie 2026/27 · 15 apps, 1,330 min"
FORM = dv.__doc__.split("Formulas")[1].split("Writes")[0].strip()


def out(n):
    return os.path.join(CH, n + ".png"), os.path.join(CD, n + ".json")


def meta(extra):
    return {"formulas": FORM, "pool_definition": POOL_SET, **extra}


vb = dv.vb
SL = [dv.byid[p] for p in dv.SHORT]
names_short = {1413536: "Van Bergen", 1188191: "Diakité", 1394411: "Ngoura", 1489193: "Stepanov", 1177167: "Tresoldi"}
GREY_HI = "#cfd6de"

# 01 ─ the need ──────────────────────────────────────────────────────────────
need = sorted(D["barca_st_listed"], key=lambda q: -q["laliga_minutes"])
lbl = {q["name"]: f'{q["name"]} ({q["age_on_2026_12_11"]})' for q in need}
groups = [("LaLiga minutes", {lbl[q["name"]]: q["laliga_minutes"] for q in need}, "{:,.0f}"),
          ("LaLiga goals", {lbl[q["name"]]: q["laliga_goals"] for q in need}, "{:.0f}"),
          ("LaLiga xG", {lbl[q["name"]]: q["laliga_xG"] for q in need}, "{:.2f}")]
p, dp = out("01-the-need")
sc.SUB = "Every player listed as a striker (ST) in Barça's squad · LaLiga 2026/27 · data pulled 10 Dec 2026"
sc.hbar_groups(groups, p, "WHO PLAYS NO.9 FOR BARÇA?", "Four players carry the ST tag. One of them does the scoring",
               size=(12.5, 6.2), note="Raphinha is listed LW and ST · age as of 11 Dec 2026 in brackets",
               row_colors={lbl["Raphinha"]: sc.RAPH, lbl["Gabriel Jesus"]: sc.JESUS},
               data=meta({"rows": need, "src": "raw/team-2817-squad.json (positionsDetailed, dateOfBirthTimestamp); raw/team-2817-playerStatistics-laliga.json (minutesPlayed, goals, expectedGoals)"}),
               data_path=dp)

# 02 ─ the screen ────────────────────────────────────────────────────────────
stages = [(D["pool"]["n"], "strikers with 600+ league minutes in six leagues"),
          (D["pool"]["cleared_output_bar"], "cleared the output bar: 0.40+ xG or 0.50+ non-penalty goals per 90"),
          (D["pool"]["age_band_18_23"], "of those, aged 18 to 23"),
          (len(dv.SHORT), "shortlist"),
          (1, "the pick: Thom van Bergen")]
p, dp = out("02-the-screen")
sc.SUB = POOL_SUB
sc.funnel(stages, p, "FROM 133 STRIKERS TO ONE", "How the shortlist was built",
          note="Ages were checked only for the 77 who cleared the output bar · 90 clubs read, league games only",
          data=meta({"stages": stages, "pool_by_league": D["pool"]["by_league"], "output_bar": D["pool"]["output_bar"],
                     "teams_read": D["pool"]["teams_read"]}), data_path=dp)

# 03 ─ press and chances scatter ─────────────────────────────────────────────
band_ids = {x["id"] for x in dv.band}
sl_ids = set(dv.SHORT)
bg = [(x["ballRecovery_p90"], x["xG_p90"]) for x in dv.POOL if x["id"] not in band_ids]
mid = [(x["ballRecovery_p90"], x["xG_p90"]) for x in dv.band if x["id"] not in sl_ids]
hi = [(x["ballRecovery_p90"], x["xG_p90"], names_short[x["id"]], sc.SUBJ if x["id"] == dv.VB else GREY_HI) for x in SL]
p, dp = out("03-press-and-chances")
sc.SUB = POOL_SUB
sc.scatter_pool(bg, mid, hi, p, "THE STRIKER WHO DOES BOTH JOBS", "Chances per 90 against ball recoveries per 90",
                "Ball recoveries per 90", "Expected goals (xG) per 90",
                medians=(D["pool"]["median"]["ballRecovery_p90"], D["pool"]["median"]["xG_p90"]),
                legend_entries=[("Rest of the pool", sc.POOL), ("Aged 18-23", sc.BAND), ("Shortlist", GREY_HI),
                                ("Thom van Bergen", sc.SUBJ)],
                note="Dashed lines: pool medians · per 90 = total x 90 / league minutes", xlim=(0, 6.2), ylim=(0, 1.2), legend_loc="upper right",
                data=meta({"x": "ballRecovery_p90", "y": "xG_p90", "medians": D["pool"]["median"],
                           "points": [{"name": x["name"], "team": x["team"], "league": x["league"], "minutes": x["minutes"],
                                       "age": x["age"], "x": round(x["ballRecovery_p90"], 3), "y": round(x["xG_p90"], 3),
                                       "src": x["src"]} for x in dv.POOL]}), data_path=dp)

# 04 ─ pizza ─────────────────────────────────────────────────────────────────
labels = {"np_goals_p90": ("Non-pen\ngoals", "{:.2f}"), "xG_p90": ("xG", "{:.2f}"), "shots_p90": ("Shots", "{:.2f}"),
          "touchesInOppBox_p90": ("Touches in\nopp. box", "{:.2f}"), "xA_p90": ("xA", "{:.2f}"),
          "keyPasses_p90": ("Key\npasses", "{:.2f}"), "passPct": ("Pass\naccuracy %", "{:.1f}"),
          "possWonAttThird_p90": ("Possession won\nfinal third", "{:.2f}"), "ballRecovery_p90": ("Ball\nrecoveries", "{:.2f}"),
          "groundWonPct": ("Ground duels\nwon %", "{:.1f}"), "aerialWonPct": ("Aerial duels\nwon %", "{:.1f}"),
          "rating": ("Average\nrating", "{:.2f}")}
mets = [(labels[k][0], sc.hu(labels[k][1], vb[k]), D["vb_pool_pct"][k]) for k, _ in dv.PIZZA]
p, dp = out("05-pizza")
sc.SUB = POOL_SUB
sc.pizza(mets, p, "THOM VAN BERGEN — PERCENTILE PIZZA", "Eredivisie 2026/27 · 1,330 min · per 90 unless marked %",
         note="Slice length = percentile against the 133-striker pool · printed value = his raw figure",
         data=meta({"metrics": [{"metric": k, "value": round(vb[k], 3), "percentile": D["vb_pool_pct"][k],
                                 "pool_rank_of_133": D["vb_pool_rank"][k]} for k, _ in dv.PIZZA],
                    "src": vb["src"]}), data_path=dp)

# 05 ─ heatmaps ──────────────────────────────────────────────────────────────
hm = {}
for name in ("shortlist-heatmap-o0-l3.json", "shortlist-heatmap-o3-l3.json"):
    for it in dv.j(name)["items"]:
        hm[it["id"]] = it["seasonHeatmap"]["points"]
p, dp = out("06-heatmaps")
sc.SUB = "League season heatmaps, 2026/27 · Van Bergen: Eredivisie, 15 matches · Jesus: LaLiga, 9 matches, 308 min"
sc.heatmap_pair([("Thom van Bergen · Groningen", hm[dv.VB], sc.SUBJ), ("Gabriel Jesus · Barcelona", hm[dv.JESUS], sc.JESUS)],
                p, "WHERE THEY TOUCH THE BALL", "The Groningen No.9 against Barça's only senior specialist striker",
                note="Both attack upward · smoothed from the season heatmap points",
                data=meta({"zone_shares": D["heatmap"], "zone_defs": D["heatmap_zone_defs"],
                           "src": "raw/shortlist-heatmap-o0-l3.json, raw/shortlist-heatmap-o3-l3.json (seasonHeatmap.points)"}),
                data_path=dp)

# 06 ─ finishing ─────────────────────────────────────────────────────────────
S = D["vb_season"]
bars = [("Goals", S["goals"], sc.SUBJ), ("Non-pen goals", S["np_goals"], "#6d2343"), ("xG", S["expectedGoals"], "#55606e"),
        ("xG on target", S["expectedGoalsOnTarget"], sc.GOLD)]
outcomes = [("on target", S["shotsOnTarget"], sc.SUBJ), ("off target", S["shotsOffTarget"], "#55606e"),
            ("blocked", S["blockedShots"], "#3b4656")]
zones = [("inside the box", S["shotsFromInsideTheBox"], sc.SUBJ), ("outside", S["shotsFromOutsideTheBox"], "#55606e")]
p, dp = out("08-finishing")
sc.SUB = VB_SUB
sc.finishing(bars, outcomes, zones, p, "HOW HE FINISHES", "Ten goals, 68 shots, all ten goals from inside the box",
             note="xG includes his two penalties (one scored) · xG on target rates only shots that hit the target",
             data=meta({"season": S, "src": "raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics"}),
             data_path=dp)

# 07 ─ three seasons ─────────────────────────────────────────────────────────
ss = D["vb_eredivisie_seasons"]
rl = {s["season"]: f'{s["season"]} · {s["minutes"]:,} min' for s in ss}
groups = [("xG per 90", {rl[s["season"]]: s["xG_p90"] for s in ss}, "{:.2f}"),
          ("Non-pen goals per 90", {rl[s["season"]]: s["np_goals_p90"] for s in ss}, "{:.2f}"),
          ("Shots per 90", {rl[s["season"]]: s["shots_p90"] for s in ss}, "{:.2f}"),
          ("Goals minus xG", {rl[s["season"]]: s["goals_minus_xG"] for s in ss}, "{:+.2f}")]
# hbar_groups expects non-negative bars; goals minus xG are all negative, so chart its size and label sign
groups[3] = ("Goals below xG", {k: abs(v) for k, v in groups[3][1].items()}, "{:.2f}")
p, dp = out("09-three-seasons")
sc.SUB = "Thom van Bergen · FC Groningen · Eredivisie league games only · 24/25, 25/26, 26/27 (to 4 Dec 2026)"
sc.hbar_groups(groups, p, "HIS LAST THREE EREDIVISIE SEASONS", "The chances have climbed every year. The finishing has lagged every year",
               size=(13, 5.6), note="Goals below xG = xG minus goals (fewer goals than xG in all three) · 2022/23 (12 apps, 361 min, no xG) not shown",
               data=meta({"seasons": ss, "src": "raw/player-1413536-career-ratings-lastMatches.json:items[0].careerStatistics[VriendenLoterij Eredivisie]"}),
               data_path=dp)

# 08 ─ form ──────────────────────────────────────────────────────────────────
rows = [(f'R{x["round"]}\n{x["opp_short"]} ({"H" if x["home"] else "A"})\n{x["res"]} {x["gf"]}-{x["ga"]}', x["rating"], x["res"])
        for x in D["vb_ratings"]]
p, dp = out("04-form")
sc.SUB = VB_SUB + " · score shown Groningen first"
sc.rating_bars(rows, p, "FIFTEEN MATCHES, FIFTEEN RATINGS", "Four games at 8.5 or above, in a side that has won four",
               mean=S["rating"],
               data=meta({"matches": D["vb_ratings"], "season_rating": S["rating"],
                          "src": "raw/player-1413536-career-ratings-lastMatches.json:items[0].seasonRatings"}), data_path=dp)

# 09 ─ engine ────────────────────────────────────────────────────────────────
bg = [(x["km_p90"], x["sprints_p90"]) for x in dv.POOL if x["id"] not in band_ids]
mid = [(x["km_p90"], x["sprints_p90"]) for x in dv.band if x["id"] not in sl_ids]
hi = [(x["km_p90"], x["sprints_p90"], names_short[x["id"]], sc.SUBJ if x["id"] == dv.VB else GREY_HI) for x in SL]
p, dp = out("07-engine")
sc.SUB = POOL_SUB
sc.scatter_pool(bg, mid, hi, p, "THE ENGINE", "Distance and sprints per 90 across the pool",
                "Kilometres covered per 90", "Sprints per 90",
                medians=(D["pool"]["median"]["km_p90"], D["pool"]["median"]["sprints_p90"]),
                legend_entries=[("Rest of the pool", sc.POOL), ("Aged 18-23", sc.BAND), ("Shortlist", GREY_HI),
                                ("Thom van Bergen", sc.SUBJ)],
                note="Physical per-90 figures as published, over tracked minutes (1,245 of his 1,330) · dashed lines: pool medians",
                data=meta({"x": "kilometersCoveredPer90 (as given)", "y": "numberOfSprintsPer90 (as given)",
                           "medians": D["pool"]["median"],
                           "points": [{"name": x["name"], "league": x["league"], "x": round(x["km_p90"], 3),
                                       "y": round(x["sprints_p90"], 3), "src": x["src"]} for x in dv.POOL]}), data_path=dp)

# 10 ─ against the incumbents ────────────────────────────────────────────────
I = D["incumbents"]
order = ["Thom van Bergen", "Gabriel Jesus", "Raphinha"]
mrows = [("Non-pen goals per 90", "np_goals_p90", "{:.2f}"), ("xG per 90", "xG_p90", "{:.2f}"),
         ("Shots per 90", "shots_p90", "{:.2f}"), ("xA per 90", "xA_p90", "{:.2f}"),
         ("Key passes per 90", "keyPasses_p90", "{:.2f}"), ("Touches in opp. box per 90", "touchesInOppBox_p90", "{:.2f}"),
         ("Possession won, final third, per 90", "possWonAttThird_p90", "{:.2f}"),
         ("Ball recoveries per 90", "ballRecovery_p90", "{:.2f}"), ("Aerial duels won %", "aerialWonPct", "{:.1f}"),
         ("Pass accuracy %", "passPct", "{:.1f}")]
trows = [(lab, [I[n][k] for n in order], f) for lab, k, f in mrows]
p, dp = out("10-vs-incumbents")
sc.SUB = "Each player's own league season, 2026/27 · Eredivisie per 90 is not LaLiga per 90"
sc.triple_bars(trows, ["Van Bergen · Eredivisie · 1,330 min", "Gabriel Jesus · LaLiga · 308 min", "Raphinha · LaLiga · 1,117 min"],
               [sc.SUBJ, sc.JESUS, sc.RAPH], p, "LIKE FOR LIKE, NOT LEAGUE FOR LEAGUE",
               "Van Bergen against Barça's two centre-forward options",
               note="Each row scaled to its highest value · Jesus: 0 of 4 aerial duels won · Raphinha: 4 of 9",
               size=(12, 10.4),
               data=meta({"rows": {n: I[n] for n in order}}), data_path=dp)

# 11 ─ risks ─────────────────────────────────────────────────────────────────
rk = {"aerialWonPct": ("Aerial duels won %", "{:.1f}%"), "groundWonPct": ("Ground duels won %", "{:.1f}%"),
      "unsuccessfulTouches_p90": ("Unsuccessful touches per 90 (fewer is better)", "{:.2f}"),
      "dispossessed_p90": ("Dispossessed per 90 (fewer is better)", "{:.2f}"),
      "possessionLost_p90": ("Possession lost per 90 (fewer is better)", "{:.2f}"),
      "bigChancesMissed_p90": ("Big chances missed per 90 (fewer is better)", "{:.2f}"),
      "keyPasses_p90": ("Key passes per 90", "{:.2f}")}
prow = [(rk[k][0], sc.hu(rk[k][1].replace("%", ""), vb[k]) + ("%" if "%" in rk[k][1] else ""), D["vb_pool_pct"][k]) for k, _ in dv.RISK]
p, dp = out("11-risks")
sc.SUB = POOL_SUB
sc.pct_bars(prow, p, "WHERE HE FALLS SHORT", "Five numbers to worry about, with ground duels and key passes for contrast",
            note="Percentile: share of the other 132 strikers he beats, ties count half · 'fewer is better' metrics inverted",
            size=(12.5, 7.8),
            data=meta({"metrics": [{"metric": k, "inverted": inv, "value": round(vb[k], 3), "percentile": D["vb_pool_pct"][k],
                                    "pool_rank_of_133": D["vb_pool_rank"][k]} for k, inv in dv.RISK], "src": vb["src"]}),
            data_path=dp)

# 12 ─ shortlist matrix ──────────────────────────────────────────────────────
cols = ["Age", "League\nminutes", "Non-pen\ngoals /90", "xG\n/90", "Shots\n/90", "xA\n/90", "Poss. won\nfinal 3rd /90",
        "Recoveries\n/90", "Aerials\nwon %", "Est. value\n€m"]
keys = [None, None, "np_goals_p90", "xG_p90", "shots_p90", "xA_p90", "possWonAttThird_p90", "ballRecovery_p90", "aerialWonPct", None]
rows_l, vals, disp = [], [], []
for x in SL:
    rows_l.append(f'{x["name"]}\n{x["team"]}')
    vals.append([None if k is None else x[k] for k in keys])
    disp.append([str(x["age"]), f'{x["minutes"]:,}', sc.hu("{:.2f}", x["np_goals_p90"]), sc.hu("{:.2f}", x["xG_p90"]),
                 sc.hu("{:.2f}", x["shots_p90"]), sc.hu("{:.2f}", x["xA_p90"]), sc.hu("{:.2f}", x["possWonAttThird_p90"]),
                 sc.hu("{:.2f}", x["ballRecovery_p90"]), sc.hu("{:.1f}", x["aerialWonPct"]), sc.hu("{:.1f}", x["value"] / 1e6)])
p, dp = out("12-shortlist")
sc.SUB = "League season 2026/27 · Eredivisie (Van Bergen, Stepanov), Austrian Bundesliga (Diakité), Belgian Pro League (Ngoura, Tresoldi)"
sc.matrix(rows_l, cols, vals, disp, p, "THE SHORTLIST", "Five strikers aged 19-22 who cleared the screen",
          note="Shading: stronger red = higher within each per-90 column · age, minutes and estimated market value unshaded",
          data=meta({"rows": [{k: (round(v, 3) if isinstance(v, float) else v) for k, v in x.items()} for x in SL]}),
          data_path=dp)

# 13 ─ value ─────────────────────────────────────────────────────────────────
mid = [(x["value"] / 1e6, x["xG_p90"]) for x in dv.band if x["id"] not in sl_ids]
hi = [(x["value"] / 1e6, x["xG_p90"], names_short[x["id"]], sc.SUBJ if x["id"] == dv.VB else GREY_HI) for x in SL]
for x in dv.band:
    if x["name"] in ("Ricardo Pepi",):
        hi.append((x["value"] / 1e6, x["xG_p90"], "Pepi", sc.BAND))
p, dp = out("13-value")
sc.SUB = "34 strikers aged 18-23 from the pool · estimated market value, Dec 2026 (log scale)"
sc.scatter_pool([], mid, hi, p, "WHAT THE CHANCES COST", "Expected goals per 90 against estimated market value",
                "Estimated market value, € million (log scale)", "Expected goals (xG) per 90", xlog=True,
                medians=(None, D["pool"]["median"]["xG_p90"]),
                legend_entries=[("Aged 18-23", sc.BAND), ("Shortlist", GREY_HI), ("Thom van Bergen", sc.SUBJ)],
                note="Dashed line: median xG per 90 of the full 133-striker pool",
                xlim=(0.2, 60), ylim=(0.2, 1.2),
                data=meta({"points": [{"name": x["name"], "team": x["team"], "age": x["age"], "value_eur": x["value"],
                                       "xG_p90": round(x["xG_p90"], 3), "src": x["src"], "value_src": x["age_src"]}
                                      for x in dv.band]}), data_path=dp)
print("done")
