# Procedural planets

## Work on the sphere

Convert each map pixel to a point on the unit sphere and compute noise and distance there. The seam at the map edge and the pinching at the poles disappear.

```text
lon = (u - 0.5) * 2 * pi        lat = (0.5 - v) * pi
x = cos(lat) * cos(lon)         y = cos(lat) * sin(lon)         z = sin(lat)
```

For a 3D planet, divide a cube into patches and normalise the points. Patches give even chunks and simple detail levels.

On an equirectangular map a row near a pole covers much less ground. Weight every area figure by `cos(lat)`: share of water, plate size, biome shares. Rows wrap left to right but never top to bottom.

## Pipeline

1. **Major plates**: spread points evenly (Fibonacci sphere with jitter) and assign each position to the nearest.
2. **Minor plates**: add centres only along the borders of major plates, then assign again. Random placement leaves islands in the middle of large plates.
3. **Crust**: mark plates as continental until they cover the wanted land area.
4. **Base height**: continental or oceanic offset, smoothed over the border, plus 3D fractal noise.
5. **Motion**: give each plate a rotation axis. The speed at a point is `axis x position`.
6. **Stress**: at each border, project the relative motion onto the direction between the plates. Positive means closing, negative means opening.
7. **Relief**: smooth the stress and add it to height, most for two continents, less at coasts, negative for rifts.
8. **Sea level**: choose the height below which the wanted area lies.
9. **Climate**: temperature from latitude and height, rain from latitude bands minus the shadow behind mountains for the local wind.
10. **Biomes**: nearest match in temperature and rain. Sea below freezing becomes ice.

`scripts/planet_generator.py` implements the steps in Python:

```bash
python scripts/planet_generator.py --seed 42 --water-ratio 0.7 --output planet.png
```

It is a simplified model for drafts. Motion is a constant direction projected per plate, trenches are not formed, and rain does not follow ocean currents. Refine the result with [climate-zones.md](climate-zones.md).

## Moving it into an engine

- Compute plates, stress and climate once at low resolution, store them in textures or per patch, and add fine noise when a patch is built.
- Make fine detail depend on position only, so that patches agree.
- Keep the simulation in double precision and render relative to the camera.

## Checks

- Wrap the map on a sphere and look at the seam and both poles.
- Compare the weighted share of water with the target.
- Mountains follow closing borders; ridges follow opening ones.
- Rain shadows lie downwind: west of a range under easterly winds, east of it under westerlies.
