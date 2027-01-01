# Mini plant shelter: braced corners and cover clips

Printed parts for a small plant shelter made of 1/2" (12.7 mm) square pine sticks, 36" long. No drilling, tools or hardware for the frame.
Four identical corners have their braces built in. A printed thumbscrew in each sleeve presses a blunt point into the stick to hold it, and turns back by hand.
The cover clip is a smaller version of the [shelter cover clip](../shelter-cover-clip/), for the same plastic sheet.

![Assembled frame](preview.png)

Editable, interactive model with step-by-step assembly: https://claude.ai/artifact/7Cy9Z6PQPuv5tHthrq2shB (private to its owner)

**Nothing here has been printed yet, and the screws' grip on the wood is only calculated. Do the grip test first.**
Have someone qualified check the design before relying on it.

## 1. Grip test

Print `grip-test-plate.3mf` (37 g): a short piece of the real sleeve and one thumbscrew.

1. Slide it onto a weathered stick and tighten the screw by hand: until it meets the wood, then about half a turn more.
2. Hang 3, 5, then 10 kg from it, low over soft ground with your feet clear. Leave 5 kg on for a day.
3. If it slips at 5 kg or less, don't print the corners.

If the stick is too tight or very loose in the sleeve, change `room` (0.8 mm) by 0.2 mm in the model.

## 2. Print the rest

| File (`.stl`, `.3mf`, `.step`) | Count | Weight each | How it lies |
|---|---|---|---|
| `corner` | 4, one per plate | 303 g | On its cut-off corner, with a wide brim. 196 × 196 × 88 mm |
| `thumbscrew` | 12 | 6 g | On its flat side |
| `clip` | 12 | 6 g | On its side; standing up it would snap along the layers |

`thumbscrews-and-clips-plate.3mf` holds all 24 small parts.

- PETG, dried first. 0.4 mm nozzle, 0.2 mm layers, 5 walls, 100% infill, no supports.
- Keep the orientation the files open in. Turn the brim on in the slicer.
- About 1.35 kg of filament in all. Print one corner and try it before the other three.

## 3. Cut

Five 36" sticks, about 99 × 51 × 48 cm assembled:

- 2 whole, 914 mm: long top sticks
- 3 cut into two 440 mm pieces each: 4 legs and 2 short top sticks

Trim off rotten or crumbly ends first, and leave out sticks that then come up short.

## 4. Assemble

1. Start three thumbscrews in each corner, about two turns.
2. Push each stick into its sleeve until it stops, then tighten the screw by hand. No pliers, they could strip the thread. Tug every stick once.
3. **Tie every corner to a tent peg**, with cord through an opening in its brace. The frame weighs only about 1.7 kg. Push the feet a few centimetres into the soil too.
4. Lay the cover over, and push the clips up from below until the hook clicks over the stick: four on each long side, two on each short side.
   Where the cover hangs below the stick, cut a 40 mm slit for the clip and tape the slit's ends.
5. **Retighten the screws** after a day, then about monthly and before storms. Wood shrinks and plastic relaxes, so the grip fades.

To take it apart: pull the clip's tab outward and slide it down; turn each screw back about two turns and pull the stick out.

## Estimates

Strength is simulated for a typical PETG print, not measured.

| Check | Load | Margin | Goal |
|---|---|---|---|
| Knock on a leg across the depth | 100 N (10 kg) | 1.71 | 1.5 |
| Knock on a leg along the length | 100 N | 1.67 | 1.5 |
| Steady wind on a leg, 10 h at 40 °C | 10 N | 3.8 | 2 |
| Tug on a leg, corner | 100 N | 4.9 | 2 |
| Tug on a leg, thumbscrew | 100 N | 2.9 | 1.5 |
| Screw left tight, 90 days at 30 °C | 100 N | 2.9 | 2 |
| Wind lifting the cover, clip, 10 h at 50 °C | 15 N | 12.5 | 2 |
| Pull on the clip's release tab | 30 N | rough 2.0; 0.66 if poorly printed | 1.5 |

- These say whether the plastic breaks, not whether a stick slips.
- **Grip, by hand calculation:** at pessimistic friction (0.2, no help from the dent) a hand-tight screw holds about 40 N, falling to about 20 N as the plastic relaxes. With the dent, perhaps 60 to 200 N. Wind uplift is roughly 10 to 15 N per corner.
- A poorly bonded corner could break at about 0.6 of the knock.
- Don't lean on the middle of a long stick. Keep the cover tight so rain doesn't pool.
- Not tested: thread stripping, drops, frost, the tie-down, and how well the clip's teeth grip the plastic. In the gust simulation one short-side clip slid down about 10 mm.

The earlier version, with drilled sticks, lock pegs and separate wooden braces, is in this folder's git history.
