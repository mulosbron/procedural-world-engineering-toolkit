# FastNoise Lite

[FastNoise Lite](https://github.com/Auburn/FastNoiseLite) is a portable single-file noise library under the MIT licence. It covers C#, C, C++, GLSL, HLSL, Java, JavaScript, Go, Rust and more. Godot 4 ships it as the `FastNoiseLite` class.

## Parameters

| Setting | Library default | Meaning |
|---|---|---|
| Seed | 1337 | 32-bit integer |
| Frequency | 0.01 | One over feature size |
| Noise type | OpenSimplex2 | Also OpenSimplex2S, Cellular, Perlin, ValueCubic, Value |
| Fractal type | None | FBm, Ridged, PingPong, plus two modes for domain warp only |
| Octaves | 3 | Used only with a fractal type |
| Lacunarity | 2.0 | Frequency step per octave |
| Gain | 0.5 | Amplitude step per octave |
| Weighted strength | 0.0 | Damps detail where the previous octave is low |
| Cellular distance | EuclideanSq | Also Euclidean, Manhattan, Hybrid |
| Cellular return | Distance | CellValue, Distance2, Distance2Sub and others |
| Cellular jitter | 1.0 | Above 1.0 the grid becomes visible |
| Domain warp amplitude | 1.0 | Largest offset in input units |

Godot starts from different defaults (smooth simplex, FBm, five octaves). Set every value you depend on instead of relying on either list.

## Choosing settings

- **OpenSimplex2** for general use. **OpenSimplex2S** is smoother and a little slower.
- **Cellular with CellValue** gives flat Voronoi regions. **Distance2Sub** gives borders and cracks.
- **Ridged** for spines and webs, **PingPong** for terraces and marbling.
- The two domain warp fractal types affect `DomainWarp` only, never `GetNoise`.
- When reading 2D slices of 3D noise, set the 3D rotation type (ImproveXYPlanes or ImproveXZPlanes) to avoid directional artefacts.

## Usage

C#:

```csharp
var height = new FastNoiseLite(seed);
height.SetNoiseType(FastNoiseLite.NoiseType.OpenSimplex2);
height.SetFractalType(FastNoiseLite.FractalType.FBm);
height.SetFractalOctaves(4);
height.SetFrequency(0.005f);

var warp = new FastNoiseLite(seed + 101);
warp.SetDomainWarpType(FastNoiseLite.DomainWarpType.OpenSimplex2);
warp.SetDomainWarpAmp(25f);

float x = worldX, y = worldZ;
warp.DomainWarp(ref x, ref y);
float n = height.GetNoise(x, y);
```

JavaScript (`fastnoise-lite` on npm):

```javascript
import FastNoiseLite from "fastnoise-lite";

const noise = new FastNoiseLite(seed);
noise.SetNoiseType(FastNoiseLite.NoiseType.OpenSimplex2);
noise.SetFractalType(FastNoiseLite.FractalType.FBm);
const unit = (noise.GetNoise(worldX, worldY) + 1) / 2;
```

Rust (`fastnoise-lite` crate):

```rust
use fastnoise_lite::*;

let mut noise = FastNoiseLite::with_seed(seed);
noise.set_noise_type(Some(NoiseType::OpenSimplex2));
noise.set_fractal_type(Some(FractalType::FBm));
let n = noise.get_noise_2d(x, y);
```

GLSL:

```glsl
fnl_state noise = fnlCreateState(1337);
noise.noise_type = FNL_NOISE_OPENSIMPLEX2;
noise.fractal_type = FNL_FRACTAL_FBM;
noise.octaves = 4;
float n = fnlGetNoise2D(noise, worldPos.x, worldPos.y);
```

Check the header of the version in use if a constructor does not match.

## Practice

- Configure instances once and reuse them. Do not create one per cell.
- Keep one instance for warp and one for the value.
- Far from the origin, 32-bit coordinates lose precision and terrain turns blocky. Use the double precision option of the port, or sample relative to a chunk origin with matching offsets.
- GPU and CPU ports can differ in the last digits. Let only one of them decide gameplay data.
