# World map in a shader

A fragment shader can classify climate and draw a whole world map each frame. Use it for previews, planet views and map screens. Keep gameplay decisions on the CPU, because GPU results can differ between devices.

## Pipeline

1. Write height to a single-channel 32-bit float texture. An 8-bit texture creates visible steps.
2. Trace rivers on the CPU and draw them into a second texture with mipmaps.
3. Compute heat from latitude and height, and moisture from noise.
4. Read the river texture at a coarse mip level. The blur works as a band of moist land along each river.
5. Classify heat and moisture with a lookup texture and nearest filtering.
6. Draw coast and biome borders with an edge filter such as Sobel.

```glsl
float latitude_heat(vec2 uv) {
    return pow(sin(3.14159265 * uv.y), 2.0);   // 0 at both poles, 1 at the equator
}

float heat = latitude_heat(uv) - lapse * max(0.0, height - sea_level);
float river_near = step(0.01, textureLod(rivers, uv, 3.0).r);
float wet = max(moisture, river_near);
```

## Useful steps

- Normalise height with fixed bounds for the generator. Using the smallest and largest value of one texture makes tiles with different extremes disagree.
- Sample noise on a sphere or cylinder so the left and right edges join. See [procedural-planets.md](procedural-planets.md).
- Limit edge width in screen pixels, not texture pixels, or outlines vanish when zoomed out.
- Keep the lookup colours as data, shared with the CPU version.

The world map demo of GDQuest, linked in [implementation-references.md](implementation-references.md), shows a full Godot version with biomes, rivers and outlines.

## Checks

- Compare biome IDs from shader and CPU at a few hundred points.
- Test on a mobile or integrated GPU, where float texture filtering may be missing.
- Look for a seam at the antimeridian and stretched detail at the poles.
