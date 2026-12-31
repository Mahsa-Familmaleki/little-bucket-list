# Little Bucket List: start here

For Claude (or any helper) continuing this project. Last updated Dec 31, 2026.

## Who and what
- Owner: Mahsa, Chicago. Please use simple English and short, clear steps.
- A free, mobile-friendly website of activities for little kids near Chicago: 100 places, 4 events, 40 birthday party places.
- No accounts. "My list" is saved only in each visitor's browser.
- Planned address: https://littlebucketlist.netlify.app (it looked free on Dec 31, 2026; Netlify decides when the site is named).

## Files
- `site/`: the website app. Edit `site/index.html` directly. Data is in `site/data/`.
- `web/`: the finished website to put online. Never edit by hand.
- `pages.py`: makes `web/`. Run `python3 pages.py https://littlebucketlist.netlify.app` from this folder. Change the address if it changes.
- `build.py`: makes the data from the Excel file. Running it replaces `site/data`, so later data fixes made there would be lost.
- `parties.py`, `parties.json`: birthday party facts.
- `tests/`: browser checks (Playwright). Run from this folder. Serve `web` on port 8131 for `all_pages.py` and `birthdays.py`, and `site` on port 8130 for `app.py`. `all_pages.py` also remakes `site/share.jpg`.

## Status
1. DONE: website, page for each place, SEO, AI-assistant files, privacy note, checks.
2. DONE: GitHub account Mahsa-Familmaleki, repository `little-bucket-list` (only a README inside).
3. DONE: GitHub connected to Claude (Dec 31, 2026).
4. DONE: project files are in the repository.
5. DONE: Netlify site `littlebucketlist` is linked to this repository. `netlify.toml` publishes `web`. The repository is public (free Netlify blocked Claude's pushes while it was private).
6. DONE: Google Search Console verified (tag in `site/index.html`) and `sitemap.xml` submitted (Dec 31, 2026).
7. PARTLY: scheduled task "Little Bucket List daily check" runs at 5:37 AM Chicago time.

## Daily update plan
Every morning, check about 12 places (oldest check first, plus holidays and events) on each venue's own website.
- Save a price, age or hour only when the venue's own page clearly says it. Never guess.
- Remove finished events and update the "last checked" date.
- Ask Mahsa before saving if a place looks closed or a price changes a lot.
- Run `pages.py` and the tests before saving. If a test fails, save nothing and tell her.
- If it uses too much of the plan, run every 2 or 3 days.

## Known gaps
- 77 of 100 places have no full family price, and 78 have no age information.
- Many Thursday and Friday hours are New Year holiday hours. Check these first.
- Pages with few facts are hidden from Google (`noindex`) until facts are added.
- The list covers the Chicago area, not all of Illinois.
- A company named Bucket Listers has a similar Chicago brand. Get trademark advice before spending money on the name.
- Netlify credits: the free plan has 300 a month and each production publish uses 15. At zero, all sites in the account pause. Put [skip netlify] in commit messages that should not publish.
