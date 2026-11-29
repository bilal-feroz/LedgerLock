# LEDGERLOCK

A team for [Mozilla Otari Fight Night](https://github.com/mozilla-ai/otari-fight-night), Jam Sesh #1.

> The mess comes from a public function. We wrote its inverse as a prompt.

`fightnight/corrupt.py` makes the messy CSV with a fixed set of corruptions and public tables:
a vendor roster, a vendor-to-category map, category synonyms, seven date shapes, seven amount
shapes, four junk rows. Every corruption has a one-line inverse. LEDGERLOCK puts those inverses
and tables in the prompts, so the model's job is a lookup, never a guess.

One model, `qwen2.5:3b`, 1.93 GB of weights. Every request goes through Otari to a local Ollama.

**Live page:** https://ledgerlock-nine.vercel.app (a ten-second intro runs one messy row through the inverse, then the results).

## Results

Six official fights through Otari on one Windows laptop (Ryzen 7 7435HS, 16 GB RAM, RTX 3050
4 GB), `ROWS=50 PRESET=medium`, stock first on the same file every time. Cards, logs and console
output for every row are in [results/](results/).

<!-- RESULTS -->
| Seed | LEDGERLOCK | Stock | Delta | Broken (ours / stock) | Dup kept | Junk kept | Seconds (ours / stock) | Net repair per GB |
|---|---|---|---|---|---|---|---|---|
| 20261120 | **84.1%** | 40.9% | **+43.2** | 6 / 18 | 1 | 0 | 92 / 112 | 43.6 |
| 20261120 (second run) | **86.4%** | 43.2% | **+43.2** | 6 / 23 | 0 | 0 | 113 / 163 | 44.8 |
| 12345 | **91.4%** | 21.0% | **+70.4** | 1 / 26 | 0 | 0 | 89 / 97 | 47.4 |
| 4242 | **87.1%** | 52.7% | **+34.4** | 1 / 12 | 0 | 0 | 89 / 99 | 45.1 |
| 777 | **89.4%** | 64.7% | **+24.7** | 2 / 4 | 1 | 0 | 96 / 104 | 46.3 |
| 31337 | **90.8%** | 54.0% | **+36.8** | 0 / 7 | 1 | 0 | 89 / 98 | 47.0 |
| **Mean of 6** | **88.2%** | 46.1% | **+42.1** | 2.7 / 15.0 | 0.5 | 0.0 | 95 / 112 | 45.7 |

Per-column repair, mean: date 92% (stock 82%), vendor 88% (stock 48%), amount 92% (stock 87%), category 96% (stock 42%), note 82% (stock 61%).
<!-- /RESULTS -->

### What each part earned

Fights on seed 12345, against `team.yml`'s 91.4% on the same file. Each row is a team file in
[experiments/](experiments/).

| Variant | Net repair | Seconds | GB | What it shows |
|---|---|---|---|---|
| `team.yml` | **91.4%** | 89 | 1.93 | |
| without the category route and dedup | 79.0% | 76 | 1.93 | 4 duplicate ids kept, their repairs score nothing. The route earns 12 points. |
| plus an audit stage (verify, one retry) | 93.8% | 136 | 1.93 | Inside the noise (two runs of `team.yml` on one seed differ by 2.3 points), and 47 s slower. Cut. |
| on `qwen2.5:1.5b` | 56.8% | 50 | 0.99 | More repair per GB (57.4 against 47.4), far less repair. Cut. |

Earlier steps, measured with a dev loop that runs the referee's own pipeline and grader straight
against Ollama (no Otari, no stock team): the first prompt at batch 10 scored 56.8% on seed
20261120 because the model wrote one row's values under another row's id; the same prompt at
batch 5 scored 89.8%. Splitting the job into a date and amount stage and a vendor, category and
note stage broke zero cells but lost vendor repairs (88.6%, 160 s). Moving notes into their own
stage cut clean cells broken from 7/2/5 to 2/3/1 on three seeds. Taking drops away from `invert`
lifted the six-fight mean from 86.3% to 88.2%. The full story is in [FRICTION.md](FRICTION.md).

## The team

```
messy rows
   |
   v
invert     map, batch 5     vendor, category, date, amount   (never a note, never a drop)
   |
   v
notes      map, batch 10    note, junk rows                   (returns only id and note)
   |
   v
group      route by category: every copy of an id now has the same category
   |
   +--> dedup-groceries  dedup-dining  dedup-transport ... dedup-other
             map, one batch per category, returns only ids and drop flags
   |
   v
clean rows
```

| Stage | Owns | What it does | Why it is its own stage |
|---|---|---|---|
| `invert` | vendor, category, date, amount | Applies the inverse of every corruption with the generator's own tables. Category is read off the vendor line in the roster, never off the category cell. It never drops a row. | One pass covers four columns, and three of them are pure lookups. When it was allowed to drop, it dropped real rows with a blank cell, and the referee kept them unrepaired. |
| `notes` | note | Maps the cell to one of the seven notes the generator can write, or empty. Drops rows with an empty id (junk). | Inside `invert` the model kept emptying clean notes. Notes earn the least and a broken one costs as much as a fix earns, so they get a narrow job. |
| `group` | none | Routes rows by the category `invert` wrote. | Rows are shuffled, so a duplicate and its original rarely share a batch. Category is a function of the vendor, so every copy of an id lands in the same slice. |
| `dedup-*` | none | Lists each id once and flags repeated ones. | It rewrites no values, so it cannot break a cell, and the referee refuses any drop of an id that appears once. |

The design rule behind the split: **the referee applies only the keys a model returns**
(`_apply` in `fightnight/pipeline.py`). A stage that returns only `id` and `note` physically
cannot break a date. So each stage is told which columns it owns, and returns only those.

## The inverse, column by column

| Corruption (rate per row, medium) | Example | Inverse | Stage |
|---|---|---|---|
| date shape (0.45) | `14/3/2026`, `March 14, 2026`, `20260314` | Parse, write `YYYY-MM-DD`. Slash date: first number 13 or more is the day, otherwise the month. Year is always 2026. | invert |
| amount shape (0.40) | `$1,234.50`, `USD 12.30`, `12.3`, `12.340` | Strip `$`, `USD`, commas, spaces. Always two decimals; a third decimal is always 0. | invert |
| category synonym (0.40) | `GROCERY`, `bills`, `Food & Dining` | Ignore the cell. Write the vendor's category from the roster. | invert |
| vendor case (0.35) | `wHOLE hARVEST mARKET` | Roster lookup, case-insensitive. | invert |
| spaces (0.30) | `  Taco  Lane`, `\tgift` | Trim and collapse. | invert, notes |
| curly quotes (0.10) | `“monthly”` | Strip. | notes |
| blank (0.06) | `""` | Category: from the vendor. Note: cannot be recovered, stays empty. | invert |
| swap (0.03) | amount `commute`, category `USD 0.85` | A word in amount and a number in category: swap back. | invert |
| exact duplicate (0.08) | same id twice | Flag the repeated id; the referee keeps one. | dedup |
| near duplicate (0.06) | `Noodle Hosue` | Same id: flag it. The typo is fixed by the roster lookup either way. | invert, dedup |
| junk row (0.04, at least 1) | header, `TOTAL`, dashes, blank | Empty id: drop. | notes, dedup |

## Reproduce

Windows: run `git config core.autocrlf false` before you clone, or the referee hashes will not
match `main` (see [FRICTION.md](FRICTION.md)). This repo's `.gitattributes` forces LF anyway.

```
uv run fight.py init-env
docker compose up -d
SEED=12345 ROWS=50 PRESET=medium uv run fight.py
```

With `make`: `SEED=12345 make fight`. Every experiment in the results table is a team file in
[experiments/](experiments/): `TEAM=experiments/e4-invert-1.5b.yml SEED=12345 uv run fight.py`.

## Files

- [team.yml](team.yml), [prompts/invert.md](prompts/invert.md), [prompts/notes.md](prompts/notes.md), [prompts/dedup.md](prompts/dedup.md): the team.
- [experiments/](experiments/): every variant measured, as runnable team files.
- [results/](results/): the fight cards behind every number here. `results/v3/` holds the cards of the previous prompt.
- [site/index.html](site/index.html): the results page, with a three.js intro that runs one messy row through the inverse. `uv run python site/build.py` refills it from the cards.
- [SUBMISSION.md](SUBMISSION.md): the submission, with the fight card.
- [FRICTION.md](FRICTION.md): what broke, as it happened.
- [docs/kit-README.md](docs/kit-README.md): the starter kit's own README.

Made from the [otari-fight-night](https://github.com/mozilla-ai/otari-fight-night) template.
`fightnight/`, `teams/stock*`, `data/`, `otari.yml` and `docker-compose.yml` are untouched.
Apache 2.0.
