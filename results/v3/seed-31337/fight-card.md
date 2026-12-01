# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+27.6 points**: net repair 83.9% vs 56.3% on 50 rows (54 messy, 87 problems), preset `medium`. Generated 2026-11-28T20:50:04+00:00.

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
| Net repair | 56.3% | **83.9%** (+27.6) |
| Problems fixed | 56 / 87 | 74 / 87 |
| Clean cells broken | 7 | 1 |
| Cells exactly right (reference) | 85.1% | 94.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 51 | 24 |
| Request seconds (including failures) | 105.3 | 89.4 |
| Requests | 12 | 26 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 29.2 | 43.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 72.7%, vendor 42.9%, amount 93.8%, category 54.2%, note 75.0%

Repair rate per column, yours: date 90.9%, vendor 85.7%, amount 81.2%, category 79.2%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 26 |
| Errors | 0 | 0 |
| Prompt tokens | 17143 | 44960 |
| Completion tokens | 6509 | 5141 |
| Avg gateway latency (ms) | 8276 | 3260 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 11 | 54 | 47.3 | 0 | 0 |
| notes | qwen2.5:3b | 6 | 53 | 17.0 | 0 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 5 | 1.6 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 11 | 2.2 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 5 | 4.0 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 5 | 4.7 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 4 | 3.8 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 6 | 1.5 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 7 | 4.8 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 6 | 1.4 | 0 | 0 |
| dedup-other | qwen2.5:3b | 1 | 3 | 1.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 29719 | 2701 | 64.7% | 52.9% | ollama: 11 |
| notes | 7894 | 961 | 17.7% | 19.0% | ollama: 6 |
| dedup-groceries | 776 | 71 | 1.7% | 1.8% | ollama: 1 |
| dedup-dining | 1113 | 127 | 2.5% | 2.4% | ollama: 1 |
| dedup-transport | 767 | 241 | 2.0% | 4.5% | ollama: 1 |
| dedup-utilities | 771 | 287 | 2.1% | 5.3% | ollama: 1 |
| dedup-rent | 724 | 245 | 1.9% | 4.3% | ollama: 1 |
| dedup-entertainment | 836 | 81 | 1.8% | 1.7% | ollama: 1 |
| dedup-health | 881 | 301 | 2.4% | 5.4% | ollama: 1 |
| dedup-office | 827 | 81 | 1.8% | 1.6% | ollama: 1 |
| dedup-other | 652 | 45 | 1.4% | 1.1% | ollama: 1 |

Most request time: **invert** (52.9%). Most tokens: **invert** (64.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 10712
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=31337 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c871c5d3530d`. Team file sha256 `2cda467dee06`, stock `13571dac3037`.
