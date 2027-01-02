# Thermoacoustic engine: electricity from hot and cold with only air moving

A tube with a plug of fine channels, hot on one side and cold on the other. Above a certain temperature
difference the air in it starts to oscillate by itself. This folder models how to build one for hot water and ice.

Calculated only. Nothing has been built or measured yet.

## Recommended tube

```
 closed end                                                        open end
 ┌───────────────────────┬─┬──────┬─┬──────────────────────────────────
 │   hot air, 28 cm      │H│ plug │C│        cold air, 68 cm
 └───────────────────────┴─┴──────┴─┴──────────────────────────────────
                          H = hot copper mesh, C = cold copper mesh, 5 mm each
```

| Item | Value |
|---|---|
| Tube | 1 m long, 50 mm inside. Metal on the hot side, PVC is fine on the cold side |
| Plug | 3 cm of ceramic catalytic-converter honeycomb, 400 channels per square inch (1.1 mm channels) |
| Starts at | about 52 K difference **across the plug** |
| Tone | about 85 Hz, a deep hum |

Moving the plug 5 cm changes the start by 1 K. Other channel sizes (0.9 to 1.3 mm), thicker meshes or a 2 to 5 cm plug give 43 to 71 K.
A 1.5 m × 75 mm tube starts at about 42 K and gives roughly 2.5 times the power.

## Power (1 m tube)

The size of the pressure swing is assumed, since this model cannot predict it.

| Difference across the plug | Swing ±1% | ±2% | ±3% |
|---|---|---|---|
| 70 K | 0.02 W from 6 W of heat | 0.08 W from 17 W | 0.18 W from 36 W |
| 90 K | 0.04 W from 7 W | 0.16 W from 21 W | 0.37 W from 45 W |
| 150 K | 0.09 W from 11 W | 0.37 W from 31 W | 0.84 W from 65 W |

This is sound power a generator could take, before the generator's losses.

## Generator

The [two-way turbine](../two-way-air-turbine/README.md) is a poor match. At ±2% it would take about 0.5 W, more than the tube
makes at 90 K, so the tube would probably fall silent. A loudspeaker used backwards is the better first generator.

## Looped version

`real_study.py loop` gives starts of 12 to 23 K for 3 and 4 stages. Do not trust that: the published engine with ordinary air needed
65 K. The model leaves out bends, joints and turbulence, and was not fitted to that engine.

## How far to trust this

- The code matches the known pitch of an empty tube (within 1%), wall damping (within 1%) and the limit without a temperature difference.
- It assumes each mesh brings the air fully to its temperature. Real ones do not, so the water and ice must differ by more than the plug needs.
- It was not compared with a measured engine of this size.

## Safety

±2% is about 160 dB inside the tube. Wear ear protection and stay away from the open end. Keep that end open, and never seal a heated tube.

## Rerun

From `source/`, with numpy and scipy: `python ta.py` (checks), `tube_study.py`, `real_study.py tube`, `real_study.py loop`, `final_design.py`.
