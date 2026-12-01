# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+70.4 points**: net repair 91.4% vs 21.0% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-28T21:09:34+00:00.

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
| Net repair | 21.0% | **91.4%** (+70.4) |
| Problems fixed | 43 / 81 | 75 / 81 |
| Clean cells broken | 26 | 1 |
| Cells exactly right (reference) | 75.8% | 97.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 4 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 19 |
| Request seconds (including failures) | 97.3 | 88.7 |
| Requests | 12 | 27 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 10.9 | 47.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 29.4%, amount 84.6%, category 46.4%, note 33.3%

Repair rate per column, yours: date 95.0%, vendor 94.1%, amount 92.3%, category 92.9%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 27 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 49291 |
| Completion tokens | 6437 | 5699 |
| Avg gateway latency (ms) | 8034 | 3210 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 12 | 58 | 45.0 | 3 | 0 |
| notes | qwen2.5:3b | 6 | 58 | 16.1 | 0 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 11 | 1.8 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 6 | 4.5 | 1 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 8 | 1.6 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 5 | 1.2 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 7 | 6.4 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 6 | 5.0 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 5 | 4.4 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 4 | 1.4 | 0 | 0 |
| dedup-other | qwen2.5:3b | 1 | 2 | 1.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 33757 | 2884 | 66.6% | 50.7% | ollama: 12 |
| notes | 8082 | 993 | 16.5% | 18.2% | ollama: 6 |
| dedup-groceries | 1102 | 117 | 2.2% | 2.0% | ollama: 1 |
| dedup-dining | 825 | 303 | 2.1% | 5.1% | ollama: 1 |
| dedup-transport | 936 | 91 | 1.9% | 1.8% | ollama: 1 |
| dedup-utilities | 769 | 65 | 1.5% | 1.3% | ollama: 1 |
| dedup-rent | 905 | 440 | 2.4% | 7.2% | ollama: 1 |
| dedup-entertainment | 822 | 346 | 2.1% | 5.7% | ollama: 1 |
| dedup-health | 775 | 299 | 2.0% | 4.9% | ollama: 1 |
| dedup-office | 714 | 82 | 1.4% | 1.6% | ollama: 1 |
| dedup-other | 604 | 79 | 1.2% | 1.5% | ollama: 1 |

Most request time: **invert** (50.7%). Most tokens: **invert** (66.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 11120
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `58a104d27e33`. Team file sha256 `9d696b95e3b5`, stock `13571dac3037`.
