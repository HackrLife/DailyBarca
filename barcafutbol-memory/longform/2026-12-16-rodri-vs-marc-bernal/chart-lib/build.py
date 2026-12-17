"""Rodri vs Marc Bernal: derived figures + charts.

Sources (all Sofascore pulls saved verbatim, see raw/runs.md):
  ../data.json                       clean numbers built by build/build_rb.py + build/lineups_rb.py
  ../raw/rodri-lastmatches-heatmap.json, ../raw/bernal-lastmatches-heatmap.json  seasonHeatmap points
  match folders (incidents) for three substitution times:
    Alavés   ../../2026-12-09-fermin-lopez-profile/raw/match-16421091-incidents.json
    City     ../../../matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json
    Málaga   ../../../matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json
    Zaragoza ../../../matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/lineups.json (Copa, one sentence only)

Formulas (also written to derived.json["formulas"]):
  per90                 = total * 90 / minutes (as in data.json)
  lost_per100_touches   = possessionLost / touches * 100
  touches_per_loss      = touches / possessionLost
  percentile_in_set     = (others below + 0.5 * others tied) / (n - 1) * 100, n = 6 Barça players with 450+ LaLiga min;
                          for possessionLost_p90 and dribbledPast_p90 lower is better (inverted)
  overlap_est           = max(0, rodri_min + bernal_min - 90) (ignores stoppage time); alone = own minutes - overlap
  heatmap share         = sum(count in zone) / sum(count) * 100; x 0..100 own goal -> opponent goal; y < 33.3 = Barça's right
  mean rating           = arithmetic mean of per-match ratings
  yoy delta             = new - old (per-90 values from data.json)
"""
import json, os, sys
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import rb_charts as rc  # noqa: E402

MEM = os.path.abspath(os.path.join(ROOT, "..", ".."))
D = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
P = D["players"]
R_LL = P["Rodri"]["seasons"]["LaLiga 26/27"]
B_LL = P["Marc Bernal"]["seasons"]["LaLiga 26/27"]
R_PL = P["Rodri"]["seasons"]["Premier League 25/26 (Man City)"]
B_25 = P["Marc Bernal"]["seasons"]["LaLiga 25/26"]
LU = D["lineups_2627_LaLiga_UCL"]
SET = D["barca_midfield_context_laliga_2627"]["players"]

SUB_LL = "LaLiga 2026/27 to 12 Dec · per 90 · Rodri 927 min, Bernal 570 min"
SUB_ALL = "LaLiga and Champions League 2026/27 to 12 Dec · 23 matches"

OUT = {"formulas": {
    "per90": "total * 90 / minutes",
    "lost_per100_touches": "possessionLost / touches * 100",
    "touches_per_loss": "touches / possessionLost",
    "percentile_in_set": "(others below + 0.5 * others tied) / (n - 1) * 100 within the six Barça players with 450+ LaLiga 26/27 minutes (Pedri, Rodri, Olmo, Eric García, Bernal, Fermín); lower-is-better metrics inverted",
    "overlap_est": "max(0, rodri_min + bernal_min - 90); ignores stoppage time; replaced by event times where incidents exist",
    "heatmap_share": "sum(count in zone) / sum(count) * 100",
    "mean_rating": "arithmetic mean of per-match ratings",
    "share_of_minutes": "bernal_min / rodri_min * 100",
}}


def r2(x, n=2):
    return round(x, n)


def chart_paths(n, name):
    return (os.path.join(ROOT, "charts", f"{n:02d}-{name}.png"), os.path.join(ROOT, "chart-data", f"{n:02d}-{name}.json"))


# ── derived ──────────────────────────────────────────────────────────────────
def season_derived(s):
    t = s["totals"]
    return {
        "minutes": s["minutes"],
        "lost_per100_touches": r2(t["possessionLost"] / t["touches"] * 100),
        "touches_per_loss": r2(t["touches"] / t["possessionLost"]),
        "passes_per_touch_pct": r2(t["totalPasses"] / t["touches"] * 100, 1),
        "final_third_share_of_accurate_pct": r2(t["accurateFinalThirdPasses"] / t["accuratePasses"] * 100, 1),
    }

OUT["derived_laliga_2627"] = {"Rodri": season_derived(R_LL), "Marc Bernal": season_derived(B_LL)}
OUT["derived_prev"] = {"Rodri PL 25/26": season_derived(R_PL), "Marc Bernal LaLiga 25/26": season_derived(B_25)}
OUT["share_of_minutes_laliga_pct"] = r2(B_LL["minutes"] / R_LL["minutes"] * 100, 1)
OUT["minutes_per_app_laliga"] = {"Rodri": r2(R_LL["minutes"] / R_LL["appearances"], 1),
                                 "Marc Bernal": r2(B_LL["minutes"] / B_LL["appearances"], 1)}

# percentiles in the Barça set
elig = [p for p in SET if p["eligible_450"]]
LOWER = {"possessionLost_p90", "dribbledPast_p90"}


def pct(name, key):
    me = next(p for p in elig if p["name"] == name)[key]
    others = [p[key] for p in elig if p["name"] != name]
    if key in LOWER:
        below = sum(1 for o in others if o > me)
    else:
        below = sum(1 for o in others if o < me)
    tied = sum(1 for o in others if o == me)
    return r2((below + 0.5 * tied) / (len(elig) - 1) * 100, 1)

PZ = [("Accurate\npasses", "accuratePasses_p90", "{:.1f}"), ("Pass\naccuracy", "passAcc_pct", "{:.1f}%"),
      ("Opp-half\npasses", "accurateOppositionHalfPasses_p90", "{:.1f}"),
      ("Final-third\npasses", "accurateFinalThirdPasses_p90", "{:.1f}"),
      ("Long balls\ncompleted", "accurateLongBalls_p90", "{:.2f}"), ("Key\npasses", "keyPasses_p90", "{:.2f}"),
      ("xA", "expectedAssists_p90", "{:.2f}"), ("Tackles", "tackles_p90", "{:.2f}"),
      ("Interceptions", "interceptions_p90", "{:.2f}"), ("Recoveries", "ballRecovery_p90", "{:.2f}"),
      ("Defensive\ncontribs", "defensiveContributions_p90", "{:.2f}"), ("Duels\nwon", "totalDuelsWon_p90", "{:.2f}"),
      ("Possession\nlost (inv.)", "possessionLost_p90", "{:.2f}"), ("Dribbled\npast (inv.)", "dribbledPast_p90", "{:.2f}")]


def setval(name, key):
    return next(p for p in elig if p["name"] == name)[key]

OUT["percentiles_barca_set"] = {
    "set": [p["name"] for p in elig], "n": len(elig), "threshold_min": 450,
    "rows": [{"metric": lbl.replace("\n", " "), "key": k,
              "Rodri": setval("Rodri", k), "Rodri_pct": pct("Rodri", k),
              "Marc Bernal": setval("Marc Bernal", k), "Marc Bernal_pct": pct("Marc Bernal", k)} for lbl, k, f in PZ]}

# lineups
matches = LU["matches"]
OPP_SHORT = {"Elche": "Elche", "Athletic Club": "Athletic", "Rayo Vallecano": "Rayo", "Valencia": "Valencia",
             "Feyenoord": "Feyenoord", "Levante UD": "Levante", "Real Racing Club": "Racing", "Sevilla": "Sevilla",
             "Getafe": "Getafe", "Galatasaray": "Galatasaray", "Real Betis": "Betis", "Paris Saint-Germain": "PSG",
             "Real Madrid": "Real Madrid", "Deportivo Alavés": "Alavés", "Aston Villa": "Aston Villa",
             "Atlético Madrid": "Atlético", "Villarreal": "Villarreal", "Sabah FK": "Sabah",
             "Deportivo de A Coruña": "Deportivo", "Celta Vigo": "Celta", "Manchester City": "Man City", "Málaga CF": "Málaga"}
MON = {"08": "Aug", "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec"}


def label(m):
    home = m["home"] == "FC Barcelona"
    opp = m["away"] if home else m["home"]
    d = m["date"]
    return f"{OPP_SHORT[opp]} ({'h' if home else 'a'}) {int(d[8:10])} {MON[d[5:7]]}", opp, home


def result(m):
    a, b = (int(x) for x in m["score"].split("-"))
    bar, opp = (a, b) if m["home"] == "FC Barcelona" else (b, a)
    return "W" if bar > opp else ("L" if bar < opp else "D")

strip = []
for m in matches:
    lb, opp, home = label(m)
    strip.append({"label": lb, "date": m["date"], "eventId": m["eventId"], "comp": "LaLiga" if m["competition"] == "LaLiga" else "UCL",
                  "result": result(m), "score": m["score"],
                  "R": {"status": m["Rodri"]["status"], "min": m["Rodri"].get("minutes")},
                  "B": {"status": m["Marc Bernal"]["status"], "min": m["Marc Bernal"].get("minutes")}})


def tally(key):
    out = {}
    for s in strip:
        st = s[key]["status"]
        out[st] = out.get(st, 0) + 1
    return out

starter_min = {"Rodri": sum(s["R"]["min"] for s in strip if s["R"]["status"] == "started"),
               "Marc Bernal": sum(s["B"]["min"] for s in strip if s["B"]["status"] == "started")}
bench_min = {"Rodri": sum(s["R"]["min"] for s in strip if s["R"]["status"] == "sub on"),
             "Marc Bernal": sum(s["B"]["min"] for s in strip if s["B"]["status"] == "sub on")}
both_started = [s["label"] for s in strip if s["R"]["status"] == "started" and s["B"]["status"] == "started"]
res_in_starts = {}
for nm, k in (("Rodri", "R"), ("Marc Bernal", "B")):
    rs = [s["result"] for s in strip if s[k]["status"] == "started"]
    res_in_starts[nm] = {"W": rs.count("W"), "D": rs.count("D"), "L": rs.count("L"), "n": len(rs)}
bern_sub = [x for x in strip if x["B"]["status"] == "sub on"]
OUT["bernal_off_bench"] = {"n": len(bern_sub), "minutes": sum(x["B"]["min"] for x in bern_sub),
                           "avg_minutes": r2(sum(x["B"]["min"] for x in bern_sub) / len(bern_sub), 1),
                           "team_results": {r: sum(1 for x in bern_sub if x["result"] == r) for r in "WDL"},
                           "formula": "avg_minutes = sum(minutes as substitute) / number of substitute appearances"}
# Bernal LaLiga tackles by match (raw lineups: statistics.totalTackle / wonTackle)
import glob as _g
_tk = []
for m in matches:
    if m["competition"] != "LaLiga" or not m["Marc Bernal"].get("minutes"):
        continue
    _f = _g.glob(os.path.join(ROOT, "raw", "lineups", f"*-match-{m['eventId']}.json"))[0]
    _o = json.load(open(_f, encoding="utf-8"))
    _it = _o["items"][0] if "items" in _o else _o
    _st = next(pp["statistics"] for sd in ("home", "away") for pp in _it["lineups"][sd]["players"] if pp["player"]["name"] == "Marc Bernal")
    _tk.append({"date": m["date"], "eventId": m["eventId"], "status": m["Marc Bernal"]["status"], "minutes": _st["minutesPlayed"],
                "totalTackle": _st.get("totalTackle", 0), "wonTackle": _st.get("wonTackle", 0),
                "duelWon": _st.get("duelWon", 0), "aerialWon": _st.get("aerialWon", 0), "file": os.path.relpath(_f, ROOT)})
def _agg(rows):
    mins = sum(x["minutes"] for x in rows); t = sum(x["totalTackle"] for x in rows)
    dw = sum(x["duelWon"] for x in rows); aw = sum(x["aerialWon"] for x in rows)
    return {"matches": len(rows), "minutes": mins, "tackles": t, "won": sum(x["wonTackle"] for x in rows), "per90": r2(t * 90 / mins),
            "duelsWon": dw, "duelsWon_per90": r2(dw * 90 / mins), "aerialsWon": aw,
            "won_pct": r2(sum(x["wonTackle"] for x in rows) / t * 100, 1) if t else None}
OUT["bernal_tackle_splits_laliga"] = {
    "by_match": _tk,
    "all": _agg(_tk),
    "elche": _agg([x for x in _tk if x["eventId"] == 16416311]),
    "without_elche": _agg([x for x in _tk if x["eventId"] != 16416311]),
    "as_starter": _agg([x for x in _tk if x["status"] == "started"]),
    "off_bench": _agg([x for x in _tk if x["status"] == "sub on"]),
    "formula": "per90 = sum(totalTackle) * 90 / sum(minutesPlayed) over the listed LaLiga matches",
}
OUT["formations"] = {f: sum(1 for m in matches if m["barca_formation"] == f) for f in sorted({m["barca_formation"] for m in matches})}
OUT["lineups"] = {"status_counts": {"Rodri": tally("R"), "Marc Bernal": tally("B")},
                  "minutes_as_starter": starter_min, "minutes_off_bench": bench_min,
                  "bench_share_of_minutes_pct": {k: r2(bench_min[k] / (bench_min[k] + starter_min[k]) * 100, 1) for k in bench_min},
                  "matches_both_started": both_started,
                  "team_results_in_starts": res_in_starts,
                  "note_results": "team results in matches the player started; not an individual measure"}

# incidents (substitution times)
def subs_from(path):
    o = json.load(open(path, encoding="utf-8"))
    acc = []
    def walk(x):
        if isinstance(x, dict):
            if x.get("incidentType") == "substitution":
                acc.append((x.get("time"), x.get("playerIn", {}).get("name"), x.get("playerOut", {}).get("name")))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(o)
    return sorted(set(acc))

INC = {
    16421091: os.path.join(MEM, "longform/2026-12-09-fermin-lopez-profile/raw/match-16421091-incidents.json"),
    16938782: os.path.join(MEM, "matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json"),
    16462535: os.path.join(MEM, "matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json"),
}
confirmed = {}
for ev, pth in INC.items():
    s = [x for x in subs_from(pth) if "Marc Bernal" in x or "Rodri" in x]
    confirmed[ev] = {"file": os.path.relpath(pth, ROOT), "subs": s}
OUT["incident_confirmations"] = confirmed

shared = []
for s in strip:
    if s["R"]["min"] and s["B"]["min"]:
        rm, bm = s["R"]["min"], s["B"]["min"]
        tog = max(0, rm + bm - 90)
        shared.append({"label": s["label"], "eventId": s["eventId"], "rodri_min": rm, "bernal_min": bm,
                       "together_est": tog, "rodri_alone": rm - tog, "bernal_alone": bm - tog,
                       "kind": "minutes add to 90" if tog == 0 else "overlap", "confirmed_by_incidents": s["eventId"] in INC,
                       "starter": "Rodri" if s["R"]["status"] == "started" else "Marc Bernal"})
OUT["shared_matches"] = shared
OUT["shared_summary"] = {"n": len(shared), "minutes_add_to_90": sum(1 for x in shared if x["kind"] == "minutes add to 90"),
                         "of_which_bernal_started": sum(1 for x in shared if x["kind"] == "minutes add to 90" and x["starter"] == "Marc Bernal"),
                         "overlaps": sum(1 for x in shared if x["kind"] == "overlap"),
                         "together_minutes_est_total": sum(x["together_est"] for x in shared)}

# ratings
def ratings(name):
    key = "R" if name == "Rodri" else "B"
    lu = {m["eventId"]: m for m in matches}
    out = []
    for i, s in enumerate(strip):
        st = s[key]["status"]
        if st in ("started", "sub on"):
            rt = lu[s["eventId"]][name]["rating"]
            out.append((i, rt, st == "started", s["comp"]))
    return out

RAT = {"Rodri": ratings("Rodri"), "Marc Bernal": ratings("Marc Bernal")}
OUT["ratings"] = {}
for nm in RAT:
    ll = [x["rating"] for x in P[nm]["match_ratings_laliga_2627"]]
    st = [x[1] for x in RAT[nm] if x[2]]
    sb = [x[1] for x in RAT[nm] if not x[2]]
    OUT["ratings"][nm] = {"laliga_mean": r2(mean(ll)), "laliga_min": min(ll), "laliga_max": max(ll), "laliga_n": len(ll),
                          "laliga_ge_7_5": sum(1 for v in ll if v >= 7.5),
                          "all_mean": r2(mean([x[1] for x in RAT[nm]])), "mean_when_started": r2(mean(st)), "n_started": len(st),
                          "mean_off_bench": r2(mean(sb)) if sb else None, "n_off_bench": len(sb)}
bern_ll_starts = [m["Marc Bernal"]["rating"] for m in matches if m["competition"] == "LaLiga" and m["Marc Bernal"]["status"] == "started"]
OUT["ratings"]["Marc Bernal"]["laliga_mean_when_started"] = r2(mean(bern_ll_starts))
OUT["ratings"]["Marc Bernal"]["laliga_n_started"] = len(bern_ll_starts)

# heatmaps
def hm(fname):
    it = json.load(open(os.path.join(ROOT, "raw", fname), encoding="utf-8"))["items"][0]["seasonHeatmap"]
    pts = it["points"]
    tot = sum(p["count"] for p in pts)
    sh = lambda f: r2(sum(p["count"] for p in pts if f(p)) / tot * 100, 1)
    return pts, {"matches": it["matches"], "points": len(pts), "weight": tot,
                 "own_third": sh(lambda p: p["x"] < 100 / 3), "middle_third": sh(lambda p: 100 / 3 <= p["x"] < 200 / 3),
                 "final_third": sh(lambda p: p["x"] >= 200 / 3),
                 "own_half": sh(lambda p: p["x"] < 50),
                 "right_lane": sh(lambda p: p["y"] < 100 / 3), "central_lane": sh(lambda p: 100 / 3 <= p["y"] <= 200 / 3),
                 "left_lane": sh(lambda p: p["y"] > 200 / 3),
                 "centre_circle_box": sh(lambda p: 35 <= p["x"] < 65 and 100 / 3 <= p["y"] <= 200 / 3),
                 "convention": "x 0 own goal to 100 opponent goal; y < 33.3 = Barcelona's right (Fermín profile check)"}

R_PTS, R_HM = hm("rodri-lastmatches-heatmap.json")
B_PTS, B_HM = hm("bernal-lastmatches-heatmap.json")
OUT["heatmap"] = {"Rodri": R_HM, "Marc Bernal": B_HM}

# year on year
YOY_KEYS = [("Accurate passes", "per90", "accuratePasses", "{:.1f}"),
            ("Pass accuracy %", "rate", "accuratePassesPercentage", "{:.1f}"),
            ("Final-third passes", "per90", "accurateFinalThirdPasses", "{:.1f}"),
            ("Ball recoveries", "per90", "ballRecovery", "{:.2f}"),
            ("Tackles", "per90", "tackles", "{:.2f}"),
            ("Interceptions", "per90", "interceptions", "{:.2f}"),
            ("Duels won %", "rate", "totalDuelsWonPercentage", "{:.1f}"),
            ("Aerial duels won %", "rate", "aerialDuelsWonPercentage", "{:.1f}"),
            ("Possession lost", "per90", "possessionLost", "{:.2f}")]


def raw(s, kind, k):
    """Unrounded value from season totals: per90 = total*90/min; rates = successes/attempts*100."""
    t = s["totals"]
    if kind == "per90":
        return t[k] * 90 / s["minutes"]
    if k == "accuratePassesPercentage":
        return t["accuratePasses"] / t["totalPasses"] * 100
    if k == "totalDuelsWonPercentage":
        return t["totalDuelsWon"] / (t["totalDuelsWon"] + t["duelLost"]) * 100
    if k == "aerialDuelsWonPercentage":
        return t["aerialDuelsWon"] / (t["aerialDuelsWon"] + t["aerialLost"]) * 100
    raise KeyError(k)


def gv(s, kind, k):
    return r2(raw(s, kind, k))

OUT["formulas"]["yoy_delta"] = "computed from unrounded values (season totals), then rounded to 2 dp"
OUT["yoy"] = {}
for nm, old, new in (("Marc Bernal", B_25, B_LL), ("Rodri", R_PL, R_LL)):
    OUT["yoy"][nm] = [{"metric": m, "old": gv(old, kind, k), "new": gv(new, kind, k),
                       "delta": r2(raw(new, kind, k) - raw(old, kind, k))} for m, kind, k, f in YOY_KEYS]
OUT["yoy"]["aerial_duels_contested"] = {"Marc Bernal LaLiga 25/26": B_25["totals"]["aerialDuelsWon"] + B_25["totals"]["aerialLost"],
                                        "Marc Bernal LaLiga 26/27": B_LL["totals"]["aerialDuelsWon"] + B_LL["totals"]["aerialLost"],
                                        "Rodri PL 25/26": R_PL["totals"]["aerialDuelsWon"] + R_PL["totals"]["aerialLost"],
                                        "Rodri LaLiga 26/27": R_LL["totals"]["aerialDuelsWon"] + R_LL["totals"]["aerialLost"]}
OUT["yoy"]["minutes"] = {"Marc Bernal LaLiga 25/26": B_25["minutes"], "Marc Bernal LaLiga 26/27": B_LL["minutes"],
                         "Rodri PL 25/26": R_PL["minutes"], "Rodri LaLiga 26/27": R_LL["minutes"]}

# Copa (one sentence only)
zl = json.load(open(os.path.join(MEM, "matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/lineups.json"), encoding="utf-8"))
copa = {}
for side in ("home", "away"):
    for p in zl["lineups"][side]["players"]:
        if p["player"]["name"] in ("Rodri", "Marc Bernal"):
            st = p.get("statistics", {})
            copa[p["player"]["name"]] = {"substitute": p.get("substitute"), "minutes": st.get("minutesPlayed"), "rating": st.get("rating")}
OUT["copa_zaragoza_17625402"] = {"source": "matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/lineups.json", **copa}

# gaps quoted in the text (Rodri minus Bernal, or Rodri / Bernal), LaLiga 26/27 per 90
_rt, _bt = R_LL["totals"], B_LL["totals"]
_r = {k: v * 90 / R_LL["minutes"] for k, v in _rt.items()}
_b = {k: v * 90 / B_LL["minutes"] for k, v in _bt.items()}
OUT["gaps_laliga_2627"] = {
    "formulas": {"diff": "rodri_per90 - bernal_per90, both unrounded (total*90/min), then rounded", "ratio": "rodri_per90 / bernal_per90, unrounded"},
    "accuratePasses_diff": r2(_r["accuratePasses"] - _b["accuratePasses"]),
    "touches_diff": r2(_r["touches"] - _b["touches"]),
    "oppHalfPasses_ratio": r2(_r["accurateOppositionHalfPasses"] / _b["accurateOppositionHalfPasses"]),
    "finalThirdPasses_ratio": r2(_r["accurateFinalThirdPasses"] / _b["accurateFinalThirdPasses"]),
    "longBalls_ratio": r2(_r["accurateLongBalls"] / _b["accurateLongBalls"]),
    "xA_ratio": r2(R_LL["totals"]["expectedAssists"] / R_LL["minutes"] / (B_LL["totals"]["expectedAssists"] / B_LL["minutes"])),
    "recoveries_diff": r2(_r["ballRecovery"] - _b["ballRecovery"]),
    "duelsWon_diff_bernal_minus_rodri": r2(_b["totalDuelsWon"] - _r["totalDuelsWon"]),
    "duelLost_p90": {"Rodri": r2(_r["duelLost"]), "Marc Bernal": r2(_b["duelLost"])},
    "tackles_total": {"Rodri": _rt["tackles"], "Marc Bernal": _bt["tackles"]},
    "keyPasses_total": {"Rodri": _rt["keyPasses"], "Marc Bernal": _bt["keyPasses"]},
    "successfulDribbles_total": {"Rodri": _rt["successfulDribbles"], "Marc Bernal": _bt["successfulDribbles"]},
    "losses_per100_ratio_bernal_over_rodri": r2((_bt["possessionLost"] / _bt["touches"]) / (_rt["possessionLost"] / _rt["touches"])),
    "possessionLost_p90_ratio_bernal_over_rodri": r2(_b["possessionLost"] / _r["possessionLost"]),
    "rating_diff": r2(R_LL["sofascore_rates"]["rating"] - B_LL["sofascore_rates"]["rating"]),
    "bernal_assists_minus_xA": r2(B_LL["totals"]["assists"] - B_LL["totals"]["expectedAssists"]),
    "bernal_oppHalf_misplaced_share_pct": r2((B_LL["totals"]["totalOppositionHalfPasses"] - B_LL["totals"]["accurateOppositionHalfPasses"]) / B_LL["totals"]["totalOppositionHalfPasses"] * 100, 1),
}

with open(os.path.join(ROOT, "derived.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=2, ensure_ascii=False)

# ── charts ───────────────────────────────────────────────────────────────────
RP, BP = R_LL["per90"], B_LL["per90"]
RR, BR = R_LL["sofascore_rates"], B_LL["sofascore_rates"]
RD, BD = OUT["derived_laliga_2627"]["Rodri"], OUT["derived_laliga_2627"]["Marc Bernal"]


def c01():
    p, dp = chart_paths(1, "never-together")
    rc.lineup_strip(strip, p, "TWO No. 6s, ZERO SHARED STARTS",
                    "Every Barça LaLiga and Champions League match: who started, who came on, who was missing",
                    SUB_ALL + " · minutes in each cell",
                    data={"chart": "lineup strip", "source": "data.json:lineups_2627_LaLiga_UCL.matches", "matches": strip,
                          "status_counts": OUT["lineups"]["status_counts"]}, data_path=dp,
                    note="Blue labels: Champions League. Minutes are per-match lineup minutes.")


def rows_dump(rows):
    return [{"metric": r[0], "Rodri": r[1], "Marc Bernal": r[2]} for r in rows]


def c02():
    p, dp = chart_paths(2, "phase-polars")
    rows = [("Accurate\npasses", RP["accuratePasses"], BP["accuratePasses"], "{:.1f}"),
            ("Opp-half\npasses", RP["accurateOppositionHalfPasses"], BP["accurateOppositionHalfPasses"], "{:.1f}"),
            ("Final-third\npasses", RP["accurateFinalThirdPasses"], BP["accurateFinalThirdPasses"], "{:.1f}"),
            ("Long balls\ncompleted", RP["accurateLongBalls"], BP["accurateLongBalls"], "{:.2f}"),
            ("Key passes", RP["keyPasses"], BP["keyPasses"], "{:.2f}"),
            ("Tackles", RP["tackles"], BP["tackles"], "{:.2f}"),
            ("Interceptions", RP["interceptions"], BP["interceptions"], "{:.2f}"),
            ("Recoveries", RP["ballRecovery"], BP["ballRecovery"], "{:.2f}"),
            ("Duels won", RP["totalDuelsWon"], BP["totalDuelsWon"], "{:.2f}"),
            ("Aerials won", RP["aerialDuelsWon"], BP["aerialDuelsWon"], "{:.2f}"),
            ("Touches per\npossession lost", RD["touches_per_loss"], BD["touches_per_loss"], "{:.1f}")]
    rc.twin_polars(rows, p, "TWO SHAPES OF No. 6", "Eleven per-90 measures, each axis scaled to the higher of the two players",
                   SUB_LL, data={"chart": "twin polars", "scale": "value / max(Rodri, Bernal) * 100 per axis",
                                 "source": "data.json:players.*.seasons['LaLiga 26/27'].per90; derived.json:derived_laliga_2627.touches_per_loss",
                                 "rows": [{"metric": r[0].replace("\n", " "), "Rodri": r[1], "Marc Bernal": r[2]} for r in rows]},
                   data_path=dp, note="Dashed grey outline: the other player. Values under each label are per 90 (touches per possession lost is a ratio).")


def c03():
    p, dp = chart_paths(3, "build-up")
    rows = [("Accurate passes", RP["accuratePasses"], BP["accuratePasses"], "{:.1f}"),
            ("Pass accuracy %", RR["accuratePassesPercentage"], BR["accuratePassesPercentage"], "{:.1f}"),
            ("Own-half pass accuracy %", R_LL["derived"]["ownHalfPassAcc_pct"], B_LL["derived"]["ownHalfPassAcc_pct"], "{:.1f}"),
            ("Touches", RP["touches"], BP["touches"], "{:.1f}"),
            ("Long balls completed", RP["accurateLongBalls"], BP["accurateLongBalls"], "{:.2f}"),
            ("Long-ball accuracy %", RR["accurateLongBallsPercentage"], BR["accurateLongBallsPercentage"], "{:.1f}"),
            ("Chipped passes completed", RP["accurateChippedPasses"], BP["accurateChippedPasses"], "{:.2f}")]
    rc.paired_bars(rows, p, "CIRCULATION: THE VOLUME GAP", "Build-up and ball circulation", SUB_LL,
                   data={"chart": "paired bars", "source": "data.json:players.*.seasons['LaLiga 26/27'] per90 / sofascore_rates / derived",
                         "rows": rows_dump(rows)}, data_path=dp,
                   note="Percentages are shares of attempts; everything else is per 90.")


def c04():
    p, dp = chart_paths(4, "progression")
    rows = [("Accurate opp-half passes", RP["accurateOppositionHalfPasses"], BP["accurateOppositionHalfPasses"], "{:.1f}"),
            ("Opp-half pass accuracy %", R_LL["derived"]["oppHalfPassAcc_pct"], B_LL["derived"]["oppHalfPassAcc_pct"], "{:.1f}"),
            ("Accurate final-third passes", RP["accurateFinalThirdPasses"], BP["accurateFinalThirdPasses"], "{:.1f}"),
            ("Key passes", RP["keyPasses"], BP["keyPasses"], "{:.2f}"),
            ("Expected assists (xA)", RP["expectedAssists"], BP["expectedAssists"], "{:.2f}"),
            ("Big chances created", RP["bigChancesCreated"], BP["bigChancesCreated"], "{:.2f}"),
            ("Successful dribbles", RP["successfulDribbles"], BP["successfulDribbles"], "{:.2f}")]
    rc.paired_bars(rows, p, "PROGRESSION AND CHANCE CREATION", "Moving the ball up the pitch, and what comes of it",
                   SUB_LL, data={"chart": "paired bars", "source": "data.json:players.*.seasons['LaLiga 26/27']",
                                 "rows": rows_dump(rows)}, data_path=dp,
                   note="Per 90 except the accuracy row. Season totals: key passes 14 v 9, big chances created 3 v 1.")


def c05():
    p, dp = chart_paths(5, "defending")
    rows = [("Tackles", RP["tackles"], BP["tackles"], "{:.2f}"),
            ("Tackles won %", RR["tacklesWonPercentage"], BR["tacklesWonPercentage"], "{:.1f}"),
            ("Interceptions", RP["interceptions"], BP["interceptions"], "{:.2f}"),
            ("Tackles + interceptions", R_LL["derived"]["tacklesPlusInterceptions_per90"], B_LL["derived"]["tacklesPlusInterceptions_per90"], "{:.2f}"),
            ("Ball recoveries", RP["ballRecovery"], BP["ballRecovery"], "{:.2f}"),
            ("Defensive contributions", RP["defensiveContributions"], BP["defensiveContributions"], "{:.2f}"),
            ("Clearances", RP["clearances"], BP["clearances"], "{:.2f}"),
            ("Possession won, att. third", RP["possessionWonAttThird"], BP["possessionWonAttThird"], "{:.2f}")]
    rc.paired_bars(rows, p, "DEFENDING AND RECOVERIES", "Winning the ball back", SUB_LL,
                   data={"chart": "paired bars", "source": "data.json:players.*.seasons['LaLiga 26/27']",
                         "rows": rows_dump(rows)}, data_path=dp,
                   note="Per 90 except tackles won %. Season totals: tackles 28 v 21, recoveries 67 v 31. 8 of Bernal's 21 tackles came v Elche.")


def c06():
    p, dp = chart_paths(6, "duels")
    rows = [("Duels won", RP["totalDuelsWon"], BP["totalDuelsWon"], "{:.2f}"),
            ("Duels won %", RR["totalDuelsWonPercentage"], BR["totalDuelsWonPercentage"], "{:.1f}"),
            ("Ground duels won %", RR["groundDuelsWonPercentage"], BR["groundDuelsWonPercentage"], "{:.1f}"),
            ("Aerial duels won", RP["aerialDuelsWon"], BP["aerialDuelsWon"], "{:.2f}"),
            ("Aerial duels won %", RR["aerialDuelsWonPercentage"], BR["aerialDuelsWonPercentage"], "{:.1f}"),
            ("Dribbled past", RP["dribbledPast"], BP["dribbledPast"], "{:.2f}"),
            ("Fouls committed", RP["fouls"], BP["fouls"], "{:.2f}")]
    rc.paired_bars(rows, p, "DUELS AND AERIALS", "Volume against success rate", SUB_LL,
                   data={"chart": "paired bars", "source": "data.json:players.*.seasons['LaLiga 26/27']",
                         "rows": rows_dump(rows)}, data_path=dp,
                   note="Aerial duels contested in the season: Rodri 14 (won 11), Bernal 15 (won 9). Lower is better for the last two rows.")


def c07():
    p, dp = chart_paths(7, "ball-security")
    rows = [("Possession lost per 90", RP["possessionLost"], BP["possessionLost"], "{:.2f}"),
            ("Possession lost per 100 touches", RD["lost_per100_touches"], BD["lost_per100_touches"], "{:.2f}"),
            ("Dispossessed per 90", RP["dispossessed"], BP["dispossessed"], "{:.2f}"),
            ("Opp-half passes misplaced per 90", r2((R_LL["totals"]["totalOppositionHalfPasses"] - R_LL["totals"]["accurateOppositionHalfPasses"]) * 90 / R_LL["minutes"]),
             r2((B_LL["totals"]["totalOppositionHalfPasses"] - B_LL["totals"]["accurateOppositionHalfPasses"]) * 90 / B_LL["minutes"]), "{:.2f}"),
            ("Errors leading to a shot (total)", R_LL["totals"]["errorLeadToShot"], B_LL["totals"]["errorLeadToShot"], "{:.0f}"),
            ("Errors leading to a goal (total)", R_LL["totals"]["errorLeadToGoal"], B_LL["totals"]["errorLeadToGoal"], "{:.0f}")]
    rc.paired_bars(rows, p, "BALL SECURITY", "How often the ball goes the wrong way · lower is better on every row",
                   "LaLiga 2026/27 to 12 Dec · Rodri 927 min, Bernal 570 min · unit in each row label",
                   data={"chart": "paired bars", "formulas": {"lost_per100_touches": "possessionLost / touches * 100",
                                                              "misplaced_opp_half_p90": "(totalOppositionHalfPasses - accurateOppositionHalfPasses) * 90 / minutes, from unrounded totals"},
                         "source": "data.json:players.*.seasons['LaLiga 26/27']; derived.json:derived_laliga_2627",
                         "rows": rows_dump(rows)}, data_path=dp,
                   note="Rows are per 90, per 100 touches or season totals, as labelled.")


def c08():
    p, dp = chart_paths(8, "squad-pizzas")
    met = []
    for lbl, k, f in PZ:
        met.append((lbl, rc.hu(f.replace("%", ""), setval("Rodri", k)) + ("%" if "%" in f else ""), pct("Rodri", k),
                    rc.hu(f.replace("%", ""), setval("Marc Bernal", k)) + ("%" if "%" in f else ""), pct("Marc Bernal", k)))
    rc.pizza_pair(met, p, "AGAINST THEIR OWN DRESSING ROOM",
                  "Percentile within Barça's six midfield-capable players with 450+ LaLiga minutes",
                  "LaLiga 2026/27 to 12 Dec · per 90 · Rodri 927 min, Bernal 570 min · a Barça squad set, not a league ranking",
                  data={"chart": "pizza pair", "source": "data.json:barca_midfield_context_laliga_2627",
                        **OUT["percentiles_barca_set"]}, data_path=dp,
                  note="Set: Pedri, Rodri, Dani Olmo, Eric García, Marc Bernal, Fermín López. Six players, so each step is 20 points. (inv.) = lower is better.")


def c09():
    p, dp = chart_paths(9, "touch-maps")
    def zr(h):
        return [("By depth", None), ("Final third", h["final_third"]), ("Middle third", h["middle_third"]),
                ("Own third", h["own_third"]), ("", None), ("Width", None), ("Central lane", h["central_lane"])]
    rc.twin_heatmaps([("Rodri", R_PTS, zr(R_HM)), ("Marc Bernal", B_PTS, zr(B_HM))], p,
                     "WHERE THE BALL FINDS THEM", "Season heatmap points: where their on-ball actions were recorded",
                     f"LaLiga 2026/27 to 12 Dec · Rodri {R_HM['matches']} matches, 927 min · Bernal {B_HM['matches']} matches, 570 min",
                     data={"chart": "twin heatmaps", "source": "raw/rodri-lastmatches-heatmap.json, raw/bernal-lastmatches-heatmap.json (seasonHeatmap.points)",
                           "summary": {k: {kk: vv for kk, vv in v.items() if kk not in ("left_lane", "right_lane", "convention")} for k, v in OUT["heatmap"].items()},
                           "note": "left/right lane shares dropped: lane orientation not verified", "transform": "X=(100-y)*68/100, Y=x*105/100; gaussian smoothing bw 5 m; each map scaled to its own peak"},
                     data_path=dp,
                     note=f"Heatmap points weighted by count (Rodri {R_HM['weight']}, Bernal {B_HM['weight']}); shares by weight; central lane = middle third of the width; each map scaled to its own peak.")


def c10():
    p, dp = chart_paths(10, "form")
    labels = [s["label"] for s in strip]
    avgs = {"Rodri": R_LL["sofascore_rates"]["rating"], "Marc Bernal": B_LL["sofascore_rates"]["rating"]}
    rc.form_line(labels, RAT, avgs, p, "MATCH BY MATCH", "Rating in every LaLiga and Champions League appearance",
                 "LaLiga and Champions League 2026/27 to 12 Dec · Rodri 19 appearances, Bernal 17",
                 data={"chart": "form line", "source": "data.json:lineups_2627_LaLiga_UCL.matches[*].{Rodri,Marc Bernal}.rating; season averages data.json sofascore_rates.rating",
                       "series": {k: [{"match": labels[i], "rating": r, "started": st, "comp": c} for i, r, st, c in v] for k, v in RAT.items()},
                       "laliga_average": avgs, "summary": OUT["ratings"]}, data_path=dp,
                 note="Gaps: not in the matchday squad or an unused substitute. Ratings from short cameos rest on few actions.")


def c11():
    p, dp = chart_paths(11, "swaps-overlaps")
    rows = [(x["label"], x["rodri_alone"], x["together_est"], x["bernal_alone"], x["confirmed_by_incidents"], x["starter"]) for x in shared]
    rc.overlap_bars(rows, p, "SWAPPED MORE THAN PAIRED", "The 14 matches both played: minutes apart and minutes together",
                    "LaLiga and Champions League 2026/27 to 12 Dec · minutes from match lineups · not a timeline of exact substitutions",
                    data={"chart": "stacked bars", "formula": OUT["formulas"]["overlap_est"], "rows": shared,
                          "incident_confirmations": {str(k): v for k, v in confirmed.items()}}, data_path=dp,
                    note="Together = Rodri's minutes + Bernal's minutes - 90 (an estimate; stoppage time ignored). * substitution time confirmed by match events.")


def c12():
    p, dp = chart_paths(12, "year-on-year")
    def rows(nm):
        return [(x["metric"], x["old"], x["new"], f) for x, (m, kind, k, f) in zip(OUT["yoy"][nm], YOY_KEYS)]
    rc.yoy_panels([("Marc Bernal", "Marc Bernal", "LaLiga 25/26, 795 min", "LaLiga 26/27, 570 min", rows("Marc Bernal")),
                   ("Rodri", "Rodri", "Premier League 25/26, 1,513 min", "LaLiga 26/27, 927 min", rows("Rodri"))],
                  p, "LAST SEASON TO THIS ONE", "Bernal's year in LaLiga; Rodri from Manchester City to Barcelona",
                  "Per 90 unless a percentage · 2025/26 full season v LaLiga 2026/27 to 12 Dec · different leagues for Rodri",
                  data={"chart": "year on year", "source": "data.json:players.*.seasons (LaLiga 25/26, Premier League 25/26 (Man City), LaLiga 26/27)",
                        "yoy": OUT["yoy"]}, data_path=dp,
                  note=("Each row scaled to the higher of its two values. Aerials contested: Bernal 31 then 15; Rodri 50 then 14. "
                        "Bernal's 26/27 tackles without Elche: 2.39 per 90. "
                        "Rodri's panel crosses leagues: context only."))


if __name__ == "__main__":
    which = sys.argv[1:] or [f"c{i:02d}" for i in range(1, 13)]
    for w in which:
        globals()[w]()
        print("ok", w)
