# Fixes, round 3: Rodri vs Marc Bernal

All nine items are fixed in draft.md. The .md and .html are re-exported, and the plain-text parity check between them passes. Chart 12 changed, so I re-rendered it and checked it by eye. **Body: 2,984 words.** Nothing was published, and Ghost, Typefully and git were not touched.

1. **Year-on-year tackles:**
   - The text now says the rise from 2.94 to 3.32 holds only with Elche: "though without Elche this season's figure is 2.39, below last season's".
   - "Mostly defensive" is replaced by "it shows mainly in recoveries".
   - "More aggressive" is replaced by "He wins the ball back more often without yet becoming more influential on it". That sentence rests on recoveries, 3.28 to 4.89.
   - Chart 12's footnote adds "Bernal's 26/27 tackles without Elche: 2.39 per 90". To make room I shortened its other notes.
2. **Rating sentence:** now reads "In the rating model, Rodri's passing component is 0.34 and Bernal's 0.11; their shooting components are -0.03 and -0.34; the shooting gap is the bigger one, so the rating says more about Bernal's finishing than his passing."
3. **Audit lead-in:** restored as "Three warnings before the verdict. The first is sample size." "All three warnings" now refers back to it.
4. **Standfirst:** now "Bernal wins more duels per 90". "More headers" is dropped. writer-notes is updated to match.
5. **Line 35:** now reads "Bernal leads on duels won, aerials won and key passes, and on tackles only because of a single match at Elche; without it he trails Rodri there too."
6. **"One afternoon":**
   - The heading is now "Eight Tackles at Elche, and Rodri Reads the Pass First".
   - The intro is now "Start at Elche on 23 August…" and "That match carries…".
   - The only "afternoon" left is the sample-size line ("a single bad afternoon moves his averages"), which is a different usage.
7. **Chart 08 intro:** now "Against the other regular midfielders, Rodri is the safest and most prolific passer in the squad, and Bernal the most frequent duel winner." It no longer repeats the caption's count.
   - The trace points to Rodri's 100th percentile for accurate passes, pass accuracy and possession lost, and Bernal's for duels won.
8. **Tackle success:** now "outside Elche Bernal won 10 of 13, 77%, so the gap reverses".
   - 76.9% is added to derived.json as `bernal_tackle_splits_laliga.without_elche.won_pct`, computed from the raw lineup counts.
9. **Game state:** now "The score at the moment he came on is in our data only for his three half-time entries".
   - Traced to the half-time scores for Alavés and Málaga in the heatmap events, and for Aston Villa (1-0) in the UCL file.

**Cuts to stay under 3,000 words:**
- The opening's "and the change barely registered. It should have, because it was a familiar move." The paragraph now ends "Barça won 6-0."
- "The European gap in accuracy is smaller than the league one, on a thinner sample still."
