# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+35.2 points**: net repair 88.6% vs 53.4% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-28T20:35:47+00:00.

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
| Net repair | 53.4% | **88.6%** (+35.2) |
| Problems fixed | 57 / 88 | 81 / 88 |
| Clean cells broken | 10 | 3 |
| Cells exactly right (reference) | 83.1% | 96.0% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 36 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 16 |
| Request seconds (including failures) | 119.7 | 91.3 |
| Requests | 14 | 27 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 27.7 | 45.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 61.9%, amount 77.8%, category 31.6%, note 50.0%

Repair rate per column, yours: date 91.7%, vendor 90.5%, amount 94.4%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 27 |
| Errors | 0 | 0 |
| Prompt tokens | 19887 | 50235 |
| Completion tokens | 8097 | 5755 |
| Avg gateway latency (ms) | 8473 | 3299 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 13 | 63 | 48.3 | 0 | 0 |
| notes | qwen2.5:3b | 6 | 57 | 16.7 | 1 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 10 | 2.1 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 6 | 4.1 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 8 | 1.9 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 1 | 1.1 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 9 | 2.1 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 6 | 1.6 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 9 | 7.9 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 7 | 5.5 | 0 | 0 |
| dedup-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 34988 | 3095 | 68.0% | 52.9% | ollama: 13 |
| notes | 8144 | 1001 | 16.3% | 18.3% | ollama: 6 |
| dedup-groceries | 1063 | 121 | 2.1% | 2.3% | ollama: 1 |
| dedup-dining | 830 | 264 | 2.0% | 4.5% | ollama: 1 |
| dedup-transport | 937 | 107 | 1.9% | 2.1% | ollama: 1 |
| dedup-utilities | 545 | 65 | 1.1% | 1.2% | ollama: 1 |
| dedup-rent | 1004 | 117 | 2.0% | 2.3% | ollama: 1 |
| dedup-entertainment | 843 | 93 | 1.7% | 1.8% | ollama: 1 |
| dedup-health | 1005 | 529 | 2.7% | 8.7% | ollama: 1 |
| dedup-office | 876 | 363 | 2.2% | 6.0% | ollama: 1 |
| dedup-other | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **invert** (52.9%). Most tokens: **invert** (68.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 10712
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `bded790788be`. Team file sha256 `2cda467dee06`, stock `13571dac3037`.
