# Island World Map from Two Noise Maps

A small pixel art world map with coast, desert, forest and snow on every seed, from one height map and one rain map. Good for overworlds and quick prototypes.

> Credit: method, settings and test results from SpriteCook's guide [Procedural island world map](https://www.spritecook.ai/blog/procedural-island-world-map-noise-biomes), which has tested Godot code. That guide names Red Blob Games as the origin of the height and moisture idea.

For climates that follow wind and mountains use [climate-zones](climate-zones.md) and [winds-and-pressure](winds-and-pressure.md). General biome tables are in [biome-systems](biome-systems.md).

## Steps

1. **Height:** smooth simplex, fractal, 5 octaves, frequency `2.6 / min(width, height)`, mapped to 0..1.
2. **Keep land off the border:** with `nx, ny` from -1 to 1, blend height toward `(1 - nx^2) * (1 - ny^2)` by 0.45.
3. **Rain:** the same noise type with another seed, 0.7 times the frequency, 3 octaves.
4. **Cut by share, not by fixed value.** Sort the values and take the cut at the wanted share.
5. **Classify** in this order, first match wins: sea, snow, mountain, beach, desert, forest, grass.
6. **Clean up:** turn land pieces under 12 cells into sea.
7. **Place** up to 4 towns first, far apart, then trees and peaks. Sort sprites by their feet.

| Share | Value |
|---|---|
| Land of all cells | 42% |
| Beach, lowest land | 7% |
| Mountain, highest land | 16%, of which snow is the top 5% of land |
| Desert, driest land | 28% |
| Forest, wettest land | 38% |

Desert and forest end up smaller than their share, because beach and mountain are taken first.

The tested map is 270 x 336 cells with one pixel per cell and takes about 0.1 s in GDScript.

## Why shares

A fixed desert value gave 9.5% desert on a wet seed and 43.9% on a dry one in the guide's test. Shares keep every seed playable.

## Traps

- One noise map for both height and rain ties deserts to low land.
- A fixed frequency fits only one map size.
- An edge blend near 1 gives the same round island every time.
- Small maps often have no room for a town. At 128 x 128, 176 of 200 worlds had none. Decide what happens then.
- Any changed setting changes every saved seed. Store a version number next to the seed.
- Hard steps between biomes need edge tiles. See [autotiling](autotiling.md).

## Check

- The same seed gives the same map.
- Over at least 200 seeds: no land on the border, land close to 42%, all seven biomes present, largest island at least 85% of the land.
- No sprite stands in the sea or on the wrong biome.
- Look at 12 seeds side by side, plus height and rain as debug views.
