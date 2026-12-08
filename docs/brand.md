# Brand

The last drop of a titration, cut by the level line. Above the line is the headline number. Below it is what the provider returned.

## Palette

| Role | Light ground `#ffffff` | Dark ground `#0d1117` |
|---|---|---|
| Ink, the loud tone: lines, labels, the mark's tip | `#111111` | `#fffff5` |
| Mass: the six tips | `#d9d8cb` | `#2f3742` |
| Mid: empty bowls | `#b9b8ab` | `#4d5662` |
| Muted: secondary labels | `#666660` | `#9a9a90` |
| Endpoint magenta (the bowl only) | `#c8107e` (5.48:1) | `#f25cae` (6.23:1) |

Flat fills only, no background. Magenta is the phenolphthalein endpoint. It appears below the cut and nowhere else; the figure is loud, muted and hairlines in the mass tone.

## Mark

`docs/assets/mark-light.svg`, `mark-dark.svg`. Drawn on a 64 grid, cropped to `viewBox="8 0 48 64"`:

- the drop: tip at (32, 2) over a circle of radius 22 centred on (32, 40). Each side is one cubic from the tip through controls (40, 15) and (54, 27) to the widest point (54, 40), mirrored on x = 32;
- the cut: a level gap 5 high, centred on the widest point, from y = 37.5 to y = 42.5;
- the tip above the cut is ink, the bowl below it is magenta.

It carries no letters. In one colour, fill both parts with ink.

## Hero

`docs/assets/hero-light.svg`, `hero-dark.svg`. An 880 x 240 box. Six copies of the drop, each 84 wide, centres 104 apart, stand on one loud level rule that runs through every cut. Above the rule the six tips are the mass tone and identical. Below it the first five bowls are empty, drawn as the bowl's arc alone in mid, and the sixth is the mark's magenta bowl.

Four outlined labels, one size: `headline number` and `rows returned` sit on the rule at the left edge, `five artefacts` and `one survived` share a baseline under the bowls. Only `one survived` is loud. Two stroke weights, 2 and 4 (1.8 and 3.6 in the dark file).

The count is the README's first table: six headline numbers, five artefacts, and number six survived. Mark and hero have no build step. They are static files; edit the paths to change them.

## Figure

`docs/assets/fig-false-affirmation-*.svg` is drawn from `results/expertise_e1_v2.json` and `results/expertise_control.json`. The two adjacent rows are loud; the different-domain row is the control, a separate run, so it is muted.

    python3 scripts/make_readme_figure.py            # write both themes
    python3 scripts/make_readme_figure.py --check    # fail if they are stale
