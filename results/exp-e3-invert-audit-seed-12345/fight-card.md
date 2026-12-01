# Fight card: Otari Fight Night

**e3-invert-audit** beat the stock team by **+71.6 points**: net repair 93.8% vs 22.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-28T21:36:00+00:00.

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
| Team file | `teams\stock.yml` | `experiments\e3-invert-audit.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 22.2% | **93.8%** (+71.6) |
| Problems fixed | 41 / 81 | 77 / 81 |
| Clean cells broken | 23 | 1 |
| Cells exactly right (reference) | 76.2% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 41 | 36 |
| Request seconds (including failures) | 95.8 | 135.6 |
| Requests | 12 | 39 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 11.5 | 48.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 70.0%, vendor 35.3%, amount 84.6%, category 32.1%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 94.1%, amount 92.3%, category 92.9%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 39 |
| Errors | 0 | 0 |
| Prompt tokens | 17567 | 65675 |
| Completion tokens | 6372 | 8450 |
| Avg gateway latency (ms) | 7933 | 3429 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 12 | 58 | 47.1 | 2 | 0 |
| audit | qwen2.5:3b | 12 | 58 | 51.6 | 1 | 0 |
| notes | qwen2.5:3b | 6 | 54 | 15.6 | 0 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 10 | 2.0 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 5 | 1.3 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 7 | 1.7 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 5 | 1.2 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 7 | 1.7 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 7 | 6.3 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 6 | 5.3 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 4 | 1.4 | 0 | 0 |
| dedup-other | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 33757 | 2879 | 49.4% | 34.7% | ollama: 12 |
| audit | 16706 | 3349 | 27.1% | 38.1% | ollama: 12 |
| notes | 7876 | 920 | 11.9% | 11.5% | ollama: 6 |
| dedup-groceries | 1047 | 111 | 1.6% | 1.4% | ollama: 1 |
| dedup-dining | 768 | 73 | 1.1% | 1.0% | ollama: 1 |
| dedup-transport | 878 | 97 | 1.3% | 1.2% | ollama: 1 |
| dedup-utilities | 769 | 65 | 1.1% | 0.9% | ollama: 1 |
| dedup-rent | 902 | 97 | 1.3% | 1.3% | ollama: 1 |
| dedup-entertainment | 879 | 404 | 1.7% | 4.6% | ollama: 1 |
| dedup-health | 830 | 354 | 1.6% | 3.9% | ollama: 1 |
| dedup-office | 714 | 82 | 1.1% | 1.0% | ollama: 1 |
| dedup-other | 549 | 19 | 0.8% | 0.3% | ollama: 1 |

Most request time: **audit** (38.1%). Most tokens: **invert** (49.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 12830
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM='experiments\e3-invert-audit.yml' SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `58a104d27e33`. Team file sha256 `f764a92bda65`, stock `13571dac3037`.
