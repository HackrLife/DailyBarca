# Gemini reconciliation: Barcelona 2-1 Manchester City review

## Input

- **Model:** gemini_rewrite (gemini-4-argon).
- **Text sent:** the verified draft.md after the independent fixes, with trace comments stripped (gemini_in.md).
- **First attempt:** the whole draft in one call timed out after 60 s. An earlier test call with a placeholder draft returned nothing usable.
- **Second attempt:** the draft was sent in three parts (gemini_in_a.md, gemini_in_b.md, gemini_in_c.md), split at "## A 4-3-3…" and "## Raphinha's Seven Shots". Each part went with instructions to keep every number, name, minute, heading, image line and caption, and to add no facts or chart descriptions.
- **Gemini's number check:**
  - Part 1 flagged new numbers 34, 39, 73, 1.34 and 0.82 (repeats of existing figures).
  - Parts 2 and 3 flagged none.
  - All three parts had nothing missing.

## Kept (prose polish only)

Smoother sentences across all three parts. For example:

- "by the touchline"
- "Raphinha has darted…"
- "The whole goal lives inside Olmo's pass…"
- "Even so, it agrees with the shots"
- "39 minutes locked at 1-0"
- "outshot City ten to two"
- "Barça logged a higher share of their points in their own third"
- "He touched the ball just 24 times. He only needed one of them."

## Restored or removed (Gemini additions and changes reversed)

**Part 1**
- Removed the added parenthesis "(finishing 1.34 to 0.82 overall)".
- Removed the added "at 34'" and "at 73'".
- Restored the hedge "Caution as much as ambition, I think." Gemini had turned it into the assertion "a move driven by caution as much as ambition".

**Part 2**
- Restored "Start with where the three goals came from." and "Then widen out to the rest." These carry the chart intro method, close-up then widen.
- Restored "arriving in the space his average says he lived in". Gemini had overclaimed "inhabited all night".
- Removed the added interpretation "the shape grows even more fluid".
- Restored "City competed with it on everything else". Gemini had changed "with" to "without".
- Removed "whistled", "bit back", "pulled the trigger", "pre-shot xG" and "shot ledger".

**Part 3**
- "proves it was no fluke" went back to "says it was not a one-off" (overclaim).
- "the later changes came with the lead to hold" was restored. Gemini had written "purely to lock down the lead".
- "level at best after Maresca's changes" was restored. Gemini's "once Maresca emptied his bench" was false: Maresca made 4 substitutions.
- "a structure built in the first half" was restored. Gemini had "structural muscle memory".
- "Olmo's pass went to the one player who was always going to be there" was restored.
- The attributions "Olmo told Goal" and "Maresca told the Spanish agency EFE" were kept verbatim, as paraphrase, with no quotation marks.

## Result

final.md matches the verified draft:

- Same number tokens; the only difference is "39" in figures where the draft wrote "Thirty-nine".
- Same 20 image and caption blocks.
- Same 11 headings.
- Same names.

The frontmatter is added: title, standfirst, meta_title (64 characters), meta_description (160 characters), slug and tags.

Gemini's raw outputs were returned inline by the tool and not saved verbatim. The reconciled text is final.md.
