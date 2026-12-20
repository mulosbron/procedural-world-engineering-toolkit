# Biome systems

Choosing a biome is a lookup. Pick the smallest system that gives the wanted result.

| Situation | System |
|---|---|
| Few biomes, fixed map | Ordered thresholds or a temperature and moisture table |
| Tile atlas arranged by climate | The atlas as the table |
| Endless world with patch-shaped regions | Jittered Voronoi cells |
| Many biomes tied to terrain | Climate space with nearest match |
| Retro region shapes | Layered cellular automata |

## Table

Draw temperature against moisture and fill every cell. No combination is left without a biome, and neighbours in the table are neighbours on the map.

```text
           dry       medium     wet
cold       tundra    taiga      taiga
mild       steppe    plains     forest
hot        desert    savanna    rainforest
```

Test water and beaches before the table. Because noise gathers around its middle, equal steps give unequal areas: place the steps at percentiles if every biome should get a fair share.

If the tile atlas is laid out the same way, the table index is the atlas coordinate. Keep a data table anyway once biomes carry more than one tile.

## Jittered Voronoi

1. Split the world into cells and give each one a point from its own seed.
2. For a position, check the points of the 3 x 3 neighbouring cells. Use 5 x 5 if jitter covers the whole cell and exact borders matter.
3. The nearest point decides the biome.
4. Warp the position first to bend the borders.
5. Blend where the distances to the nearest and second nearest point are close.
6. Choose each cell's biome from slow temperature and moisture channels read at the cell point, so a desert does not touch tundra.

## Climate space

Sample several slow channels, such as temperature, humidity, distance from the coast, flatness and a variation channel. Give each biome an ideal point and choose the nearest. Build terrain height from the same channels, so a mountain biome always lies on mountains. Sampling in 3D allows cave biomes.

Scale the channels before measuring distance. Otherwise the one with the widest range decides everything.

## Automata layers

Start with a small map of random land and sea, then repeat: double the size with slight random copying, grow or erode coasts, assign climate, smooth it, choose biomes, add rare variants and shores. Each layer needs a seed from its position and layer name. The result has an authored look but is harder to query at a single point.

## Rules for every system

- Place rare variants inside a parent biome, not as separate regions.
- Let biomes change height and roughness through blended parameters. Switching at a border creates cliffs.
- Keep ocean temperature and depth in their own channels.
- Measure the share of each biome over a large sample. Question anything under 1 percent or over 60 percent.
- Keep gameplay rules in biome data, not in branches scattered through the code.

For climates that follow from winds, currents and mountains, continue with [climate-zones.md](climate-zones.md).
