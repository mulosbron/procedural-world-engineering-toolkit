# FastNoise2

[FastNoise2](https://github.com/Auburn/FastNoise2) is a C++17 noise library under the MIT licence. It evaluates a graph of noise nodes with SIMD instructions and fills whole blocks at once.

## When to choose it

| Need | Choice |
|---|---|
| One file, many languages, shaders | FastNoise Lite |
| Large voxel or height blocks in C++ | FastNoise2 |
| Artists design noise in a visual editor | FastNoise2 with its Node Editor |

Moving from Lite to FastNoise2 changes the generated values. Treat it as a new generator version for existing saves.

## What it offers

- Perlin, simplex, value and cellular sources in 2D, 3D and 4D.
- FBm and ridged fractals, domain warp, arithmetic, smooth minimum and maximum, remap, terrace.
- Runtime choice of the best SIMD level on the machine.
- A node tree is read-only while generating, so worker threads can share it.

## Usage

```cpp
#include "FastNoise/FastNoise.h"

auto simplex = FastNoise::New<FastNoise::Simplex>();
auto fractal = FastNoise::New<FastNoise::FractalFBm>();
fractal->SetSource(simplex);

std::vector<float> block(256 * 256);
fractal->GenUniformGrid2D(block.data(), 0, 0, 256, 256, 1, 1, 1337);
```

The grid call has changed between major versions: older ones take a frequency, newer ones take an offset and a step per axis. Read the header of the version you pin.

A graph made in the Node Editor can be loaded from its encoded text with `FastNoise::NewFromEncodedNodeTree(...)`. Check the result for null and keep the text in version control, since it is the definition of your terrain.

## Build notes

- CMake project, C++17.
- On Windows the project recommends ClangCL over MSVC.
- Small floating-point differences between SIMD levels are possible. If players share seeds across machines, compare a reference block on each target, use the strict floating-point build option, or let a server decide.
- Community bindings exist for C#, Unreal, Rust and Java. Check how current each one is before depending on it.
