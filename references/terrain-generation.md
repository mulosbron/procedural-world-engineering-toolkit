# Terrain generation

Use only the profile that fits the architecture decision. Keep terrain solid here and carve caves later.

## Top-down 2D

Read height noise per cell and compare it with named levels: deep water, shallow water, beach, land, rock. Choose the levels from percentiles of the measured height, so that "45 percent water" is a decision and not an accident.

To force land into the middle of a fixed map, subtract a falloff that grows toward the edge before applying the levels. To thin out oceans, lower sea level or add a broad low-frequency channel. Random land patches in open water look like noise.

## Side view 2D

1. Start from a flat horizon.
2. Move each column by 1D noise. Amplitude decides hills or mountains.
3. For cliffs and overhangs, add a 2D density near the surface, or shift sample positions sideways with a second noise. A column height alone can never make an overhang.
4. Vary amplitude along x with a slow noise so regions feel different.

## Voxel terrain

Treat terrain as density: above zero is solid. Start from a height gradient and add 3D noise, so ground stays mostly ground.

```text
density(x, y, z) = (base_height(x, z) - y) * steepness + noise3d(x, y, z) * strength
```

- Sample density on a coarse lattice and interpolate. With 4 x 8 x 4 cells this needs up to about 128 times fewer evaluations.
- Share lattice points with neighbouring chunks, so borders match.
- Derive base height and steepness from slow channels, so plains and mountains occupy different regions.
- Scanning down for the first solid block finds the surface but misses overhangs. Keep the full column if anything lives under them.

## Heightfield terrain

Displace a grid mesh by height. Compute normals from the height function, not from chunk triangles, so lighting matches across borders:

```gdscript
func surface_normal(x: float, z: float, eps: float) -> Vector3:
    var dx := (height(x - eps, z) - height(x + eps, z)) / (2.0 * eps)
    var dz := (height(x, z - eps) - height(x, z + eps)) / (2.0 * eps)
    return Vector3(dx, 1.0, dz).normalized()
```

The sign matters: ground rising toward +x must tilt the normal toward -x. For a tangent use `Vector3(1, dh_dx, 0).normalized()`, where `dh_dx` is the slope toward +x. A cross product with the up vector is zero on flat ground.

Colour by height and slope: steep faces take rock, flat ones take the biome's ground. Hide cracks between detail levels with skirts or stitched edges.

## Shaping

| Step | Effect |
|---|---|
| Power curve on 0..1 height | Broad lowland, few high peaks |
| Ridged noise | Connected ranges instead of separate cones |
| Domain warp | Natural coasts and bent ridges |
| Terracing | Mesas and stepped cliffs |
| Slow mask between two terrains | Distinct plains and mountain regions |
| Hydraulic or thermal erosion | Valleys and scree; costly and hard to chunk, so run it on fixed maps |

## Checks

- Print the height percentiles and the share below sea level.
- Render two neighbouring chunks made in different order and compare their border.
- Sample with world coordinates everywhere. Local coordinates give seams.
- Fly over at play speed and time how long until something changes.
