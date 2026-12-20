# Implementation references

Working projects to read or use. They are linked, not copied. Links point to the revision that was reviewed; check the current version and licence before using code.

## Godot demos by GDQuest

[godot-4-procedural-generation](https://github.com/gdquest-demos/godot-4-procedural-generation/tree/19c98cee16ed18e642b3ce178f4c649d56b334b2), code under MIT, art under CC BY 4.0.

| Folder or file | Shows |
|---|---|
| `basic_dungeon` | Rectangular rooms, organic rooms, corridors |
| `random_walker` | A sure path with hand-made rooms |
| `mst_dungeon` | Physics separation and a spanning tree |
| `cellular_automata` | Plants, caverns, dungeon variant |
| `infinite_space` | White noise, even spacing, layers, saved changes |
| `world_map` | Biome shader, rivers, edge filter |
| `modular_weapons` | Weapons built from parts |

## Dungeon Forge for Three.js

[threejs-procedural-dungeon](https://github.com/majidmanzarpour/threejs-procedural-dungeon/tree/0a2aa0980028cbbc77af6642b4232b45713dc5de), MIT. A full browser pipeline: scatter, separate, triangulate, spanning tree with loops, room roles, carving, distance field, decoration. Useful to see each stage and how one seed controls all of them.

## TileMapDual

[TileMapDual](https://github.com/pablogila/TileMapDual/tree/b4dc7750035432fc7ec76076589bed34721cb147), MIT. Godot addon for dual-grid tiles on square, isometric and hexagonal maps.

## OpenPixel RPG

[OpenPixel-RPG](https://github.com/tensor2023/OpenPixel-RPG/tree/12e6feddcea5b4b2283826ec135ec07e6ee7ea50). Generates playable RPG maps with AI models and needs provider keys. The repository as a whole had no licence when reviewed, only one subfolder did, so treat it as something to study.

## Noise libraries

- [FastNoise Lite](https://github.com/Auburn/FastNoiseLite), MIT, covered in [fastnoise-lite.md](fastnoise-lite.md).
- [FastNoise2](https://github.com/Auburn/FastNoise2), MIT, covered in [fastnoise2.md](fastnoise2.md).

## Before using a project

1. Read its licence for code and for art separately.
2. Pin a revision and note it.
3. Run it in its own folder, outside the game project.
4. Move ideas over in small steps, with your own seeds, tests and data format.
