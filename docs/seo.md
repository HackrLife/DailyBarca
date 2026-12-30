# Search and AI discovery

How dailybarca gets found on Google, Bing, ChatGPT, Claude and Perplexity.

## For every edition

1. Put the player or club name in at least three story headlines. People search for "Yamal injury", so a headline that never says Yamal can't match it.
2. Write a `brief:` line of 60 to 110 characters. It becomes the text under the link in search results.
3. State the fact in the first sentence of a story, then the opinion. Assistants quote the sentence that answers the question.
4. Say who reported it and link the report.
5. Keep the opinion. Google's own advice for AI results is a clear point of view, because a plain summary exists everywhere else.
6. Describe each picture in its caption. The caption is also its alt text.
7. Correct mistakes on the edition's own page. The page's "last changed" date updates itself.
8. Link one BarcaFutbol piece, and link back to dailybarca from BarcaFutbol.

## Leave alone

- One address per edition, for example `/editions/2026-12-29`. Never rename it.
- No extra pages made for keywords, and no hidden text. Google treats both as spam.
- No tricks for AI search. Google says no special file or markup is needed.

## What the site does by itself

`scripts/seo.py` runs after `scripts/build_editions.py` and writes:

| Output | Purpose |
|---|---|
| Title, description, canonical address, share card | Search results and link previews |
| NewsArticle data with author, dates and the reports cited | Tells search engines what the page is and who wrote it |
| `sitemap.xml` | Every edition |
| `news-sitemap.xml` | The last two days, for Google News and Top Stories |
| `feed.xml` | RSS readers and AI tools |
| `robots.txt` | Lets in all search engines and AI assistants, including those that train on pages |
| `llms.txt` | A short guide for AI tools. Google ignores it |
| `404.html`, icons, `share.png` | Missing pages, browser tab, link previews |

`content/published.json` remembers when each edition was published and last changed. Don't delete it.

`.github/workflows/publish.yml` runs all of this when an edition reaches `main`, then tells Bing through IndexNow.

The site's address is set once, as `SITE` in `scripts/seo.py`. It is `https://dailybarca.com`, so attach that domain before the new design goes live.

## Each week, in Search Console

- Pages: are new editions indexed? If not, open one with URL Inspection and read the reason.
- Performance: which searches bring people in, and which pages show often but rarely get clicked? Rewrite those `brief:` lines.
- Bing Webmaster Tools, AI Performance: which editions Copilot cites.
