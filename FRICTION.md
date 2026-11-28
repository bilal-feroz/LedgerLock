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
not on mozilla-ai's main. Read from `fightnight/integrity.py`; confirmed against my own card
further down.
