# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+34.4 points**: net repair 87.1% vs 52.7% on 50 rows (57 messy, 93 problems), preset `medium`. Generated 2026-11-28T21:12:58+00:00.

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
| Net repair | 52.7% | **87.1%** (+34.4) |
| Problems fixed | 61 / 93 | 82 / 93 |
| Clean cells broken | 12 | 1 |
| Cells exactly right (reference) | 82.7% | 95.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 17 |
| Request seconds (including failures) | 99.4 | 89.1 |
| Requests | 12 | 27 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 27.3 | 45.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.2%, vendor 47.4%, amount 95.5%, category 37.9%, note 83.3%

Repair rate per column, yours: date 94.1%, vendor 78.9%, amount 86.4%, category 93.1%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 27 |
| Errors | 0 | 0 |
| Prompt tokens | 17494 | 49123 |
| Completion tokens | 6469 | 5705 |
| Avg gateway latency (ms) | 8185 | 3201 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 12 | 57 | 45.5 | 2 | 0 |
| notes | qwen2.5:3b | 6 | 56 | 15.9 | 0 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 4 | 1.0 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 3 | 0.7 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 12 | 9.9 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 7 | 5.7 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 5 | 1.1 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 4 | 3.7 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 7 | 1.6 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 7 | 1.4 | 0 | 0 |
| dedup-other | qwen2.5:3b | 1 | 3 | 2.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 33763 | 2883 | 66.8% | 51.0% | ollama: 12 |
| notes | 8015 | 986 | 16.4% | 17.9% | ollama: 6 |
| dedup-groceries | 717 | 55 | 1.4% | 1.1% | ollama: 1 |
| dedup-dining | 660 | 39 | 1.3% | 0.8% | ollama: 1 |
| dedup-transport | 1159 | 683 | 3.4% | 11.1% | ollama: 1 |
| dedup-utilities | 879 | 399 | 2.3% | 6.4% | ollama: 1 |
| dedup-rent | 774 | 55 | 1.5% | 1.2% | ollama: 1 |
| dedup-entertainment | 724 | 250 | 1.8% | 4.1% | ollama: 1 |
| dedup-health | 889 | 97 | 1.8% | 1.8% | ollama: 1 |
| dedup-office | 883 | 91 | 1.8% | 1.6% | ollama: 1 |
| dedup-other | 660 | 167 | 1.5% | 2.8% | ollama: 1 |

Most request time: **invert** (51.0%). Most tokens: **invert** (66.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=4242 PRESET=medium ROWS=50 make fight`. Messy file sha256 `6342c9425895`. Team file sha256 `9d696b95e3b5`, stock `13571dac3037`.
