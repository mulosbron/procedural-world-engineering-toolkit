# Plate tectonics

Plates explain where mountains, trenches, volcanoes and island chains belong. A rough plan is enough for a believable map.

## Start on the globe

- Use a map twice as wide as high, where each 30 degree square is a guide. `scripts/map_grid.py` draws one.
- The left and right edges are the same line. A plate that leaves on the right returns on the left.
- Shapes near the poles look far larger than they are. Check on a globe, for example in [GPlates](https://www.gplates.org/).
- Pick a starting idea that is not a copy of Earth: a breaking supercontinent, an ocean world, one quarter of a globe for an age of exploration.

## Plates

- Earth has seven or eight major plates and many smaller ones. Plan 15 to 30 for an Earth-like world.
- Normally three plates meet at a point, in a T or Y shape. Junctions of four are unstable and split, so replace every X.
- Each plate carries **oceanic crust** (thin, dense, mostly younger than 200 million years), **continental crust** (thick, light, much older), or both.
- Coastlines are not plate borders. A continent includes its shallow shelf and often sits in the middle of its plate.

```bash
python scripts/plate_graph_check.py --input tools/example-plate-graph.json
```

## Motion

Give each plate a direction and speed. Plates turn on a sphere, so one border can collide at one end and slide at the other. For a quick draft, roll directions:

```bash
python scripts/tectonic_roller.py --plates 14 --water-ratio 0.7 --seed 42
python scripts/plate_boundary.py --crust-a oceanic --crust-b continental --motion convergent
```

## Boundaries

| Motion | Crust | Result | Examples |
|---|---|---|---|
| Converging | Ocean and continent | Trench, coastal range, volcanic arc | Andes, Cascadia, Sumatra and Java |
| Converging | Ocean and ocean | Trench and curved island arc | Mariana Islands, Tonga, Lesser Antilles |
| Converging | Two continents | Highest ranges, wide plateaus, little volcanism | Himalayas and Tibet |
| Diverging | Ocean | Mid-ocean ridge, islands where it surfaces | Mid-Atlantic Ridge, Iceland |
| Diverging | Continent | Rift valley, volcanoes, later a narrow sea | East African Rift, then the Red Sea |
| Sliding | Continent | Long straight faults, shifted rivers | San Andreas |
| Sliding | Ocean | Steps along a mid-ocean ridge | Atlantic fracture zones |

The strongest earthquakes come from converging borders. A range can consist of more than one type along its length.

## Away from boundaries

- **Hotspots** stay roughly in place while the plate moves over them. The result is a chain that ages in the direction of motion (Hawaii), or calderas under a continent (Yellowstone).
- **Old ranges** such as the Appalachians mark collisions long finished. They are lower and rounder. Use them to explain interior mountains that a story needs.
- **Plateaus** rise as a block and are cut by rivers into canyons.

## Fitting an existing map

Draw plate borders through the mountains already there, replace X crossings, add the arcs and trenches that follow, and explain the rest with hotspots or old collisions.

## Common mistakes

- Borders that look like cracked glass with four-way crossings.
- Islands spread like polka dots instead of arcs and chains.
- A single mountain on a plain without a volcanic or invented reason.
- One plate per continent with identical outlines.
