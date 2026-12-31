# Mini plant shelter: corner connectors and cover clips

Printed parts for a small plant shelter made of 1/2" (12.7 mm) square pine sticks, 36" long.
Four identical 3-way corner connectors hold the sticks, and a printed lock peg pins each stick end so it can't slide out.
Eight diagonal braces stiffen the legs, two per leg: four along the length and four shorter ones across the depth. Their connectors go onto the standing frame and use longer pegs that pass right through.
The cover clip is a smaller version of the [shelter cover clip](../shelter-cover-clip/), for the same plastic sheet.

![Assembled frame](preview.png)

Editable, interactive model with step-by-step assembly: https://claude.ai/artifact/7Cy9Z6PQPuv5tHthrq2shB (private to its owner)

**Nothing here has been printed or tested outdoors yet.** Have someone qualified check the design before relying on it.

## Print

| File (`.stl`, `.3mf`, `.step`) | Count | Weight each | How it lies |
|---|---|---|---|
| `fit-test` | 1, first | 15 g | Upright |
| `connector` | 4 | 133 g | On its cut-off corner, with a brim |
| `brace-connector` | 16 | 48 g | On its two arms, with a brim |
| `peg` | 12 for the corners, plus spares | 2 g | On its flat side |
| `long-peg` | 32 for the braces, plus spares | 2.5 g | On its flat side |
| `clip` | 12 | 6 g | On its side; standing up it would snap along the layers |

Two plate files make the full set. Use them only once single parts fit:

- `corners-and-clips-plate.3mf`: 4 connectors, 12 pegs, 12 clips. 246 × 246 mm before any brim
- `brace-set-plate.3mf`, **printed twice**: 8 brace connectors, 16 long pegs. 212 × 193 mm before any brim
- `long-pegs-x16-plate.3mf`: only if you already printed 8 brace connectors with short pegs. The short pegs are then corner spares

Settings:

- PETG, dried first. 0.4 mm nozzle, 0.2 mm layers, 5 walls, 100% infill, no supports.
- Keep the orientation the files open in. Turn the brim on in the slicer.

**Order:** fit test, then one connector, one brace connector, one peg of each length and one clip, then the rest.
A stick should slide through the fit test by hand with a little play, and a peg should wedge in its hole.
If not, change `room` (room around the stick, 0.6 mm) by 0.2 mm in the model.

## Cut

Seven 36" sticks, about 97 × 50 × 47 cm assembled:

- 2 whole, 914 mm: long top sticks
- 3 cut into two 440 mm pieces each: 2 short top sticks and 4 legs
- 1 cut into four 220 mm braces, with square ends
- 1 cut into four 120 mm braces, with square ends, leaving about 430 mm

Trim off rotten or crumbly ends first, and leave out sticks that then come up short.

## Assemble

1. Push a stick into a socket until it stops.
2. Wrap tape around a 1/4" (6.35 mm) bit, 16.8 mm from its tip. Drill through the connector's peg hole until the tape touches it. Don't go through the stick.
3. Push a peg in firmly. Repeat for all 12 ends, and number each end and its socket.
4. Take the tape off the bit. On the table, push a brace connector onto each end of a brace, with both open sides facing the same way.
   With scrap wood underneath, drill right through and out of the hole on the other side. Push in a long peg from the side that will face the inside.
5. Fit the four **short braces first**, between the short sticks and the legs; the long ones would block the drill. Then fit the long braces just below them.
   Push each into its corner from inside the frame until it sits fully over both sticks, drill right through from the inside, and push in the long pegs. Keep your hand clear of the far side.
6. **Tie every corner to a tent peg**, with cord through the hole in the connector's web. The frame weighs only about 1.9 kg and nothing else holds it down in wind.
   Push the feet a few centimetres into the soil too. A leg whose foot can't slide takes a knock far better.
7. Lay the cover over, and push the clips up from below until the hook clicks over the stick, On the long sides, put one between each brace and its corner and two in the middle. On the short sides, put two between the braces.
   Where the cover hangs below the stick, cut a 40 mm slit for the clip and tape the slit's ends.

To take it apart: pull the clip's tab outward and slide it down; twist and pull the pegs, then pull the sticks out.
Take the long braces off first. A brace comes off in one piece once the two pegs holding it to the frame are out.

## Estimates

Simulated for a typical PETG print, not measured.

| Check | Load | Margin | Goal |
|---|---|---|---|
| Straight tug on a leg, connector | 100 N (10 kg) | 10 | 2 |
| Same tug, lock peg | 100 N | 3.1 | 2 |
| Steady wind across the depth, corner connector, 10 h at 40 °C | 10 N at the leg's end | 4.8 | 2 |
| Same wind, brace peg | 100 N in the brace | 3.2 | 2 |
| Knock along the length, corner connector | 100 N, 200 mm below the connector | 2.7 | 1.5 |
| **Knock across the depth, corner connector** | 100 N, 200 mm below the connector | **1.3, fails** (0.98 without braces) | 1.5 |
| **Same knock, brace peg** | 560 N in the brace | **1.38, fails** | 1.5 |
| Same knock, brace connector pushed / pulled | 560 N | 4.9 / rough 2.7 | 1.5 |
| Wind lifting the cover, clip, 10 h at 50 °C | 15 N | 12.5 | 2 |
| Hard tug on the cover, clip | 35 N up, 20 N out | 7.1 | 1.5 |
| Pull on the clip's release tab | 30 N | rough 2.0; 0.66 if poorly printed | 1.5 |

- The knocks assume the leg's foot is free to slide. The short top stick would then likely snap (about 103 MPa, and pine breaks at about 90), and in the lengthwise knock the long stick is borderline.
- With the feet held in soil, the brace load falls from 560 to about 144 N and the short stick to about 21 MPa. This is a hand calculation, not a stress test.
- A poorly bonded print lowers the knock margins to about 0.45 across the depth and 0.88 along the length.
- Don't lean on the middle of a long stick. Keep the cover tight so rain doesn't pool.
- Not simulated: how well the clip's teeth grip the plastic, how firmly the pegs wedge, and the tie-down.
