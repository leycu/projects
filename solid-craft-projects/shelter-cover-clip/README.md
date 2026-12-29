# Shelter cover snap clip

J-shaped clip that holds a clear plastic cover onto a 19 × 38 mm (1×2) wooden bar.
It pushes up from below, its hook snaps over the bar's top outer edge, and pulling the tab outward releases it.
Wind lifting the cover pulls the hook upward against the floor of the clip, instead of prying it open.

![Clip on the bar](preview.png)

Editable, interactive model: https://claude.ai/artifact/U8nvYuZ9h6Doq1D3KTP73t (private to its owner)

| File | Use |
|---|---|
| `test-slice-38mm.stl` | Print this first: a 10 mm slice to check the fit |
| `clip-standard-38mm.3mf` / `.stl` | The clip, 35 mm long, about 17 g |
| `clip-loose-39mm.stl` | 1 mm taller, if the slice won't latch over the plastic |
| `clip-standard-38mm.step` | For editing in CAD |
| `source/` | Parametric source (Partdown, used by the interactive model) |

## Printing (PETG, 0.4 mm nozzle)

- Keep it lying on its side, as the files open. Standing up, it would snap along the layers.
- 0.2 mm layers, 5 walls, 100% infill, no supports. Add a brim if a corner lifts.
- Dry the PETG first: weak layers are the likeliest way for this clip to break.

## Fitting

1. Pull the cover snug over the bar and down its outer face.
2. Put the short heel behind the bar from below, with the tall leg outside, over the plastic.
3. Push up until the hook clicks over the top edge. Pulling the tab outward a little makes it easier and stops the plastic riding up.
4. To remove, pull the tab outward about 7 mm and slide the clip down.

- Space clips about 20 cm apart, with one close to each corner. Skip spots where a post or crossbar blocks the inside or underside.
- Where the cover hangs below the bar as a curtain, either tuck it under the bar with the clip,
  or cut a 40 mm slit just below the bar for the clip's floor. Tape the slit's ends so it can't tear further.

## Estimates (simulated, not yet printed or tested)

| Check | Result |
|---|---|
| Lift of 40 N (4 kg) per clip, 10 h total at 40 °C | about 5.8× strength margin (goal 2×), 2.8 mm movement (limit 3 mm) |
| Push to snap on | about 45 N (4.5 kg) |
| Pull on the tab to release | under 20 N (2 kg) |
| Hard 25 N pull on the tab | rough estimate 2.1× margin for a typical print, but a poorly bonded print could crack |

Sizes were read from photos of a ruler, so check them against the test slice.
