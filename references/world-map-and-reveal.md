# World map and reveal

## Render the map from data

Read height, biome and water from the generator at a coarse step. Screenshots of tiles turn to mush and only cover loaded chunks.

- Colour by biome and shade by slope: compare each height with its neighbour toward the light.
- Add contour steps or darker depth bands where height matters.
- Draw roads, sites and labels on top as separate layers.

The same view is the best tuning tool. Build it early with a key to change the seed and show single channels. A change in sea level is obvious from above and nearly invisible on the ground.

Text maps in `tools/` examples and `scripts/relief_prototype.py` give a quick look before any engine work.

## Reveal

A full map removes discovery and a black one removes orientation. A workable middle:

- always show a small radius around the player,
- show a large radius around landmarks the player activates,
- keep explored terrain visible but mark that its state may be old,
- store discovered places as permanent markers.

Store reveal as a coarse bitmap per chunk, not per tile. Reveal sites by ID so that they survive a change in map resolution.

## Reading height

- In isometric views use edge highlights, contact shadows and consistent light. Darkening lower levels alone looks muddy.
- Put interiors in their own scene instead of drawing them under the ground.
- Do not rely on colour alone. Add patterns, icons or labels for players with colour vision differences.

## Water

Larger oceans come from a lower frequency in the height channel, not from a higher sea level, which drowns coasts and islands. Show depth in two or three steps. Draw rivers wider on the map than they are, or they vanish when zoomed out.

## Checks

- The map matches the ground at ten random points.
- It is readable at two zoom levels and in greyscale.
- Opening it does not stall the game. Render in parts and cache by region.
- A player finds the way back to a known town without help.
