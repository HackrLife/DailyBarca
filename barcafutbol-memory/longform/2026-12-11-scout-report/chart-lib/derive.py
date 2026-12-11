"""Scout report 11 Dec 2026: every derived number, computed from raw/ only.

Raw = Sofascore pulls via Apify, saved as returned (see raw/runs.md).
Formulas (written into derived.json and each chart-data JSON):
  per90(x)        = x * 90 / minutesPlayed
  np_goals_p90    = (goals - penaltyGoals) * 90 / minutesPlayed
  percentile      = (pool members below + 0.5 * pool members tied, self excluded) / (n - 1) * 100
                    within the named pool; for "lower is better" metrics the sign is flipped first
  physical per 90 = kilometersCoveredPer90 / numberOfSprintsPer90 / metersCoveredHighSpeedRunningPer90
                    as given in raw (the provider's own per-90 over tracked minutes)
  age             = the 'age' field as given in raw (pulled 10 Dec 2026)
Writes ../derived.json.
"""
import glob
import json
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "raw")


def j(name):
    with open(os.path.join(RAW, name), encoding="utf-8") as fh:
        return json.load(fh)


def r(v, n=2):
    """ROUND_HALF_UP on the decimal repr (Python round() is half-to-even)."""
    if v is None:
        return None
    from decimal import Decimal, ROUND_HALF_UP
    return float(Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def p90(v, m):
    return v * 90 / m


VB = 1413536
JESUS = 794839
RAPH = 831005
SHORT = [1413536, 1188191, 1394411, 1489193, 1177167]   # pick first, then Diakité, Ngoura, Stepanov, Tresoldi

# ── league map (team id -> league) ───────────────────────────────────────────
LEAGUE_SHORT = {37: "Eredivisie", 238: "Primeira Liga", 38: "Belgian Pro League", 45: "Austrian Bundesliga",
                215: "Swiss Super League", 39: "Danish Superliga"}
team_league = {}
for it in j("feeder-leagues-teams.json")["items"]:
    for t in it["teams"]:
        tid = t["id"] if isinstance(t, dict) else t
        team_league[tid] = (it["id"], LEAGUE_SHORT[it["id"]], it["seasonYear"])

# ── the pool ─────────────────────────────────────────────────────────────────
files = sorted(glob.glob(os.path.join(RAW, "*-teamstats-*.json")))
pool = {}
teams_read = set()
for f in files:
    for it in json.load(open(f, encoding="utf-8"))["items"]:
        teams_read.add(it["id"])
        for p in it["playerStatistics"]:
            pl, st = p["player"], p["statistics"]
            pos = pl.get("positionsDetailed")
            is_st = (pos and "ST" in pos) or (not pos and pl.get("position") == "F")
            m = st.get("minutesPlayed", 0) or 0
            if not is_st or m < 600:
                continue
            lg = team_league[it["id"]]
            row = {
                "id": pl["id"], "name": pl["name"], "team": it["name"], "teamId": it["id"],
                "league": lg[1], "tournamentId": lg[0], "season": lg[2],
                "src": f"raw/{os.path.basename(f)}:items[id={it['id']}].playerStatistics[player.id={pl['id']}].statistics",
                "minutes": m, "apps": st.get("appearances"), "goals": st["goals"], "penaltyGoals": st.get("penaltyGoals", 0),
                "xG": st.get("expectedGoals", 0) or 0, "xA": st.get("expectedAssists", 0) or 0,
                "shots": st.get("totalShots", 0),
            }
            g = lambda k: st.get(k, 0) or 0
            row.update({
                "np_goals_p90": p90(row["goals"] - row["penaltyGoals"], m),
                "xG_p90": p90(row["xG"], m),
                "shots_p90": p90(g("totalShots"), m),
                "xA_p90": p90(row["xA"], m),
                "keyPasses_p90": p90(g("keyPasses"), m),
                "touchesInOppBox_p90": p90(g("touchesInOppBox"), m),
                "possWonAttThird_p90": p90(g("possessionWonAttThird"), m),
                "ballRecovery_p90": p90(g("ballRecovery"), m),
                "dispossessed_p90": p90(g("dispossessed"), m),
                "possessionLost_p90": p90(g("possessionLost"), m),
                "unsuccessfulTouches_p90": p90(g("unsuccessfulTouches"), m),
                "bigChancesMissed_p90": p90(g("bigChancesMissed"), m),
                "successfulDribbles_p90": p90(g("successfulDribbles"), m),
                "aerialWonPct": g("aerialDuelsWonPercentage"),
                "aerialDuelsWon": g("aerialDuelsWon"), "aerialLost": g("aerialLost"),
                "groundWonPct": g("groundDuelsWonPercentage"),
                "passPct": g("accuratePassesPercentage"),
                "rating": g("rating"),
                "km_p90": g("kilometersCoveredPer90"),
                "sprints_p90": g("numberOfSprintsPer90"),
                "hsr_m_p90": g("metersCoveredHighSpeedRunningPer90"),
            })
            pool[(pl["id"], it["id"])] = row
POOL = list(pool.values())
N = len(POOL)

# ── ages / values / contracts (pulled for the 77 who cleared the output bar) ─
prof = {}
for name in ("candidates-profile-26.json", "agecheck-51-o0-l25.json", "agecheck-51-o25-l26.json"):
    for it in j(name)["items"]:
        prof[it["id"]] = {"age": it.get("age"), "dob": it.get("dateOfBirth"), "value": it.get("marketValue"),
                          "contract": it.get("contractUntil"), "src": f"raw/{name}:items[id={it['id']}]"}
for row in POOL:
    pr = prof.get(row["id"])
    row["age"] = pr["age"] if pr else None
    row["value"] = pr["value"] if pr else None
    row["contract"] = pr["contract"] if pr else None
    row["age_src"] = pr["src"] if pr else None

bar = [x for x in POOL if x["xG_p90"] >= 0.40 or x["np_goals_p90"] >= 0.50]
band = [x for x in POOL if x["age"] is not None and 18 <= x["age"] <= 23]
not_checked = [x for x in POOL if x["age"] is None]


def pct(row, key, pool=POOL, invert=False):
    v = row[key] * (-1 if invert else 1)
    others = [q[key] * (-1 if invert else 1) for q in pool if q is not row]
    below = sum(1 for o in others if o < v - 1e-12)
    tied = sum(1 for o in others if abs(o - v) <= 1e-12)
    return (below + 0.5 * tied) / len(others) * 100


def rank(row, key, pool, desc=True):
    vals = sorted(pool, key=lambda q: -q[key] if desc else q[key])
    return [q is row for q in vals].index(True) + 1


byid = {x["id"]: x for x in POOL}
vb = byid[VB]

PIZZA = [("np_goals_p90", False), ("xG_p90", False), ("shots_p90", False), ("touchesInOppBox_p90", False),
         ("xA_p90", False), ("keyPasses_p90", False), ("passPct", False), ("possWonAttThird_p90", False),
         ("ballRecovery_p90", False), ("groundWonPct", False), ("aerialWonPct", False), ("rating", False)]
RISK = [("aerialWonPct", False), ("groundWonPct", False), ("unsuccessfulTouches_p90", True),
        ("dispossessed_p90", True), ("possessionLost_p90", True), ("bigChancesMissed_p90", True),
        ("keyPasses_p90", False)]
ENGINE = [("km_p90", False), ("sprints_p90", False), ("hsr_m_p90", False)]

D = {"formulas": __doc__.split("Formulas")[1].split("Writes")[0].strip(),
     "pool": {"n": N, "teams_read": len(teams_read),
              "by_league": {lg: sum(1 for x in POOL if x["league"] == lg) for lg in LEAGUE_SHORT.values()},
              "cleared_output_bar": len(bar), "age_checked": sum(1 for x in POOL if x["age"] is not None),
              "age_band_18_23": len(band), "not_age_checked": len(not_checked),
              "output_bar": "xG_p90 >= 0.40 or np_goals_p90 >= 0.50",
              "median": {}}}
for key in ["xG_p90", "np_goals_p90", "ballRecovery_p90", "possWonAttThird_p90", "km_p90", "sprints_p90",
            "shots_p90", "aerialWonPct"]:
    vals = sorted(x[key] for x in POOL)
    D["pool"]["median"][key] = r((vals[N // 2] + vals[(N - 1) // 2]) / 2, 3)

D["vb_pool_pct"] = {k: r(pct(vb, k, invert=inv), 1) for k, inv in PIZZA + RISK + ENGINE}
D["vb_pool_rank"] = {k: rank(vb, k, POOL, desc=not inv) for k, inv in PIZZA + RISK + ENGINE}
D["vb_band_rank"] = {k: rank(vb, k, band, desc=not inv) for k, inv in PIZZA + RISK + ENGINE}
D["vb_pool_row"] = {k: (r(v, 3) if isinstance(v, float) else v) for k, v in vb.items()}

ered = [x for x in POOL if x["league"] == "Eredivisie"]
D["eredivisie_strikers"] = {"n": len(ered),
                            "vb_rank": {k: rank(vb, k, ered) for k in ["xG_p90", "shots_p90", "ballRecovery_p90",
                                                                       "possWonAttThird_p90", "km_p90", "sprints_p90"]}}

# shortlist rows
SL = []
for pid in SHORT:
    x = byid[pid]
    SL.append({k: (r(v, 3) if isinstance(v, float) else v) for k, v in x.items()})
    SL[-1]["pool_pct"] = {k: r(pct(x, k, invert=inv), 1) for k, inv in PIZZA}
D["shortlist"] = SL

# age band table
D["age_band"] = sorted([{k: (r(v, 3) if isinstance(v, float) else v) for k, v in x.items()} for x in band],
                       key=lambda q: -q["xG_p90"])

# ── van Bergen profile / season / career / ratings / heatmap ─────────────────
prof6 = {x["id"]: x for x in j("shortlist-profile-attributes-seasonStatistics.json")["items"]}
P = prof6[VB]
S = P["seasonStatistics"]["statistics"]
D["vb_profile"] = {k: P.get(k) for k in ["id", "name", "age", "dateOfBirth", "height", "preferredFoot", "positions",
                                          "marketValue", "contractUntil", "strengths", "weaknesses"]}
D["vb_profile"]["team"] = P["team"]["name"] if isinstance(P["team"], dict) else P["team"]
D["vb_profile"]["attributes_now"] = P["attributes"]["playerAttributeOverviews"][0]
D["vb_profile"]["attributes_all"] = P["attributes"]["playerAttributeOverviews"]
D["vb_profile"]["attributes_avg_forward"] = P["attributes"]["averageAttributeOverviews"][0]
D["vb_season"] = {"season": P["seasonStatistics"]["season"], **{k: S[k] for k in [
    "appearances", "matchesStarted", "minutesPlayed", "goals", "penaltyGoals", "penaltiesTaken", "assists", "expectedGoals",
    "expectedAssists", "expectedGoalsOnTarget", "totalShots", "shotsOnTarget", "shotsOffTarget", "blockedShots",
    "shotsFromInsideTheBox", "shotsFromOutsideTheBox", "goalsFromInsideTheBox", "goalsFromOutsideTheBox", "leftFootGoals",
    "rightFootGoals", "headedGoals", "bigChancesMissed", "bigChancesCreated", "hitWoodwork", "keyPasses",
    "accuratePassesPercentage", "touchesInOppBox", "possessionWonAttThird", "ballRecovery", "tackles", "tacklesWon",
    "aerialDuelsWon", "aerialLost", "aerialDuelsWonPercentage", "groundDuelsWonPercentage", "dispossessed",
    "unsuccessfulTouches", "possessionLost", "successfulDribbles", "totalContest", "wasFouled", "offsides", "rating",
    "totwAppearances", "kilometersCovered", "kilometersCoveredPer90", "numberOfSprintsPer90", "topSpeed",
    "metersCoveredHighSpeedRunningPer90", "goalConversionPercentage"]}}
D["vb_season"]["tracked_minutes_implied"] = r(S["kilometersCovered"] / S["kilometersCoveredPer90"] * 90, 0)
D["vb_season"]["np_goals"] = S["goals"] - S["penaltyGoals"]
D["vb_season"]["goals_minus_xG"] = r(S["goals"] - S["expectedGoals"], 2)
D["vb_season"]["xGOT_minus_xG"] = r(S["expectedGoalsOnTarget"] - S["expectedGoals"], 2)
D["vb_season"]["xG_per_shot"] = r(S["expectedGoals"] / S["totalShots"], 3)
D["vb_season"]["on_target_share"] = r(S["shotsOnTarget"] / S["totalShots"] * 100, 1)
D["vb_season"]["aerials_total"] = S["aerialDuelsWon"] + S["aerialLost"]
D["vb_season"]["split_home_away"] = {k: {kk: P["seasonStatistics"]["splits"][k].get(kk) for kk in
                                         ["appearances", "minutesPlayed", "goals", "expectedGoals", "rating"]}
                                     for k in ("home", "away")}

cr = j("player-1413536-career-ratings-lastMatches.json")["items"][0]
car = []
for c in cr["careerStatistics"]:
    st = c["statistics"]
    car.append({"season": c.get("year"), "competition": c["uniqueTournament"]["name"], "team": c["team"]["name"],
                **{k: st.get(k) for k in ["appearances", "minutesPlayed", "goals", "penaltyGoals", "assists",
                                          "expectedGoals", "expectedAssists", "totalShots", "rating"]}})
D["vb_career"] = car
seasons = []
for s in ("24/25", "25/26", "26/27"):
    c = [x for x in car if x["season"] == s and x["competition"] == "VriendenLoterij Eredivisie"][0]
    m = c["minutesPlayed"]
    seasons.append({"season": s, "minutes": m, "apps": c["appearances"], "goals": c["goals"],
                    "penaltyGoals": c["penaltyGoals"], "xG": c["expectedGoals"], "shots": c["totalShots"],
                    "rating": c["rating"],
                    "xG_p90": r(p90(c["expectedGoals"], m), 3), "np_goals_p90": r(p90(c["goals"] - c["penaltyGoals"], m), 3),
                    "shots_p90": r(p90(c["totalShots"], m), 3), "goals_minus_xG": r(c["goals"] - c["expectedGoals"], 2)})
D["vb_eredivisie_seasons"] = seasons
D["vb_eerste_2324"] = [x for x in car if x["season"] == "23/24" and x["competition"] == "Eerste Divisie"][0]

rat = []
for x in sorted(cr["seasonRatings"], key=lambda q: q["startTimestamp"]):
    e = x["event"]
    gro_home = e["homeTeam"]["id"] == 2951
    gf = e["homeScore"]["current"] if gro_home else e["awayScore"]["current"]
    ga = e["awayScore"]["current"] if gro_home else e["homeScore"]["current"]
    rat.append({"eventId": e["id"], "date": datetime.fromtimestamp(x["startTimestamp"], timezone.utc).strftime("%Y-%m-%d"),
                "round": e["roundInfo"]["round"], "opponent": x["opponent"]["name"],
                "opp_short": x["opponent"].get("nameCode") or x["opponent"].get("shortName"),
                "home": x["isHome"], "gf": gf, "ga": ga, "res": "W" if gf > ga else ("D" if gf == ga else "L"),
                "rating": x["rating"]})
D["vb_ratings"] = rat
D["vb_ratings_mean"] = r(sum(x["rating"] for x in rat) / len(rat), 3)
D["groningen_record_in_his_games"] = {k: sum(1 for x in rat if x["res"] == k) for k in "WDL"}
D["groningen_gf_ga_in_his_games"] = [sum(x["gf"] for x in rat), sum(x["ga"] for x in rat)]

hm = {}
for name in ("shortlist-heatmap-o0-l3.json", "shortlist-heatmap-o3-l3.json"):
    for it in j(name)["items"]:
        hm[it["id"]] = {"points": it["seasonHeatmap"]["points"], "matches": it["seasonHeatmap"]["matches"], "src": f"raw/{name}"}


def zone_share(points):
    tot = sum(p["count"] for p in points)
    fin = sum(p["count"] for p in points if p["x"] >= 66.7)
    own = sum(p["count"] for p in points if p["x"] < 50)
    box = sum(p["count"] for p in points if p["x"] >= 83 and 21 <= p["y"] <= 79)
    return {"points": tot, "final_third_pct": r(fin / tot * 100, 1), "own_half_pct": r(own / tot * 100, 1),
            "box_approx_pct": r(box / tot * 100, 1)}


D["heatmap"] = {pid: {"matches": hm[pid]["matches"], **zone_share(hm[pid]["points"]), "src": hm[pid]["src"]}
                for pid in (VB, JESUS)}
D["heatmap_zone_defs"] = "x>=66.7 final third; x<50 own half; box approx x>=83 and 21<=y<=79 (heatmap grid 0-100)"

# ── Barça: the need ──────────────────────────────────────────────────────────
squad = j("team-2817-squad.json")["items"][0]["squad"]
lal = {p["player"]["id"]: p for p in j("team-2817-playerStatistics-laliga.json")["items"][0]["playerStatistics"]}
ref = datetime(2026, 12, 11, tzinfo=timezone.utc)
need = []
for s in squad:
    pl = s["player"]
    pos = pl.get("positionsDetailed") or []
    if "ST" not in pos:
        continue
    dob = datetime.fromtimestamp(pl["dateOfBirthTimestamp"], timezone.utc)
    age = ref.year - dob.year - ((ref.month, ref.day) < (dob.month, dob.day))
    st = lal.get(pl["id"], {}).get("statistics", {})
    need.append({"id": pl["id"], "name": pl["name"], "positionsDetailed": pos, "dob": dob.strftime("%Y-%m-%d"),
                 "age_on_2026_12_11": age,
                 "contractUntil": datetime.fromtimestamp(pl["contractUntilTimestamp"], timezone.utc).strftime("%Y-%m-%d") if pl.get("contractUntilTimestamp") else None,
                 "marketValue": pl.get("proposedMarketValueRaw", {}).get("value") if isinstance(pl.get("proposedMarketValueRaw"), dict) else pl.get("proposedMarketValueRaw"),
                 "laliga_minutes": st.get("minutesPlayed", 0), "laliga_apps": st.get("appearances", 0),
                 "laliga_starts": st.get("matchesStarted", 0), "laliga_goals": st.get("goals", 0),
                 "laliga_penaltyGoals": st.get("penaltyGoals", 0), "laliga_xG": r(st.get("expectedGoals", 0) or 0, 2)})
D["barca_st_listed"] = need
team_goals = sum(p["statistics"].get("goals", 0) for p in lal.values())
D["barca_laliga_goals_by_players"] = team_goals
D["raphinha_share_of_player_goals_pct"] = r(lal[RAPH]["statistics"]["goals"] / team_goals * 100, 1)
D["barca_max_player_laliga_minutes"] = max(p["statistics"].get("minutesPlayed", 0) for p in lal.values())


def inc_row(st):
    m = st["minutesPlayed"]
    g = lambda k: st.get(k, 0) or 0
    return {"minutes": m, "goals": g("goals"), "penaltyGoals": g("penaltyGoals"), "xG": r(g("expectedGoals"), 2),
            "np_goals_p90": r(p90(g("goals") - g("penaltyGoals"), m), 6), "xG_p90": r(p90(g("expectedGoals"), m), 6),
            "shots_p90": r(p90(g("totalShots"), m), 6), "xA_p90": r(p90(g("expectedAssists"), m), 6),
            "keyPasses_p90": r(p90(g("keyPasses"), m), 6), "touchesInOppBox_p90": r(p90(g("touchesInOppBox"), m), 6),
            "possWonAttThird_p90": r(p90(g("possessionWonAttThird"), m), 6),
            "ballRecovery_p90": r(p90(g("ballRecovery"), m), 6), "aerialWonPct": r(g("aerialDuelsWonPercentage"), 1),
            "aerialDuelsWon": g("aerialDuelsWon"), "aerialLost": g("aerialLost"),
            "groundWonPct": r(g("groundDuelsWonPercentage"), 1), "passPct": r(g("accuratePassesPercentage"), 1),
            "rating": r(g("rating"), 2), "km_p90": r(g("kilometersCoveredPer90"), 2),
            "sprints_p90": r(g("numberOfSprintsPer90"), 2)}


D["incumbents"] = {"Thom van Bergen": {**inc_row(S), "league": "Eredivisie 26/27", "src": "raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics"},
                   "Gabriel Jesus": {**inc_row(lal[JESUS]["statistics"]), "league": "LaLiga 26/27", "src": "raw/team-2817-playerStatistics-laliga.json:items[0].playerStatistics[player.id=794839].statistics"},
                   "Raphinha": {**inc_row(lal[RAPH]["statistics"]), "league": "LaLiga 26/27", "src": "raw/team-2817-playerStatistics-laliga.json:items[0].playerStatistics[player.id=831005].statistics"}}
D["jesus_profile"] = {k: prof6[JESUS].get(k) for k in ["age", "height", "marketValue", "contractUntil", "strengths", "weaknesses"]}
D["jesus_season_check"] = {"season": prof6[JESUS]["seasonStatistics"]["season"],
                           "minutes": prof6[JESUS]["seasonStatistics"]["statistics"]["minutesPlayed"]}
# self-audit: team-level row for van Bergen vs his own season statistics
D["audit_vb_teamlevel_vs_season"] = {"teamlevel_minutes": vb["minutes"], "season_minutes": S["minutesPlayed"],
                                     "teamlevel_xG": r(vb["xG"], 4), "season_xG": S["expectedGoals"],
                                     "match": vb["minutes"] == S["minutesPlayed"] and abs(vb["xG"] - S["expectedGoals"]) < 1e-6}
# shortlist profiles (height, foot, strengths)
D["shortlist_profiles"] = {prof6[pid]["name"]: {k: prof6[pid].get(k) for k in ["age", "height", "marketValue", "contractUntil", "strengths", "weaknesses"]}
                           for pid in SHORT}
# market value comparisons in the age band
D["band_value_rank_vb"] = rank(vb, "value", band)
D["band_values_sorted"] = sorted([(x["name"], x["value"]) for x in band], key=lambda q: -q[1])

# three Eredivisie seasons combined (goals vs xG) and share of Groningen's goals
D["vb_three_seasons_total"] = {"goals": sum(x["goals"] for x in seasons), "xG": r(sum(x["xG"] for x in seasons), 2),
                               "minutes": sum(x["minutes"] for x in seasons),
                               "goals_minus_xG": r(sum(x["goals"] for x in seasons) - sum(x["xG"] for x in seasons), 2),
                               "formula": "sum over 24/25, 25/26, 26/27 Eredivisie careerStatistics"}
gf = D["groningen_gf_ga_in_his_games"][0]
D["vb_share_of_groningen_goals_in_his_games"] = {"goals_pct": r(S["goals"] / gf * 100, 1),
                                                 "goals_plus_assists_pct": r((S["goals"] + S["assists"]) / gf * 100, 1),
                                                 "formula": "goals (or goals+assists) / Groningen goals in the 15 matches he played"}
D["only_striker_xg060_rec350"] = [x["name"] for x in POOL if x["xG_p90"] >= 0.60 and x["ballRecovery_p90"] >= 3.50]
D["band_more_xg_and_cheaper_than_vb"] = [x["name"] for x in band if x["xG_p90"] > vb["xG_p90"] and x["value"] < vb["value"]]
D["band_more_xg_than_vb"] = [(x["name"], r(x["xG_p90"], 2), x["minutes"], x["value"]) for x in band if x["xG_p90"] > vb["xG_p90"]]

with open(os.path.join(ROOT, "derived.json"), "w", encoding="utf-8") as fh:
    json.dump(D, fh, indent=1, ensure_ascii=False, default=str)

if __name__ == "__main__":
    print("pool", N, D["pool"]["by_league"], "bar", len(bar), "checked", D["pool"]["age_checked"], "band", len(band))
    print("vb pct", D["vb_pool_pct"])
    print("vb pool rank", D["vb_pool_rank"])
    print("vb band rank", D["vb_band_rank"])
    print("ered", D["eredivisie_strikers"])
    print("audit", D["audit_vb_teamlevel_vs_season"])
    print("need", json.dumps(D["barca_st_listed"], ensure_ascii=False))
    print("goals", team_goals, D["raphinha_share_of_player_goals_pct"])
    print("inc", json.dumps(D["incumbents"], ensure_ascii=False, indent=0))
    print("seasons", D["vb_eredivisie_seasons"])
    print("heat", D["heatmap"])
    print("medians", D["pool"]["median"])
    print("record", D["groningen_record_in_his_games"], D["groningen_gf_ga_in_his_games"], D["vb_ratings_mean"])
    for s in SL:
        print(s["name"], s["age"], s["minutes"], s["value"], s["pool_pct"])
    print(D["band_value_rank_vb"], D["band_values_sorted"][:8])
