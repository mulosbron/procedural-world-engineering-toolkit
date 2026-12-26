# World architecture

Decide these points before writing generator code. A wrong answer here, such as a fixed map where the game needs an endless one, invalidates every system built on top.

Read the project first (engine, scenes, tilesets, save system) and ask the user only what the project cannot answer, in one batch.

## View and simulation

| Profile | Rendering | Simulation | Usual generator |
|---|---|---|---|
| 2D top-down | Tile map | 2D grid (x, y) | Height noise plus biomes |
| 2D side view | Tile map with gravity | Columns (x, depth) | Horizon line plus offset passes |
| 2.5D isometric | Projected sprites | Often a 3D grid inside | 3D data drawn in 2D, interiors as separate scenes |
| 3D voxel | Chunk meshes | 3D grid | 3D density |
| 3D mesh | Heightfield or meshes | Continuous (x, z) | Displaced plane, chunked with detail levels |

Decide separately whether going indoors or underground needs its own space. Isometric games almost always want that, because caves carved under visible terrain are hard to read.

## World model

- **Fixed map**: generated once at new game. Simpler, easy to validate, and enough for most games whose map fits in memory.
- **Chunked**: generated around the player. Every chunk must be a pure function of world seed and coordinates, never of the order in which chunks were visited. See [infinite-worlds.md](infinite-worlds.md).

Size the world for the area players really cross. A large world with thin variety feels smaller than a dense one.

## Seeds

- One 64-bit master seed.
- Every system gets its own seed from the master seed and a fixed name: `seed = mix(master, "temperature")`.
- Anything tied to a place also mixes in its integer coordinates: `mix(master, "cave", x, y)`.
- Keep the master seed fixed while tuning, so a bad result can be reproduced. Switch to a random one for release and show it to the player.
- Store a generator version next to the seed. The same seed with different parameters is a different world.

## Persistence

Store only what the player changed: removed blocks, opened chests, felled trees. Generate the base again and reapply the changes by stable key (chunk plus cell, or site ID plus cell). Never store untouched content.

## Features and parameters

Answer yes or no for biomes, oceans, rivers, caves, resources, vegetation, creatures, towns, dungeons, world map. Give every number the user cares about (share of water, distance between towns) a name in one table. Systems read that table and do not invent their own copies.

## Generation order

1. Derive seeds.
2. Sample the noise channels.
3. Build solid terrain.
4. Reserve critical structures that terrain must respect.
5. Fill water to sea level.
6. Assign biomes.
7. Carve rivers and caves.
8. Place structures after checking the finished ground.
9. Place decorations.
10. Place resources.
11. Reapply player changes.
12. Render map data.

Later steps must not overwrite earlier ones. If a biome changes terrain height, compute both from the same channels instead of running the steps twice.

## Build in phases

| Phase | Content | Proof |
|---|---|---|
| Walkable | Seeds, terrain, water | Walk from edge to edge, same seed gives the same map |
| Varied | Biomes, decoration | Biome shares measured, no unassigned cell |
| Worth exploring | Caves, sites, dungeons | Every required place reachable on many seeds |
| Readable | World map, reveal, tuning | Map at two zoom levels, playtest notes |

Write the result down with `tools/world-architecture-template.md`, then plan the work with `tools/generation-plan-template.md`.

## Emergence, simulation abstraction, and spatial storytelling

Three principles from *Rules of Play* (Salen & Zimmerman) keep generated worlds playable rather than merely complex:

- **Emergence from coupled local rules:** Rich worlds arise when simple local systems (elevation, moisture, biome, settlement rules) are coupled and context-dependent. Because local rules do not guarantee global properties, always verify global invariants (reachability, resource balance, landmark spacing) across many seeds.
- **Simulation fidelity vs. abstraction:** A game world is a procedural representation, not a physics textbook. Model physical realism where it creates readable player decisions (rain shadows shaping travel routes, rivers guiding trade), and abstract away details that add generation cost or visual noise without affecting play.
- **Embedded vs. emergent spatial narrative:** Handcrafted landmarks, ruins, road networks, and map labels act as *embedded narrative descriptors*; the paths players discover, survive, and retell across a seed form *emergent narrative*. Reserve space for both.
