# LEDGERLOCK intro: build brief

A brief for whoever builds the three.js intro for `site/index.html`. It is self-contained: if you
cannot see the repo, everything you need is here. If you can, the files named below are the
source of truth.

## The goal in one sentence

Within 10 seconds of opening the page, with no clicking, no scrolling and no sound, a judge
understands three things: **the messy data comes from a public function, LEDGERLOCK's prompts
are that function run backwards, and it works** (the numbers are on screen).

## What LEDGERLOCK is (context for the builder)

An entry for Mozilla Otari Fight Night. The contest hands every team a messy CSV of expense rows
(date, vendor, amount, category, note) and scores how many corrupted cells a local LLM team
repairs. The messy CSV is made by a public Python function, `fightnight/corrupt.py`, using
public tables: a vendor roster, a vendor-to-category map, category synonyms, seven date shapes,
seven amount shapes. Every corruption has a one-line inverse. LEDGERLOCK puts those inverses in
its prompts, so the model does a lookup, never a guess. It uses one model, `qwen2.5:3b`
(1.93 GB), and every request is served locally.

The headline of the site: **"The mess comes from a public function. We wrote its inverse."**

## Decision: the intro IS the hero, not a splash screen

- No loading screen, no "enter site" button, nothing in front of the page.
- The animation plays inside a full-viewport dark hero on load, ends on the headline and the
  numbers, and the rest of the site is right below it.
- The page scrolls normally the whole time. No scroll-jacking. If the visitor scrolls or clicks
  during the intro, jump straight to the final frame.
- A small `skip` control during the intro and `replay` after it.

## The row (use these exact strings)

These strings follow the generator's rules exactly, so nothing on screen is invented. Do not take
rows from `data/golden.csv` or any file in `data/` (contest rules).

| Column | Messy | Clean | Rule label |
|---|---|---|---|
| date | `14/3/2026` | `2026-03-14` | `r3  14 is 13 or more, so it is the day` |
| vendor | `wHOLE hARVEST mARKET` | `Whole Harvest Market` | `r1  roster lookup` |
| amount | `$84.20` | `84.20` | `r4  strip $` |
| category | `GROCERY` | `groceries` | `r2  read off the vendor` |

Why they are valid: the day-first slash shape is only produced when the day is over 12; grocery
amounts are 8 to 190; `GROCERY` is one of the four synonyms for `groceries`; the vendor is the
swapcase of a roster name. The `r1` to `r6` labels match the legend already on the page
(r1 vendor roster, r2 category from vendor, r3 date shape, r4 amount shape, r5 swap, r6 junk).

The note column is left out on purpose: five cells of particle text do not read at laptop
width. If it fits after all, add note `“monthly”` → `monthly`, label `notes  strip quotes`.

## Storyboard (10 seconds)

**0.0 to 0.5 s, the frame.** Black. Hairline geometry draws itself in: a thin outer frame,
corner ticks, a couple of large thin circles behind the row. Tiny mono labels at the top:
`LEDGERLOCK` left, `fightnight/corrupt.py` center, `qwen2.5:3b · 1.93 GB` right.

**0.5 to 2.2 s, disorder.** Particles condense out of noise into the **messy** row. It is
readable but wrong: particles are scattered in depth (z), jitter, and are dim grey. Above the row
a small mono label: `corrupt(row)`.

**2.2 to 4.0 s, the rules.** A vertical hairline scans left to right across the row. As it
passes each cell, that cell's rule label (table above) appears under it in crisp mono text. When
the scan ends, the label above the row changes from `corrupt(row)` to `corrupt⁻¹(row)`.

**4.0 to 7.0 s, the repair.** Cell by cell, left to right, about 0.4 s apart, each cell's
particles fly from the messy glyphs to the clean glyphs. Depth flattens to zero, the jitter dies,
grey turns white. As each cell locks, a small orange dot pulses at its corner. That dot is the
only color in the whole intro.

**7.0 to 10.0 s, the pull-back.** The camera dollies back and tilts slightly: the row was one of
50 rows (the contest runs 50) lying on a flat ledger plane. The other rows are dim particle noise
that snaps clean in a wave spreading out from the hero row. If time allows, two more beats show
the rest of the pipeline:
- a `TOTAL` junk row dissolves and drifts away (junk dropped, `r6`);
- two rows with the same id slide together and merge into one (dedup).

The headline fades in as real HTML over the scene, bottom left:

> The mess comes from a public function. We wrote its **inverse**.

All of it grey except the word *inverse* in white (the "one bright word" trick from the second
reference). Under it, one line of numbers, from the page's data, never typed by hand:

`88.6% net repair · stock 53.4% · +35.2 points · 1.93 GB · 100% local`
(those values are only an example of the format; see "Numbers" below)

Then two buttons (the ones already in the hero: "Read the team file", "See the fight card") and a
small scroll cue. The particles settle into a slow idle drift. When the hero is scrolled out of
view, stop rendering.

## Visual language

The references are a black halftone and wireframe handshake poster and a black particle
landscape with a mono headline. Take the **language**, not the content: no hands, no people, no
stock images. The data is the subject.

- **Background:** near black, about `#0b0b0b`. A very faint film grain over everything (3 to 5%).
- **Text:** white `#f2f2f2`, secondary grey `#8a8a8a`, muted `#5a5a5a`.
- **Hairlines:** white at 10 to 20% opacity, 1 px. Frame lines, corner ticks, thin circles, the
  scan line. Small annotations in mono, sometimes in parentheses: `(r3)`, `(batch 5)`, `(seed 12345)`.
- **One accent:** a warm orange, about `#ff8a4c`. It means only one thing: a cell was fixed. In
  the numbers line it may also mark the delta. Nothing else is colored.
- **Particles:** small round soft points, size falls off with depth, additive blending. A light
  bloom is fine; do not make everything glow. Messy state is grey, scattered and moving; clean
  state is white, flat and still. Disorder in 3D becoming a flat exact plane is the whole message.
- **Type:** IBM Plex Mono and IBM Plex Sans, already loaded by the page. Headline in a light or
  regular weight, large, tight tracking.

## The rest of the page

The page is currently a light, warm-paper design. Make the **whole page dark** so the intro and
the site read as one thing:

- The page already uses CSS variables in `:root`, so most of it is a token swap. Also fix the few
  hard-coded colors (`#3a332b` on the button hover, the `rgba(31, 27, 22, ...)` shadows and lines).
- Cards lose their soft shadows and become hairline-bordered panels.
- Charts: LEDGERLOCK in white, stock in dim grey, the delta in the orange accent. Drop the green.
- The existing hero ledger table (five real rows with strike-throughs and rule labels) moves to
  become the **first section after the intro**, titled something like "Five rows from the real
  fights". It is the perfect follow-up: the animation shows one row, the table shows real ones.
- Everything else keeps its content and order: Results, Team, Inverse, Experiments, What broke
  on Windows, footer.

## How the page gets its numbers (do not break this)

- `site/index.html` is one file with no build step.
- `site/build.py` reads every `results/*/fight-card.json` and replaces the text between
  `/*DATA*/` and `/*END*/` in the page with a JSON blob. The script `render(DATA)` fills
  `#stats`, `#chart`, `#chart-foot`, `#cols`, `#exp`, `#exp-foot` and `#results-lede`.
- Keep the `/*DATA*/.../*END*/` marker and those element ids. The intro reads its numbers from
  the same `DATA` object: `DATA.summary.ours`, `.stock`, `.delta`, `.gb`.
- `100% local` is not in `DATA` yet. Each card has `team.local_requests_pct`; add it to the
  summary in `build.py` (the minimum across fights) and read it from there.
- Run `uv run python site/build.py` before you start. The blob in the page was built when only
  one fight card existed; `results/` now has more, so the numbers will change.

## Numbers

Never type a number into the intro. Read them from `DATA` at runtime. The example line above
used the single-fight values in the page today; after `build.py` runs they will be means over
several seeds.

## Technical spec

- **three.js** as an ES module through an import map, pinned to an exact version, for example
  `https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js` and its `examples/jsm/`
  add-ons from the same version if you use bloom. Optional: GSAP 3.12.5 from cdnjs for the
  timeline, or a hand-rolled timeline.
- **Text to particles:** wait for the font (`await document.fonts.load('500 160px "IBM Plex Mono"')`)
  or the particles take the shape of a fallback font. Draw each cell's string on an off-screen 2D
  canvas, read `getImageData`, put a point on every Nth pixel whose alpha is over 128, and map it
  to world coordinates. Sample each cell separately, messy and clean.
- **Matching messy to clean:** per cell, make both point sets the same size by duplicating random
  points in the smaller set. Sort both by x so the morph sweeps left to right, then add a little
  curl noise during the flight so it does not look linear.
- **Attributes:** `aMessy` (vec3, with random z), `aClean` (vec3, z = 0), `aCell` (float),
  `aRand` (float). **Uniforms:** `uTime`, a per-cell progress (array or small texture). In the
  vertex shader, mix the two positions with an eased progress offset by `aRand * 0.15`, and scale
  jitter and z by `1 - progress`.
- **Ledger rows for the pull-back:** a second, sparser point cloud. Generate plausible rows in
  JavaScript from the public tables (vendor roster, categories, date and amount shapes); they are
  public and listed in `fightnight/corrupt.py`. Never from `data/`.
- **Overlay text** (rule labels, `corrupt(row)`, headline, numbers) is real HTML positioned over
  the canvas, with 3D anchors projected to screen coordinates every frame. It stays crisp,
  selectable and readable by screen readers.
- **Performance:** cap `devicePixelRatio` at 2. About 40k to 80k points on desktop, about 15k on
  phones. Pause the render loop when the hero is off screen (IntersectionObserver) and when the
  tab is hidden. It must hold 60 fps on integrated graphics.
- **Phone width:** stack the four cells vertically (one per line) and replace the pull-back with
  a simple fade-in of more rows. No horizontal scroll.
- **Fallbacks:** with `prefers-reduced-motion`, or `?static` in the URL (the page already honors
  it), show the final frame with no motion. Without WebGL, show the existing HTML ledger table as
  the hero.
- **Accessibility:** the canvas is `aria-hidden`; the headline is a real `<h1>`; a visually
  hidden sentence describes what the animation shows.

## Done means

- [ ] Fresh load on a 1440×900 laptop: by second 10, with no input, the messy row has become the
      clean row, the rule labels were shown, and the headline and numbers are on screen.
- [ ] It makes sense with the sound off and without anyone explaining it.
- [ ] The final frame alone, as a screenshot, still tells the story (it is the preview image).
- [ ] The numbers on screen equal `DATA` after `uv run python site/build.py`.
- [ ] The row strings are exactly the ones in the table above.
- [ ] Skip, replay, and scroll-to-skip all work; scrolling never stutters.
- [ ] Reduced motion, `?static` and no-WebGL all show a correct still hero.
- [ ] No horizontal scroll at 375 px. No console errors in Chrome, Firefox and Safari.
- [ ] Every section below the hero keeps its content, and `build.py` still fills it.

## Do not

- Touch `fightnight/`, `teams/stock.yml`, `teams/stock/`, `data/`, `otari.yml` or
  `docker-compose.yml`. Any change to `fightnight/` shows on the fight card as a modified referee
  and disqualifies the entry. This job only changes `site/index.html`, plus the one addition to
  `site/build.py`.
- Read rows out of `data/golden.csv` or any file in `data/`.
- Add a loading screen, an "enter" button or scroll-jacking.
- Use more than one accent color, purple gradients, or glow on everything.
- Copy the reference images. Take the style only.

## Afterwards

The contest video must be a screen recording in the entrant's own voice, with no AI-generated
video. Screen-recording this intro as the first 10 seconds of that video is fine: it is the
entrant's own page.
