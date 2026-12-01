# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+38.7 points**: net repair 89.8% vs 51.1% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-28T20:54:02+00:00.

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
| Net repair | 51.1% | **89.8%** (+38.7) |
| Problems fixed | 57 / 88 | 82 / 88 |
| Clean cells broken | 12 | 3 |
| Cells exactly right (reference) | 83.5% | 96.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 32 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 16 |
| Request seconds (including failures) | 116.5 | 105.3 |
| Requests | 14 | 27 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 26.5 | 46.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.7%, vendor 61.9%, amount 72.2%, category 31.6%, note 50.0%

Repair rate per column, yours: date 91.7%, vendor 95.2%, amount 94.4%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 27 |
| Errors | 0 | 0 |
| Prompt tokens | 19887 | 50229 |
| Completion tokens | 7028 | 5749 |
| Avg gateway latency (ms) | 8232 | 3742 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 13 | 63 | 55.0 | 0 | 0 |
| notes | qwen2.5:3b | 6 | 57 | 20.8 | 1 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 10 | 2.3 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 6 | 4.5 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 8 | 2.1 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 1 | 1.4 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 9 | 2.3 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 6 | 2.0 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 9 | 8.9 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 7 | 6.1 | 0 | 0 |
| dedup-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 34988 | 3092 | 68.0% | 52.2% | ollama: 13 |
| notes | 8141 | 1001 | 16.3% | 19.7% | ollama: 6 |
| dedup-groceries | 1063 | 121 | 2.1% | 2.2% | ollama: 1 |
| dedup-dining | 830 | 264 | 2.0% | 4.3% | ollama: 1 |
| dedup-transport | 937 | 107 | 1.9% | 2.0% | ollama: 1 |
| dedup-utilities | 545 | 65 | 1.1% | 1.3% | ollama: 1 |
| dedup-rent | 1004 | 117 | 2.0% | 2.2% | ollama: 1 |
| dedup-entertainment | 843 | 93 | 1.7% | 1.9% | ollama: 1 |
| dedup-health | 1002 | 526 | 2.7% | 8.4% | ollama: 1 |
| dedup-office | 876 | 363 | 2.2% | 5.8% | ollama: 1 |
| dedup-other | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **invert** (52.2%). Most tokens: **invert** (68.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `bded790788be`. Team file sha256 `2cda467dee06`, stock `13571dac3037`.
