# Tuning and verification

A generator is correct when its promises hold on every seed, and good when people like the places it makes. Test the first by script and the second by looking and playing.

## Promises to test on many seeds

| Promise | Test |
|---|---|
| Same seed, same world | Hash the output of two runs |
| Order does not matter | Build chunks in three orders and compare |
| No empty cell | Count cells without tile or biome |
| Spacing | Smallest distance between sites of one type |
| Reachability | Flood fill or pathfinding from the start to every required place |
| Rules hold | Doors touch paths, rivers run downhill, lakes have one outlet |
| Budget | Slowest chunk time, memory per chunk |

Run a few seeds on every change and a few hundred before a release. Log each failing seed and keep it as a regression case.

## Distributions

- Height percentiles and share of water.
- Share of each biome, cave and tile type.
- Objects per area and biome.
- Room count, main path length and number of loops.

Use ranges, not exact values. Tests that pin the exact map break on every tuning step. Keep one golden hash per generator version to notice accidental changes.

## Tuning

1. Fix the seed and change one parameter.
2. Look from above, then on the ground at play speed.
3. Repeat with five other seeds before keeping the change.
4. Write down what each parameter does when raised.

A contact sheet of 20 small maps shows sameness and outliers better than one large map.

## Common causes

| Symptom | Look at |
|---|---|
| Seams between chunks | Local coordinates, neighbour data, normals per chunk |
| World changes after reload | Shared random generator, time-based seed, unordered dictionary or set |
| Different result on another machine | Physics, GPU values, float optimisation, built-in random functions |
| A threshold never triggers | Assumed noise range |
| Two patterns match | Same seed and frequency |
| Looks fine from above, dull on foot | Feature size too large for player speed |
| Stutter while walking | Work on the main thread, objects created in one frame |

## Tools

```bash
python scripts/worldgen_config_check.py tools/example-worldgen-config.json
python scripts/noise_probe.py chunks
python scripts/wfc_solver.py check tools/example-wfc-dungeon-ruleset.json --seeds 200
```

They test the configuration and prototypes. They cannot see bugs in the engine code, so port the promises above into the project's own test suite.
