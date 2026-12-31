# Shelter cover rain drain

Drain for the clear plastic cover of the plant shelter. A flat funnel sits on top of the plastic and a dish sits below,
so the sheet is gripped between two shallow cones. One hand nut clamps them together, and a second locks a swivelling
45° elbow that sends the water into a hose, away from the plants.

![Rain drain](preview.png)

Interactive model, rain simulation and step-by-step assembly: https://claude.ai/artifact/8pxHEvFGAvRk893PLySmE9 (private to its owner)

| File | Use |
|---|---|
| `rain-drain-all-parts.3mf` | Everything for one drain: funnel, dish, two nuts, elbow |
| `funnel.stl`, `clamp.stl`, `nut.stl` (print 2), `elbow.stl` | Single parts, already lying the right way up |
| `rain-drain.step` | The whole assembly, for editing in CAD |
| `source/` | Parametric source (Partdown, used by the interactive model) |

Sized for a 0.4 mm sheet and a hose 19 mm (3/4 in) inside. The funnel is 110 mm across.

## Printing (PETG, 0.4 mm nozzle)

About 174 g in total, no supports.

| Part | Walls | Infill |
|---|---|---|
| Funnel | 5 | 100% |
| Clamp dish | 4 | 25% |
| Nuts (2) | 4 | 30% |
| Elbow | 5 | 40% |

**Print the funnel and one nut first**, and check that the nut turns all the way up the spout by hand before cutting the plastic.
If it binds, raise "Thread gap" on the nut and elbow in the model.

## Fitting

1. Find the lowest point of the cover, where water pools, at least 10 cm from any wood. Cut a smooth, round 44 mm hole there.
2. Drop the funnel in from above. From below, slide the dish on, dished side up, and tighten the first nut **by hand only**.
3. Run the second nut up near the first. Screw the elbow on at least three turns, then turn it back less than one turn to aim it.
4. Turn the second nut down against the elbow to lock it.
5. Push the hose on, add a hose clamp, and tie the hose to the frame so its weight doesn't hang on the plastic. Run it downhill all the way.
6. Test with a bucket of water, and clear leaves off the grille now and then.

## Estimates

Nothing has been printed or tested in real rain yet. These are simulated.

| Check | Result |
|---|---|
| 6 kg pull on the hose fitting for 1 hour at 40 °C, goal 2× | 2.3× |
| Nut clamping with 25 kg for 30 days at 40 °C, goal 2× | 2.0×, only just |
| 350 ml poured onto the funnel at 50 ml/s | None spilled, 338 ml had reached the bucket when the run ended |

Not tested: how watertight the clamp and threads are, and whether the plastic tears at the hole in wind.
A few drips at the clamp are possible.
