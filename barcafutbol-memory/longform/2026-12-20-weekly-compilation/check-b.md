# Checker B: analysis, fairness, style

Weekly compilation, 20 Dec 2026. Checked 21 Dec 2026 against draft.md (2,193 words of body copy excluding trace comments and frontmatter), sweep.md, notes.md, raw/. draft.md not edited.

## What I checked

1. Fresh re-pull of the LaLiga table and next fixtures, diffed against raw/standings-TRANSCRIBED.json and raw/team-last-next-TRANSCRIBED.json.
2. Analysis: whether each claim follows from the numbers, overreach, like-for-like comparisons, fairness of each pick's summary against sweep.md, the eleven/eight gap handling, and labelling of the edge-of-window item.
3. Style against the brief's rules (no em-dashes, no one-line beats or timing sentences, no "tells you", no contrast-for-effect, no paired "A did X, B did Y" lines, no bullets in the body, no mention of the data provider, no betting talk), plus spelling, grammar, headline, standfirst and length. The house-style skill (barcafutbol-match-review:house-style) was loaded. Where it conflicts with this brief (it asks for em-dashes and one-line paragraphs), I followed the brief.

## Re-pull

- Actor zen-studio/sofascore-scraper, input teamIds ["2817"], teamSections lastMatches,nextMatches,standings, teamMatches none, maxItems 5, maxTotalChargeUsd 1.0.
- Run ID **Vlxwr8yZptsG7UQKd**, dataset ID **hlnMJoFENKocwCoE8**. SUCCEEDED, 2026-12-21 00:04:40 UTC. Fields read: standings, nextMatches.
- **Standings: no differences.** Same season (97268) and same updatedAtTimestamp (1797803523) as the transcribed file. I compared all 20 rows on position, matches, W/D/L, goals for and against, points and xG/xGA, and they are identical. Barça: 1st, 18 played, 17-0-1, 71-18, 51 pts, xG 59.32, xGA 18.7. Real Madrid: 2nd, 18 played, 14-1-3, 47-14, 43 pts. That gives a gap of 8 with both sides on 18 games, which confirms the draft's year-end figure.
- **Next fixtures: no differences.** Espanyol v Barça, LaLiga round 18, 2027-01-02 20:00 UTC (id 16462582). Sporting Gijón v Barça, Copa del Rey round of 16, 2027-01-06 11:00 UTC (id 17625377). Osasuna v Barça, LaLiga round 19, 2027-01-10 20:00 UTC (id 16462624). The draft's footer times (21:00 CET Saturday 2 Jan, 7am Sunday 3 Jan Sydney, Wednesday 6 Jan) are correct.

## Issues

### ERRORS (must fix)

**E1. Headline grammar (tense clash).**
"Barça learned to win without Lamine and Pedri, and end 2026 eight points clear. The week's five best reads"
The past tense "learned" is joined to the present "end". Fix: "Barça have learned to win without Lamine and Pedri and end 2026 eight points clear. The week's five best reads". Apply the same fix to the H1 and the title field.

**E2. Season totals used to test a December structure (not like for like).**
"The structure Peyret praises is what the numbers back without reservation; the finishing is what is most likely to cool."
Peyret's structure is the four-centre-back line used since the Atlético game in December, about five matches. The evidence offered is the full-season figure (18 conceded against 18.70 xGA over 18 games), and most of those games were played with a different back line. That figure also shows the defence conceding about what its chances allowed, so it cannot back anything "without reservation". The sentence is also a paired A/B contrast (see E9). Fix: "Over the season the defence has conceded almost exactly what its chances were worth, so its record is not luck. The finishing is the figure most likely to cool." If a December-only split of goals against and xGA can be built from the match folders, use it to test the structure directly.

**E3. Same mismatch in the Eric section.**
"For that, the better evidence is the team line from the first section, 18 conceded in 18 league games, plus two clean sheets this week."
The 18 in 18 covers the whole season, but Eric has only been in the middle since December. Fix: "For that, the fairer evidence is this week's two clean sheets, though two games are a small sample." Or give a figure since the Atlético game if one can be sourced.

**E4. Batlle summary adds a claim the article does not make (per sweep.md).**
"...as a test of Flick's experiment with Cancelo as a winger, a role that hides the defensive weaknesses that cost him his place at full-back."
sweep.md records Batlle as saying the winger role hides his defensive weaknesses. The point that they "cost him his place at full-back" comes from SPORT (#8, Correas), not Batlle. Fix: "...as a test of Flick's experiment with Cancelo as a winger, a role that hides his defensive weaknesses."

**E5. Internal error: "Padilla's first argument".**
"Raphinha's night is Padilla's first argument in miniature."
Two paragraphs earlier the draft says Padilla's first part defends the club's choices around the match, and Raphinha is his second. Fix: "Raphinha's night is Padilla's main football argument in miniature."

**E6. "As Gascón says" is not supported by sweep.md, and "only just" overreaches.**
"The shape kept the ball, as Gascón says, and kept the game, but only just."
The sweep's account of Gascón covers the shape and the roles, not possession. "Only just" does not fit the numbers given: Barça led 3-0 from the 51st minute, and Real Sociedad's second-half xG was 0.38, so the half was low-event and even. It was not a narrow escape. Fix: "The shape kept the ball and kept the game quiet, without ever owning it."

**E7. The close attributes the "lost its two best players" story to writers who did not tell it.**
"Peyret, Delorenzo and Gascón tell that story from three angles: a side that lost its two most gifted players and answered with structure."
Per sweep.md, only Peyret frames his piece around Lamine and Pedri. Delorenzo writes about the centre-back puzzle and Eric, and Gascón about the ten-man reorganisation. Fix: "Peyret tells that story head on, and Delorenzo and Gascón fill in the back line that made it possible."

**E8. Padilla mischaracterised as a "warning".**
"Batlle and Padilla supply the warnings, about a player's temper and a rule's fairness."
Padilla's column is largely celebratory (Raphinha and the Ballon d'Or, "let the team tremble"). His card point is a complaint about a rule, not a warning about Barça. The sentence also pairs two writers in an "A and B do X" line. Fix: "Batlle's is the one warning of the week, about a talented player's discipline, and Padilla's complaint is with the rule, not the team."

**E9. Contrast-for-effect and paired A/B lines (banned by the brief).**
- "Madrid's Sunday win changed the margin, not the story" → "Madrid's Sunday win cut the margin to eight, and the story of the week stands."
- "SPORT calls Cancelo a winger and Gascón a wing-back; both are right, since he was a winger asked to defend the space Martín left." → "The two papers frame his role differently, and they can be reconciled: he was a winger asked to defend the space Martín left." Also note that "both are right" is our reconciliation, because SPORT's "winger" refers to his recent role in general, not this second half.
- "They show how secure Eric is in possession, not the defending Delorenzo writes about." → "They show how secure Eric is in possession, which is a different thing from the defending Delorenzo writes about."
- "The best writing of the week cared less about the gap than about how a side without Lamine Yamal and Pedri had built it." → "The best writing of the week was about how a side without Lamine Yamal and Pedri had built it."
- "Pedri is back on the pitch, Lamine is still to return, and the back four built in their absence is not going anywhere." This is a paired line, and "is not going anywhere" states a forecast as fact (Martín was sent off and may be suspended for the derby, though that is not in our data). → Suggested: "With Pedri back on the pitch and Lamine still to return, the back four built in their absence has earned the right to stay."

Open errors: **9** (E1 to E9).

### NOTES (suggestions)

**N1.** "On Saturday night the number everybody printed was eleven." "Everybody" overreaches. Suggest "most reports printed". Consider also adding "with Madrid holding a game in hand" after "Real Madrid's 40", so the reader sees at once why eleven was provisional. The eleven/eight handling is otherwise accurate (51-40 on 18 v 17 games, then 51-43 on 18 v 18), and Madrid's opponent is rightly left unnamed.

**N2.** "beating it by almost twelve in half a season is not a rate that lasts" is stated as certain. Suggest "is rarely a rate that lasts". It sits more comfortably with the hedged "My reading, and I may be wrong" in the close.

**N3.** "The conclusion is that balance, more than brilliance, is what changed." "More than brilliance" is our gloss and a contrast-for-effect. Suggest "The conclusion is that balance is what changed."

**N4.** "With no new centre-back coming in January" states as fact something the sweep attributes to Laporta via El País. Suggest "With Laporta ruling out a new centre-back in January, as she reports".

**N5.** "hours before a red card forced Flick to rebuild the shape around Eric." Per Gascón, the rebuild centred on Rodri dropping in, with Eric moving. Suggest "...forced Flick to rebuild the back line, with Eric moved to left-back."

**N6.** "For a half it looked like a revelation": "revelation" is not in the sweep's account of Batlle. Suggest "For a half it worked".

**N7.** On the Zaragoza shot split (7-6 to the 66th minute, then 8-2), game state confounds it: Barça were 3-0 up and Zaragoza were chasing at home. Suggest adding "and with a three-goal lead Barça would have sat deeper anyway" before "The lead held". This is also a 66-minute against roughly 24-minute comparison, which the copy should not frame as a rate.

**N8.** "He closes by reading the ten-man win as a warning to the rest of Spain". Sweep: a message "to their rivals". Suggest "a warning to their rivals".

**N9.** The section heading "Raphinha at Home, and a Red Card Without Malice" states Padilla's view of intent as fact, while the body says intent cannot be measured. Suggest "Raphinha at Home, and a Red Card Without Bad Faith?", or attribute the view.

**N10.** "Barça won 0-3". House convention elsewhere puts the winner's score first. Suggest "Barça won 3-0".

**N11.** "Rodri, one of its three centre-backs, finished the night with 104 of 108 passes...". These are full-match figures inside a second-half paragraph. "Finished the night" is honest, but "across the whole match" would be clearer.

**N12.** Spelling. Joan Garcia and Eric Garcia are Catalan and are usually written without the accent by the club and by Catalan outlets. The draft uses "García" for both. Either form is defensible, but pick one convention and keep it. All other names and accents checked are correct: Cubarsí, Koundé, Livaković, Gerard Martín, Dídac Peyret, Pasqual Maragall, Julián Álvarez, Sporting Gijón, João Cancelo, Málaga.

**N13.** Headline: the house style says "Barca" without the accent in headlines. That is the editor's call. The standfirst is good: concrete, three fragments, no terminal stop.

**N14.** The Mundo Deportivo edge-of-window item is labelled honestly. 14:56 CET is 13:56 UTC, about 56 minutes after the window closed at 13:00 UTC, and the copy says no earlier time is shown. Fine as written. Gascón's 52 minutes is correctly attributed and consistent with the 38th-minute red. Delorenzo's piece is correctly flagged as pre-match.

## Clean on

- No em-dashes or en-dashes in the copy. The only hyphens are compounds such as "Champions League-winning".
- No "tells you", no bullet lists or tables in the body, no mention of the data provider (comments included), no betting talk.
- No one-line beats. The shortest paragraph (the MD timestamp note) is two sentences and does a job.
- Quotes match the sweep text, translations are labelled "Our translation", and Ara is labelled as an unverified English translation.
- Audits of our own numbers appear in every section (xG overperformance, passing flattering defenders, possession not control, intent not measurable).
- Length: 2,193 words, within the target of about 2,000 to 2,200.

**Open errors: 9.**
