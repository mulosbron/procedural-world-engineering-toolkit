# Wave function collapse

Each cell starts with every module possible. Fix one cell, remove what no longer fits around it, and repeat until every cell holds one module. The method suits maps where neighbours must match: roads, pipes, walls, rooms.

## Data

- A **module** is a tile, or a larger piece, with a socket label on each side and a weight.
- A **socket pair** says which labels may touch. Pairs work in both directions.
- From both, build one table ahead of time: for each side and module, the set of modules allowed next to it. With sets stored as bitmasks, propagation is a few bit operations. One 64-bit integer holds up to 64 modules; signed integers are easier to handle up to 62.

## Solving

1. Apply fixed cells and edge rules, then propagate.
2. Choose the open cell with the lowest entropy.
3. Draw one of its modules by weight.
4. Propagate: a neighbour keeps only modules that some remaining option of this cell supports. Continue from every cell that changed.
5. If a cell has no option left, the attempt failed. Start again with the next attempt seed.

Entropy for the weights `w` of the remaining modules, with total `W`:

```text
H = ln(W) - sum(w * ln(w)) / W
```

Add a tiny random amount to break ties. A larger amount gives a less regular growth order but more failures. Choosing only among cells next to solved ones grows one connected region, which looks more coherent.

Restarting is simple and works for small maps. For large ones use backtracking, or solve in overlapping blocks. Replace the search for the lowest entropy with a heap once a scan over all cells becomes slow.

## Determinism

Route every draw through one seeded generator and derive the attempt seed from map seed and attempt number. If two languages must produce the same map, implement the same small generator in both and compare the output. Built-in random functions differ between engines and versions.

## What local rules cannot do

The solver sees only neighbours. It cannot promise that all roads connect, that there is exactly one castle, or that a key lies before its door. Handle these outside:

- Fix important cells before solving and check that the module is still allowed there.
- Count and flood-fill afterwards, and reject maps that fail.
- Plan the path first with a [layout algorithm](layout-algorithms.md) and let the solver fill the rest.

## Two passes

Solve a coarse layout first (roads, houses, trees), then a finer grid for details, with options and weights that depend on the coarse result: flowers near houses, pebbles on paths, nothing under an overhanging roof. Each pass stays small and easy to test.

SpriteCook explains a village built this way, with code, in [Wave Function Collapse explained](https://www.spritecook.ai/blog/wave-function-collapse-explained). No licence for that code was found, so ask before copying it.

## Run the solver

```bash
python scripts/wfc_solver.py solve tools/example-wfc-dungeon-ruleset.json --seed 3 --min-connected 0.6
python scripts/wfc_solver.py check tools/example-wfc-dungeon-ruleset.json --width 12 --height 8 --seeds 200
```

Rules and tests are covered in [wfc-rulesets.md](wfc-rulesets.md).
