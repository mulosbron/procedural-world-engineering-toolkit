# Noise foundations

Terrain, climate, caves and vegetation all read noise. Set the channels up once, measure them, then let every system use the same definitions.

## Know the range

| Source | Typical return range |
|---|---|
| FastNoise Lite and Godot `FastNoiseLite` | about -1 to 1, with most values near the middle |
| Unity `Mathf.PerlinNoise` | about 0 to 1, and it can leave that range slightly |
| White noise from a random generator | 0 to 1, flat distribution |

Do not trust the documented bounds for thresholds. Summed octaves rarely reach the extremes, so `height > 0.9` may never happen. Sample the real noise over a large area and read the percentiles:

```bash
python scripts/noise_probe.py sample --octaves 5 --thresholds=-0.05,0.02
python scripts/noise_probe.py read altitude.csv --column value --thresholds=0.35,0.4
```

`sample` uses a built-in gradient noise to build intuition. Use `read` on values exported from the engine before fixing thresholds.

## Remapping

| Goal | Formula |
|---|---|
| -1..1 to 0..1 | `(n + 1) * 0.5` |
| Integer index into a table of size N | `clamp(floor(unit * N), 0, N - 1)` |
| Wide plains, tall peaks | `pow(unit, p)` with p above 1 |
| Sharp ridges | `1 - abs(n)` |
| Winding band for rivers or caves | `abs(n) < half_width` |
| Terraces | `round(h / step) * step` |

`2 * abs(n)` is not a remap: it folds the noise, so low and high values meet. Power shaping needs a 0..1 input. A negative base with a fractional exponent gives NaN.

## Choosing a noise

- **Simplex family or Perlin**: default for height, temperature and moisture.
- **White noise**: single-cell variation and seeds for automata. Not for terrain.
- **Cellular**: regions, cracks, mesas. The gap between nearest and second nearest distance (F2 - F1) marks borders.
- **Ridged fractal**: mountain spines and river webs.

## Octaves and frequency

Each octave multiplies frequency by the lacunarity (2.0) and amplitude by the gain (0.5). Three to five octaves suit most terrain. Climate needs one or two, because temperature should not flicker from tile to tile.

Frequency sets feature size: one feature is about `1 / frequency` units wide. At 0.005 a landmass is around 200 units across. Compare this with the distance a player covers in a minute before tuning anything else.

## Domain warping

Offset the sample point with another noise before reading the main one. It turns straight or blobby borders into flowing ones.

```gdscript
func warped(main: FastNoiseLite, warp: FastNoiseLite, x: float, y: float, amount: float) -> float:
    var dx := warp.get_noise_2d(x, y) * amount
    var dy := warp.get_noise_2d(x + 137.0, y - 59.0) * amount
    return main.get_noise_2d(x + dx, y + dy)
```

Use a separate warp instance so its frequency can be tuned alone.

## Independent channels

Two systems that share a seed and frequency produce matching patterns, such as deserts on every hill. Give each channel a name, derive its seed from that name, and keep the list in one table: name, type, octaves, frequency, measured range, thresholds. `scripts/worldgen_config_check.py` finds shared names and thresholds outside the measured range.

## Seeds from coordinates

Integer mixing is enough and far cheaper than a cryptographic hash per cell.

```gdscript
static func mix(h: int) -> int:
    h = (h ^ (h >> 31)) * 0x7fb5d329728ea185
    h = (h ^ (h >> 27)) * 0x4cf5ad432745937f
    return h ^ (h >> 33)

static func pos_seed(master: int, salt: String, x: int, y: int) -> int:
    return mix(mix(mix(master ^ salt.hash()) ^ x) ^ y)
```

Cache `salt.hash()` in hot loops. `FastNoiseLite.seed` is a 32-bit integer, so pass `pos_seed(...) & 0x7fffffff`. Avoid additive schemes such as `seed + x * 1000 + y`: neighbours collide and patterns show.

GDScript samples in this toolkit follow the Godot 4 API but have not been run here. Test them in the project's engine version.
