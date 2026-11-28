# LEDGERLOCK

A team for [Mozilla Otari Fight Night](https://github.com/mozilla-ai/otari-fight-night), Jam Sesh #1.

> The mess comes from a public function. We wrote its inverse as a prompt.

`fightnight/corrupt.py` makes the messy CSV with a fixed set of corruptions and public tables:
a vendor roster, a vendor-to-category map, category synonyms, seven date shapes, seven amount
shapes, four junk rows. Every corruption has a one-line inverse. LEDGERLOCK puts those inverses
and tables in the prompts, so the model's job is a lookup, never a guess.

One model, `qwen2.5:3b`, 1.93 GB of weights. Every request goes through Otari to a local Ollama.

<!-- RESULTS -->

## The team

```
messy rows
   |
   v
invert     map, batch 5     vendor, category, date, amount   (never returns a note)
   |
   v
notes      map, batch 10    note                              (returns only id and note)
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
| `invert` | vendor, category, date, amount | Applies the inverse of every corruption with the generator's own tables. Category is read off the vendor line in the roster, never off the category cell. | One pass covers four columns, and three of them are pure lookups. |
| `notes` | note | Maps the cell to one of the seven notes the generator can write, or empty. | Inside `invert` the model kept emptying clean notes. Notes earn the least and a broken one costs as much as a fix earns, so they get a narrow job. |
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
| junk row (0.04, at least 1) | header, `TOTAL`, dashes, blank | Empty id: drop. | invert, dedup |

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
- [results/](results/): the fight cards behind every number here.
- [SUBMISSION.md](SUBMISSION.md): the submission, with the fight card.
- [FRICTION.md](FRICTION.md): what broke, as it happened.
- [docs/kit-README.md](docs/kit-README.md): the starter kit's own README.

Made from the [otari-fight-night](https://github.com/mozilla-ai/otari-fight-night) template.
`fightnight/`, `teams/stock*`, `data/`, `otari.yml` and `docker-compose.yml` are untouched.
Apache 2.0.
