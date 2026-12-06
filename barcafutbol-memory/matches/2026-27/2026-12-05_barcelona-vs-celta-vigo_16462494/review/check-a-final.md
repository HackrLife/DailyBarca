# Check A, final copy: Barcelona 4-1 Celta Vigo (event 16462494)

Files checked: review/final.md and review/barcelona-4-1-celta-vigo-match-review.html. Baselines: review/verified_clean.md and the raw files. Draft.md was verified against raw in rounds 1-3 (see check-a.md). Nothing was edited or committed.

## Method

1. **Baseline:** verified_clean.md is identical to draft.md with its source comments stripped. All 90 paragraphs match after normalising whitespace. Every raw-checked fact in check-a.md therefore carries over to verified_clean.md.
2. **Numbers:** I aligned final.md with verified_clean.md paragraph by paragraph (90 = 90, 1:1) and compared the sorted list of digits in each paragraph. The lists match in all 90 paragraphs. Number words (three, two, one, seventy-two, thirty-four, ninety and so on) were compared too. Every difference is an editorial rewording with no change of fact: "the two who were saved" became "the heavyweights saved", "three men" became "triple change", and "two changes of character" was dropped.
3. **Meaning:** In the 23 paragraphs Gemini changed and reconcile kept, I re-read every sentence that carries a number. I checked that each number is still attached to the same player, stat, minute and game state, against raw.
4. **New claims:** I read every rewritten paragraph for any claim, characterisation or game state that neither verified_clean nor raw supports.
5. **HTML:** I parsed the figures, placeholders, alt text, captions, headings and body text, and compared them block by block with final.md.

## (1) Numbers, names, minutes against raw

Rewritten paragraphs that carry numbers, rechecked against raw:

| Para | Final wording | Raw | Result |
|---|---|---|---|
| 7 | Rodri: 72 minutes, 63 of 65 passes, 31 of 32 in Celta's half, 7 of 8 long balls | LU Rodri | PASS |
| 8 | Adeyemi right, Jesus central, Gordon left, Cancelo LB, Eric/Cubarsí CB, Koundé right; Celta listed 3-4-3, Rueda high right, Moriba central | meta; AP | PASS |
| 24 | Celta triple change at the interval (Núñez, Driouech, Alonso off; Swedberg, H. Álvarez, Galán on); 56th minute Pedri for Gavi, Raphinha for Jesus | INC subs 46, 56 | PASS ("Giráldez blinked first" is right: Celta changed first) |
| 27 | Goal one minute later, no Pedri/Raphinha touch; 2-0 built by Cubarsí, Joan García, Rodri, Eric García, then Cancelo's long pass down the left | INC goal 57 | PASS |
| 39 | 34 min, 17 touches, 8 of 8 passes, 3 shots, 2 goals, 1.19 xG, match-high 8.4 | LU; meta | PASS |
| 48 | 6 key passes, "double the next man on the pitch", 2 BCC, 0.48 xA, 10 progressive carries, 387 m, 4 shots 1.13 xG none on target, 0.58 in stoppage time over the bar, 19 turnovers (possessionLostCtrl), 7.4 | LU; SM | PASS (next highest anywhere: Fermín 3; Celta max 2) |
| 50 | Fermín 90 min, 3 key passes, assist for the third goal, 0.26 xA, 151 m, 7.6 | LU; INC | PASS |
| 52 | Five big chances, four sources: Adeyemi 2, one each Fermín, Martín (18 min), Joan García | ST; LU | PASS |
| 53 | Adeyemi 0.48 xA + 1.13 xG; Raphinha 1.19 xG, almost nothing created | LU | PASS |
| 55 | Rueda, Moriba ~0.36 xG; Rueda 7.3; Moriba 6 tackles, 10 duels won | LU | PASS |
| 59 | 64%, 21 to 8, 3.33 to 1.03; Celta 23 tackles to 10, 56% of duels, 41 of 70 ground duels | ST ALL | PASS |
| 63 | Celta possession 31 -> 41, shots 3 -> 5, xG 0.51 / 0.52 | ST 1ST/2ND | PASS on numbers (see N-F1 for the causal wording) |
| 67 | 14 of 21 shots inside the area | ST | PASS |
| 69 | Four of five highest-value chances to Adeyemi and Gordon, none converted | SM | PASS |
| 74 | 4-0 in the 89th minute | INC | PASS |
| 78 | Pedri on for the whole closing spell; 34 minutes | INC sub 56; LU | PASS |
| 87-90 | Rest Pedri and Raphinha three days before City; first two goals by the rotated starters; 56 minutes; Raphinha's 34; Rodri seventy-two; thirty-four; Málaga away Saturday | INC; LU; NXT | PASS |

The 67 unchanged paragraphs (including all 22 image and caption blocks) are byte-identical to verified_clean.md, so they keep their PASS from check-a.md round 3. Title and standfirst are identical to verified.

**Result for (1):** every number, name and minute in final.md agrees with raw. The per-paragraph digit lists equal verified_clean in all 90 paragraphs.

## (2) Paragraph-by-paragraph: claims not supported by verified draft or raw

23 paragraphs differ from verified_clean.md. Reconcile.md says it restored 27 of Gemini's 56 changes, which leaves 29 kept edits. My paragraph-level diff finds 23 changed paragraphs, consistent with several kept edits sitting in the same paragraph. I reviewed every changed paragraph.

| Para | Change | Assessment |
|---|---|---|
| 3, 5 | Intro reworded; "heavyweights saved for City" | Supported |
| 7 | "that is a master pivot running the **entire** circulation" | **Not supported (N-F2).** Rodri's 65 passes were only 5th among Barça players (Cubarsí 96, Koundé 85, Eric García 82, Cancelo 71). Verified said "a pivot running the circulation". |
| 8 | Shape and positions reworded | Supported (AP) |
| 24, 25, 27 | Sub sequence; "Not here."; 2-0 build-up | Supported |
| 31 | "That settles the first half of our pre-match question" | Supported (the 2-0 came at 57'). Advisory: a reader could mistake "first half" for the match half; "first part" is safer. |
| 39, 42, 46, 48, 50, 52, 53, 55 | Stylistic rewording around the same numbers | Supported (see table above). "Cleanest look of the night after Raphinha's tap-in" = 0.58, 2nd-highest xG in the match. |
| 57, 59, 60 | Consequence and cause; physical contest | Supported |
| 63 | "His three half-time changes **altered** the geography of the contest, **lifting** Celta's share of possession from 31 per cent to 41 and **nudging** their shot count from 3 to 5." | **Not supported (N-F1).** Raw shows only before and after, not cause. Check B round 1 (A3) changed this exact sentence to the non-causal "After his three half-time changes the game's geography did shift", and the same paragraph still hedges ("Whether those spaces were cracked open by the substitutions or the scoreline"). Gemini reintroduced the causal claim, and the two sentences now contradict each other. |
| 64, 67, 69, 74, 78, 82 | Rewording | Supported |
| 87 | "Gavi and Gordon buried strikes the probability models said they had no business scoring" | Acceptable. Hyperbole with the same meaning as verified ("scored what the model said they should not"); xG 0.06 and 0.03. |
| 87-90 | "still cruise", "late consolation goal", "the exact same rotation question" | Supported |

I found no wrong game state and no invented events, players or minutes in final.md. Reconcile's restored paragraphs (including the P80 "four-goal cushion" and P85 errors) are restored correctly: those paragraphs equal verified_clean.

## (3) HTML (barcelona-4-1-celta-vigo-match-review.html)

| Check | Result |
|---|---|
| Figures | 22 `<figure>` blocks, placeholders {{CHART_01}} to {{CHART_22}} in order | PASS |
| Alt text | All 22 equal to the draft's verified alt text | PASS |
| Captions | All 22 equal to the verified captions | PASS |
| Body | 87 blocks (paragraphs, h2, figures) equal to final.md in order | PASS |
| "Sofascore" in text or markup | 0 | PASS |
| "the chart shows" / "chart shows" / "this chart" | 0 | PASS |
| Title and standfirst | Not in the HTML body. They go to Ghost as title and custom_excerpt (notes.md excerpt = standfirst, 184 chars). | PASS (expected) |

## (4) Headings

The title and the 8 H2s in final.md are identical to verified_clean.md and draft.md. The 8 H2s in the HTML are identical too. PASS.

## Counts

- Items checked: 17 number rows in (1) + 67 unchanged paragraphs carried as a group (1) + 23 changed paragraphs in (2) + 7 HTML checks in (3) + 1 headings check in (4) = **50 check rows** (covering all 180 body numbers and all 90 paragraphs).
- Passed: **48**. Open errors: **2** (both characterisation, neither numeric). Advisory: 1 (para 31).

## Open errors and exact fixes (apply to final.md and the HTML)

**N-F1 (para 63, causal claim reintroduced, contradicts the same paragraph and the check-B A3 fix)**
- old: `Still, give Giráldez his due. His three half-time changes altered the geography of the contest, lifting Celta's share of possession from 31 per cent to 41 and nudging their shot count from 3 to 5.`
- new: `Still, give Giráldez his due. After his three half-time changes the geography of the contest shifted: Celta's share of possession rose from 31 per cent to 41 and their shot count from 3 to 5.`

**N-F2 (para 7, overclaim)**
- old: `that is a master pivot running the entire circulation.`
- new: `that is a pivot running the circulation.`

Advisory, optional (para 31): `That settles the first half of our pre-match question` -> `That settles the first part of our pre-match question`.
