# Autotiling

The generator decides which cells are land. Autotiling chooses the matching edge and corner pieces.

## Methods

| Method | Tiles per terrain | Fits |
|---|---|---|
| Side matching | 16 | Paths, fences, pipes |
| Corner matching | 16 (15 without the empty one) | Top-down ground and coasts |
| Sides and corners ("blob") | 47 | Walls and platforms where inner corners matter |
| Dual grid | 15, fewer with rotation | Top-down ground with a small tileset |

A dual grid draws tiles shifted by half a cell, so each drawn tile covers the corner where four data cells meet and only their four values matter. [TileMapDual](https://github.com/pablogila/TileMapDual) offers it as a Godot addon for square, isometric and hexagonal grids.

Choose the method before drawing art. A tileset made for one does not fit another.

## Godot 4

- A terrain set lives in the `TileSet` and has a mode: match corners and sides, match corners, or match sides.
- Terrains inside a set are the materials. Paint the peering bits of every tile. One wrong bit shows as one tile that is always wrong.
- Use one `TileMapLayer` per layer that must not affect another, all with the same `TileSet`, which can hold several atlas sources.
- For pixel art set the texture filter to nearest.

```gdscript
# Terrain that needs edges: collect every cell, then connect once.
ground.set_cells_terrain_connect(land_cells, terrain_set, terrain)

# Plain tiles: set directly.
water.set_cell(cell, source_id, atlas_coords)
```

Calling the connect function once per cell is slow and can give a different result from one batch. For large maps compute the bitmask yourself, look the tile up in a table and use `set_cell`. That also runs on a worker thread up to the final write.

## Chunks

A border tile depends on cells in the next chunk. Ask the generator for a ring of one extra cell around the chunk and compute the mask from data, not from tiles already placed.

## Gaps at coasts

Transparent corners show the background. Draw water under the coast on a lower layer and place edged land above it.

## Other engines

Unity uses rule tiles, Tiled uses terrain sets, and any engine can use a bitmask table. The masks stay the same, but the bit order differs, so write yours down next to the table.

To generate a 47-tile set for Tiled or Godot instead of drawing one, see [opengamekit](https://github.com/mulosbron/game-asset-engineering-toolkit/blob/main/references/opengamekit.md) in game-asset-engineering-toolkit.

## Checks

- Draw a test map with every case: single cell, one-cell bridge, diagonal contact, inner corner, map edge.
- Compare tiles along a chunk border built from both sides.
- Remove diagonal single-cell contacts in the generator if the art cannot show them.
