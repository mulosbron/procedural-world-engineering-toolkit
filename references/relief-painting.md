# Relief painting

Layers for a physical atlas look in Krita, GIMP, Photoshop or a similar program.

## Layers from bottom to top

1. Paper
2. Deep ocean, lightly textured
3. Trenches along subduction zones
4. Middle depths
5. Shelf, a light band around every coast
6. Lowland green
7. Plateaus and dry land in ochre
8. Orange transition to the mountains
9. Main ranges in red-brown, lighter on lower slopes
10. Snow and glaciers: soft grey, then white on the highest parts
11. Darker green in wet basins
12. Coastline
13. Rivers with a faint shadow below
14. Hill shading, with light from one side
15. Labels and scale

`tools/relief-layer-checklist.md` has the same list to tick off. Never paint land, sea and rivers on one layer.

```bash
python scripts/atlas_palette.py --output-dir palette
```

This writes a palette file for Krita and GIMP from `tools/hypsometric-palette.json` and a reference card.

Height colours look like climate: green reads as forest and ochre as desert. State in the legend what the colour means, or tint by biome and leave height to the shading.

## Brushes

- Use chalk, charcoal or dry bristle for land. A soft airbrush looks like plastic.
- Draw rivers with a fine pen, thin at the source and wider toward the mouth.
- Soften the ocean with one large, faint brush at the end.

## Drawn mountains

1. Sketch the ridge line.
2. Place peaks of different height along it, overlapping.
3. Draw side ridges down from each peak.
4. Add foothills.
5. Choose one light direction and shade the other side.

## Inking order

Coast first, then **names**, then mountains, rivers, forests and towns, and finally small details. If names come last, there is no room for them.

## Globe layers in Blender

To paint currents, winds and ice on a sphere, stack one transparent image texture per layer over the base map: ice, currents and winds, each for summer and winter. Join them with Mix nodes set to Color. The layers below go into A, the new layer's colour into B and its alpha into Factor. Feed the last node into an Emission shader. Select a Mix node and press `M` to hide its layer.

Draw difficult shapes flat first, then correct the poles and the seam on the globe.

## Checks

- Readable in greyscale and at the final print or screen size.
- One light direction everywhere.
- Every river visible from source to mouth.
- Labels do not cross coasts or ridges more than necessary.
