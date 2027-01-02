# Two-way air turbine

Small turbine whose rotor turns the same way whichever end the air enters, so it needs no valves.
It is meant for the pulsing air of the [heat engine](../tesla-valve-heat-engine/README.md), and for testing by blowing.

![The turbine](preview.png)

Editable, interactive model: https://claude.ai/artifact/MHc6VRKvjB3cH7J1qBDGie (private to its owner)

Simulated only. Nothing has been printed or measured yet.

## Parts

| File | Use |
|---|---|
| `turbine-print-plate.3mf` | All three printed parts with settings, about 26 g of PETG, no supports |
| `body.stl`, `rotor.stl`, `lid.stl` | The same parts one by one, as they sit when assembled. Print the rotor and the lid with their flat side down (turn the rotor over) |

Also needed: an RF-300 type DC motor (24.4 mm body, 2 mm shaft about 8 mm long), four M3 × 10 screws, one zip tie, a drop of super glue.
**Measure the motor first.** Its size here is from memory; motor diameter and shaft hole can be changed in the model.

## Assembly

1. Push the motor into the lid's collar, shaft down, and tighten the zip tie in the groove.
2. Slide the rotor on the shaft, blades away from the motor, leaving 0.7 mm between disc and lid (two business cards). Spin it, then fix it with a tiny drop of glue. Keep glue out of the motor.
3. Set the lid on the body, turn the shaft to check that nothing rubs, and screw it down. A thin smear of silicone on the rim stops leaks.
4. Connect an 8 mm hose, or push a 6 mm straw into either end.

Keep it on the cold side of the engine: PETG softens at about 75 °C. Keep the lid on whenever it spins.

## What to expect

![Air flow](air-flow.png)

The shape came from about 150 simulated variants (2D, rotor moving). The first version reached 6% efficiency, this one 12% on a finer grid.
It pushes hardest when stopped, so it should start by itself. That was checked at one rotor position only.

Usable power after the motor's own drag, before electrical losses (`turbine.py`, includes a guessed 30% loss for what 2D leaves out):

| Air | Ordinary small motor | Low-drag motor |
|---|---|---|
| Breath, 0.4 L/s | about 2 mW, barely turns | about 40 mW |
| Hard breath, 0.6 L/s | about 60 mW | about 150 mW |
| 1 L engine at 2 Hz, 142 W of heat | about 70 mW | about 185 mW |
| 1 L engine at 1 Hz, 71 W of heat | about 1 mW | about 30 mW |
| 0.3 L engine at 1 Hz, 21 W of heat | nothing | nothing |

Motor drag (0.16 and 0.03 mN·m) is an assumption. All figures could be off by a factor of two.
For a smaller engine, make the jet narrower (`Jet width`, `Jet height` in the model).

## Rerun

From `source/`, with `WORK` any scratch folder: `gcc -O3 -march=native -ffast-math -o WORK/rotor rotor.c -lm`, then
`TURB='{"RO":20,"rr":0.58,"NB":12,"TB":1.2,"BETA":41,"f":0.93,"gap":1.1,"THR":3.5,"LT":22,"HUB":3.3}' python rotor_sim.py WORK 0.3 .2 50000`.
