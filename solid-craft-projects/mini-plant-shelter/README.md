# Mini plant shelter: corner connectors and cover clips

Printed parts for a small plant shelter made of 1/2" (12.7 mm) square pine sticks, 36" long.
Four identical 3-way corner connectors hold the sticks, and a printed lock peg pins each stick end so it can't slide out.
Four diagonal braces stiffen the legs along the shelter's length. Their connectors go onto the standing frame and use the same pegs.
The cover clip is a smaller version of the [shelter cover clip](../shelter-cover-clip/), for the same plastic sheet.

![Assembled frame](preview.png)

Editable, interactive model with step-by-step assembly: https://claude.ai/artifact/7Cy9Z6PQPuv5tHthrq2shB (private to its owner)

**Nothing here has been printed or tested outdoors yet.** Have someone qualified check the design before relying on it.

## Print

| File (`.stl`, `.3mf`, `.step`) | Count | Weight each | How it lies |
|---|---|---|---|
| `fit-test` | 1, first | 15 g | Upright |
| `connector` | 4 | 133 g | On its cut-off corner, with a brim |
| `brace-connector` | 8 | 48 g | On its two arms, with a brim |
| `peg` | 28, plus spares | 2 g | On its flat side |
| `clip` | 12 | 6 g | On its side; standing up it would snap along the layers |

Two plates make the full set. Use them only once single parts fit:

- `corners-and-clips-plate.3mf`: 4 connectors, 12 pegs, 12 clips. 246 × 246 mm before any brim
- `brace-parts-plate.3mf`: 8 brace connectors, 16 pegs. 216 × 169 mm before any brim

Settings:


- PETG, dried first. 0.4 mm nozzle, 0.2 mm layers, 5 walls, 100% infill, no supports.
- Keep the orientation the files open in. Turn the brim on in the slicer.

**Order:** fit test, then one connector, one brace connector, one peg and one clip, then the rest.
A stick should slide through the fit test by hand with a little play, and a peg should wedge in its hole.
If not, change `room` (room around the stick, 0.6 mm) by 0.2 mm in the model.

## Cut

Six 36" sticks, about 97 × 50 × 47 cm assembled:

- 2 whole, 914 mm: long top sticks
- 3 cut into two 440 mm pieces each: 2 short top sticks and 4 legs
- 1 cut into four 220 mm braces, with square ends

Trim off rotten or crumbly ends first, and leave out sticks that then come up short.

## Assemble

1. Push a stick into a socket until it stops.
2. Wrap tape around a 1/4" (6.35 mm) bit, 16.8 mm from its tip. Drill through the connector's peg hole until the tape touches it. Don't go through the stick.
3. Push a peg in firmly. Repeat for all 12 ends, and number each end and its socket.
4. Braces: on the table, push a brace connector onto each end of a brace, with both open sides facing the same way. Drill and peg both on the same side.
   Push the brace into its corner from inside the frame until it sits fully over both sticks, then drill and peg it there.
5. **Tie every corner to a tent peg**, with cord through the hole in the connector's web. The frame weighs only about 1.5 kg and nothing else holds it down in wind.
6. Lay the cover over, and push the clips up from below until the hook clicks over the stick, one between each brace and its corner and the rest 22 to 25 cm apart.
   Where the cover hangs below the stick, cut a 40 mm slit for the clip and tape the slit's ends.

To take it apart: pull the clip's tab outward and slide it down; twist and pull the pegs, then pull the sticks out.
A brace comes off in one piece once the two pegs holding it to the frame are out.

## Estimates

Simulated for a typical PETG print, not measured.

| Check | Load | Margin | Goal |
|---|---|---|---|
| Straight tug on a leg, connector | 100 N (10 kg) | 10 | 2 |
| Same tug, lock peg | 100 N | 3.1 | 2 |
| Steady wind on a leg, 10 h at 40 °C | 10 N at the leg's end | 2.07 | 2 |
| Knock on a leg along the length, with braces | 100 N, 200 mm from the socket | 2.55 (0.98 without braces) | 1.5 |
| **Same knock across the depth** | 100 N, 200 mm from the socket | **0.98, fails** | 1.5 |
| **Brace peg in the lengthwise knock** | 280 N, leg's foot free | **1.1, fails** | 1.5 |
| Brace connector, pushed / pulled | 280 N | 4.9 / rough 2.7 | 1.5 |
| Wind lifting the cover, clip, 10 h at 50 °C | 15 N | 12.5 | 2 |
| Hard tug on the cover, clip | 35 N up, 20 N out | 7.1 | 1.5 |
| Pull on the clip's release tab | 30 N | rough 2.0; 0.66 if poorly printed | 1.5 |

- The braces don't help against a knock across the depth, which may still crack a corner connector. That would need braces on the short sides too, not designed yet.
- In a hard lengthwise knock with the foot free, a brace peg may break, and the long top stick is near where pine breaks. With the feet held in soil the brace carries far less, about 81 N.
- Don't lean on the middle of a long stick. Keep the cover tight so rain doesn't pool.
- Not simulated: how well the clip's teeth grip the plastic, how firmly the pegs wedge, and the tie-down.
