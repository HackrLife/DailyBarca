# Reconcile: Gemini rewrite v verified draft (Málaga v Barcelona preview)

- **Gemini call:** `mcp__Ghost__gemini_rewrite`, model gemini-4-argon. The input was the verified body of malaga-vs-barcelona-match-preview.md, without frontmatter, sent inline. The instructions were as given by the orchestrator. The raw output is in `gemini_out.md`, with the tool's number_check at the top.
- **Verified copy:** the pre-Gemini .md is kept as `verified-pre-gemini.md`.
- **final.md:** draft.md (with trace comments) plus the four accepted wording changes below. `build_html.py` now reads final.md and regenerated malaga-vs-barcelona-match-preview.md and .html.
- **Rule used:** if in doubt, keep the verified sentence.

## Tool number_check (as returned)
- `missing_from_rewrite: 730 ×1`: Gemini dropped one "730".
- `new_in_rewrite: 4 ×1, 11 ×1, 15 ×2, 34 ×1, 2013 ×1, 12.6 ×1`: Gemini moved figures between sentences. It put the alt-text "12.6 m" into prose, repeated "34", added "15-game" and "August 2013" to prose, and turned "11 goals to four" into "11-4".

None of this reaches final.md: every sentence containing a number is the verified sentence, apart from the two accepted rewrites (A1, A3, A4) that keep the same numbers in the same order.

## Accepted (pure wording, same facts, same numbers in the same order)
| # | Verified | Final |
|---|---|---|
| A1 | All night they managed one shot on target and 0.37 expected goals, against Sevilla's 2.35. | Across the entire evening they mustered just one shot on target and 0.37 expected goals, against Sevilla's 2.35. |
| A2 | The problem is what happens after the dribble. | Their crisis begins the moment the dribble ends. |
| A3 | Málaga produce 0.96 xG a game and 1.60 big chances, both 19th in LaLiga. | For all that ball-carrying, Málaga generate a meagre 0.96 xG and 1.60 big chances a game, both 19th in LaLiga. (Spelled "meagre", British; Gemini wrote "meager".) |
| A4 | Barça are on 3.88 goals and 3.26 xG a game. Nothing more needs saying about that gap. | Put that beside Barça's 3.88 goals and 3.26 xG a game, and the mismatch speaks for itself. |

## Rejected (and why)
- **Factual error.** "Forty points separate first from last, with just one game in hand." Barça have played one game more, not one in hand.
- **Claims not in the verified draft:**
  - "leaving Fermín on the bench from the start": the data only says he is not in the predicted XI.
  - "official team sheets still hours away"
  - "The Executioner in Blue and White": club colours are not in the data.
  - "Nobody outside Andalusia…"
  - "His movement is repeatedly tearing defences open"
  - "notoriously tight those fixtures used to be"
  - "mirrors their 15-game season profile to the letter"
  - "where nearly half of their recent attempts have already died"
  - "guarantees he will test our left-back both ways"
  - "Hansi Flick travels south with a crowded treatment room"
  - "Funes threw three different tactical shapes at the wall to stop the bleeding"
  - "a ball-playing centre-back"
  - "Jordi Pesquer is away on national-team duty": the data says only "national team".
- **Reverses the round-1 like-for-like fix (B2).** "Chupete has accumulated a nearly identical 4.21 xG" and "from the same underlying volume" drop the minutes difference.
- **Voice.** Gemini used "we/our" for the publication, which breaks the house rule that "we" means Barça only:
  - "We stick to the official match figures"
  - "our preview sample"
  - "our dataset" (twice)
  - "we evaluate this duel"
  - "With our primary creators unavailable"
  - "Our last visit to La Rosaleda"
- **Structure:**
  - A bullet list in the duels section (house: no bullets in the body).
  - Every H2 rewritten, some with changed meaning ("Forty Points Apart, Yet Seven Matches Without a Clean Sheet", "Half the Ball, Zero Bite…", "Three Pitch Battles That Will Decide the Evening").
  - Figure lead-ins deleted or moved ("The form guide confirms…", "Where the shots come from tells the rest.", "That is the pattern from the season chart…").
  - Opening one-line beats merged ("Cast your mind back to…").
  - Closing short line replaced.
- **Numbers moved.** The rewrite of the shot paragraph added "ten of their 11 goals from within roughly 12.6 metres" to the prose. That fact is in the alt text only and is not traced in prose, so the verified sentence was kept. "Outscoring the hosts 11-4", "August 2013 and March 2018" and a repeated "34" were rejected in the same way.
- **Style.** Rejected generic flourishes that do not match the house voice: "rattled off", "plundered", "dwarfs", "hoovers up", "metronome", "the tactical questions practically write themselves", "tightrope walk", "launchpad for a correction".
- **Attributions.** Kept the verified wording for all five linked outlets (Andalucía Información, 101TV, Futeros, FútbolFantasy x2, beIN Sports, Barça Blaugranes, LiveScore). Gemini's versions kept the links but slightly reframed them ("brings relief", "noted via"), so the verified sentences were kept.

## Code checks (verified-pre-gemini.md v final malaga-vs-barcelona-match-preview.md)
- **Numbers:** every number token was extracted after stripping comments and URLs. Verified 249, final 249: **IDENTICAL_IN_ORDER** (unified diff empty).
- **Links:** identical list and order.
- **Figures:** 14 img/alt/caption blocks, identical.
- **Headings:** identical.
- **Banned text:** "Sofascore" 0; "the chart shows" 0.
- **Regenerated HTML:** 75 blocks, 14 figures, 2,190 words, 0 comments.

The thread was not sent to Gemini and is unchanged. Not committed. No Ghost posts or Typefully touched.
