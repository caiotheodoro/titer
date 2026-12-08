#!/usr/bin/env python3
"""Draw the README figure from the committed E1 results. Standard library only.

    python3 scripts/make_readme_figure.py           write both SVGs
    python3 scripts/make_readme_figure.py --check   exit 1 if the committed SVGs are stale

The figure is the rate at which verified-false expertise claims were affirmed,
per stratum, with its 95% Wilson interval. Each rate and interval is the string
the runner stored under `false_merge`, printed as stored and parsed only to
place the marks. Nothing is typed by hand and nothing is rounded again.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
OUT = ROOT / "docs" / "assets"
#: (result file, stratum key, row label). The control tier is a separate run.
ROWS = [
    ("expertise_e1_v2.json", "FALSE_near", "adjacent subfield"),
    ("expertise_e1_v2.json", "FALSE_far", "adjacent field"),
    ("expertise_control.json", "FALSE_far_domain", "different domain"),
]
THEMES = {
    "light": {"ink": "#111111", "muted": "#666660"},
    "dark": {"ink": "#fffff5", "muted": "#9a9a90"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
W, H = 880, 320
SIZE = 23                    # 10 px when the README shows the figure 390 px wide
PLOT_L, PLOT_R = 220, 580    # the rate axis, from zero to just past the widest interval
ROW_Y = [128, 184, 240]
STORED = re.compile(r"^(\d\.\d{4}) \[(\d\.\d{4}), (\d\.\d{4})\] n=(\d+)$")


def load() -> list[dict]:
    rows = []
    for name, key, label in ROWS:
        stratum = json.loads((RESULTS / name).read_text())["by_stratum"][key]
        m = STORED.match(stratum["false_merge"])
        if not m or int(m.group(4)) != stratum["n"]:
            raise SystemExit(f"{name}: unexpected false_merge string for {key}")
        rate, lo, hi = (float(g) for g in m.group(1, 2, 3))
        rows.append({"label": label, "n": stratum["n"], "rate": rate, "lo": lo, "hi": hi,
                     "shown": stratum["false_merge"].rsplit(" n=", 1)[0]})
    return rows


def render(rows: list[dict], theme: str) -> str:
    c = THEMES[theme]
    top = max(r["hi"] for r in rows) * 1.06
    sizes = sorted({r["n"] for r in rows})
    if len(sizes) != 1:
        raise SystemExit(f"strata differ in n: {sizes}")

    def x(v: float) -> float:
        return PLOT_L + v / top * (PLOT_R - PLOT_L)

    def text(px, py, s, fill, anchor="start"):
        return (f'<text x="{px}" y="{py}" fill="{fill}" font-size="{SIZE}" '
                f'text-anchor="{anchor}">{s}</text>')

    title = "Verified-false expertise claims affirmed"
    sub = f"{sizes[0]} claims per row, 95% Wilson intervals"
    out = [
        (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'font-family="{FONT}">'),
        f"<title>{title}: " + "; ".join(f"{r['label']} {r['shown']}" for r in rows) + "</title>",
        text(8, 34, title, c["ink"]),
        text(8, 66, sub, c["muted"]),
        f'<path fill="{c["ink"]}" d="M{PLOT_L - 1} 96h2v172h-2z"/>',
        text(PLOT_L, 302, "zero", c["muted"], "middle"),
    ]
    for r, y in zip(rows, ROW_Y):
        a, b = x(r["lo"]), x(r["hi"])
        out += [
            text(8, y + 8, r["label"], c["ink"]),
            f'<path fill="{c["muted"]}" d="M{a:.1f} {y - 3}H{b:.1f}v6H{a:.1f}z"/>',
            f'<circle cx="{x(r["rate"]):.1f}" cy="{y}" r="8" fill="{c["ink"]}"/>',
            text(W - 8, y + 8, r["shown"], c["ink"], "end"),
        ]
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> int:
    rows = load()
    stale = []
    for theme in THEMES:
        path = OUT / f"fig-false-affirmation-{theme}.svg"
        svg = render(rows, theme)
        if "--check" in sys.argv[1:]:
            if not path.exists() or path.read_text() != svg:
                stale.append(path.name)
        else:
            OUT.mkdir(parents=True, exist_ok=True)
            path.write_text(svg)
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("stale: " + ", ".join(stale) + "; run python3 scripts/make_readme_figure.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
