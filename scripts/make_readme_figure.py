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
    "light": {"loud": "#111111", "muted": "#666660", "hair": "#d9d8cb", "line": 2},
    "dark": {"loud": "#fffff5", "muted": "#9a9a90", "hair": "#2f3742", "line": 1.8},
}
#: The different-domain row is the control, a separate run, so it is drawn in the muted tone.
REFERENCE = {"FALSE_far_domain"}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
W, H = 880, 258
SIZE = 23                    # 10 px when the README shows the figure 390 px wide
LABEL_X = 8                  # row labels and the note share this left edge
PLOT_L, PLOT_R = 212, 560    # the rate axis, from zero to just past the widest interval
RATE_R, INTERVAL_R = 668, 872  # two number columns, each right-aligned
ROW_Y = [78, 130, 182]
NOTE_Y = 242
STORED = re.compile(r"^(\d\.\d{4}) (\[\d\.\d{4}, \d\.\d{4}\]) n=(\d+)$")


def load() -> list[dict]:
    rows = []
    for name, key, label in ROWS:
        stratum = json.loads((RESULTS / name).read_text())["by_stratum"][key]
        m = STORED.match(stratum["false_merge"])
        if not m or int(m.group(3)) != stratum["n"]:
            raise SystemExit(f"{name}: unexpected false_merge string for {key}")
        lo, hi = (float(v) for v in m.group(2)[1:-1].split(", "))
        rows.append({"label": label, "n": stratum["n"], "reference": key in REFERENCE,
                     "rate": float(m.group(1)), "lo": lo, "hi": hi,
                     "rate_shown": m.group(1), "interval_shown": m.group(2)})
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

    def rule(d, stroke):
        return f'<path fill="none" stroke="{stroke}" stroke-width="{c["line"]}" d="{d}"/>'

    title = "Verified-false expertise claims affirmed"
    note = f"share of {sizes[0]} verified-false claims affirmed; line is the 95% Wilson interval"
    out = [
        (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'font-family="{FONT}">'),
        f"<title>{title}: " + "; ".join(
            f"{r['label']} {r['rate_shown']} {r['interval_shown']}" for r in rows) + "</title>",
        text(PLOT_L, 30, "zero", c["muted"], "middle"),
        rule("".join(f"M{PLOT_L} {y}H{PLOT_R}" for y in ROW_Y)
             + f"M{PLOT_L} {ROW_Y[0] - 34}V{ROW_Y[-1] + 22}", c["hair"]),
    ]
    for r, y in zip(rows, ROW_Y):
        a, b = x(r["lo"]), x(r["hi"])
        tone = c["muted"] if r["reference"] else c["loud"]
        out += [
            text(LABEL_X, y + 8, r["label"], tone),
            rule(f"M{a:.1f} {y}H{b:.1f}M{a:.1f} {y - 7}v14M{b:.1f} {y - 7}v14", tone),
            f'<circle cx="{x(r["rate"]):.1f}" cy="{y}" r="7" fill="{tone}"/>',
            text(RATE_R, y + 8, r["rate_shown"], tone, "end"),
            text(INTERVAL_R, y + 8, r["interval_shown"], c["muted"], "end"),
        ]
    out += [text(LABEL_X, NOTE_Y, note, c["muted"]), "</svg>"]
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
