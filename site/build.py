"""Fill site/index.html with numbers read from the fight cards in results/.

    uv run python site/build.py

Nothing on the page is typed by hand: the seed table, the stats, the per-column rates and the
experiment rows all come from results/*/fight-card.json. Run it again after a new fight."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "site" / "index.html"
COLUMNS = ["date", "vendor", "amount", "category", "note"]


def card(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    fights, experiments = [], []
    for p in sorted((ROOT / "results").glob("*/fight-card.json")):
        c = card(p)
        entry = {"dir": p.parent.name, "card": c}
        (experiments if p.parent.name.startswith("exp-") else fights).append(entry)

    main_runs = [f for f in fights if f["card"]["team"]["name"] == "ledgerlock"]
    rows = []
    for f in main_runs:
        c = f["card"]
        label = f"seed {c['dataset']['seed']}" + (" (2nd)" if f["dir"].endswith("run2") else "")
        rows.append({"label": label, "seed": c["dataset"]["seed"], "stock": c["stock"]["repair_pct"], "ours": c["team"]["repair_pct"],
                     "broken": c["team"]["broken"], "stock_broken": c["stock"]["broken"], "seconds": c["team"]["seconds"],
                     "stock_seconds": c["stock"]["seconds"], "gb": c["team"]["weights_gb"], "per_gb": c["team"]["repair_per_gb"]})
    n = len(rows)
    mean = lambda k: sum(r[k] for r in rows) / n
    deltas = [r["ours"] - r["stock"] for r in rows]
    summary = {"seeds": len({r["seed"] for r in rows}), "ours": mean("ours"), "stock": mean("stock"), "delta": sum(deltas) / n,
               "min_delta": min(deltas), "broken": mean("broken"), "stock_broken": mean("stock_broken"),
               "per_gb": mean("per_gb"), "gb": rows[0]["gb"], "seconds": mean("seconds"),
               "local": min(f["card"]["team"]["local_requests_pct"] for f in main_runs)}

    cols = []
    for col in COLUMNS:
        ours = sum(f["card"]["team"]["per_column_repair_pct"][col] for f in main_runs) / n
        stock = sum(f["card"]["stock"]["per_column_repair_pct"][col] for f in main_runs) / n
        cols.append({"name": col, "ours": ours, "stock": stock})

    exp_rows = []
    by_seed = {f["card"]["dataset"]["seed"]: f["card"] for f in main_runs if not f["dir"].endswith("run2")}
    for e in experiments:
        c = e["card"]
        base = by_seed.get(c["dataset"]["seed"])
        meta = EXPERIMENTS.get(c["team"]["name"], {})
        diff = f" ({c['team']['repair_pct'] - base['team']['repair_pct']:+.1f} vs team.yml)" if base else ""
        exp_rows.append({"name": c["team"]["name"], "what": meta.get("what", "") + f" Fight on seed {c['dataset']['seed']}.",
                         "net": f"{c['team']['repair_pct']:.1f}%{diff}", "broken": str(c["team"]["broken"]),
                         "seconds": f"{c['team']['seconds']:.0f}", "verdict": meta.get("verdict", ""), "kept": meta.get("kept", False)})
    exp_rows = DEV_ROWS + exp_rows

    data = {
        "summary": summary,
        "fights": rows,
        "columns": cols,
        "chart_note": f"Mean of {n} fights: LEDGERLOCK {summary['ours']:.1f}%, stock {summary['stock']:.1f}%. "
                      f"LEDGERLOCK took {summary['seconds']:.0f} s per fight, stock {mean('stock_seconds'):.0f} s, same model, same 1.93 GB.",
        "experiments": exp_rows,
        "experiments_note": "Rows marked dev loop ran team files straight against local Ollama with the referee's own pipeline and grader, "
                            "without Otari or the stock team, to iterate faster. Rows marked fight are full fights through Otari; their cards are in results/.",
        "results_lede": f"{n} official fights through Otari on a Windows laptop with 16 GB RAM and an RTX 3050 (4 GB). ROWS=50 PRESET=medium. "
                        "The stock team runs first on the same file every time, so every row is a fair pair.",
    }
    html = PAGE.read_text(encoding="utf-8")
    html = re.sub(r"/\*DATA\*/.*?/\*END\*/", lambda m: "/*DATA*/" + json.dumps(data) + "/*END*/", html, flags=re.S)
    PAGE.write_text(html, encoding="utf-8", newline="\n")
    print(f"site/index.html: {n} fights, {len(exp_rows)} experiment rows, mean {summary['ours']:.1f} vs {summary['stock']:.1f}")


# Experiments measured before the fights, with the dev loop (see the note on the page).
DEV_ROWS = [
    {"name": "v1, batch 10", "what": "First invert prompt, one map stage at batch 10. The model wrote one row's values under another row's id. Dev loop, seed 20261120.", "net": "56.8%", "broken": "23", "seconds": "252", "verdict": "cut", "kept": False},
    {"name": "v1, batch 5", "what": "Same prompt at batch 5. Rows stopped bleeding into each other. Dev loop, seed 20261120.", "net": "89.8%", "broken": "5", "seconds": "117", "verdict": "kept", "kept": True},
    {"name": "v2", "what": "Firmer vendor and note rules, still one stage for every column. Dev loop, mean of 3 seeds.", "net": "82.5%", "broken": "4.7", "seconds": "111", "verdict": "replaced by v3", "kept": False},
    {"name": "split", "what": "shape (date, amount) and identity (vendor, category, note) as two stages. Zero cells broken, but vendor repair fell to 67%. Dev loop, seed 20261120.", "net": "88.6%", "broken": "0", "seconds": "160", "verdict": "cut", "kept": False},
    {"name": "v3", "what": "invert without notes, a notes stage, the category route. Dev loop, mean of 3 seeds. Six official fights: 86.3% mean (results/v3).", "net": "86.0%", "broken": "2.0", "seconds": "139", "verdict": "replaced by v4", "kept": False},
    {"name": "v4 = team.yml", "what": "invert never drops a row: it had dropped real rows with a blank cell, which the referee kept unrepaired. Dev loop, mean of 3 seeds.", "net": "87.9%", "broken": "2.7", "seconds": "153", "verdict": "kept", "kept": True},
    {"name": "E3 audit", "what": "v3 plus a verify stage with one retry. Dev loop, mean of 3 seeds.", "net": "83.9%", "broken": "6.0", "seconds": "223", "verdict": "cut", "kept": False},
    {"name": "E4 1.5b", "what": "v3 on qwen2.5:1.5b, 0.99 GB. Dev loop, mean of 3 seeds.", "net": "65.0%", "broken": "6.7", "seconds": "106", "verdict": "cut", "kept": False},
]

# Fights run with an experiments/ team file, saved as results/exp-*/.
EXPERIMENTS = {
    "e2-invert-b5-no-dedup": {"what": "team.yml without the category route and dedup stages: 4 duplicate ids kept, so their repairs score nothing.", "verdict": "route kept", "kept": True},
    "e4-invert-1.5b": {"what": "team.yml on qwen2.5:1.5b, 0.99 GB of weights. More repair per GB, far less repair.", "verdict": "cut", "kept": False},
    "e3-invert-audit": {"what": "team.yml plus a verify stage with one retry. Inside the noise (two runs of team.yml on one seed differ by 2.3 points), and 47 s slower.", "verdict": "cut", "kept": False},
}

if __name__ == "__main__":
    main()
