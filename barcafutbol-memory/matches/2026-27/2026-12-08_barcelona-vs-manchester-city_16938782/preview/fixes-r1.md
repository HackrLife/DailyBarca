# Fixes, round 1: Barça v Manchester City preview

Source reports: preview/check-a.md (4 errors), preview/check-b.md (17 errors), coordinator list (19 items). No git, Ghost or Typefully touched.

## New data
- Copied Checker B's files unchanged into raw/ with a 'fresh-' prefix: raw/fresh-fresh-pull-summary.json, raw/fresh-team-2817-squad.json, raw/fresh-team-17-squad.json. Added runs 9-10 (Pu6ijH5ZWQERaYtS5 / ZKTNrVYMCvVsVHNYI; 8vanv8RHUFriF4wE6 / PcQXCOKItHy59mcow) to raw/runs.md, noting that the summary file is a checker-written summary, not a verbatim dataset response.

## Fix list
1. Referee: "had not been named" replaced by "Clement Turpin will referee", traced to raw/fresh-fresh-pull-summary.json:match_identity.referee (spelling as in the data).
2. Bernal: moved from the absentee list to doubtful alongside Christensen (traced to the fresh pull); beIN sentence now reads that his reported return to training "fits his move from out to doubtful in the latest injury data".
3. Title, H1, standfirst, custom_excerpt, meta_title: Haaland big-chance framing dropped. New thesis: "City have won one of their last five and concede early. Flick's depleted side has to win the first half hour." Standfirst uses 8 of 17 league goals against in the first half hour. "Barça" now used in title, H1 and meta_title (slug unchanged ascii; the brief-specified tag "Barca vs Manchester City" left as briefed).
4. H2 changed to "Fourth Against Eighth: A Six-Pointer On The Top-Eight Line"; first line now says round 6 of 8 decides nothing on its own.
5. Last-15 paragraph: "is a pattern" removed; now "six of 18, a third of the total; sixteen games is a small sample, a warning rather than a law". City's 46-60 goals no longer called "late": "eight between the 46th and 60th minutes and five after the 75th".
6. "I would not bet on" replaced by "I would not expect the misses to continue".
7. Enzo "level with/beside Haaland" changed to "ahead of Haaland" in prose (trace with averageX 66.5 v 56.9) and in the chart 06 subtitle. Chart 06 re-rendered and re-opened.
8. Chart 03 subtitle now "Both keep the ball; Barça shoot and sprint far more". Re-rendered, re-opened.
9. Chart 10 alt text: pass accuracy moved to Cubarsí; chart 10 subtitle now "With Lamine and Pedri out, this is who is left". Re-rendered, re-opened.
10. Chart 12 (article and x-12): the aerial win % row removed from the per-90 bars and printed as text under each panel ("Aerial duels won: 8 of 10 (80.0%)" / "7 of 13 (53.8%)"); both shared measures (aerials won per 90, aerial win rate) marked with *, footnote rewritten; subtitle "Each in his own role; aerial duels are the measure they share". Values now printed to 2 decimals (1.75 not 1.8). Prose now gives aerials per 90 (2 v 1.75) as well as the counts. Both PNGs re-opened.
11. Chart 07: legend moved off the pitch into the bottom margin (figure legend, one row). Re-opened.
12. Chart 14 and x-14: goalkeeper labels placed beside the marker on the pitch side, no longer crossing the goal lines; small source line now reads "Data: Sofascore · Predicted XI: Sports Mole" in the same understated style. Both re-opened.
13. Chart intros: chart 05 now introduced number first ("4.44 xG for and 4.66 against: City have not dominated..."), chart 06 by a plain claim, chart 07 consequence first ("Stop two players and most of City's threat goes with them."), chart 10 by a claim naming the five players. No two consecutive charts are now brought in the same way; no teaser questions before 05, 07 or 10.
14. "So here is each man's own Champions League profile..." cut; replaced by the point ("Only aerial duels are measured the same way for both, and they are the worrying part.").
15. "City's shows nobody missing" now "City's injury list shows nobody missing" (traced to raw and the fresh pull).
16. Thread post 4 heading now "Barça's survivors, LaLiga 26/27:".
17. Thread post 1 now "City on 10, eighth, above Sporting and Dortmund on goal difference." Post 3 also drops the 7-big-chances line and adds "Four games, a small sample" to match the new framing.
18. "from his Chelsea days" cut; only "Maresca leads Flick 1-0" from raw/headToHead.json managerDuel. Also cut "Maresca's old club" for Chelsea.
19. Press-only items:
   - Pedri injured against Celta: now attributed in the opening to the club statement relayed by Goal (linked); team-news line already linked to Goal.
   - Rodri: "facing the club he left in the summer" cut; the Guardian (AOL syndication, linked) sentence now carries "his reunion with City, his former club".
   - Semenyo: "back in the starting XI" replaced with raw-supported "started at Brentford after not starting at Arsenal or Leeds" (lineups files).
   - Lamine's return timeline stays attributed to the club statement via Goal (linked). No other return dates used.

## Also added (from Checker A's notes)
- Elliot Anderson went off injured against Leeds in the 75th minute (raw incidents, injury=true) but played 90 minutes at Brentford: one sentence in team news, traced.

## After the fixes
- Word count: 2,195 words of prose (2,494 with headline and captions), excluding comments. In range.
- Thread char counts (Python len): 284, 285, 262, 292, 342. One emoji, three hashtags in the last post only, no "!", no we/us/our.
- Charts re-rendered: 03, 06, 07, 10, 12 (+x-12), 14 (+x-14); each re-opened and checked (labels, sides, clipping, credit line, understated data line). chart-data 03, 06, 07, 10, 12, 14 regenerated by the build.

## Not fixed / left as is
- The tag "Barca vs Manchester City" keeps the unaccented form specified in the brief's tag list.
- Checker A note on chart 14 carrying "Data: Sofascore": kept per the house rule (data line on every chart) and now paired with "Predicted XI: Sports Mole".
- All press items remain SNIPPET (not verified on the page); the Maresca quote still needs checking before publishing.
