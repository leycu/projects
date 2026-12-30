# Shelter cover snap clip

J-shaped clip that holds a clear plastic cover onto a 19 × 38 mm (1×2) wooden bar.
It pushes up from below, its hook snaps over the bar's top outer edge, and pulling the tab outward releases it.
Two pointed teeth in the upper half of the outer face press the plastic onto the wood, so the cover can stop halfway down the bar.
Wind lifting the cover pulls the hook upward against the floor of the clip, instead of prying it open.

![Clip on the bar](preview.png)

Editable, interactive model: https://claude.ai/artifact/U8nvYuZ9h6Doq1D3KTP73t (private to its owner)

| File | Use |
|---|---|
| `clip-standard-38mm.3mf` / `.stl` | One clip, 35 mm long, about 27 g. Print one first and pull-test it |
| `clip-standard-38mm-plate-of-10.3mf` / `.stl` | Ten clips in one print, about 262 g, laid out for a 260 × 260 mm bed |
| `test-slice-38mm.stl` | A 10 mm slice, for a quick fit check |
| `clip-loose-39mm.stl` | 1 mm taller, if the slice won't latch over the plastic |
| `clip-standard-38mm.step` | For editing in CAD |
| `source/` | Parametric source (Partdown, used by the interactive model) |

## Printing (PETG, 0.4 mm nozzle)

- Keep it lying on its side, as the files open. Standing up, it would snap along the layers.
- 0.2 mm layers, 5 walls, 100% infill, no supports. Add a brim if a corner lifts.
- Dry the PETG first: weak layers are the likeliest way for this clip to break.

## Fitting

1. Pull the cover snug over the bar and down its outer face, at least 20 mm, so it passes both teeth.
2. Put the short heel behind the bar from below, with the tall leg outside, over the plastic.
3. Push up until the hook clicks over the top edge. Pulling the tab outward a little makes it easier and stops the plastic riding up.
4. To remove, pull the tab outward about 8 mm (a firm pull, 2.5 kg) and slide the clip down.

- Space clips about 20 cm apart, with one close to each corner. Skip spots where a post or crossbar blocks the inside or underside.
- Where the cover hangs below the bar as a curtain, either tuck it under the bar with the clip,
  or cut a 40 mm slit just below the bar for the clip's floor. Tape the slit's ends so it can't tear further.

## Estimates for version 3

One clip has been printed in PETG and pull-tested by hand: it seats well and the cover held under a hard pull.
The figures below are simulated, not measured. It has not been tested outdoors in wind yet.

| Check | Version 1 | Version 3 |
|---|---|---|
| Hook over the bar's top once seated | about 4 mm | about 5 mm |
| Force pressing the plastic onto the bar's face | about 1 N | about 10 N |
| Lift of 40 N (4 kg) per clip, 10 h total at 40 °C, goal 2× and under 3 mm | 5.8×, 2.8 mm | 5.4×, 2.9 mm |
| The same lift plus the teeth pressing, goal 2× | not tested | 2.9× |
| Push to snap on | about 45 N (4.5 kg) | about 48 N (5 kg) |
| Pull on the tab to release | under 20 N (2 kg) | about 24 N (2.5 kg) |
| Hard pull on the tab, goal 1.5× | rough 2.1× at 25 N | rough 1.6× at 30 N, but a poorly bonded print could crack |

The press relaxes over time, to very roughly half, as plastic does under constant bending.
The slip force of the cover itself was not simulated.

## Versions

- **1**: two round ribs. Printed: fits and snaps well, but the cover slipped under a hard pull.
- **2**: two pointed teeth, both in the upper half of the bar, pressed on harder. Longer hook with an easier ramp.
- **3**: hook reaches 1.4 mm further over the bar. The leg is thicker at its root and upper half, so the longer hook still snaps on by hand and resists wind. Printed: feels stronger, and the cover held under a hard pull.
