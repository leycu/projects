# Mini plant shelter: light corners and cover clips

A small rain shelter for plants, made of 1/2" (12.7 mm) square pine sticks, 36" long, for light to medium wind.
Four corners and ten clips, about 250 g of PETG. No drilling.
Each stick pushes into a tapered cup, and one cable tie holds it. The back legs are shorter, so the roof slopes and sheds rain.

![Assembled frame](preview.png)

Editable, interactive model with step-by-step assembly: https://claude.ai/artifact/7Cy9Z6PQPuv5tHthrq2shB (private to its owner)

**Status:** the corners are printed and hold well with cable ties. The first clips were too loose and the cover slipped, so the clip was redesigned. The current clip (version 3) has not been printed yet. Have someone qualified check the design before relying on it. Take the cover off in a real storm.

## Print

Single parts are in `corner` and `clip` (`.stl`, `.3mf`, `.step`). `full-plate.3mf` has all 4 corners and 10 clips.

Ready-sliced clips for a Creality Hi, 0.4 mm nozzle, PETG (250 °C nozzle, 70 °C bed), in `gcode-creality-hi/`:

| File | Prints | Time | PETG |
|---|---|---|---|
| `clip3_test.gcode` | 1 clip. Print and try this first | about 27 min | 10 g |
| `clip3_other_9.gcode` | the other 9 | about 4 h | 90 g |

- PETG, dried first. 0.4 mm nozzle, 0.24 mm layers, no supports.
- Corners: 5 walls, 15% infill and a 5 mm brim, standing on their cut-off tip as the file opens. Clips: 4 walls, 100% infill, lying on their side.
- Watch the first layers, since the corners' feet are small.

## Fit the clips

![Sheet over the stick, clip pushed up from below](clip-how-to.png)

## Also needed

- 16 cable ties, 200 mm: 12 for the corners, 4 for the rafters. Releasable ones can be reused
- 4 tent pegs and about 4 m of cord
- The clear sheet, at least 1.9 × 1.4 m to reach the ground

## Cut

Six 36" sticks:

- 2 whole, 914 mm: long top sticks
- 2 cut into one 456 mm rafter and one 415 mm short top stick each
- 1 cut into two 440 mm front legs
- 1 cut into two 340 mm back legs

Trim off rotten or crumbly ends first, and leave out sticks that then come up short.

## Assemble

1. Push each stick through the ring of a corner into the cup until it jams. Put a cable tie through the two slots, round the stick and corner, and pull it tight.
   The long legs go at the front and the short ones at the back. The corners are square, so all legs lean by the roof's slope, about 13°.
2. Tug every stick. None should move.
3. Lay the two rafters on top of the long sticks, a third of the way in from each end, and tie each crossing. They keep the cover from sagging into a pool.
4. **Tie every corner to a tent peg**, with cord through the opening in the corner. The frame weighs only about 0.6 kg. Push the feet a few centimetres into the soil too.
5. Lay the cover over, **tight from front to back**, and push the clips up from below with the long tab outside, until the hook snaps over the top edge: three on each long side, two on each short side. No slits needed. Extra plastic can hang down or wrap round under the stick.
6. After heavy rain, push off any standing water and pull the cover tighter.

To take it apart: pull a clip's outside tab away from the stick and slide it down; release or cut the cable tie and twist the stick out.

## Estimates

Simulated for a typical PETG print at 40 °C (clips 50 °C), not measured. Goal: a margin of 2.

| Check | Load | Margin |
|---|---|---|
| Gust pushing legs out / in | 6 N per foot | 2.24 / 2.21 |
| Pooled rain for a day | 5 kg of water plus leg bending | 2.18 |
| Gust lifting on a cord | 15 N, 10 h | 20 |
| Wind lifting the cover, per clip | 10 N, 10 h | 6.5 |
| Clip squeezing for a month at 50 °C, goal 1.5 | 10 N a side, what is left after settling | 1.58 |
| Pulling the clip's tab, goal 1.5 | 25 N | about 2.2 |

- The gust is 12 m/s (43 km/h), with the cover down to the ground.
- A cover sagging 80 mm could pool about 4 kg on this slope, against about 13 kg on a flat roof. A taut one should hold almost none.
- The corner margins are thin. A poorly bonded corner came out at 0.96, so it could break in that gust.
- This version is not made for hard knocks. The earlier heavy versions, made for a 10 kg knock, are in this folder's git history.
- Not tested: how firmly the cable ties hold, drops and frost.
- Clip version 3, simulated on a bare 12.7 mm stick: about 30 N squeeze on each side (the first clip had none by design), about 23 N to push on, about 130 N to force off without the tab, 1.4% stretch against a 2.5% limit. With 0.6 mm of folded plastic: about 38 N a side and 27 N to push on.
- Version 2, pushed on from above, was never recommended for printing: its inside leg crossed the roof sheet and its hooks missed the stick once the sides sprang open.
- The squeeze fades as the plastic settles, to very roughly a third after a month at 50 °C. How hard the cover must be pulled before it slips was not simulated.
