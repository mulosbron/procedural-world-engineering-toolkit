# Procedural World Engineering Toolkit

A skill for AI coding agents that helps to create worlds: generators for games, and the geography and maps behind a game, campaign or story. It covers noise, terrain, biomes, caves, dungeons and towns as well as plates, rivers, climate and cartography.

## Two modes

- **Mode A, design and build:** one lead agent plans, writes or fixes a generator, planet or map with you.
- **Mode B, audit:** scripts collect facts, specialists review generator or map in parallel, and one agent writes a single report.

## Repository structure

```text
procedural-world-engineering-toolkit/
├── README.md
├── SKILL.md
├── agents/
│   ├── biome-and-population-engineer.md
│   ├── cartographer.md
│   ├── climate-specialist.md
│   ├── generation-test-engineer.md
│   ├── layout-and-structure-engineer.md
│   ├── planetary-geologist.md
│   ├── settlement-and-culture-designer.md
│   ├── terrain-engineer.md
│   ├── tile-and-map-presenter.md
│   ├── world-report-synthesizer.md
│   └── world-systems-architect.md
├── references/
│   ├── autotiling.md
│   ├── biome-ecology.md
│   ├── biome-systems.md
│   ├── caves-and-carving.md
│   ├── climate-zones.md
│   ├── coastlines-and-relief.md
│   ├── fastnoise-lite.md
│   ├── fastnoise2.md
│   ├── godot-voxel.md
│   ├── implementation-references.md
│   ├── infinite-worlds.md
│   ├── layout-algorithms.md
│   ├── ldtk.md
│   ├── level-pipeline.md
│   ├── map-planning.md
│   ├── map-styles.md
│   ├── markovjunior.md
│   ├── mountain-cultures.md
│   ├── noise-foundations.md
│   ├── ocean-currents.md
│   ├── plate-tectonics.md
│   ├── procedural-planets.md
│   ├── relief-painting.md
│   ├── rivers-and-lakes.md
│   ├── scatter-and-population.md
│   ├── settlements-and-ports.md
│   ├── shader-world-map.md
│   ├── shadowcasting-custom-engine.md
│   ├── shadowcasting-godot4.md
│   ├── shadowcasting-unity.md
│   ├── shadowcasting.md
│   ├── site-placement.md
│   ├── terrain-generation.md
│   ├── terrain3d.md
│   ├── tuning-and-verification.md
│   ├── wang-tiles-art.md
│   ├── wang-tiles-engines.md
│   ├── wang-tiles.md
│   ├── water-shorelines-custom-engine.md
│   ├── water-shorelines-godot4.md
│   ├── water-shorelines-unity.md
│   ├── water-shorelines.md
│   ├── wave-function-collapse.md
│   ├── wfc-rulesets.md
│   ├── winds-and-pressure.md
│   ├── world-architecture.md
│   └── world-map-and-reveal.md
├── scripts/
│   ├── atlas_palette.py
│   ├── biome_predictor.py
│   ├── circulation_diagram.py
│   ├── dungeon_layout.py
│   ├── level_pipeline.py
│   ├── map_grid.py
│   ├── map_realism_audit.py
│   ├── map_scale.py
│   ├── micro_engine.py
│   ├── mountain_settlement.py
│   ├── noise_probe.py
│   ├── planet_generator.py
│   ├── plate_boundary.py
│   ├── plate_graph_check.py
│   ├── relief_prototype.py
│   ├── settlement_scorer.py
│   ├── shadowcasting.py
│   ├── site_sampler.py
│   ├── tectonic_roller.py
│   ├── test_toolkit.py
│   ├── validate_toolkit.py
│   ├── wang_tiles.py
│   ├── water_shorelines.py
│   ├── wfc_solver.py
│   ├── world_climate.py
│   └── worldgen_config_check.py
└── tools/
    ├── biome-catalog.json
    ├── example-map-spec.json
    ├── example-planet.json
    ├── example-plate-graph.json
    ├── example-river-network.json
    ├── example-wfc-dungeon-ruleset.json
    ├── example-wfc-island-ruleset.json
    ├── example-worldgen-config.json
    ├── generation-plan-template.md
    ├── geology-brief-template.md
    ├── hypsometric-palette.json
    ├── map-brief-template.md
    ├── mountain-settlement-template.md
    ├── relief-layer-checklist.md
    ├── shadowcasting-shadowcast.gd
    ├── third-party-notices.md
    ├── water-shorelines-shore_distance.gd
    ├── water-shorelines-water_shoreline.gdshader
    ├── world-architecture-template.md
    ├── world-finding.schema.json
    └── world-report-template.md
```

There are no nested subdirectories inside `agents/`, `references/`, `scripts/` or `tools/`.

## Agent map

| Agent | Area |
|---|---|
| [world-systems-architect](agents/world-systems-architect.md) | Plan a world generator: view, world model, seeds, saves, order, phases |
| [terrain-engineer](agents/terrain-engineer.md) | Noise setup, height maps, voxels, heightfields, caves, noise libraries |
| [biome-and-population-engineer](agents/biome-and-population-engineer.md) | Biome lookup, blending, vegetation, objects, resources, spawn zones |
| [layout-and-structure-engineer](agents/layout-and-structure-engineer.md) | Dungeons, room graphs, town and ruin placement, wave function collapse |
| [tile-and-map-presenter](agents/tile-and-map-presenter.md) | Autotiles, dual grid, in-game map, fog of war, map shaders |
| [planetary-geologist](agents/planetary-geologist.md) | Plates, generated planets, mountains, coasts, islands, rivers |
| [climate-specialist](agents/climate-specialist.md) | Winds, currents, sea ice, climate zones, rain shadow, unusual planets |
| [cartographer](agents/cartographer.md) | Map planning, scale, travel time, in-world map styles, relief painting |
| [settlement-and-culture-designer](agents/settlement-and-culture-designer.md) | City and port sites, roads, mountain cultures, life in a biome |
| [generation-test-engineer](agents/generation-test-engineer.md) | Tests across many seeds, distributions, determinism, speed |
| [world-report-synthesizer](agents/world-report-synthesizer.md) | Checks findings and writes the final report |

## Example prompts

- "Plan an endless top-down world for my Godot game. Players should find a town every few minutes."
- "My chunks have visible seams. Find out why and fix it."
- "Write a dungeon generator where every room can be reached and the boss is far from the entrance."
- "Design a wave function collapse ruleset for a space station and test it on 200 seeds."
- "Create a planet with a breaking supercontinent and explain its mountains."
- "Where are the deserts on this map if the planet spins the other way?"
- "Check this fantasy map for rivers, climates and cities that make no sense."
- "Audit our world generator before release and tell me what to fix first."

## References

### Generators

- [world-architecture](references/world-architecture.md): View, world model, seeds, persistence, generation order
- [infinite-worlds](references/infinite-worlds.md): Chunks, layers, neighbours, player changes, precision
- [noise-foundations](references/noise-foundations.md): Ranges, remapping, octaves, warping, seeds
- [fastnoise-lite](references/fastnoise-lite.md): Settings and use of FastNoise Lite
- [fastnoise2](references/fastnoise2.md): Settings and use of FastNoise2
- [terrain-generation](references/terrain-generation.md): 2D, voxel and mesh terrain
- [godot-voxel](references/godot-voxel.md): Voxel terrain, meshers, generator graphs and streams in Godot 4
- [terrain3d](references/terrain3d.md): Clipmap heightmap terrain, texturing and instancing in Godot 4
- [biome-systems](references/biome-systems.md): Tables, Voronoi cells, climate space, automata
- [caves-and-carving](references/caves-and-carving.md): Bands, voxel caves, separate spaces, resources
- [scatter-and-population](references/scatter-and-population.md): Tiles, objects, rules, creature zones
- [site-placement](references/site-placement.md): Spacing, required structures, room stitching
- [layout-algorithms](references/layout-algorithms.md): Walks, separated rooms, automata
- [markovjunior](references/markovjunior.md): Rewrite-rule programs for dungeons, mazes and voxel buildings
- [level-pipeline](references/level-pipeline.md): Hand-made room pieces, reachability checks and playtest heatmaps
- [wave-function-collapse](references/wave-function-collapse.md): Solver, determinism, limits, two passes
- [wfc-rulesets](references/wfc-rulesets.md): File format, patterns, weights, tests
- [tuning-and-verification](references/tuning-and-verification.md): Promises, distributions, symptoms
- [implementation-references](references/implementation-references.md): Open projects to read or use

### Presentation

- [autotiling](references/autotiling.md): Tile methods, dual grid, Godot terrain sets
- [wang-tiles](references/wang-tiles.md): Edge-matched 16-tile sets against repetition inside one terrain ([art](references/wang-tiles-art.md), [engines](references/wang-tiles-engines.md))
- [ldtk](references/ldtk.md): LDtk levels, auto-layer rules, entities and JSON export
- [water-shorelines](references/water-shorelines.md): Distance-field coasts with depth bands and foam ([Godot 4](references/water-shorelines-godot4.md), [Unity](references/water-shorelines-unity.md), [custom engines](references/water-shorelines-custom-engine.md))
- [shadowcasting](references/shadowcasting.md): Torchlight, fog of war and line of sight on grids ([Godot 4](references/shadowcasting-godot4.md), [Unity](references/shadowcasting-unity.md), [custom engines](references/shadowcasting-custom-engine.md))
- [world-map-and-reveal](references/world-map-and-reveal.md): In-game map, reveal, depth, water
- [shader-world-map](references/shader-world-map.md): World map on the GPU

### World science

- [plate-tectonics](references/plate-tectonics.md): Plates, boundaries, hotspots, existing maps
- [procedural-planets](references/procedural-planets.md): Planet pipeline on the sphere
- [coastlines-and-relief](references/coastlines-and-relief.md): Coasts, mountains, islands, glaciers
- [rivers-and-lakes](references/rivers-and-lakes.md): Rules, tracing, people and rivers
- [winds-and-pressure](references/winds-and-pressure.md): Belts, seasons, other planets
- [ocean-currents](references/ocean-currents.md): Loops, ice, swings between years
- [climate-zones](references/climate-zones.md): Zones, rain shadow, height, exceptions
- [biome-ecology](references/biome-ecology.md): Seasons, food webs, daily life

### Maps and people

- [map-planning](references/map-planning.md): Order of work, scale, audit
- [map-styles](references/map-styles.md): Maps as objects of their world
- [relief-painting](references/relief-painting.md): Layers, brushes, inking, globe layers
- [settlements-and-ports](references/settlements-and-ports.md): Reasons, harbours, roads, names
- [mountain-cultures](references/mountain-cultures.md): Passes, towns, culture beyond landscape

## Scripts

```powershell
python scripts/noise_probe.py sample --octaves 5 --thresholds=-0.05,0.02
python scripts/dungeon_layout.py rooms --seed 4
python scripts/wfc_solver.py solve tools/example-wfc-island-ruleset.json --width 34 --height 14 --seed 3
python scripts/site_sampler.py grid --sector-size 512 --margin 96
python scripts/planet_generator.py --seed 42 --output planet.png
python scripts/plate_graph_check.py --input tools/example-plate-graph.json
python scripts/world_climate.py koppen --lat 22 --current cold --wind offshore
python scripts/map_scale.py --width 40 --height 30 --miles-per-unit 10
python scripts/map_realism_audit.py tools/example-map-spec.json
python scripts/wang_tiles.py verify --selftest --json
python scripts/shadowcasting.py verify --json
python scripts/water_shorelines.py verify --json
python scripts/test_toolkit.py
```

| Script | Purpose | Extra needs |
|---|---|---|
| `worldgen_config_check.py` | Checks generator parameters: salts, thresholds, weights, spacing, order | None |
| `noise_probe.py` | Noise range, percentiles, threshold shares, chunk order | None |
| `dungeon_layout.py` | Prototypes of rooms with a spanning tree, caves and random walks | None |
| `wfc_solver.py` | Solves and tests wave function collapse rulesets | None |
| `site_sampler.py` | Spaced sites on a sector grid or on rings | None |
| `planet_generator.py` | Planet draft with plates, relief, climate and biomes | `numpy`, `matplotlib` |
| `plate_boundary.py` | Landforms for two crust types and a motion | None |
| `plate_graph_check.py` | Finds four-way junctions, open borders and edges that do not match | None |
| `tectonic_roller.py` | Random plates, motions and hotspots | None |
| `world_climate.py` | Currents, winds, climate zones, river and planet checks, biome dossier | None |
| `biome_predictor.py` | Biome estimate from latitude, height, wind side and distance to the sea | None |
| `circulation_diagram.py` | Diagram of wind belts, loops of currents and climate bands | `matplotlib` |
| `map_scale.py` | Map area, real regions of similar size, travel time | None |
| `map_realism_audit.py` | Checks a map described as JSON | None |
| `map_grid.py` | World map grid of 30 degree squares | `matplotlib` |
| `relief_prototype.py` | Continent draft with relief, shelf and rivers | `numpy`, `matplotlib` |
| `atlas_palette.py` | Krita and GIMP palette with reference card | `matplotlib` |
| `settlement_scorer.py` | Compares city and port sites | None |
| `mountain_settlement.py` | Draft of a mountain settlement | None |
| `wang_tiles.py` | Cuts, places and verifies 16-tile edge Wang sets, prints engine code | `numpy`, `Pillow` |
| `water_shorelines.py` | Bakes and renders shoreline distance fields, verifies them, exports engine code | `numpy`, `Pillow`, optional `scipy` |
| `shadowcasting.py` | Eight-octant field of view for torchlight, fog of war and enemy sight | `numpy`, `Pillow`, `scipy` |
| `level_pipeline.py` | Room pieces: scaffold, validate reachability and softlocks, assemble by rules, playtest heatmaps | `Pillow` |
| `micro_engine.py` | Builds a one-file HTML level studio and engine for 2D levels | None |
| `validate_toolkit.py` | Checks the layout, links and headings of this toolkit | None |
| `test_toolkit.py` | Offline tests of the toolkit | Image tests need the packages above |

## Tools

| File | Purpose |
|---|---|
| [world-architecture-template.md](tools/world-architecture-template.md) | Decisions and parameters of a generator |
| [generation-plan-template.md](tools/generation-plan-template.md) | Pipeline, phases and tests |
| [map-brief-template.md](tools/map-brief-template.md) | Plan for a map |
| [geology-brief-template.md](tools/geology-brief-template.md) | Plan for a planet or continent |
| [mountain-settlement-template.md](tools/mountain-settlement-template.md) | Profile of a mountain settlement |
| [relief-layer-checklist.md](tools/relief-layer-checklist.md) | Layers for relief painting |
| [world-report-template.md](tools/world-report-template.md) | Form of the audit report |
| [world-finding.schema.json](tools/world-finding.schema.json) | JSON form of specialist findings |
| [example-worldgen-config.json](tools/example-worldgen-config.json) | Generator parameters for the config check |
| [example-wfc-dungeon-ruleset.json](tools/example-wfc-dungeon-ruleset.json) | Halls and rooms with doors |
| [example-wfc-island-ruleset.json](tools/example-wfc-island-ruleset.json) | Island built from height steps |
| [example-plate-graph.json](tools/example-plate-graph.json) | Plate borders as a graph |
| [example-planet.json](tools/example-planet.json) | Planet for the climate checks |
| [example-river-network.json](tools/example-river-network.json) | Rivers with one magical exception |
| [example-map-spec.json](tools/example-map-spec.json) | Map with deliberate mistakes for the audit |
| [biome-catalog.json](tools/biome-catalog.json) | Ranges for 16 biomes |
| [hypsometric-palette.json](tools/hypsometric-palette.json) | Colours for height and depth |
| [water-shorelines-shore_distance.gd](tools/water-shorelines-shore_distance.gd) | Godot 4 shoreline distance baker |
| [water-shorelines-water_shoreline.gdshader](tools/water-shorelines-water_shoreline.gdshader) | Godot 4 shoreline water shader |
| [shadowcasting-shadowcast.gd](tools/shadowcasting-shadowcast.gd) | Godot 4 shadowcasting script |
| [third-party-notices.md](tools/third-party-notices.md) | Sources, licences and credits |

## Requirements

- Python 3.10 or newer. Most scripts need nothing else.
- Image scripts need `pip install numpy matplotlib`.
- Tile, shoreline, shadowcasting and level scripts need `pip install numpy pillow scipy`.
- A game engine only if you build a generator for one. Examples use Godot 4, and the methods apply to any engine.

## Limitations

- GDScript, C#, C++, Rust and shader samples in the references show the method. They are not tested here against a particular engine version.
- The layout scripts are prototypes. Port the idea and its tests, not the file, into a game.
- Geography scripts use rules of thumb for Earth-like planets. They find contradictions and do not predict real climate.
- The planet generator uses a simplified model of plate motion and forms no ocean trenches.
- The realism score compares versions of one map. It says nothing about beauty or fun.

## Credits and sources

Generator methods draw on open projects by GDQuest, Majid Manzarpour, Pablo Gila-Herranz and Auburn. They are linked in [implementation-references.md](references/implementation-references.md), and no code is copied. The geography references were shaped by worldbuilding videos, among them the series by Artifexian. All sources and licences are listed in [third-party-notices.md](tools/third-party-notices.md).
