# Brand

The last drop of a titration, cut by the level line. Above the line is the headline number. Below it is what the provider returned.

## Palette

| Role | Light ground `#ffffff` | Dark ground `#0d1117` |
|---|---|---|
| Ink | `#111111` | `#fffff5` |
| Muted | `#666660` | `#9a9a90` |
| Endpoint magenta (the bowl only) | `#c8107e` (5.48:1) | `#f25cae` (6.23:1) |

Flat fills only. Magenta is the phenolphthalein endpoint. It appears below the cut and nowhere else; the figure is ink and muted.

## Mark

`docs/assets/mark-light.svg`, `mark-dark.svg`. Drawn on a 64 grid, cropped to `viewBox="8 0 48 64"`:

- the drop: tip at (32, 2) over a circle of radius 22 centred on (32, 40). Each side is one cubic from the tip through controls (40, 15) and (54, 27) to the widest point (54, 40), mirrored on x = 32;
- the cut: a level gap 5 high, centred on the widest point, from y = 37.5 to y = 42.5;
- the tip above the cut is ink, the bowl below it is magenta.

It carries no letters. In one colour, fill both parts with ink.

## Hero

`docs/assets/hero-light.svg`, `hero-dark.svg`. A 900 x 256 box holding six copies of the drop, each 100 wide, centres 144 apart, all cut on the same level. The six tips are ink and identical. Below the cut, the first five bowls are a 4-wide muted outline, inset so the outer edge matches a filled bowl. The sixth bowl is the mark's magenta one.

The count is the README's first table: six headline numbers, five artefacts, and number six survived. Mark and hero have no build step. They are static files; edit the paths to change them.

## Figure

`docs/assets/fig-false-affirmation-*.svg` is drawn from `results/expertise_e1_v2.json` and `results/expertise_control.json`:

    python3 scripts/make_readme_figure.py            # write both themes
    python3 scripts/make_readme_figure.py --check    # fail if they are stale
