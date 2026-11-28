# Friction log

Kept as it happened, newest at the bottom. Machine: Windows 11 Home, AMD Ryzen 7 7435HS,
16 GB RAM, NVIDIA RTX 3050 Laptop GPU (4 GB VRAM), Ollama 0.40.18, Docker Desktop 4.46.0,
Git for Windows, uv. No `make`.

## Setup

**1. Docker Desktop would not start (about 15 minutes).**
Docker Desktop opened and closed again with no window. The backend log
(`%LOCALAPPDATA%\Docker\log\host\com.docker.backend.exe.log`) said:

```
starting services: initializing Inference manager: listening on unix://<HOME>\AppData\Local\Docker\run\dockerInference:
remove <HOME>\AppData\Local\Docker\run\dockerInference: The file cannot be accessed by the system.
```

`dockerInference` is a stale AF_UNIX socket. `del /f`, `Remove-Item -Force` and
`fsutil reparsepoint delete` all fail with "The file cannot be accessed by the system".
What worked: rename the folder aside and start Docker again.

```powershell
Rename-Item "$env:LOCALAPPDATA\Docker\run" "run.stale"
```

Not the kit's fault, but `make fight` / `docker compose up -d` only says it cannot reach the
Docker pipe, so a Windows entrant has to dig through Docker's own logs to find this.

**2. No `make` on Windows.** The README covers it: `uv run fight.py init-env`,
`docker compose up -d`, `uv run fight.py`. Fine once you know.

**3. A prompt with a curly quote crashes the fight on Windows.**
My first prompt used the literal characters U+201C and U+201D to show the model what a
quoted note looks like. On Windows the referee died before the first request:

```
File "fightnight\pipeline.py", line 145, in prompt
    self._prompts[key] = stage.prompt.read_text().replace("{sample}", self.sample_text).strip()
UnicodeDecodeError: 'charmap' codec can't decode byte 0x9d in position 4003
```

`Path.read_text()` without an encoding uses the Windows code page (cp1252), and byte 0x9d
of a UTF-8 right curly quote is undefined there. On macOS and Linux the same file works. Fix
on my side: every prompt is plain ASCII, with the quotes written as the JSON escapes
`“` and `”`. Fix on the kit's side would be `read_text(encoding="utf-8")`, or
`PYTHONUTF8=1` in the README's Windows notes.

**4. A Windows checkout fails the integrity check (found before my first card).**
Git for Windows sets `core.autocrlf=true` system-wide, so cloning the kit checks
`fightnight/*.py` and `teams/stock/*.md` out with CRLF. The card hashes those bytes:

| | referee sha256 | stock sha256 |
|---|---|---|
| official (LF, commit c90c3df) | `f8ffb651e804` | `13571dac3037` |
| Windows checkout (CRLF) | `f9dd96db03c3` | differs |

So an honest Windows entrant gets a card whose referee hash does not match `main`, and a
stock sha that is not the official one. Fix in this repo: `git config core.autocrlf false`
before checkout, plus a `.gitattributes` with `* text=auto eol=lf` so anyone who clones it
gets LF. The kit could ship that `.gitattributes` itself.

**5. "Use this template" gives a new root commit.**
`check-card` asks whether the referee commit on the card is an ancestor of
`mozilla-ai/otari-fight-night` main. A repo made with "Use this template" starts from a
fresh root commit, so the last commit touching `fightnight/` is the entrant's own, which is
not on mozilla-ai's main. Confirmed: running `verify_card` from a clean clone of
`mozilla-ai/otari-fight-night` against my seed 20261120 card gives

```
FAIL
 - referee commit 33589fc is not on origin/main
```

and nothing else. The referee code sha on the card, `f8ffb651e804`, is exactly the sha of
`fightnight/` at upstream `c90c3df`, the stock sha is the official `13571dac3037`, the model
digest is official, the answer-key check is clean. So the check is right about the history and
wrong about the code. Every entrant who followed "Use this template" will hit this. Keeping
upstream's history instead would pass, at the cost of a repo that is no longer a template copy.

**6. The same seed gives a different messy file hash on Windows.**
`write_csv` opens files with the platform encoding, so the curly quotes in notes are written as
cp1252 bytes on Windows and UTF-8 on macOS. Same rows, different bytes:

| seed 20261120, ROWS=50, medium | messy file sha256 |
|---|---|
| macOS (the kit's example card) | `f244b6558da5` |
| Windows (my card) | `bded790788be` |

A judge comparing the "Messy file sha256" line across machines would think the files differ.

## The model

**7. Batch 10 makes rows bleed into each other.** With my first prompt at batch 10, the model
wrote one row's values under another row's id: T0023 and T0028 swapped vendor, amount,
category and note wholesale, and T0034 and T0038 did the same. Net repair 56.8% on seed
20261120. The same prompt at batch 5: 89.8%, and faster (117 s against 252 s in my dev loop),
because batch 10 with a 2,700-token prompt sat close to Ollama's 4,096-token context.

**8. The model emptied clean notes.** Inside the one-stage prompt, T0023 came back with every
cell right except the note, `reimbursable`, which it blanked. Same rows, every run. Fix: the
note left `invert` for its own stage, which returns only `id` and `note`. Broken cells per seed
went from 7/2/5 to 2/3/1.

**9. A stray array after the answer.** The referee reads the last JSON array in a reply. Once
the notes model ended its reply with `] ["drop": true]`. That one did not parse as an array of
objects, so no harm, but if it had, the whole batch's answer would have been thrown away. Every
prompt now ends with "write exactly one JSON array and stop".

**10. Category from the name, not the table.** The model filed `Cable Depot` under utilities
(probably because "cable" sounds like a bill: both rows were Cable Depot). The prompt now says to go by the table, not by what the name sounds
like, and the output puts `category` right after `vendor`, the same order as the roster lines.

## Otari

**11. Context length is invisible.** `ollama ps` shows qwen2.5:3b loaded with a 4,096-token
context. A request past it is truncated silently. The card's stage table shows prompt tokens per
stage, which is how I worked out that batch 10 was close to the edge, but nothing on the card or
in the dashboard says "this request was near or over the model's context".

## Noise

**12. One seed, four stock scores.** Seed 20261120 was fought four times on this machine (two
with each version of my prompts). The stock team, which never changed, scored 53.4%, 51.1%,
40.9% and 43.2%: a 12.5-point spread on the same file. LEDGERLOCK scored 88.6% and 89.8% with
the v3 prompt, 84.1% and 86.4% with v4. So any single delta on a card carries a few points of
noise on our side and up to ten on stock's. That is why every number in the README is a mean of
six fights, and why I cut the audit stage despite one good fight: +2.4 points on seed 12345 sits
inside the 2.3 points between two runs of the same team.

**13. Swapped rows are still the weak spot.** Six rows across the v4 fights had amount and
category swapped. Four came back fully fixed. In two, the model fixed one cell and not the
other: seed 4242 T0009 kept the word `rent` in the amount, and seed 12345 T0017 got
`309.85` right but wrote `drop` into the category. At 0.03 per row it costs about one cell a
fight.

**14. The kit's own tests fail once on Windows.** `uv run --group dev pytest -q` gives 83 passed,
1 failed on a clean checkout:

```
FAILED tests/test_clean.py::test_clean_file_strips_bom_and_reads_latin1
assert [{'id': '1', 'who': 'Zoë'}] == [{'id': '1', 'who': 'Zo�'}]
```

Same root cause as item 6: `clean_file` writes its output as UTF-8, and `read_csv` reads it back
with the platform encoding (cp1252 on Windows). Passing `encoding="utf-8"` to both `open` calls
in `corrupt.py` would fix this, item 3 and item 6 together.
