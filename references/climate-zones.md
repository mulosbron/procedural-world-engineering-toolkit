# Climate zones

Combine latitude, winds, currents, height and distance from the sea. Place lowland climates first and add mountains afterwards.

## What makes a place wet or dry

| Wet | Dry |
|---|---|
| Rain belt, polar front | Subtropical and polar highs |
| Wind from warm sea | Wind from land or along the coast |
| Warm current offshore | Cold current offshore |
| Windward slope | Lee of a range, deep interior |

Interiors have hot summers and cold winters. Coasts stay even.

## Koppen zones on an Earth-like planet

| Code | Climate | Usual latitude | Notes |
|---|---|---|---|
| Af | Tropical rainforest | 0 to 10 | Farther out on warm, windward coasts |
| Am | Monsoon | 5 to 20 | Where seasonal winds reverse |
| Aw | Savanna | 5 to 20 | Up to 25 or 30 on warm coasts |
| BWh | Hot desert | 15 to 30 | West coasts with cold currents, interiors, rain shadows |
| BSh | Hot steppe | 10 to 35 | Belt around deserts |
| Csa, Csb | Mediterranean | 30 to 45 | West coasts: dry summer, wet winter |
| Cfa, Cfb | Mild and wet | 25 to 60 | East coasts with hot summers, west coasts with mild ones |
| BSk, BWk | Cold steppe and desert | 35 to 55 | Interiors and basins behind mountains |
| Dfa, Dfb | Warm-summer continental | 40 to 55 | Interiors with real winters |
| Dfc | Boreal forest | 50 to 70 | Needs large land masses |
| ET | Tundra | 60 to 75, high mountains | Warmest month below 10 degrees |
| EF | Ice cap | 75 to 90 | All months below freezing |

The southern hemisphere of Earth has almost no Dfc because it has little land at that latitude. Zones follow land and sea, not lines on the map.

```bash
python scripts/world_climate.py koppen --lat 22 --elevation 150 --current cold --wind offshore --rain-shadow
python scripts/biome_predictor.py --latitude 38 --elevation 400
python scripts/world_climate.py validate-map --input tools/example-planet.json
```

The scripts use simple rules of thumb. They catch contradictions and give a starting point, not a forecast. `tools/biome-catalog.json` lists 16 biomes with their ranges.

## Rain shadow

Air rises on the windward side, cools and drops its rain. It sinks warm and dry on the other side. Which side is dry depends on wind direction, not on the sea being near: the Andes are wet on the Amazon side in the tropics and on the Pacific side in southern Chile.

## Height

Temperature falls by about 6.5 degrees per 1,000 metres. On a tropical mountain this stacks forest, cloud forest, grassland, bare rock and ice. The treeline lies near 4,000 metres in the tropics and drops to sea level around 70 degrees.

## Transitions

Change through neighbours: rainforest, dry forest, savanna, scrub, desert. A sharp edge needs a mountain range, a coast or an invented cause.

## Order of work

1. Planet: spin, tilt, number of cells, special cases.
2. Land, mountains and rivers.
3. Currents and ice for both seasons.
4. Winds and fronts for both seasons.
5. Climate zones, then height zones.
6. Biomes, resources and people.
7. Check the map with the scripts.

## Breaking the rules

A frozen equator or a river that runs uphill is fine if it is intended. Mark it with `magical_override: true`, name the cause and follow the consequences: trade that moves, crops that fail, cults that form.
