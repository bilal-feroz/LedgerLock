# Fight card: Otari Fight Night

**e2-invert-b5-no-dedup** beat the stock team by **+59.2 points**: net repair 79.0% vs 19.8% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-28T21:28:36+00:00.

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
| Team file | `teams\stock.yml` | `experiments\e2-invert-b5-no-dedup.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 19.8% | **79.0%** (+59.2) |
| Problems fixed | 42 / 81 | 66 / 81 |
| Clean cells broken | 26 | 2 |
| Cells exactly right (reference) | 75.5% | 89.2% |
| Duplicates kept | 0 | 4 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 4 |
| Request seconds (including failures) | 124.2 | 75.5 |
| Requests | 12 | 18 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 10.3 | 40.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 17.6%, amount 84.6%, category 50.0%, note 33.3%

Repair rate per column, yours: date 85.0%, vendor 70.6%, amount 84.6%, category 85.7%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 18 |
| Errors | 0 | 0 |
| Prompt tokens | 17573 | 41835 |
| Completion tokens | 6553 | 3880 |
| Avg gateway latency (ms) | 10084 | 4059 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 12 | 58 | 54.1 | 2 | 0 |
| notes | qwen2.5:3b | 6 | 58 | 21.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 33757 | 2879 | 80.1% | 71.7% | ollama: 12 |
| notes | 8078 | 1001 | 19.9% | 28.3% | ollama: 6 |

Most request time: **invert** (71.7%). Most tokens: **invert** (80.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 9704
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM='experiments\e2-invert-b5-no-dedup.yml' SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `58a104d27e33`. Team file sha256 `3b06faad6d0f`, stock `13571dac3037`.
