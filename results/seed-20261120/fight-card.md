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
