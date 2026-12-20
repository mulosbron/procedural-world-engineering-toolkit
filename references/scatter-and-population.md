# Scatter and population

Decorate a finished world. Every roll uses a seed from world position and a system name, never a shared random generator, so a bush is still there on the next visit.

## Ground variation

Give each biome a set of tiles with weights that add up to 1. Draw once per cell. Make the last entry the fallback so that rounding cannot leave a hole.

```gdscript
func pick_weighted(options: Dictionary, roll: float) -> String:
    var total := 0.0
    var last := ""
    for key in options:
        last = key
        total += options[key]
        if roll < total:
            return key
    return last
```

## Objects

Objects are sparse, so their chances do not add up to 1. One to three percent of cells already reads as dense for large props. Independent chance per cell lets two trees touch. For even spacing use one jittered point per small sector, or Poisson disk sampling.

Modulate chance with a vegetation noise to get groves and clearings instead of an even carpet.

In Godot 4, `TileMapLayer.map_to_local(cell)` already returns the centre of the cell, so adding half a tile shifts the object. Turn on `y_sort_enabled` on the parent and place each sprite's origin at its feet.

## Placement rules

Describe surroundings as data rather than code:

```json
{"object": "pine", "biomes": ["taiga"], "ground": ["grass"], "max_slope": 25, "clear_radius": 2, "chance": 0.015}
```

Typical tests are ground type, slope, height, distance to water, depth and free space. Start with one or two per object and add more where the world looks wrong.

## Order

Structures first, decorations second, resources last. Mark occupied cells so that later steps skip them. An object wider than one cell needs its whole footprint free, including cells in the next chunk. Decide ownership by the chunk that holds its origin.

## Creatures

The generator decides where creatures can appear: zone (deep water, open sand, dark cave), density and minimum distance from the start or a settlement. Their behaviour and current population belong to the game.

## Performance

- Create objects with the chunk and release them with it. Reuse them through a pool.
- Draw grass and small plants as instances, not as separate nodes.
- Create collision only near the player.

## Checks

- Weights add up to 1 and chances stay within range. `scripts/worldgen_config_check.py` tests both.
- Count objects per 100 x 100 cells in each biome.
- Generate the same area twice in different order and compare.
- Look for objects floating over caves, standing in water or overlapping.
