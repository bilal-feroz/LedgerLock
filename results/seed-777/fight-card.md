# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+24.7 points**: net repair 89.4% vs 64.7% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-11-28T21:16:33+00:00.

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
| Net repair | 64.7% | **89.4%** (+24.7) |
| Problems fixed | 59 / 85 | 78 / 85 |
| Clean cells broken | 4 | 2 |
| Cells exactly right (reference) | 88.0% | 94.8% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 25 |
| Request seconds (including failures) | 103.8 | 95.6 |
| Requests | 12 | 26 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 33.5 | 46.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.0%, vendor 42.1%, amount 100.0%, category 54.2%, note 75.0%

Repair rate per column, yours: date 88.0%, vendor 84.2%, amount 100.0%, category 100.0%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 26 |
| Errors | 0 | 0 |
| Prompt tokens | 17536 | 49097 |
| Completion tokens | 6757 | 5932 |
| Avg gateway latency (ms) | 8583 | 3602 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 12 | 58 | 46.3 | 1 | 0 |
| notes | qwen2.5:3b | 6 | 58 | 17.9 | 0 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 7 | 6.9 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 5 | 4.6 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 9 | 9.2 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 3 | 3.0 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 4 | 1.0 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 9 | 2.2 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 8 | 1.7 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 12 | 2.7 | 0 | 0 |
| dedup-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 33798 | 2957 | 66.8% | 48.5% | ollama: 12 |
| notes | 8155 | 1060 | 16.7% | 18.8% | ollama: 6 |
| dedup-groceries | 888 | 440 | 2.4% | 7.2% | ollama: 1 |
| dedup-dining | 775 | 299 | 2.0% | 4.8% | ollama: 1 |
| dedup-transport | 995 | 589 | 2.9% | 9.7% | ollama: 1 |
| dedup-utilities | 661 | 187 | 1.5% | 3.1% | ollama: 1 |
| dedup-rent | 721 | 55 | 1.4% | 1.1% | ollama: 1 |
| dedup-entertainment | 993 | 123 | 2.0% | 2.3% | ollama: 1 |
| dedup-health | 949 | 91 | 1.9% | 1.8% | ollama: 1 |
| dedup-office | 1162 | 131 | 2.3% | 2.8% | ollama: 1 |
| dedup-other | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **invert** (48.5%). Most tokens: **invert** (66.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4c2c04d2de55`. Team file sha256 `9d696b95e3b5`, stock `13571dac3037`.
