# Scrape log: scout report, 11 Dec 2026

Built 10 Dec 2026 (Sydney). Actor zen-studio/sofascore-scraper, 13 runs, each capped at USD 1.00. Run IDs, dataset IDs and every read: raw/runs.md.

## 1. Need (from Sofascore squad, team 2817)
Barça have one senior specialist No.9 in the squad (Gabriel Jesus, 29, 308 LaLiga minutes) plus two 18-year-olds, one of whom (Hamza Abdelkarim) is injured to 10 Jan 2027. The goals come from Raphinha (listed LW/ST, 21 LaLiga goals, 1,117 min), who turns 30 on 14 Dec 2026. A young, pressing No.9 is the clearest depth gap; centre-back depth (Christensen doubtful, Cubarsí/Martín/Eric García the only fit senior DCs) is the runner-up need.

Strikers (positionsDetailed contains ST):
- Hamza Abdelkarim (18), contract 2030-06-30, LaLiga 26/27 17 min, 0 G, xG 0
- Gabriel Jesus (29), contract 2029-06-30, LaLiga 26/27 308 min, 3 G, xG 1.88
- Òscar Gistau (18), contract 2028-06-30, LaLiga 26/27 0 min, 0 G, xG 0
- Raphinha (29), contract 2030-06-30, LaLiga 26/27 1117 min, 21 G, xG 15.45

Injury/doubt flags (Sofascore missingPlayers, Málaga preview pull):
- Jordi Pesquer: missing, national_team, expected end 2026-12-12T20:30:00+00:00
- Frenkie de Jong: missing, Calf Injury, expected end 2027-01-10T00:00:00+00:00
- Hamza Abdelkarim: missing, Thigh Injury, expected end 2027-01-10T00:00:00+00:00
- Lamine Yamal: missing, Muscle Injury, expected end 2027-01-10T00:00:00+00:00
- Pedri: missing, Muscle Injury, expected end 2026-12-20T00:00:00+00:00
- Roony Bardghji: missing, Cruciate Ligament Injury, expected end 2027-02-28T00:00:00+00:00
- Xavi Espart: missing, Ankle Injury, expected end 2027-01-10T00:00:00+00:00
- Andreas Christensen: doubtful, Physical Discomfort, expected end 2026-12-18T00:00:00+00:00

## 2. Screen
Team-level Sofascore playerStatistics (league season, statisticsType overall) for every club in six feeder leagues; filter: position ST (positionsDetailed contains ST, or position F with no detail), minutesPlayed >= 600; age band 18-23 on Sofascore age field; age/value/contract pulled by playerIds for every 600+ striker with xG_p90 >= 0.40 or np_goals_p90 >= 0.50 (77 players).
Pool: 133 strikers with 600+ league minutes in six leagues; 34 of them aged 18-23.
Formulas: np_goals_p90 = (goals - penaltyGoals) * 90 / minutesPlayed; xG_p90 = expectedGoals * 90 / minutesPlayed (Sofascore xG, penalties included); shots_p90 = totalShots * 90 / minutesPlayed; xA_p90 = expectedAssists * 90 / minutesPlayed; keyPasses_p90 = keyPasses * 90 / minutesPlayed; touchesInOppBox_p90 = touchesInOppBox * 90 / minutesPlayed; possWonAttThird_p90 = possessionWonAttThird * 90 / minutesPlayed; ballRecovery_p90 = ballRecovery * 90 / minutesPlayed; aerialWonPct = aerialDuelsWonPercentage (as given); groundWonPct = groundDuelsWonPercentage (as given); passPct = accuratePassesPercentage (as given); rating = rating (Sofascore season average, as given)

### Age band 18-23, sorted by xG/90
| player | age | team | min | npG/90 | xG/90 | shots/90 | xA/90 | possWonAtt3rd/90 | recoveries/90 | value EUR | contract |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Oumar Diakité | 22 | SK Sturm Graz | 672 | 1.07 | 1.1 | 4.15 | 0.08 | 1.34 | 2.54 | 4,900,000 | 2027-06-30 |
| Karim Konaté | 22 | Red Bull Salzburg | 604 | 0.75 | 0.93 | 4.32 | 0.06 | 0.45 | 2.09 | 10,900,000 | 2028-06-30 |
| Nicolò Tresoldi | 22 | Club Brugge KV | 1025 | 0.7 | 0.91 | 3.86 | 0.07 | 0.7 | 2.55 | 38,000,000 | 2029-06-30 |
| Mexx Meerdink | 23 | AZ Alkmaar | 1259 | 0.36 | 0.87 | 3.07 | 0.04 | 0.43 | 1.57 | 13,500,000 | 2030-06-30 |
| Steve Ngoura | 21 | Cercle Brugge | 961 | 0.56 | 0.79 | 4.12 | 0.11 | 0.47 | 3.28 | 3,700,000 | 2028-06-30 |
| Nacho Ferri | 22 | Feyenoord | 873 | 0.62 | 0.79 | 3.51 | 0.13 | 0.31 | 1.24 | 10,900,000 | 2030-06-30 |
| Thom van Bergen | 22 | FC Groningen | 1330 | 0.61 | 0.75 | 4.6 | 0.14 | 1.42 | 5.48 | 7,200,000 | 2028-06-30 |
| Marco Hoffmann | 23 | TSV Hartberg | 1253 | 0.65 | 0.71 | 3.3 | 0.07 | 0.5 | 1.87 | 635,000 | 2029-06-30 |
| Winsley Boteli | 20 | FC Sion | 886 | 0.51 | 0.71 | 4.27 | 0.14 | 0.2 | 1.52 | 16,100,000 | 2030-06-30 |
| Ricardo Pepi | 23 | PSV Eindhoven | 660 | 0.41 | 0.7 | 3.68 | 0.04 | 0.41 | 2.18 | 31,000,000 | 2030-06-30 |
| Milan Zonneveld | 23 | Sparta Rotterdam | 1058 | 0.68 | 0.68 | 3.32 | 0.15 | 0.85 | 2.47 | 730,000 | 2029-06-30 |
| Mohamed Sankoh | 23 | Randers FC | 911 | 0.4 | 0.65 | 2.27 | 0.04 | 0.59 | 2.67 | 475,000 | 2030-06-30 |
| Artem Stepanov | 19 | FC Utrecht | 766 | 0.82 | 0.65 | 2.23 | 0.04 | 0.82 | 2.82 | 9,500,000 | 2027-06-30 |
| Andrin Hunziker | 23 | FC St. Gallen 1879 | 815 | 0.88 | 0.64 | 4.2 | 0.09 | 0.66 | 2.54 | 1,300,000 | 2030-06-30 |
| Rafiu Durosinmi | 23 | KRC Genk | 1027 | 0.61 | 0.61 | 2.72 | 0.07 | 0.7 | 2.1 | 9,500,000 | 2030-06-30 |
| Mustapha Isah | 22 | RAAL La Louvière | 1071 | 0.67 | 0.56 | 2.86 | 0.06 | 0.76 | 2.52 | 2,300,000 | 2029-06-30 |
| Josué Vergara | 19 | KAA Gent | 750 | 0.48 | 0.56 | 3.72 | 0.03 | 0.24 | 2.64 | 5,200,000 | 2031-06-30 |
| Samed Baždar | 22 | Sint-Truidense VV | 651 | 0.83 | 0.54 | 3.87 | 0.13 | 0.69 | 2.07 | 3,200,000 | 2030-06-30 |
| Robin Mirisola | 20 | Oud-Heverlee Leuven | 715 | 0.38 | 0.54 | 4.03 | 0.03 | 0.63 | 1.89 | 3,600,000 | 2027-06-30 |
| Daniel Mikołajewski | 20 | FC Luzern | 921 | 0.29 | 0.51 | 3.42 | 0.16 | 0.2 | 1.95 | 2,900,000 | 2027-06-30 |
| Norman Bassette | 22 | KVC Westerlo | 980 | 0.55 | 0.51 | 2.85 | 0.03 | 0.28 | 1.56 | 3,100,000 | 2027-06-30 |
| Aliou Balde | 23 | FC St. Gallen 1879 | 995 | 0.27 | 0.5 | 4.34 | 0.13 | 0.81 | 2.98 | 2,400,000 | 2029-06-30 |
| Omar Janneh | 20 | FC Lausanne-Sport | 1084 | 0.17 | 0.5 | 2.57 | 0.01 | 0.66 | 1.99 | 3,800,000 | 2030-06-30 |
| Mihajlo Cvetković | 19 | RSC Anderlecht | 786 | 0.34 | 0.49 | 3.09 | 0.08 | 0.34 | 1.6 | 10,500,000 | 2029-06-30 |
| Tobias Hedl | 23 | SV Zulte Waregem | 841 | 0.54 | 0.49 | 2.25 | 0.16 | 0.86 | 3.64 | 930,000 | 2027-06-30 |
| Antonio Verinac | 21 | SC Austria Lustenau | 726 | 0.37 | 0.46 | 2.48 | 0.04 | 0.25 | 1.24 | 475,000 | 2027-06-30 |
| Young-Jun Lee | 23 | Grasshopper Club Zürich | 667 | 0.4 | 0.45 | 2.7 | 0.05 | 0.67 | 2.29 | 430,000 | 2028-06-30 |
| James Bogere | 18 | AGF | 631 | 0.29 | 0.45 | 3.0 | 0.04 | 0.57 | 3.14 | 270,000 | None |
| Don-Angelo Konadu | 20 | Lommel SK | 922 | 0.49 | 0.45 | 2.64 | 0.06 | 0.68 | 2.34 | 1,600,000 | 2027-06-30 |
| Nikolas Muci | 23 | Grasshopper Club Zürich | 698 | 0.26 | 0.44 | 3.35 | 0.07 | 0.39 | 2.97 | 990,000 | 2027-06-30 |
| Oliver Ross | 22 | Silkeborg IF | 1151 | 0.47 | 0.43 | 2.58 | 0.08 | 0.55 | 2.89 | 1,300,000 | 2029-12-31 |
| Georgios Koutsias | 22 | Famalicão | 1012 | 0.44 | 0.41 | 1.6 | 0.01 | 0.44 | 1.6 | 4,600,000 | 2031-06-30 |
| Anthony Descotte | 23 | Fortuna Sittard | 972 | 0.56 | 0.34 | 2.41 | 0.04 | 0.19 | 2.22 | 880,000 | 2027-06-30 |
| Furkan Dursun | 21 | FC Thun | 666 | 0.54 | 0.26 | 2.57 | 0.13 | 0.95 | 2.3 | 755,000 | 2029-06-30 |

## 3. Shortlist and pick
- **Thom van Bergen** (22, FC Groningen): 1330 min, npG/90 0.61, xG/90 0.75, shots/90 4.6, xA/90 0.14; value EUR 7,200,000, contract 2028-06-30. Strengths ['Positioning', 'Anchor play', 'High pressing'], weaknesses ['Ball control']. Pool percentiles: {'np_goals_p90': 83, 'xG_p90': 92, 'shots_p90': 98, 'xA_p90': 74, 'keyPasses_p90': 54, 'touchesInOppBox_p90': 88, 'possWonAttThird_p90': 99, 'ballRecovery_p90': 99, 'aerialWonPct': 21, 'passPct': 88, 'rating': 98}
- **Oumar Diakité** (22, SK Sturm Graz): 672 min, npG/90 1.07, xG/90 1.1, shots/90 4.15, xA/90 0.08; value EUR 4,900,000, contract 2027-06-30. Strengths ['High pressing'], weaknesses ['Ball control']. Pool percentiles: {'np_goals_p90': 100, 'xG_p90': 100, 'shots_p90': 93, 'xA_p90': 44, 'keyPasses_p90': 19, 'touchesInOppBox_p90': 77, 'possWonAttThird_p90': 98, 'ballRecovery_p90': 54, 'aerialWonPct': 32, 'passPct': 86, 'rating': 97}
- **Steve Ngoura** (21, Cercle Brugge): 961 min, npG/90 0.56, xG/90 0.79, shots/90 4.12, xA/90 0.11; value EUR 3,700,000, contract 2028-06-30. Strengths ['High pressing'], weaknesses ['Ball control', 'Passing']. Pool percentiles: {'np_goals_p90': 78, 'xG_p90': 94, 'shots_p90': 91, 'xA_p90': 61, 'keyPasses_p90': 24, 'touchesInOppBox_p90': 92, 'possWonAttThird_p90': 41, 'ballRecovery_p90': 76, 'aerialWonPct': 68, 'passPct': 27, 'rating': 88}
- **Artem Stepanov** (19, FC Utrecht): 766 min, npG/90 0.82, xG/90 0.65, shots/90 2.23, xA/90 0.04; value EUR 9,500,000, contract 2027-06-30. Strengths ['Positioning', 'Finishing'], weaknesses ['Ball control', 'Ground duels']. Pool percentiles: {'np_goals_p90': 93, 'xG_p90': 85, 'shots_p90': 29, 'xA_p90': 18, 'keyPasses_p90': 21, 'touchesInOppBox_p90': 32, 'possWonAttThird_p90': 82, 'ballRecovery_p90': 62, 'aerialWonPct': 20, 'passPct': 84, 'rating': 53}
- **Nicolò Tresoldi** (22, Club Brugge KV): 1025 min, npG/90 0.7, xG/90 0.91, shots/90 3.86, xA/90 0.07; value EUR 38,000,000, contract 2029-06-30. Strengths ['Anchor play', 'Positioning', 'Finishing'], weaknesses None. Pool percentiles: {'np_goals_p90': 89, 'xG_p90': 97, 'shots_p90': 88, 'xA_p90': 38, 'keyPasses_p90': 13, 'touchesInOppBox_p90': 82, 'possWonAttThird_p90': 74, 'ballRecovery_p90': 55, 'aerialWonPct': 79, 'passPct': 68, 'rating': 90}

Pick: **Thom van Bergen** (FC Groningen, 22).
- Largest sample in the age band: 1,330 Eredivisie minutes (15 apps), on top of 2,977 minutes in 25/26 with 17.17 xG.
- Volume striker who also presses: xG_p90 0.75, shots_p90 4.60, possWonAttThird_p90 1.42 and ballRecovery_p90 5.48 (both the highest in the 18-23 band); Sofascore strengths list Positioning, Anchor play, High pressing.
- Links play more than the other candidates: xA_p90 0.14, keyPasses_p90 1.29, pass accuracy 79.7%; highest season rating in the band (7.56).
- Under the radar on price: Sofascore value EUR 7.2m, contract to 30 Jun 2028; Tresoldi (similar xG_p90) is valued EUR 38m and already in the Barça rumour mill.
- Last season he underperformed his xG (9 goals from 17.17 xG); this season 10 goals from 11.13 xG, so the finishing has caught up to the chance volume.
Caveats:
- Aerial duels won 30.5% (weak for a 180cm No.9).
- Sofascore weakness: Ball control.
- Eredivisie, not a top-5 league; top-5 leagues were not screened (see transcription_gaps).
- No credible Barça link exists; do not imply interest.

## 4. Incumbent comparison (league per-90)
| metric | Thom van Bergen | Gabriel Jesus | Raphinha |
|---|---|---|---|
| minutes | 1330 | 308 | 1117 |
| np_goals_p90 | 0.61 | 0.88 | 1.37 |
| xG_p90 | 0.75 | 0.55 | 1.24 |
| shots_p90 | 4.6 | 2.63 | 4.11 |
| xA_p90 | 0.14 | 0.13 | 0.22 |
| keyPasses_p90 | 1.29 | 1.46 | 2.26 |
| touchesInOppBox_p90 | 7.04 | 5.55 | 6.45 |
| possWonAttThird_p90 | 1.42 | 2.05 | 0.56 |
| ballRecovery_p90 | 5.48 | 3.51 | 1.45 |
| aerialWonPct | 30.5 | 0 | 44.4 |
| groundWonPct | 52.9 | 48.4 | 50.7 |
| passPct | 79.7 | 84.9 | 85.5 |
| rating | 7.56 | 6.72 | 8.17 |

Like-for-like per-90 from each player's current league season (Eredivisie 26/27 vs LaLiga 26/27). League strength differs; Raphinha is listed LW/ST and is the de facto No.9.

## 5. Gaps
- tournamentSections topPlayers: runs 6HNJiRruso8OpOPao (8 leagues incl. LaLiga/PL/Serie A/Bundesliga/Ligue 1) and BMn4vk3SqXDBjyzvE (Brazil 325, Argentina 155, Austria 45, Switzerland 215, Denmark 39, Sweden 40, Norway 20) succeeded but each item is ~0.8MB; get-dataset-items refused (>256KB) and dot-paths into the topPlayers array return nothing. Top-5 leagues, Brazil, Argentina, Sweden and Norway were therefore NOT screened.
- tournamentSections playerStatistics (position-group percentiles) not run: the same table for UCL was ~928KB and unreadable in the 8 Dec pull; the team-level playerStatistics route was used instead and percentiles are pool percentiles.
- Brazil/Argentina team lists pulled (run QJyyW7vuBVkLLrduY, dataset VePBoYl5dbbOvy64h) but not read or screened (time).
- Gabriel Jesus seasonRatings/lastMatches read (TElrhF8dSlzoNbsa2 offset 5 limit 1) came back inline and was not persisted verbatim; not used.
- Barça injury flags come from the Málaga preview raw already in the repo (Sofascore lineups.missingPlayers), not from a fresh pull in this folder; the squad section carries no injury field.
- Characteristics type codes (1,5,6,14,15,25,26) are unmapped in raw; use the strengths/weaknesses strings instead.
- Team playerStatistics are assumed to be league-only (statisticsType overall, apps <= league rounds); not explicitly labelled with a tournament id in raw.
- xG includes penalties (no npxG field).

## 6. SCOUTED.md check
No shortlisted player appears in SCOUTED.md (entries are piece slugs; last player profiles: Lamine Yamal 25 Nov, Fermín López 9 Dec).
