# Handover: Fermín López profile (Wed 9 Dec 2026, Sydney)

**Status:** written, charted, checked, Gemini-polished and reconciled. Not committed, not uploaded, nothing published (orchestrator's job).

## Deliverables (this folder)
- `final.md` (verified, post-Gemini), `fermin-lopez-profile.html` (Ghost fragment: h2/p/figure, no h1, no standfirst in body), `fermin-lopez-profile.md` (frontmatter: title, subtitle, meta_title, meta_description, slug, tags). HTML and MD plain text are identical (diffed).
- `draft.md` (with `<!-- src: -->` trace on every number), `verified_clean.md`, `reconcile.md`.
- `charts/01-…12-*.png` (300 dpi, solid #0d1117, credit "Dev Das · BarcaFutbol · @HackrLife", "Data: Sofascore" small #3a3a3a); `chart-data/01-…12-*.json`; code `chart-lib/build.py` + `chart-lib/fl_charts.py`; `derived.json`.
- Checks: `check-a.md`, `check-b.md`, `check-a-final.md`; script `checks/checker_a.py` and its outputs.

## Headline / standfirst
Fermín López has 14 goal involvements in 934 LaLiga minutes. The chances behind them say Barca's No. 7 is very good, and running hot
Eight goals, six assists, a 9.6 against Alavés and the opener against Manchester City — the season of a No. 10 who lives in the right half-space, measured against his own dressing room and audited honestly
~2,930 words including headline, standfirst and captions. 12 charts.

## Matches used (Sofascore links with #id)
- Barcelona 6-1 Alavés, 31 Oct 2026, LaLiga r11: https://www.sofascore.com/football/match/deportivo-alaves-fc-barcelona/rgbsKhb#id:16421091
- Barcelona 2-1 Man City, 8 Dec 2026, UCL (one paragraph, from matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/data.json): https://www.sofascore.com/football/match/fc-barcelona-manchester-city/rsrgb#id:16938782
- Player: https://www.sofascore.com/football/player/fermin-lopez/1153270

## New raw pulls this run (logged in raw/runs.md)
- `raw/barca-squad-season-stats.json` (run u0hv5vEKyC5K3bBbU): 11 Barça players, LaLiga 26/27 season stats, for the comparison set (9 with 450+ min; Gavi 261, de Jong 298 excluded).
- `raw/match-16421091-incidents.json` (run cAzrLwb5ZhygRrsNX): Alavés incidents.
- Orientation check only, not saved (run FfkgLV2tizWsb5tbY): Lamine heatmap, to confirm low y = right flank.
- Both saved files were copied verbatim from get-dataset-items output (api.apify.com is blocked from the shell).

## Gate: IMPORTANT
The Agent tool was not available in this writer session, so the two checkers could not be launched as independent sub-agents. Check A was run as an independent raw-only script (159/159 PASS on draft and on final); Check B was a writer review with PNGs opened. 4 data errors and 13 analysis/visual errors were found and fixed in round 1; round 2 clean. **Run independent Checker A and B agents before publishing.**

## Data gaps
- No LaLiga-wide percentile set (playerStatistics item over 256 KB); pizza is against the Barça squad, stated plainly.
- No per-match minutes or per-match stats beyond Alavés; no City heatmap.
- All sweep items unverified (WebFetch blocked for 3cat.cat and es.ara.cat): no direct quotes used; injury, shirt number, Ara interview, SPORT report, red card circumstances, ban, appeal and Flick remarks are paraphrased with attribution. To allow verification: 3cat.cat, ara.cat, fcbarcelona.com.
- City paragraph cites the parallel scrape's data.json, not a raw file of this folder.

## Suggested Ghost fields
Tags: Player Profiles (primary), Fermín López, FC Barcelona, LaLiga, Analysis · slug `fermin-lopez-profile-barcelona-no-7-2026-27` · meta_title and meta_description in the .md frontmatter.

## Update after independent checks (9 Dec)
All 2 Checker A and 11 Checker B open errors fixed: see fixes-independent.md. Charts 06, 07, 09, 10, 12 and their chart-data re-rendered; html/md rebuilt; raw-only recompute 164/164 PASS on final.md. Headline now "Barça's". Flick's bench remark cut; every remaining press paraphrase names its outlet.
