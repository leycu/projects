# Sand battery Stirling engine

A hobby engine that stores mirror-field sunlight as heat in about 21 kg of sand, then turns it into electricity.
It is a prototype design. **Nothing has been built or measured yet, and someone qualified should check it before use.**

![Outside](preview.png)
![Cut through the middle](cutaway.png)

Interactive model with assembly steps: https://claude.ai/artifact/2MsJCUU9b8UcDWMC5MreQK (private to its owner)

## Before you order anything

A safety review found these gaps in the parts. They are **not yet changed** in the files here:

| Gap | Change needed |
|---|---|
| Stuck mirrors could take the sand to about 610 °C, and the front of the aluminium shelves to their melting point (about 643 °C) | Mirrors that turn away by spring or weight when power, water flow or a probe fails, plus a manual-reset high-limit switch |
| Both probes sit together at the cooler back | Move one next to the black plate |
| The door handle sits in the light beam when the door is shut | Move it to the door's edge, in metal |
| The guard has no flange, and can't drop over the valve | Add a screw flange and open-bottomed slots |
| The top plate has nothing to screw into, and the box lacks holes for the legs | Add a rim flange and leg holes |
| The water pipes come out above the window | Bring them out at the side |
| No port for the test heater | Add a sleeve with its own hole |

Hold off ordering the box, door, guard, top plate and shelves until these are settled. Don't print the legs in plastic.

## How it works

1. Mirrors shine through the front glass onto a black steel plate.
2. Nine aluminium shelves carry that heat into the sand.
3. The engine's hot end stands in the sand. A loose piston (the displacer) moves the same air between the hot end and a water-cooled end 7 times a second.
4. The air swells and shrinks, and pushes the power piston. A belt drives a small motor as a generator.
5. The generator fills a battery. The battery runs lights, phone or laptop, since those need more power at once than the engine makes.

The air stays near normal atmospheric pressure (0.8 to 1.3 bar absolute). A 3 bar version modelled at over twice the power, but it would be a pressure vessel.

## Expected output

| Sand | Electric power | After a 2 W water pump |
|---|---|---|
| 300 °C | 6.0 W | 4.0 W |
| 350 °C | 8.8 W | 6.8 W |
| 400 °C | 11.7 W | 9.7 W |

![Power against temperature](simulation/power-vs-temperature.png)
![One day](simulation/one-day.png)

- On a clear day, about 80 to 125 Wh before the pump takes about 20 to 25 Wh. That leaves roughly one laptop charge.
- The sand carries the engine 2 to 3 hours into the evening, not overnight.
- The day simulation runs to about 430 °C. With the 400 °C limit, expect a little less.
- Figures use 60% of the engine model and 76.5% for belt and generator. The 60% is a judgement, not a measurement.
- A 100 W solar panel would give several times more electricity for less money. Build this for the engine and the heat storage.

## Mirrors

The desk prototype (25 to 50 W) is too small: the engine needs about 200 W of heat, and the box loses about 160 W more.
Plan for an 8 × 8 field of 15 cm mirrors (1.44 m²), which the mirror model puts at about 1.1 kW at noon.

## Who can make what

| Files | Send to |
|---|---|
| `dxf/comb-ring_3.2mm-aluminium-3003_cut-50.dxf` | Laser or waterjet service. 50 rings |
| `dxf/top-plate_2.8mm-steel_cut-1.dxf`, and `step/` for shelf, box, pan, funnel, door, guard, frame, leg, bracket | Laser-cut and bent sheet metal service. Some need welding |
| `step/` for piston, crank, conrod, crosshead, deck, base plate, jacket, post, flywheel, gland, pulley, displacer | CNC machining service |
| `step/hot_shell.step`, `liner.step` | Local welder or machinist: cut from standard 304 tube. The hot end must be airtight |
| `step/complete-engine.step` | For reference, so a shop can see how parts fit |

Every STEP file is one part. `hot_comb.step` is the whole stack of 25 rings, used twice.
Metal 3D printing suits only the crosshead and bracket. Plastic printing is useful for a cold trial fit, not for running parts.

Ask the machine shop for these fits, which decide whether it runs:

- Power cylinder: bought 80 mm honed, hard-anodized air-cylinder tube. Match the piston to it, with 0.1 mm total clearance.
- Displacer rod in its gland: slides under its own weight with no side play.
- Displacer: never touches its liner.

## Order of work

1. Buy the cylinder, bearings and motor first, and adjust the piston to the real cylinder.
2. Make the engine alone and turn it with the motor. Check for leaks and rubbing.
3. Settle the gaps above, then make the store.
4. Test outdoors on a 24 V, 250 W heater with a high-limit switch. Measure heat in and power out.
5. Move to mirrors only if that works.

## Simulation

`stirling.py` models the engine, `optics.js` the mirrors (using your own mirror model, `kin_data.js`), and `day.py` a full day. The latitude is assumed to be 35° north with 900 W/m² of direct sun.
