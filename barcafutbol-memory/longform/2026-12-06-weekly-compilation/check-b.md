# Check B: analysis, sources and prose (weekly compilation, 6 Dec 2026)

Checker B, independent of the writer and of checker A. draft.md not edited. Nothing committed.

**Verdict: NOT CLEARED. 0 data errors, 13 open errors (5 analysis, 4 source-summary, 4 prose/house). Exact fixes below.**

## 1. Independent re-pull and diff

- Fresh run: `zen-studio/sofascore-scraper`, input `{"matchIds":["16462558","16462494"],"maxItems":2,"matchSections":["details","statistics","lineups"]}`, maxTotalChargeUsd 1.00. Run `zIkEQWbilE39Xg3SJ`, dataset `7GakPeH4lz0rt1mcI`, SUCCEEDED in 4.0 s, 2 items.
- Reads (fields= projections, limit 1 + offset): `id,homeTeam,awayTeam,homeScore,awayScore,date` (both); `id,statistics` offset 1 (Atlético); `id,lineups` offset 1 (Atlético) and offset 0 (Celta). Item order in the fresh dataset: offset 0 = Celta, offset 1 = Atlético (the reverse of the input order).
- Saved in `checkb/`: `details_read.json`, `atleti_statistics_extract.json` (the stats response came back inline, so this file is a verbatim extract of the items used), `atleti_lineups.json` and `celta_lineups.json` (the full responses, which the MCP spilled to disk, copied as they were), and `draft_stripped.txt` (the draft without its trace comments, used for the word count).
- Event checks: 16462558 = FC Barcelona 2-1 Atlético Madrid, 2026-12-02. 16462494 = FC Barcelona 4-1 Celta Vigo, 2026-12-05. Both match runs.md.
- **Numbers diffed: 43 values (42 trace comments; one covers Gordon's and Raphinha's "5 each"). Matches: 43/43. Mismatches: 0.**
  - Lamine (Atl): 62 min, 14 take-ons, 7 won, 0.2326 xG, 0.6372 xGOT, rating 8.2. Gordon 5 and Raphinha 5 take-ons. All match.
  - Atlético team: xG 0.57, big chances 1, accurate through balls 0, crosses 3/13. Barça clearances 31. All match (groups[2].items[2], groups[3].items[5] and groups[5].items[4] confirmed as the right keys).
  - Martín (Atl): duels 6 won and 4 lost, tackles 2/2, clearances 5, long balls 0/4, rating 6.7. All match.
  - Rodri (Atl): passes 76/80 (95.0%, recomputed), 80 min, rating 7.5, 5 recoveries, 90 touches. Pedri: 10 recoveries, 12.24 km, 91 touches, rating 6.8. All match.
  - Celta: date 2026-12-05. Raphinha 2 goals, rating 8.4. Adeyemi: 6 key passes, 2 big chances created, 1 assist, rating 7.4, 4 shots, 1.1257 xG, 0 goals. All match.
  - Top-rating claims: the fresh pull's field list has no `playerOfTheMatch*` field, so I checked by sorting every rated player in both lineups. Lamine at 8.2 is the top rating against Atlético (next: Rodri 7.5 and Oblak 7.5). Raphinha at 8.4 is the top rating against Celta (next: Gavi 8.0). Both confirmed. "Highest rating of any Barça starter bar Lamine" for Rodri at 7.5 is also confirmed (next: Olmo 7.2 and Raphinha 7.2).

## 2. Sources opened

I could not open the links with WebFetch. nytimes.com, sport.es and lavanguardia.com refused, and eldebate.com and en.ara.cat would not resolve. I opened all five with `apify/web-fetch` and read each one in full. **Opened: 5/5. Unopenable: 0.**

| # | Outlet, author, date | Byline and outlet | Date | Quotes word for word, right speaker |
|---|---|---|---|---|
| 1 | The Athletic, Pol Ballús | OK | 3 Dec 2026 (05:12 UTC) OK | Flick OK, Simeone OK, closing line OK |
| 2 | SPORT, Natan Cabana Berrocal | OK | 1 Dec 2026 OK | "una especie de agujero negro" OK |
| 3 | El Debate, Juan Vallaure | OK | 5 Dec 2026 OK | Flick on Martín, as printed by El Debate, said after the Atlético match: OK |
| 4 | Ara (English), Xavi Hernández Navarro | OK | Published 2 Dec 23:32 CET; draft says 3 Dec (see E10) | "Better to stop now than later." OK, "the baton of Pedri and the broom of Rodri" OK, page labelled "Unverified translation" OK |
| 5 | La Vanguardia, Roberto Rodríguez | OK | 5 Dec 2026 OK | "Huérfano de Lamine Yamal" OK |

Own words: none of the summaries reproduces article text. The closest paraphrases are acceptable: Ara's "know how to defend the area and escape the opponent's pressure with few passes", and El Debate's "no es el futbolista más dotado a nivel técnico".

## 3. House rules

- Sofascore is never named in the text: PASS. Betting: none (the "bet" hits are "better" and "between"): PASS. Banned handles: none: PASS.
- Accents: Martín, Fermín, Koundé, Atlético, Flick, Cubarsí, Eric García and Julián Álvarez are all correct. The one failure is "Barca" in the headline (E11).
- Length: 1,971 words without the trace comments (2,103 with them). That is on target for ~2,000: PASS.
- A data point in each of the 5 items: PASS (5/5).
- British spelling (centre, defence, judgement) is consistent: PASS.
- Charts: none. Section 8a says 1–3 charts "where they add something", so this is optional. Not an error.
- Note: section 8a of the longform skill says to "Name Sofascore as the data source". This brief and notes.md say never to name it in the text and to have Dev add the credit. I followed the brief.

## 4. Open errors and exact fixes

### Analysis (the claims do not follow from the numbers, or the comparison is not like for like)

**E1. Martín section: "not in control of the game" contradicts the data.** Barça had 57% possession, 620 passes to 458 and 2.56 xG to 0.57, and El Debate says Barça "controló" the game. Clearances alone do not show a lack of control.
Fix: replace "A team that clears the ball that often is not in control of the game. It is surviving it, and against Atlético, surviving was the plan." with "Thirty-one clearances is not how this team usually defends. It had the ball and the better chances, but when Atlético did get forward, Barça cleared first and asked questions later. Against Atlético, that was the plan."

**E2. Martín section: "Martín's night was all defending" overreaches.** He had 55 passes (45 accurate) and 78 touches. The sentence on the rating ("punishes what a centre-back at left-back cannot do with the ball and barely rewards the run he stopped") is speculation about how the rating model works, and "the run he stopped" has no source.
Fix: replace "Martín's night was all defending." with "Martín's numbers are a defender's numbers." Replace "That rating punishes what a centre-back at left-back cannot do with the ball and barely rewards the run he stopped." with "Ratings like that tend to reward what a full-back does with the ball, which was never his job on Wednesday."

**E3. Pedri and Rodri: the touches comparison is not like for like.** Pedri had 91 touches in 90 minutes. Rodri had 90 in 80 minutes, which is about 101 per 90, so "more than any other Barça midfielder (Rodri had 90)" points the wrong way. Pedri's 10 recoveries to Rodri's 5 still holds per 90 (10.0 against 5.6). The last line ("it is not the work of a midfielder who did everything") is unclear and overreaches.
Fix: replace "covered 12.24 km and had 91 touches, more than any other Barça midfielder (Rodri had 90)." with "and covered 12.24 km, more ground than any other Barça player." (Confirmed: the next highest is Eric García at 10.67.) Replace the closing line with "Whatever the rating weighs, it did not weigh the running."

**E4. SPORT section: "The next night, the hole was closed" leaves out the danger Atlético did create.** Atlético hit the woodwork twice (hitWoodwork 2; Ara names Le Normand's header off the crossbar), had 0.87 xG on target from 5 shots on target, and scored at 88'. Team xG cannot say which flank the danger came from. Accurate through balls are a proxy for the move SPORT describes (a run behind the left-back, then a cutback), not a measure of it.
Fix: replace "The next night, the hole was closed." with "The next night, the hole was mostly closed." Then add after "...only 3 found a teammate.": "They still hit the woodwork twice." Replace "the pass Cabana Berrocal feared barely happened" with "the ball in behind that Cabana Berrocal feared never arrived, at least not as a completed through ball".

**E5. Celta section: "Our ratings" and "the match award" misattribute, and the cause is overclaimed.** The ratings belong to the data provider, not to BarcaFutbol, and 8.4 is the top rating, not an award. The comparison also sets a 34-minute substitute against a 90-minute starter, and "The reason is in his shooting" asserts the rating model's reasoning.
Fix: replace "Our ratings disagree with him on who was best. Raphinha took the match award with 8.4, while Adeyemi sat at 7.4." with "The player ratings disagree with him. Raphinha, on for 34 minutes, had the match's top rating at 8.4, while Adeyemi sat at 7.4." Replace "The reason is in his shooting." with "Most of the gap is in his shooting."

### Source summaries (does the summary fairly represent the article?)

**E6. SPORT: "Most of Atlético's goals against Flick's Barça, he says, came down that same side" misstates the article.** The article says 11 of 18 goals came from the move and that 9 of those 11 came down Barça's left, which is 9 of 18 goals and not "most".
Fix: "Most of Atlético's goals against Flick's Barça, he says, came from that one move, and nearly all of those down Barça's left."

**E7. Ara: the "differential talent" sentence garbles the argument.** Ara says Atlético lacked Lamine's differential talent to truly threaten Joan García, and that one of their promising moves turned into Barça's 2-0. The draft says Atlético lack the talent "that turns a dangerous Atlético attack into Barça's second goal", which makes no sense.
Fix: "Then he makes his main point: they do not have the 'differential talent' of Lamine Yamal. Atlético pressed better after the break but never truly threatened Joan García, and one of their own promising attacks ended with Barça's second goal."

**E8. Intro: Simeone's remark and the length of the injury are misstated.** Simeone said "like 20 minutes", not "just a few minutes". The draft adds "Sitting in the Camp Nou press room" and "knowing it will never happen" ("But I know it won't happen" is in The Athletic, so that part is fine). The club statement says "out until after the Christmas break" with a "minor right hamstring injury": City plus three LaLiga games. "A winter without him" overstates that.
Fix: "admitted he would like Lamine Yamal in his team for twenty minutes, knowing it will never happen. Then came the scans, the club statement, and a December without him." You can keep "post-match press conference" in place of "Camp Nou press room"; the room is not in the source.

**E9. Lamine section: the draft never says he scored.** He scored the 2-0 (50', The Athletic), which bears directly on "The finishing made the difference" and on the 8.2. "It earned him the match's top rating" credits the rating to the take-ons alone.
Fix: replace "It it earned him the match's top rating, 8.2." with "With the second goal on top, it earned him the match's top rating, 8.2." Replace "The chances were ordinary. The finishing made the difference." with "His chances were ordinary. His finishing, the curler for the second goal included, made the difference."

### Prose and house style

**E10. Ara date.** The page was published on 2 Dec 2026 at 23:32 CET, and the "03/12/2026 00:10" shown on the page is the update time. Fix: "2 December 2026", or make it consistent with the other dates if the house uses Sydney dates (in which case say so in notes.md).

**E11. Headline: "Barca" has no cedilla.** It is the only "Barca" against 16 "Barça" across longform. At 21 words over two sentences, the headline is also long for a thesis headline. Fix: "Barça beat Atlético and Celta in one week. The five best reads on the week we learned to live without Lamine". Optional shorter version: "The week Barça learned to live without Lamine: the five best reads".

**E12. Typo "It it".** Fixed as part of E9.

**E13. The internal "(VERIFIED …)" tags appear 8 times in the reader-facing text.** They are checker markers and must not ship. Fix: delete every "(VERIFIED.)" and "(VERIFIED, as published by …)". For Ara, keep the reader-facing caveat as "(from Ara's English edition, which Ara labels an unverified translation of the Catalan)", and keep it on the first Ara quote only.

### Minor (fix if convenient)
- Celta: "ran at Marcos Alonso until the veteran had nothing left" embellishes the article (Alonso went off at half-time). Use "ran at Marcos Alonso all first half".
- Celta: "Gordon, wasteful for weeks" goes beyond the article ("de nuevo… incapaz de acertar"). Use "Gordon, wasteful again in the first half, finally…".
- El Debate: the attacking cost ("gives the left winger no overlap") is our point, not Vallaure's. Use "Our caveat: the cost is in attack."
- Intro: "the numbers that push back on each" does not fit item 5, where the numbers back Rodríguez on Adeyemi. Use "and the numbers that test each".
