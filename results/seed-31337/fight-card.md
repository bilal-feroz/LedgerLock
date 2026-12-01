# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+36.8 points**: net repair 90.8% vs 54.0% on 50 rows (54 messy, 87 problems), preset `medium`. Generated 2026-11-28T21:19:57+00:00.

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
| Net repair | 54.0% | **90.8%** (+36.8) |
| Problems fixed | 54 / 87 | 79 / 87 |
| Clean cells broken | 7 | 0 |
| Cells exactly right (reference) | 84.3% | 94.8% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 50 | 11 |
| Request seconds (including failures) | 98.1 | 89.0 |
| Requests | 12 | 25 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 28.0 | 47.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 72.7%, vendor 42.9%, amount 93.8%, category 45.8%, note 75.0%

Repair rate per column, yours: date 90.9%, vendor 95.2%, amount 87.5%, category 87.5%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 25 |
| Errors | 0 | 0 |
| Prompt tokens | 17149 | 45891 |
| Completion tokens | 6565 | 5302 |
| Avg gateway latency (ms) | 8121 | 3479 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 11 | 54 | 45.3 | 1 | 0 |
| notes | qwen2.5:3b | 6 | 54 | 17.1 | 0 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 5 | 1.6 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 13 | 3.1 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 6 | 5.6 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 5 | 4.7 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 5 | 4.1 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 6 | 1.4 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 7 | 4.6 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 6 | 1.4 | 0 | 0 |
| dedup-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 31039 | 2768 | 66.0% | 50.9% | ollama: 11 |
| notes | 7929 | 957 | 17.4% | 19.2% | ollama: 6 |
| dedup-groceries | 776 | 71 | 1.7% | 1.8% | ollama: 1 |
| dedup-dining | 1230 | 157 | 2.7% | 3.5% | ollama: 1 |
| dedup-transport | 820 | 344 | 2.3% | 6.3% | ollama: 1 |
| dedup-utilities | 771 | 295 | 2.1% | 5.3% | ollama: 1 |
| dedup-rent | 782 | 247 | 2.0% | 4.6% | ollama: 1 |
| dedup-entertainment | 836 | 81 | 1.8% | 1.6% | ollama: 1 |
| dedup-health | 881 | 301 | 2.3% | 5.2% | ollama: 1 |
| dedup-office | 827 | 81 | 1.8% | 1.6% | ollama: 1 |
| dedup-other | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **invert** (50.9%). Most tokens: **invert** (66.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=31337 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c871c5d3530d`. Team file sha256 `9d696b95e3b5`, stock `13571dac3037`.
