# Submission: LEDGERLOCK

> The mess comes from a public function. We wrote its inverse as a prompt.

One model, `qwen2.5:3b` (official digest `357c53fb659c`), 1.93 GB of weights, every request
served locally through Otari. Team file `team.yml`, prompts in `prompts/invert.md`,
`prompts/notes.md` and `prompts/dedup.md`. Results page: https://ledgerlock-nine.vercel.app
(source in `site/index.html`).

## 1. Fight card

Every fight below ran through Otari on the same machine (Windows 11, Ryzen 7 7435HS, 16 GB RAM,
RTX 3050 Laptop 4 GB, Ollama 0.40.18, Otari 0.54.0) at the scored config, `ROWS=50
PRESET=medium`. The stock team ran first on the same file in every fight. All cards, logs and
console output are in [results/](results/).

<!-- TABLE -->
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
<!-- /TABLE -->

**Integrity notes for the judges.**
- The referee code sha on every card is `f8ffb651e804`, the sha of `fightnight/` at
  upstream `mozilla-ai/otari-fight-night@c90c3df`. The stock sha is the official
  `13571dac3037`. The answer-key check is clean on every card.
- The referee git commit on the cards is `33589fc`, this repo's first commit. That is what
  GitHub's "Use this template" produces: a fresh root commit with the template's files. Its tree
  is blob for blob identical to upstream `5b04833`. Running `check-card` from a clone of
  mozilla-ai's repo flags exactly that one thing, `referee commit 33589fc is not on
  origin/main`, and nothing else (FRICTION.md, item 5).
- This is a Windows machine. `.gitattributes` forces LF line endings, without which the referee
  hash would read `f9dd96db03c3` (FRICTION.md, item 4). The messy file hash on Windows differs
  from macOS for the same seed because of the platform text encoding (item 6). The rows are the
  same.

The card for the reference seed (`results/seed-20261120/fight-card.md`), pasted as generated:

<!-- CARD -->
---

# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+43.2 points**: net repair 84.1% vs 40.9% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-28T21:06:13+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Windows 11 (AMD64)
- CPU: AMD64 Family 25 Model 68 Stepping 1, AuthenticAMD
- RAM: 16 GB
- GPU: NVIDIA GeForce RTX 3050 Laptop GPU (4096 MiB)
- Ollama 0.40.18, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams\stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 40.9% | **84.1%** (+43.2) |
| Problems fixed | 54 / 88 | 80 / 88 |
| Clean cells broken | 18 | 6 |
| Cells exactly right (reference) | 80.4% | 93.2% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 34 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 15 |
| Request seconds (including failures) | 111.6 | 91.9 |
| Requests | 14 | 29 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 21.2 | 43.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 57.1%, amount 66.7%, category 31.6%, note 50.0%

Repair rate per column, yours: date 91.7%, vendor 85.7%, amount 88.9%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 29 |
| Errors | 0 | 0 |
| Prompt tokens | 19888 | 53314 |
| Completion tokens | 7709 | 5856 |
| Avg gateway latency (ms) | 7901 | 3089 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 13 | 63 | 48.5 | 5 | 0 |
| notes | qwen2.5:3b | 7 | 62 | 17.4 | 1 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 10 | 1.9 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 6 | 4.0 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 8 | 1.9 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 1 | 1.1 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 10 | 2.2 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 6 | 1.3 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 9 | 7.7 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 7 | 5.1 | 0 | 0 |
| dedup-other | qwen2.5:3b | 1 | 1 | 0.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 36548 | 3095 | 67.0% | 52.7% | ollama: 13 |
| notes | 9093 | 1072 | 17.2% | 19.0% | ollama: 7 |
| dedup-groceries | 1063 | 121 | 2.0% | 2.1% | ollama: 1 |
| dedup-dining | 830 | 264 | 1.8% | 4.4% | ollama: 1 |
| dedup-transport | 934 | 107 | 1.8% | 2.1% | ollama: 1 |
| dedup-utilities | 545 | 65 | 1.0% | 1.2% | ollama: 1 |
| dedup-rent | 1061 | 135 | 2.0% | 2.4% | ollama: 1 |
| dedup-entertainment | 843 | 81 | 1.6% | 1.4% | ollama: 1 |
| dedup-health | 997 | 523 | 2.6% | 8.4% | ollama: 1 |
| dedup-office | 876 | 350 | 2.1% | 5.5% | ollama: 1 |
| dedup-other | 524 | 43 | 1.0% | 0.8% | ollama: 1 |

Most request time: **invert** (52.7%). Most tokens: **invert** (67.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `bded790788be`. Team file sha256 `9d696b95e3b5`, stock `13571dac3037`.

---
<!-- /CARD -->

## 2. Team

**Why this split.** `fightnight/corrupt.py` is public and deterministic, and every corruption it
applies has a one-line inverse. So the prompts carry the generator's own tables (31 vendors with
their categories, 32 category words, 7 date shapes, 7 amount shapes, 4 junk rows) and one rule
per corruption, and the model's job is a lookup. Then the team is split by one fact about the
referee: it applies only the keys a model returns. A stage that returns only `id` and `note`
cannot break a date. So each stage owns a set of columns and returns nothing else.

| Stage | Owns | Job |
|---|---|---|
| `invert` (map, batch 5) | vendor, category, date, amount | The inverse of every format corruption. Category is read off the vendor's line in the roster, never off the category cell, which also undoes synonyms, blanks and swaps. Never drops a row. |
| `notes` (map, batch 10) | note | Maps the cell to one of the seven notes the generator can write, or empty. Drops rows with an empty id (junk). |
| `group` (route by category) | none | Puts every copy of an id in the same slice. |
| `dedup-*` (map, one batch per category) | drop only | Lists each id once and flags the repeated ones. It rewrites no values. |

**Which stage made the difference.** Four changes, each measured:

1. **`invert` at batch 5.** At batch 10 the model wrote one row's values under another row's id,
   wholesale. Same prompt, seed 20261120: 56.8% at batch 10, 89.8% at batch 5.
2. **Notes out of `invert`.** In one pass, the model kept emptying clean notes. A note fix earns
   the least and a broken note costs as much as a fix earns. Moving notes to their own stage cut
   clean cells broken from 7/2/5 to 2/3/1 on three seeds.
3. **The category route.** Rows are shuffled, so a duplicate and its original rarely share a
   batch and the model never sees both. Category is a function of the vendor, so after `invert`
   every copy of an id has the same category, and routing on it puts them in one small batch.
   Measured as a fight: on seed 12345 the same team without the route kept 4 duplicate ids and
   scored 79.0%, against 91.4% with it (`results/exp-e2-invert-b5-no-dedup-seed-12345/`).
4. **`invert` never drops.** With a drop rule, the model answered `{"id": "T0002", "drop":
   "true"}` for a real row whose only oddity was a blank category. The referee refuses that
   drop, so the row stayed exactly as messy as it came. Junk now goes to the `notes` and
   `dedup-*` stages. Six official fights each: 86.3% mean before (`results/v3/`), 88.2% after.

**What we cut.**
- An audit stage (verify, one retry). Over three seeds in the dev loop it scored 83.9% against
  86.0% without it; in a fight on seed 12345 it scored 93.8% against 91.4%. Both are inside the
  noise: two runs of `team.yml` on seed 20261120 scored 84.1% and 86.4%. It costs 47 seconds a
  fight (136 s against 89 s), so it is cut.
- `qwen2.5:1.5b`. It halves the weights and the time (0.99 GB, 50 s) and gets more repair per GB
  (57.4 against 47.4), but it repairs far less: 56.8% against 91.4% on seed 12345. The delta
  against stock is what the rerun ranks, so 3b stays.

The full table, with the runnable team file for each row, is in [README.md](README.md) and
[experiments/](experiments/). The results page, `site/index.html`, opens with a ten-second
intro that runs one messy row through the inverse.

## 3. Feedback (the friction log)

The facts and steps to reproduce are in [FRICTION.md](FRICTION.md).

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

- Docker Desktop 4.46 would not start: a stale `dockerInference` socket in
  `%LOCALAPPDATA%\Docker\run` could not be deleted; renaming the folder fixed it. `make fight`
  only reports a missing Docker pipe.
- A Windows checkout fails the integrity check: Git for Windows' `core.autocrlf=true` checks the
  referee out with CRLF, and the card shows referee `f9dd96db03c3` instead of `f8ffb651e804`.
- A prompt with a curly quote crashes the fight on Windows: `Path.read_text()` in
  `pipeline.py:145` uses cp1252.
- A repo made with "Use this template" fails `check-card` from mozilla-ai's clone, because the
  referee commit is the template copy's own root commit.
- No `make` on Windows; the three-command fallback in the README works.

**What did you look for in Otari (dashboard, logs, config) and not find?**

- The model's context length, and a warning when a request is near or past it. Ollama truncates
  silently at 4,096 tokens; I found the limit with `ollama ps`, not through Otari.

**Would you put Otari in front of your own local models after this? Why or why not?**

- Yes. Every model call goes through one endpoint, and the fight card proves which provider
  served each request. That accounting is worth it.

## 4. Video

https://youtu.be/u7dZjkJMGAI (2:16, screen recording with my voice)
