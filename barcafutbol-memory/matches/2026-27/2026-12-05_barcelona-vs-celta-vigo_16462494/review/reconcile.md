# Reconcile: Gemini prose pass vs verified draft

Gemini model gemini-4-argon, temperature 0.4. The full-draft call timed out twice (60s), so the same text was sent in two halves split at the heading 'Adeyemi Did Lamine's Job...'; outputs joined in gemini_out.md.

Gemini number_check: part A new_in_rewrite ['0 x1','3 x1','0.03 x1'], missing []; part B missing ['98 x1'], new [].

Paragraphs compared: 90 (alignment 1:1). Gemini changed 56; restored to verified text: 27; Gemini polish kept: 29.

Checks on reconciled text: headings identical to verified; 22 placeholders present in order (01-22); banned strings absent; per-paragraph sorted number lists identical to verified.

## Paragraphs restored to verified text

- P10 ("Adeyemi's average position sat at 64 per cent of the way up the pitch ..."): adds claim: 'it explains the entire second half' (verified: 'It matters later')
- P12 ("There was a moment in the fourth minute that could have changed the sh..."): 'nearly altered the script' overstates 'could have changed'
- P13 ("Did they dominate the first half, or just have the ball?..."): US spelling 'monopolize' (house style is British)
- P15 ("They dominated. Barça were on top in 39 of the 46 first-half momentum ..."): adds tactical claim 'counter-pressure ... genuine menace'; 'territorial edge' misdescribes momentum readings
- P16 ("Pressure is not the same as chances, and this is where the rotated XI'..."): meaning shift: pressure vs 'clinical execution' instead of pressure vs chances
- P18 ("The best of them fell to Gordon in the 29th minute, a chance worth 0.3..."): adds characterisation 'a clean look' for the 0.39 chance
- P19 ("Then Gavi decided he had seen enough. The goal came in the 42nd minute..."): replaces 'a position the model barely rated' with unsupported 'almost nobody treats as a shooting lane'
- P21 ("The move data holds one action, the shot itself: no pass recorded befo..."): 'settle the debate' overclaims (verified: 'settle one thing at least'); 'venom' adds characterisation
- P22 ("Gavi was rated 8.0 for his 56 minutes, both his shots were on target, ..."): 'seize control of a match' overclaims (verified: 'try something')
- P28 ("That ball travelled about 43 metres forward. Gordon carried it 14 metr..."): adds 'from an angle' (not in verified); US spelling 'meager'
- P30 ("The finish raised it to 0.69 xGOT. Trite to say a winger made somethin..."): NUMBER: adds an extra 0.03; adds 'sheer individual execution' claim
- P33 ("Which leaves the obvious next question. If the starters had the game, ..."): 'already had Celta beaten' overclaims 'had the game'
- P35 ("It bought a goal he made for himself. Raphinha started the move with a..."): NUMBER: adds '3-0' framing; adds 'darted into space' (not in verified move description)
- P36 ("The fourth goal was a tap-in from under two metres, and almost all of ..."): adds action 'round him' (verified: 'already beyond him')
- P38 ("His shot across goal is logged as the assist, and Raphinha met it unde..."): 'almost the entire goal' overclaims 'Most of the goal'
- P41 ("The honesty check belongs here. Against the 15 Barça outfield players ..."): 'he executed it' changes verified 'He ended it'
- P44 ("One striker's finishing, mostly. Raphinha's 1.19 of xG plus xA dwarfs ..."): adds claims 'largely a product of fewer minutes and game state' and 'plenty left in the tank for Manchester City'
- P49 ("The number is fair; the way he earned it is the story...."): adds 'relentless'
- P62 ("It came from what each side did once it got forward. Celta actually en..."): 'crossed the final line' is unclear/inaccurate for 'got forward'
- P66 ("Barça's play leaned down the left, where Cancelo's 98 touches and Eric..."): NUMBER: merges the two 98s into 'apiece' (98 x2 -> x1); adds 'Predictably' and 'where Barça gambled most'
- P70 ("The goalkeepers tell a different story again. Joan García made 4 saves..."): adds claim 'the mechanism of the rout snaps into focus'
- P72 ("The audit on this one cuts both ways. Barça scored 0.67 more than thei..."): adds causal claims 'because Radu cratered', 'gifted by the opposition gloves', 'rescued that figure'
- P76 ("Javi Rodríguez and Moriba moved it through midfield, Swedberg carried ..."): adds 'ten-per-cent scrap'; calls a 45-minute shift a 'cameo'
- P77 ("It cost nothing in the table, but the last stretch was Celta's. The fi..."): 'belonged entirely to the visitors' overclaims
- P80 ("Quiet, and deep. Pedri completed 26 of 28 passes, made 6 recoveries, c..."): FACT ERROR: 'managing a four-goal cushion' (Pedri came on at 1-0); 'per-90 scaling only distorts' changes meaning
- P84 ("Almost to the decimal, this was a normal Barça league night. 3.33 xG a..."): 'proves' overclaims verified 'does show'
- P85 ("That is why the table reads 45 points from 16 matches, 15 wins, nine c..."): FACT ERROR: 'with a game in hand' (verified: Real Madrid have played one game fewer)

## Step 5 code check (final.md vs verified_clean.md)

- Body number multiset identical (excluding image + caption lines): True (180 numbers in final body, 180 in verified body)
- Image embed lines identical byte-for-byte: True (22 embeds)
- Caption lines identical byte-for-byte: True (22 captions)
- Title and standfirst identical to verified: True
- final.md body word count (excluding image and caption lines): 2660
