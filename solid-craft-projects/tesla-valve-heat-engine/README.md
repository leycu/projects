# Tesla valve heat engine: does it work?

Question: can printed Tesla valves between a hot chamber and a cold chamber drive a small turbine?

**Short answer:** not with steady heating and cooling. It can work if the air is *pulsed* between hot and cold,
but Tesla valves are then the weakest part. Flap valves, or a two-way turbine with no valves, give about 4 to 5 times the power.

Everything here is simulated. Nothing has been printed or measured yet.

![Inside of the valve](valve-inside.png)

## Files

| File | Use |
|---|---|
| `tesla-valve-straw-test.stl` | Test valve for 6 mm straws, 101 × 20 × 15 mm, 4 stages |
| `tesla-valve-open-top.stl` | Same part without its roof, to see the channels |
| `source/` | The simulations and the script that makes the STL files |

Print it flat as it opens, 0.2 mm layers, 4 walls, **no supports** (they could not be removed).
The arrow on top points the easy way. The valve must be airtight, so test it underwater with one end plugged.

## Valve results

Ratio = pressure needed to push the same flow the blocked way / the easy way.

| Simulation | Re 50 | 100 | 200 | 500 | 1000 |
|---|---|---|---|---|---|
| 2D, fine grid | 1.4 | 4.0 | 5.7 | 7.8 | 9.3 |
| 2D, same coarse grid as the 3D run | | | | 5.2 | |
| 3D, channel 2× as deep as wide, coarse grid | | | about 2.1 | about 2.6 | |
| 3D, channel 4× as deep as wide, coarse grid | | | | about 3.2 | |

- Deeper channels work better, so the printed one is 3 mm wide and 12 mm deep.
- Expect a ratio of about 2 to 4 from a real print. The 3D figures are rough and probably a little low.
- A ratio of 4 only means half the flow goes the wrong way at the same pressure. It slows air, it does not block it.
- More stages in series raise both resistances together, so they do not improve the ratio.
- A breath through a straw (0.2 L/s) is about Re 1100 in this valve, so the valve does switch on at that flow.

## Engine results (`engine.py`, `static_heat.py`)

1 L of air shuttled between 400 K and 300 K twice a second. Each design has its own best port sizes.
This is power in the air, an upper limit: perfect heating, no friction, before turbine and generator losses.

| What turns the breathing into one-way work | Power in the air |
|---|---|
| Tesla valves, ratio 2 to 3 | 0.49 to 0.57 W |
| Tesla valves, ratio 8 | 0.79 W |
| Thin flap valves | 2.0 W |
| Two-way turbine, no valves | 2.7 W |

That air needs about 140 W of heat without a regenerator.

- Constant heat in a level loop gives one puff, then no flow after about 20 s.
- Heating the air inside the valve pushes it out of both ends. Pulsed heating moves too little air to switch the valve on at a few pulses per second.
- Constant heat does drive a steady flow if the loop is tall (a chimney), but at 1 m that is about 1 mW in the air.

## Rerun

Needs gcc and Python with numpy, scipy, numba, shapely, trimesh, manifold3d and matplotlib. From `source/`, with `WORK` any scratch folder:

```
gcc -O3 -march=native -ffast-math -o WORK/lbm lbm.c -lm
gcc -O3 -march=native -ffast-math -o WORK/lbm3 lbm3.c -lm
python sweep.py WORK 1 40 500 fine      # search shapes
python check.py WORK 500 24 60000       # blocked way, 2D; -500 for the easy way
python check.py WORK 500 14 14000 2     # 3D, depth 2 widths (use 4 for the printed shape)
python engine.py; python static_heat.py
python make_stl.py valve.stl open.stl inside.png
```

## Next part

The valve-free option is designed in [two-way-air-turbine](../two-way-air-turbine/README.md). Its simulated efficiency is about 12%, so read the power figures above together with that.
