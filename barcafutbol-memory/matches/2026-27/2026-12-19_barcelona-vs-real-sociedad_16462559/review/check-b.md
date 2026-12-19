# Checker B (analysis and visuals): Barcelona 3-0 Real Sociedad (event 16462559)

Checked: `review/draft.md`, `review/thread-posts.json`, all 19 PNGs in `review/charts/` and all 4 in `review/charts-x/` (each opened), `review/sweep.md`, `../../STRUCTURES.csv`, raw files. All numbers were recomputed in Python from `raw/`.

## Step 1: re-pull

- Actor `zen-studio/sofascore-scraper`, input `{"matchIds":["16462559"],"maxItems":1,"matchSections":["details","statistics","lineups","incidents","shotmap","momentum","averagePositions","bestPlayers"]}`, maxTotalChargeUsd 1.
- **Run ID `kxWJytMOR8z4wZdoj`**, dataset `IjjsCddjfeJFQBciI`, SUCCEEDED in 3.6 s, 1 item.
- Read with `fields=id,statistics,incidents,momentum,shotmap,averagePositions,bestPlayers` and `fields=id,lineups` (both persisted by the harness, parsed in Python).
- Diff: a recursive deep compare of `statistics` (ALL/1ST/2ND), `incidents`, `momentum`, `shotmap`, `averagePositions`, `bestPlayers` against `raw/statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json`, and of `lineups` against `raw/lineups.json`: **identical, zero differences** (every key, every value). So the goals, cards, subs, every shot's xG and xGOT, the player ratings and every player stat in the draft match the stored data.

## Step 2: analysis

Verified true: every number in the draft and thread matches the raw files (pre-red shots 11 / 2.26 xG v 4 / 0.42; 38'-HT 4 / 0.28 v 2 / 0.11; momentum 28/37 positive to 37', 4/16 from 76', low of -76 at 79'; halves; long balls 18 to 32 attempted; Rodri, Raphinha, Adeyemi, Cubarsí, Koundé, Cancelo, Livaković, Sučić, Guedes lines; Remiro -1.084; Livaković +0.43). Superlatives checked across both teams: Rodri's 120 touches and 0.79 xA, and Raphinha's 4 key passes, are match highs; Cubarsí's 6 clearances is the team high. Sučić's 6.9 is the visitors' best.

Problems (details and fixes in the error list):
- **Fair reflection at 2-0 (line 58-60).** 11 shots worth 2.26 xG produced 2 goals; La Real's 0.42 produced none. By xG, 2-0 is almost exactly fair (Barça 0.26 under, La Real 0.42 under). "It flattered Real Sociedad" and "most of the missing goals" overreach: there were hardly any missing goals, because Raphinha's +0.8 cancelled Adeyemi's -1.12.
- **Substitutions (line 71).** Barça made six changes (Cancelo, Livaković, Pedri, Espart, Jesus, Gavi), not five. The draft's own chart 02 and chart 17 both show six.
- **Average positions (line 83).** Higher averageY = left. Eric García 74.2 v Cubarsí 45.0: he is on the left, which is supported. But "covering a missing full-back for most of the evening" does not fit: Cancelo came on at 46' and averaged Y 83.0 (the left touchline), so the full-back gap was Cancelo's for 45 of the 52 minutes. Eric García's wide average is a 90-minute blend, including 38 minutes beside Gerard Martín (Y 85.7). Treat it as a reading.
- **Strikers "not on Barça's last line" (line 83).** In Barça's frame, Sučić averages 41.7 and Oyarzabal 46.7 up the pitch, against Barça's defenders at 34.6 (Cubarsí), 42.1 (Eric García) and 43.3 (Koundé). So Sučić averages level with Eric García and Koundé. These blended averages are not like-for-like and do not support the claim.
- **Cancelo "to the left side" (line 71).** Supported: averageY 83.0.
- **Adeyemi right / Raphinha central (line 65).** Supported (Y 32.7 / 50.2). "Gordon drifting in from the left" (Y 57.2) is a reading: Olmo (63.1) averaged further left than Gordon. "The chances arrived where the shape was meant to put them" has no evidence behind it.
- **"No longer trying to get up the pitch quickly" (line 92).** This contradicts the sentence before it: Barça's long balls rose from 18 to 32 after the break.
- **Third goal "came out of that pattern" (line 94).** The club report (sweep item 15) calls it "a swift counterattack" led by Raphinha, which is the opposite of the patient-possession pattern the paragraph sets up. The goal came at 50:25 (timeSeconds 3025), so Cancelo had been on for five minutes, not six. Chart 07 says five.
- **Creator-finisher (lines 140-145).** Raphinha's xA is 0.05, lower than Adeyemi (0.07), Fermín (0.12), Gordon (0.11) and Gerard Martín (0.24). On the chart's axes he is a finisher, not "meaningful on both axes". Chart 15's own subtitle says "Raphinha and Adeyemi the finishers". His creation shows in 4 key passes and 1 assist, not xA.
- **"The third name" (line 138).** Gerard Martín's 2 key passes tie with Adeyemi and Eric García. He is second in the team on xA.
- **Radar sentence (line 161).** The radar has no interceptions or aerial-duel axes. La Real lead on tackles and duel-win % only.
- **Close (line 172).** "Not a low block but the ball ... that is the template" generalises from one half. It also ignores the counter-evidence: Flick himself described dropping deeper, at times with six back (sweep item 3, paraphrase); La Real's final-third entries went from 12 to 29; and Barça's clearances went from 6 to 11.
- Thread post 3 has the same overreach ("rather than retreating").

## Step 3: house rules

**Structure.** THE THREE ACTS is followed: scene-setter (team sheet, three-phase framing, momentum chart), then Act One / Act Two / Act Three each with its own charts, then The Players, then the close "The Act That Decided It". One structural flaw: the team-level charts 09 (match statistics) and 12 (team radar) sit at the end of The Players. They belong in Act Three (or should be cut). Headings are match-specific. No stock labels.

**Rotation** (STRUCTURES.csv):
- The last four before this were THE QUESTION, THE MOMENT, THE LEDGER and ONE PLAYER'S EVENING, so no repeat in any five consecutive reviews. THE THREE ACTS was last used 2026-11-22, eight reviews back. **Pass.**
- Opening: the previous review opened with a close-up of Cancelo on the left wing; this one opens with a team-sheet scene-setter. **Pass.**
- First chart: the previous review's first chart was the Cancelo pizza, which is not a score or statistics card, so the rule is not triggered. This review's first chart is 01-momentum anyway. **Pass.**

**Chart intros** (in order):

| # | Chart | Intro line | Type |
|---|---|---|---|
| 1 | 01 momentum | "Of the first 37 minutes, 28 tilted Barça's way..." | number first |
| 2 | 05 goal 1' | "The move is worth seeing whole..." | close-up then widen |
| 3 | 06 goal 5' | "...a position the model gives a 0.04 chance... 0.02" | number first |
| 4 | 03 xG race | "Was 2-0 a fair reflection...?" | plain question |
| 5 | 16 Adeyemi v Raphinha | "Most of the missing goals belong to one player..." | consequence first |
| 6 | 02 goal timeline | "...Barça had used five substitutes..." | number first |
| 7 | 08 average positions | "Where were they all standing, across the night?" | plain question |
| 8 | 10 halves | Flick's "increíble" tested | quote tested |
| 9 | 07 goal 51' | "A chance worth 0.02 xG. Two of Barça's three goals..." | number first |
| 10 | 04 shot map | "Remiro finished the night on minus 1.08..." | number first **(repeat of #9)** |
| 11 | 11 xG card | "How much of the night did Barça control...?" | plain question |
| 12 | 13 Rodri pizza | "Start with one number: 104 of 108" | number first |
| 13 | 18 midfield | "What did the rest of the midfield do...?" | plain question |
| 14 | 14 creators | "Raphinha made four key passes... Rodri made three." | number first |
| 15 | 15 creator-finisher | "Usually the creators and the finishers... are different people." | usual-vs-this |
| 16 | 17 bench | "The bench had to do more than usual, because of the red card..." | consequence first |
| 17 | 09 match stats | "Put the full 90 minutes together..." | close-up then widen |
| 18 | 12 radar | "The same numbers, scaled against each other, show where..." | describes the chart (walk-through) |

One consecutive repeat: #9 and #10 (07 then 04, both number first). The #18 intro narrates the chart and names the wrong metrics.

**Banned items.**
- No em- or en-dashes, no Sofascore mention in text, headings, captions, standfirst or meta, no bullet lists in the body, no "the chart shows", no "tells you".
- Walk-through phrasing: line 83 ("Eric García sits wider... Rodri stays central... are in the middle of the pitch") reads the dots off the chart; line 161 ("show where").
- Emphasis-only short sentences: "Rodri made three." (line 133) and "Raphinha was both." (line 140).
- Advisory, not counted: line 32's "tells the story before any of the detail does" is close in spirit to the banned "tells you".

**Quotes against sweep.md.**

| Quote | Source in sweep | Verdict |
|---|---|---|
| "No estoy nada contento con los primeros minutos" | Noticias de Gipuzkoa (item 11) | OK |
| "muy fácil" | EFE/Infobae fragment (item 11) | OK, but the draft's source comment credits Noticias de Gipuzkoa; it is EFE/Infobae |
| "inadvertently" | club report (item 8) | OK |
| "a clear, straight red card" | Archivo VAR via Goal (item 9) | OK |
| "increíble" | Flashscore headline (item 3) | OK; sweep contradiction 9 notes wording varies by outlet |
| "I think Joan Garcia will need a mask" | EFE/Infobae (item 6) | OK |
| Lamine pre-match hope | Jornada Perfecta (item 13) | OK |
| COPE "not ruled out" | item 7 | OK |

**Presented more strongly than the snippet supports:** Pedro Martín. The draft calls him "the former referee" (sweep does not say so) and sets him against Archivo VAR as a "split". His quoted words say contact like this has been treated as a red for 15 years, whereas referees once saw it as accidental. That is context, not dissent. All items are SNIPPET status.

## Step 4: charts

All 23 images were opened.
- Every chart carries the subtitle "Barcelona 3-0 Real Sociedad · LaLiga 26/27, round 17 · 19 Dec 2026" (correct match), the credit "Dev Das · BarcaFutbol · @HackrLife" bottom right, and "Data: Sofascore" small and low-contrast dark grey bottom left.
- Sofascore is in no title, subtitle or legend.
- Thread images x-01, x-04, x-10 and x-19 are all **3600x2025**.

Numbers, minutes and sides checked against raw:
- **01 / x-01 momentum.** Bars, red line at 38, goal markers at 1, 5 and 51, -76 at 79. OK.
- **02 goal timeline.** OK, and it shows six Barça subs. Its alt text says the 46' and 63' changes are "flagged as injury changes"; nothing on the chart flags them.
- **03 xG race.** 2.53 at HT, 2.85 / 0.90 at FT, goals placed correctly. OK.
- **04 / x-04 shot map.** 20 v 11. Raphinha 5' and Cancelo 51' are outside the box; Herrera's post is the white ring. Sides are consistent with the goal cards. OK. Minor clutter in x-04: the "Raphinha 1'" label box sits over a shot circle.
- **05 goal 1'.** Five passes, Olmo on the left to Rodri on the right of the box, 3 m, xG 0.86, xGOT 0.99. OK.
- **06 goal 5'.** 33 m, left of centre, low-left, xG 0.04, xGOT 0.02, 4:46. OK.
- **07 goal 51'.** 27 m, high right, xG 0.02, xGOT 0.07, "five minutes into the second half". OK, but the prose says "six".
- **08 average positions.** Sides correct: G. Martín, Eric García and S. Gómez on the left; Koundé and Fort on the right. Label placement is inconsistent: the "Gordon" label sits directly above Fermín's #7 marker, not beside #17, and "Gorrotxategi" sits above #4 while every other name is below its dot. A reader can attach the wrong name.
- **09 match statistics.** Values OK. The subtitle "Ten men for 52 minutes, still 61% of the ball" ties the 90-minute possession figure to the ten-man spell; with ten men it was 59% (second half).
- **10 / x-10 halves.** All values OK.
- **11 xG card.** OK: +0.15 / -0.90, +0.47 / -1.08.
- **12 radar.** Axes are xG, shots on target, possession, pass accuracy (92.8 v 89.2), duel win %, tackles and final-third entries. The alt text lists "shots ... and big chances" instead of shots on target and final-third entries. The prose names interceptions and aerial duels, which are not on it.
- **13 pizza.** Values OK; recoveries 4 and duels 3 are correct.
- **14 creators.** OK; 49% of 1.60.
- **15 creator-finisher.** OK. The subtitle contradicts the prose (see Step 2).
- **16 Adeyemi v Raphinha.** Every shot's minute and outcome is correct. Minor: the 33' blocked square touches the 5' goal marker.
- **17 bench.** xG+xA values OK.
- **18 midfield.** OK.
- **19 / x-19 score card.** OK.

No clipped text found.

## Step 5: thread

Lengths are 300, 277, 270, 266, 263, 327 and 237 characters. All posts are 500 or under. There are no we/us/our and no exclamation marks. There is one emoji (🧵) and one hashtag, in post 7 only. The images fit: post 1 has the score card; post 2 has momentum, which shows the act-one dominance; post 3 has the halves; post 4 has the shot map with Cancelo's long-range goal. Facts all re-verified, including Checker A's cut-back fix, which is already applied.

Overreach: post 3, "Flick's side kept the ball rather than retreating". They did both. Flick described dropping deeper; La Real's final-third entries went from 12 to 29; Barça's clearances went from 6 to 11. Everything else holds and is scoped to its sample.

## Step 6: spelling and grammar

- "Barca" appears in the title, the H1 and the tag "Barca vs Real Sociedad". "Barça" is used everywhere else, including the meta title.
- The Flick quote has "Joan Garcia" without the accent.
- Line 51's gloss is clumsy: "Matarazzo said afterwards, not at all happy with the first minutes,".
- Line 83 is redundant: "wider and further left".
- Line 39: "The clock said one minute." The goal was at 34 seconds, and the alt text says so.

No other spelling errors found.

---

## Error list

### THREAD errors (1)

1. **Post 3, overreach.** Replace `Flick's side kept the ball rather than retreating, though La Real got into the final third more often: 29 entries to 18.` with `Flick's side kept the ball even while defending deeper: La Real got into the final third more often, 29 entries to 18.`

### REVIEW errors (22)

1. **Line 71, substitution count.** Replace `By the end Barça had used five substitutes, one of them forced, and Real Sociedad six.` with `By the end each side had made six changes, and each had lost a player to injury: Joan García for Barça, Gorrotxategi for La Real.`
2. **Lines 58 and 60, fair reflection overreach.**
   - Replace `It flattered Real Sociedad, not Barça.` with `Close to exactly.`
   - Replace `Most of the missing goals belong to one player.` with `Inside that total the finishing cancelled itself out.`
   - Replace `Raphinha, from four shots worth 1.20 xG, scored twice` with `Raphinha, from four shots worth 1.20 xG, scored twice, so between them the two finishers ended level with the model`.
3. **Line 69, Pedro Martín presented as dissent and as a "former referee".** Replace from `The verdicts split along the usual lines:` to the end of the sentence with `Archivo VAR, quoted by Goal, called it "a clear, straight red card", and Pedro Martín put it in context on COPE: for the last 15 years or so contact like this has been treated as a sending-off, where referees once saw it as accidental.`
4. **Line 83, Eric García claim and walk-through.** Replace `Eric García sits wider and further left on average than Cubarsí, which is what you would expect from a centre-back covering a missing full-back for most of the evening. Rodri stays central and close to his centre-backs.` with `Eric García played well to the left of Cubarsí and a few metres higher. Gerard Martín was beside him for 38 minutes and Cancelo held the touchline for the whole second half, so the likeliest reading is that he slid across to cover the gap in the eight minutes before the break. Rodri played central and level with his centre-backs.`
5. **Line 83, strikers claim not supported.** Delete `Real Sociedad's two strikers, Sučić and Oyarzabal, are in the middle of the pitch, not on Barça's last line.` On average Sučić was level with Eric García and Koundé.
6. **Line 92, contradiction with long balls.** Replace `They were chasing, and they were chasing a team that was no longer trying to get up the pitch quickly.` with `They were chasing a team that had stopped trying to play through them and went long when the way through was shut.`
7. **Line 94, third goal pattern and minute.** Replace `The third goal came out of that pattern. In the 51st minute Raphinha found Cancelo, six minutes into his evening,` with `The third goal came from the other side of that pattern, on the break. In the 51st minute Raphinha led a quick counter and found Cancelo, five minutes into his evening,`.
8. **Line 138, "third name".** Replace `The third name is the surprising one: Gerard Martín, in his 38 minutes, made two key passes worth 0.24 expected assists before he was sent off.` with `The surprising name is second on expected assists: Gerard Martín, in his 38 minutes, made two key passes worth 0.24 before he was sent off.`
9. **Lines 140 and 145, Raphinha "both" is false on the chart's axes.**
   - Line 140: replace `Usually the creators and the finishers in a side are different people. Raphinha was both.` with `Usually the creators and the finishers in a side are different people, and on expected assists this match followed the rule.`
   - Line 145: replace `He is the only Barça player with meaningful numbers on both axes: 1.20 xG from his shots and a goal assist on top. Adeyemi is high on the finishing axis and low on creation; Rodri is the reverse.` with `Raphinha and Adeyemi were the finishers, 1.20 and 1.12 xG with almost nothing on the creation axis, and Rodri was the reverse. Raphinha's creating showed up instead in four key passes and the pass for Cancelo's goal, which the model barely priced at 0.05 xA.`
10. **Line 161, wrong metrics and walk-through.** Replace the whole line with `Scaled against each other, the two sides' numbers leave La Real ahead on only two counts, tackles and the share of duels won, the measures of a side without the ball.`
11. **Chart 12 alt text.** Replace `Barcelona ahead on possession, xG, shots, passing accuracy and big chances` with `Barcelona ahead on possession, xG, shots on target, pass accuracy and final-third entries`.
12. **Chart 02 alt text.** Replace `flagged as injury changes` with `both made after injuries`. Alternatively, add an injury marker to those two triangles on the chart.
13. **Chart 09 subtitle.** Change `Ten men for 52 minutes, still 61% of the ball and 683 accurate passes` to `61% of the ball over 90 minutes, 59% of it after the break with ten men`.
14. **Chart 08 labels.** Place every name directly under its own marker. Move "Gordon" under #17 (it now sits above Fermín's #7) and "Gorrotxategi" under #4. Re-render, and re-render x-variants if any.
15. **Chart intros #9 and #10 repeat (number first twice, charts 07 then 04).** Make the shot-map intro consequence first by rewriting line 99 as `A game with this many chances ended 3-0 rather than closer partly because of one goalkeeper: Remiro finished on minus 1.08 goals prevented, three conceded from shots on target worth 1.92 expected goals on target.`
16. **Structure: team charts in The Players.** Move line 156 (the paragraph), chart 09, line 161 (as fixed in error 10) and chart 12 to Act Three, directly after line 113. Then The Players covers only players and the close follows straight on. Re-check the intro-type sequence after the move: 11 is a plain question, 09 is close-up then widen, and 12 is consequence first.
17. **Line 172, close overreach (one half is not a template).** Replace `The answer to losing a player was not a low block but the ball: Rodri in the middle, short passes, long balls when the press came, and patience. Against Espanyol away, with the left-back position to fill again, that is the template.` with `The answer to losing a player was not only a deeper block but the ball: Rodri in the middle, short passes, the long one when the way through was shut, and patience. It is one half against one opponent, but against Espanyol away, with the left-back position to fill again, it is the version worth starting from.`
18. **Line 65, unsupported reading.** Replace `with Raphinha central and Gordon drifting in from the left, and the chances arrived where the shape was meant to put them.` with `with Raphinha central and Gordon inside-left, a little narrower on average than Olmo.`
19. **Line 133, emphasis-only sentence.** Replace `Raphinha made four key passes, more than anyone else on the pitch, as well as scoring twice. Rodri made three.` with `Raphinha made four key passes, more than anyone else on the pitch, as well as scoring twice; Rodri made three.`
20. **Spelling: "Barca".** Change `Barca` to `Barça` in the frontmatter title, the H1 and the tag `Barca vs Real Sociedad`. Keep "Barca" only if the unaccented spelling is a deliberate SEO choice, and then use it consistently in the meta title too.
21. **Spelling: "Garcia" in the quote (line 170).** Change `"I think Joan Garcia will need a mask"` to `"I think Joan García will need a mask"`.
22. **Line 39 and line 51, accuracy and grammar.**
    - Line 39: replace `The clock said one minute.` with `It took 34 seconds.`
    - Line 51: replace `"No estoy nada contento con los primeros minutos", Matarazzo said afterwards, not at all happy with the first minutes, and he called the first goal "muy fácil", very easy.` with `"No estoy nada contento con los primeros minutos" ("I'm not at all happy with the first minutes"), Matarazzo said afterwards, and he called the first goal "muy fácil", very easy.`
    - Fix the source comment on line 51: "muy fácil" is EFE/Infobae, not Noticias de Gipuzkoa.

Advisory (not counted): line 32's "tells the story before any of the detail does" is close to the banned "tells you"; consider `The evening moved in three distinct swings.` The close heading could be more specific, e.g. `The Act That Decided It: The First 37 Minutes`.
