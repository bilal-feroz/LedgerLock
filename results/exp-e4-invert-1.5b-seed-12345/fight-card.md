# Fight card: Otari Fight Night

**e4-invert-1.5b** beat the stock team by **+38.3 points**: net repair 56.8% vs 18.5% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-28T21:31:47+00:00.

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
| Team file | `teams\stock.yml` | `experiments\e4-invert-1.5b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:1.5b` |
| Net repair | 18.5% | **56.8%** (+38.3) |
| Problems fixed | 43 / 81 | 49 / 81 |
| Clean cells broken | 28 | 3 |
| Cells exactly right (reference) | 75.1% | 85.2% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 18 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 34 |
| Request seconds (including failures) | 109.8 | 49.9 |
| Requests | 12 | 27 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 9.6 | 57.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 17.6%, amount 92.3%, category 50.0%, note 33.3%

Repair rate per column, yours: date 35.0%, vendor 82.4%, amount 84.6%, category 50.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 27 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 49258 |
| Completion tokens | 6550 | 4588 |
| Avg gateway latency (ms) | 9020 | 1783 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:1.5b | 12 | 58 | 32.2 | 4 | 0 |
| notes | qwen2.5:1.5b | 6 | 58 | 9.7 | 5 | 0 |
| dedup-groceries | qwen2.5:1.5b | 1 | 7 | 0.7 | 3 | 0 |
| dedup-dining | qwen2.5:1.5b | 1 | 5 | 0.8 | 0 | 0 |
| dedup-transport | qwen2.5:1.5b | 1 | 4 | 0.7 | 0 | 0 |
| dedup-utilities | qwen2.5:1.5b | 1 | 4 | 0.6 | 1 | 0 |
| dedup-rent | qwen2.5:1.5b | 1 | 7 | 0.9 | 1 | 0 |
| dedup-entertainment | qwen2.5:1.5b | 1 | 3 | 0.7 | 0 | 0 |
| dedup-health | qwen2.5:1.5b | 1 | 5 | 0.7 | 1 | 0 |
| dedup-office | qwen2.5:1.5b | 1 | 1 | 0.4 | 0 | 0 |
| dedup-other | qwen2.5:1.5b | 1 | 19 | 2.7 | 3 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 33757 | 3122 | 68.5% | 64.5% | ollama: 12 |
| notes | 8066 | 847 | 16.6% | 19.4% | ollama: 6 |
| dedup-groceries | 880 | 49 | 1.7% | 1.3% | ollama: 1 |
| dedup-dining | 769 | 59 | 1.5% | 1.5% | ollama: 1 |
| dedup-transport | 713 | 49 | 1.4% | 1.4% | ollama: 1 |
| dedup-utilities | 715 | 39 | 1.4% | 1.2% | ollama: 1 |
| dedup-rent | 906 | 69 | 1.8% | 1.8% | ollama: 1 |
| dedup-entertainment | 658 | 39 | 1.3% | 1.3% | ollama: 1 |
| dedup-health | 773 | 49 | 1.5% | 1.4% | ollama: 1 |
| dedup-office | 547 | 19 | 1.1% | 0.7% | ollama: 1 |
| dedup-other | 1474 | 247 | 3.2% | 5.5% | ollama: 1 |

Most request time: **invert** (64.5%). Most tokens: **invert** (68.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM='experiments\e4-invert-1.5b.yml' SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `58a104d27e33`. Team file sha256 `b7efc80f6957`, stock `13571dac3037`.
