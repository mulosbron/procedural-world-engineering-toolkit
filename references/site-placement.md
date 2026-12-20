# Site placement

Plants can be random. Towns, ruins and quest locations need guarantees: a minimum distance, valid ground and a fixed number where the story depends on them.

## One site per sector

1. Split the world into sectors larger than the spacing you want.
2. Seed a generator from the world seed, the site type and the sector coordinates.
3. Draw one position inside the sector but outside a border margin.
4. Check the ground there: slope, water, biome, free footprint.
5. If it fails, try a fixed number of further positions from the same generator, then give up.

Two sites in neighbouring sectors are at least twice the margin apart, with no communication between sectors. The promise holds per site type. Towns and ruins use separate grids, so check them against each other where that matters, with a fixed priority.

```bash
python scripts/site_sampler.py grid --sector-size 512 --margin 96 --salt town
```

A large margin makes the grid visible. Offset alternate rows, leave some sectors empty with `--chance`, or lower the margin.

## Required structures

Do not leave the final dungeon to chance. Place a fixed number on rings around the start at roughly equal angles, with a minimum and maximum distance per ring:

```bash
python scripts/site_sampler.py rings --ring 3:1200:2600 --ring 6:4000:5600 --salt stronghold
```

Decide these positions before terrain so the ground can be shaped for them. Then prove on many seeds that each one can be reached.

## What stands on the site

| Wanted result | Method |
|---|---|
| Streets and buildings that follow adjacency rules | [wave-function-collapse.md](wave-function-collapse.md) |
| Rooms and corridors | [layout-algorithms.md](layout-algorithms.md) |
| Hand-made rooms in new combinations | Room stitching, below |
| A town that fits real geography | [settlements-and-ports.md](settlements-and-ports.md) |

## Room stitching

Start with one room. Pick a free door, pick a hand-made room with a matching door, place it if its footprint is free, and repeat up to the target count. Put the boss room at the end farthest from the start by walking distance and treasure in dead ends. The layout is new each time while every room keeps its designed quality.

Validate the room library: every door type has at least one partner, and small rooms exist to close the last gaps.

## Interiors

Load houses, shops and ruins as their own scenes under a site ID. Their layout comes from the same seed, and only player changes are stored under the site ID and cell.

## Checks

- Smallest distance between two sites over many sectors and seeds.
- Share of sectors that found no valid position.
- Sites in water, on cliffs or cut off from the road network.
- The same site when entered from any direction.
