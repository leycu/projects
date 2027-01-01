# Mini plant shelter: light corners and cover clips

A small rain shelter for plants, made of 1/2" (12.7 mm) square pine sticks, 36" long, for light to medium wind.
All printed parts fit on one 256 × 256 mm plate: four corners and ten clips, 173 g of PETG. No drilling.
Each stick pushes into a tapered cup, and one cable tie holds it. The back legs are shorter, so the roof slopes and sheds rain.

![Assembled frame](preview.png)

Editable, interactive model with step-by-step assembly: https://claude.ai/artifact/7Cy9Z6PQPuv5tHthrq2shB (private to its owner)

**Nothing here has been printed yet.** Have someone qualified check the design before relying on it. Take the cover off in a real storm.

## Print

Print `one-night-plate.3mf`. Single parts are in `corner` and `clip` (`.stl`, `.3mf`, `.step`).

| Printer | Time, sliced in PrusaSlicer with generic PETG profiles |
|---|---|
| Fast (Bambu class) | about 6 h 7 min |
| Older, slower | about 13 h 44 min, so print two corners a night |

- PETG, dried first. 0.4 mm nozzle, 0.24 mm layers, 15% infill, no supports.
- Corners: 5 walls and a 5 mm brim, standing on their cut-off tip as the file opens. Clips: 4 walls.
- Watch the first layers, since the corners' feet are small.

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
5. Lay the cover over, **tight from front to back**, and press the clips down over the sticks with the long tab inside: three on each long side, two on each short side. No slits needed.
6. After heavy rain, push off any standing water and pull the cover tighter.

To take it apart: pull a clip's inside tab inward and lift it off; release or cut the cable tie and twist the stick out.

## Estimates

Simulated for a typical PETG print at 40 °C (clips 50 °C), not measured. Goal: a margin of 2.

| Check | Load | Margin |
|---|---|---|
| Gust pushing legs out / in | 6 N per foot | 2.24 / 2.21 |
| Pooled rain for a day | 5 kg of water plus leg bending | 2.18 |
| Gust lifting on a cord | 15 N, 10 h | 20 |
| Wind lifting the cover, per clip | 10 N, 10 h | 10.5 |

- The gust is 12 m/s (43 km/h), with the cover down to the ground.
- A cover sagging 80 mm could pool about 4 kg on this slope, against about 13 kg on a flat roof. A taut one should hold almost none.
- The corner margins are thin. A poorly bonded corner came out at 0.96, so it could break in that gust.
- This version is not made for hard knocks. The earlier heavy versions, made for a 10 kg knock, are in this folder's git history.
- Not tested: how firmly the cable ties hold, drops and frost. Clip strain when snapping on is a hand calculation, 2.0 to 2.3% against a 2.5% limit.
