# Infinite worlds

## Chunks

- A chunk is a pure function of world seed, generator version and chunk coordinates.
- Use floor division for negative coordinates. Integer division that rounds toward zero makes chunk 0 twice as wide.
- The loaded radius must reach past the view distance. A chunk itself can be smaller than the screen.
- Load from near to far, spread the work over frames and unload at a slightly larger radius than you load, so a player on a border does not trigger both.
- Generate data on worker threads and create engine objects on the main thread.

When the player crosses a sector border, build the new row or column on the leading side and free the trailing one. Handle both axes, because diagonal movement adds a row and a column.

## Reading neighbours

Roads, rivers and large structures need information from other chunks. Two safe ways exist:

- **Recompute**: ask the pure function for the neighbour's data. Simple when that data is cheap, such as a town position.
- **Layers**: build the world in passes and let each pass cover one ring fewer than the pass it reads. A pass that looks at eight neighbours then always finds them ready.

```text
radius 4: seeds
radius 3: towns           (needs seeds nearby)
radius 2: roads           (needs neighbouring towns)
radius 1: houses, plants  (needs roads)
```

Never read "whatever is loaded". The result would depend on the player's path.

## Even points in a sector

Split the sector into a small grid, shuffle the grid cells, take as many as you need and place one point in each, away from its border. Every point keeps its distance without retries.

## Player changes

Keep a sparse map from chunk to changes. Apply a change at the layer it belongs to: if the player destroys a town, the town layer returns nothing there, and roads and houses follow.

Save the generator version with each changed chunk. When parameters change later, choose one:

- keep the old generator for explored chunks,
- blend heights over a margin between old and new chunks,
- or regenerate and accept that old changes may no longer fit.

## Far from the origin

32-bit floats run out of precision. Keep chunk coordinates as integers, render relative to the camera, and move the origin when the player travels far.

## Checks

- Build the same chunks in row order, reverse order and random order, then compare hashes.
- Test around 0, at negative coordinates and at a very distant chunk.
- Walk diagonally across several borders while logging loads and unloads.
- Measure the slowest frame, not the average.
