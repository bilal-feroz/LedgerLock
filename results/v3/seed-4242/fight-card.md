# Fight card: Otari Fight Night

**ledgerlock** beat the stock team by **+27.9 points**: net repair 77.4% vs 49.5% on 50 rows (57 messy, 93 problems), preset `medium`. Generated 2026-11-28T20:42:41+00:00.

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
| Net repair | 49.5% | **77.4%** (+27.9) |
| Problems fixed | 61 / 93 | 73 / 93 |
| Clean cells broken | 15 | 1 |
| Cells exactly right (reference) | 81.6% | 90.4% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 25 |
| Request seconds (including failures) | 99.4 | 94.2 |
| Requests | 12 | 27 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 25.6 | 40.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.2%, vendor 52.6%, amount 95.5%, category 34.5%, note 83.3%

Repair rate per column, yours: date 82.4%, vendor 63.2%, amount 77.3%, category 86.2%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 27 |
| Errors | 0 | 0 |
| Prompt tokens | 17496 | 47673 |
| Completion tokens | 6619 | 5377 |
| Avg gateway latency (ms) | 8209 | 3415 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| invert | qwen2.5:3b | 12 | 57 | 42.1 | 1 | 0 |
| notes | qwen2.5:3b | 6 | 54 | 23.6 | 2 | 0 |
| dedup-groceries | qwen2.5:3b | 1 | 4 | 1.0 | 0 | 0 |
| dedup-dining | qwen2.5:3b | 1 | 3 | 0.9 | 0 | 0 |
| dedup-transport | qwen2.5:3b | 1 | 12 | 9.6 | 0 | 0 |
| dedup-utilities | qwen2.5:3b | 1 | 6 | 5.4 | 0 | 0 |
| dedup-rent | qwen2.5:3b | 1 | 5 | 1.1 | 0 | 0 |
| dedup-entertainment | qwen2.5:3b | 1 | 4 | 3.9 | 0 | 0 |
| dedup-health | qwen2.5:3b | 1 | 7 | 1.7 | 0 | 0 |
| dedup-office | qwen2.5:3b | 1 | 8 | 1.6 | 0 | 0 |
| dedup-other | qwen2.5:3b | 1 | 4 | 3.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| invert | 32323 | 2637 | 65.9% | 44.7% | ollama: 12 |
| notes | 7950 | 961 | 16.8% | 25.1% | ollama: 6 |
| dedup-groceries | 717 | 55 | 1.5% | 1.1% | ollama: 1 |
| dedup-dining | 660 | 39 | 1.3% | 0.9% | ollama: 1 |
| dedup-transport | 1159 | 629 | 3.4% | 10.2% | ollama: 1 |
| dedup-utilities | 823 | 364 | 2.2% | 5.8% | ollama: 1 |
| dedup-rent | 774 | 55 | 1.6% | 1.2% | ollama: 1 |
| dedup-entertainment | 723 | 249 | 1.8% | 4.1% | ollama: 1 |
| dedup-health | 889 | 97 | 1.9% | 1.8% | ollama: 1 |
| dedup-office | 939 | 91 | 1.9% | 1.7% | ollama: 1 |
| dedup-other | 716 | 200 | 1.7% | 3.3% | ollama: 1 |

Most request time: **invert** (44.7%). Most tokens: **invert** (65.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `33589fc`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 10712
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=4242 PRESET=medium ROWS=50 make fight`. Messy file sha256 `6342c9425895`. Team file sha256 `2cda467dee06`, stock `13571dac3037`.
