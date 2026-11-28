# Video plan (3 minutes, screen recording, your own voice)

The rules: a screen recording with your voice, no AI-generated video. This is a shot list and
talking points, not a script to read. Say it in your own words.

Before you hit record:
- Docker Desktop running, `docker compose up -d` done, Ollama running.
- Terminal at the repo root, font size up.
- Open in tabs: `team.yml`, `prompts/invert.md`, `fightnight/corrupt.py`, the latest `fight-card.md`.
- A fight takes about 4 minutes on this laptop. Start `SEED=12345 ROWS=50 uv run fight.py`
  at the top of the recording and cut while it runs, or show a run that already finished.

## 0:00 to 0:20, the thesis

Open `site/index.html` (serve it with `python -m http.server 8765 --directory site`, then
http://localhost:8765; Otari already has port 8000) and let the intro play for its ten seconds: the messy row, the rule
labels, the repair, the pull-back. It is your own page, so recording it is fine. Then flip to
`fightnight/corrupt.py` and scroll past `_VENDORS`, `_CATEGORY_SYNONYMS`, `_messy_date`.
Points:
- The messy file is made by a public function with public tables.
- Every corruption has a one-line inverse. We wrote the inverse as a prompt.

## 0:20 to 1:10, one row through the rules

Show `prompts/invert.md` next to a messy row in `data/messy.csv`. Walk one row:
- date `14/3/2026`: first number is 13 or more, so it is the day.
- amount `$1,234.50`: strip the symbol and comma, two decimals.
- category `GROCERY`: ignored. The category is read off the vendor's line in the roster.
- vendor `wHOLE hARVEST mARKET`: case-insensitive roster lookup.
- note with curly quotes: the notes stage strips them.
Then one swapped row (a word in amount, a number in category) and one junk row (empty id, dropped).

## 1:10 to 2:10, the fight and the card

Show the fight running in the terminal: the stock team, then ours, request by request.
Then `fight-card.md`:
- the delta against stock,
- clean cells broken,
- duplicates kept 0, junk kept 0,
- repair per GB,
- requests served locally 100%.
Show `team.yml`: invert, notes, the category route, the dedup stages. Say why the route
exists: rows are shuffled, so copies of an id are usually in different batches, and the
route puts them back together.

## 2:10 to 3:00, what we measured and what failed

Show the results table in README.md:
- the seed table,
- 1.5b against 3b,
- batch 10 against batch 5: at 10 the model wrote one row's values under another row's id.
One thing that failed and the fix. Pick one:
- the model emptied clean notes inside invert, so notes became their own stage;
- a curly quote in a prompt crashed the fight on Windows (cp1252), so the prompts are ASCII;
- a Windows checkout changes the referee hash through CRLF line endings.
