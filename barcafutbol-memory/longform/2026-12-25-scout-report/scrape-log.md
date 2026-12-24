# Scrape log: scout report, Fri 25 Dec 2026 (prep, 24 Dec Sydney)

Status: PREP ONLY. Data and sweep are ready; nothing written, charted, checked or saved to Ghost. `python3 -I chart-lib/derive_prep.py` rebuilds data.json from raw/.

## Need
Left-footed centre-back. Of Barça's senior centre-backs only Gerard Martín is left-footed (listed DC/DL, contract to 30 Jun 2028). Cubarsí, Eric García and Christensen are right-footed. Christensen is out ("Physical Discomfort", expected back Jan 2027). Centre-back was the runner-up need in the 11 Dec report.

## Screen (as of 24 Dec; superseded by the 25 Dec note below: 42 names, not 15)
- Pool: players whose first listed position is DC, 600+ league minutes: Eredivisie 43 and Bundesliga + Ligue 1 85 (both pulled 23 Dec UTC); Portugal, Belgium, Austria, Switzerland, Denmark 181 (raw of 9-10 Dec UTC, reused from the 11 Dec folder, so a round or two older).
- Filter: left-footed or both, born on or after 25 Dec 2001 (under 25). 15 names: data.json `leftFootedU25`.
- Foot/age were pulled only for feeder centre-backs with 700+ min and a rating of 7.00+ (89) and for all 93 German/French ones listed with DC. Feeder players rated under 7.00 were never foot-checked: say so.
- NOT screened: LaLiga, Premier League, Serie A, Championship, South America, Scandinavia outside Denmark.

## Pick: Youri Baas (AFC Ajax, 1000228), left foot, 23, 188 cm
Estimated value EUR 17.5m, contract to 30 Jun 2028. 1,255 Eredivisie minutes, rating 7.32. Neither he nor the other three is in SCOUTED.md; no Ghost post title mentions him.
Shortlist: Isaak Touré (Lorient, 609 min, small sample), Valentin Zabransky (Salzburg, 19, both feet), Maas Willemsen (Heerenveen, 4 errors leading to shots), Castello Lukeba (Leipzig, benchmark, EUR 49m).

## MUST-READ for the writer
1. **Role split.** In the league he started 11 matches at left centre-back (990 min), 2 at left-back (Sparta 25 Oct, Utrecht 6 Dec), 1 in midfield (Twente 8 Nov) and came on once (Telstar). Season totals mix them. Use `baas_role_split`: at LCB, 93.1% passing, 39.5 completed passes in the opposition half and 1.00 key passes per 90 (season figure 1.36). Role = place in the line-up order, checked against average position.
2. **His best-rated match (8.5, Ajax 4-0 Utrecht) was at LEFT-BACK**, with an assist for the first goal. Do not present it as a centre-back display. Best at LCB: Willem II 5-1 (8.0). Toughest: PSV 1-3 (6.7, LCB).
3. **The jump this season is real but new**: final-third passes per 90 went from 7.79 (25/26) to 17.57, key passes from 0.29 to 1.36, under a new team context. The accurateFinalThirdPasses field is not in the per-match line-up stats, so it cannot be split by role.
4. Percentiles (`baas_percentiles_eredivisie`) use season totals against 43 Eredivisie centre-backs, so note 1 applies. He is top for passes, opposition-half passes, final-third passes and key passes; weak for long balls (2nd percentile for volume) and interceptions (33rd).
5. Champions League 25/26: 685 min, rating 6.65. This is the honest counter-argument on level.
6. He was not in the squad for Go Ahead Eagles 0-0 Ajax (20 Dec). The data gives no reason; Míchel says he had played the last four matches with hamstring complaints (sweep.md item 4). No return date: check again before writing, and allow for it when judging his December games.
7. Ajax: coach Michel, 2nd in the league (36 points from 17), 17 goals conceded (ranked 1st). Marc-André ter Stegen is one of their goalkeepers.
8. **Barça link is reported and disputed** (sweep.md): SPORT named him in early November (seen second-hand only), De Telegraaf's Mike Verweij put the chance at about 0.0, Jordi Cruijff denied it, and Laporta said on 10 Dec that Barça will not sign a centre-back. He is therefore not an undiscovered name: attribute the link, state the denials, and do not write that he wants the move.

## Matches (event ids)
- Ajax 4-0 FC Utrecht, 6 Dec: https://www.sofascore.com/football/match/afc-ajax-fc-utrecht#id:16312124
- Ajax 1-3 PSV, 5 Sep: https://www.sofascore.com/football/match/afc-ajax-psv-eindhoven#id:16316804
- All 15 league matches: data.json `baas_league_role_log`.

## Gaps
- No pass maps (playerDetails not pulled: over the read limit in earlier pieces). Season heatmaps are in raw for Baas, Gerard Martín, Cubarsí and Lukeba only; the other three are readable one at a time from dataset mT3QTgTHndHEgfvuu.
- Before writing: re-pull Baas (no league match is due before 9 Jan, so figures should not move) and re-check the manager and injuries.

## Added 25 Dec 2026 (Sydney)
- Match check: run osI0En1AAJYoSCO5Y (dataset QJtwcneU5L1QDE5SQ): nothing finished since Barça 3-0 Real Sociedad (16462559).
- Baas re-pull: run NEdFwadHa2c40IdXi (qgy0kfBbxqqh7EKJk): identical to the 23 Dec raw.
- **Foot check completed.** Checker A found that 143 of the 309 had never been checked (Ruud Nijstad among them). Run xKauMIGTw7ye94i9V (GgcDaFUdTnAM4W0jQ): all 309 now have a profile; one (Mikkel Kupijbida, Horsens) has no listed foot. Left- or two-footed and under 25: 42, not 15. Baas still leads the 42 for opposition-half, final-third and key passes.
- Nijstad: run tgZQOgeaAs9QLzZaA (IuOkkRavUnmiT0K9N), out with a knee injury, return expected January 2027. Shortlist is now Baas, Nijstad, Kaplan, Zabransky, Touré, Lukeba (Willemsen dropped).
- data.json is now kept at full precision (two figures had been rounded twice). Press pages: runs bhFgaF8PwGSeZxPLR, x3oBBiWKnxr1TXVsA, VGdfgArV7HuEeUj3H, 19C8JZCfCUYzcZavQ, 550QziHOhDSNevOtX.
