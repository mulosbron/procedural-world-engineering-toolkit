# Caves and carving

Carve after solid terrain exists and before anything is placed on it.

## Noise band

A threshold (`n > t`) gives separate blobs. A thin band around zero follows the contour where the noise changes sign, which is long and winding:

```gdscript
if abs(cave_noise.get_noise_2d(x, y)) < half_width:
    carve(x, y)
```

- Choose `half_width` from a target area. For the sample noise in `scripts/noise_probe.py` with three octaves, 0.06 covers roughly a fifth of the map.
- Two or three octaves roughen the walls.
- Widen the band with depth for larger caverns below.
- The same band filled with water makes simple top-down rivers. They ignore height, so use traced rivers where slopes are visible. See [rivers-and-lakes.md](rivers-and-lakes.md).

## Voxel caves

| Type | Method |
|---|---|
| Large chambers | Low-frequency 3D noise above a threshold |
| Long tunnels | Two 3D noises, both within a thin band |
| Thin cracks | The same with narrower bands |
| Ravines | A walker that carves spheres or ellipsoids along a path |

Fade caves out near the surface and near the sea floor, then add entrances on purpose. Otherwise the ground looks punctured and water hangs over holes. A walker that crosses chunks must be started from every chunk within its reach, not only from the chunk being built.

## Separate cave spaces

In isometric and many top-down games, treat a cave like a building interior: an entrance on the surface loads its own scene. Seed the layout from the entrance coordinates. It then stays the same and needs no saved layout.

## Cellular automata

Fill a grid at random, then make a cell wall if at least five of the nine cells in its 3 x 3 block are wall. Repeat about five times. Read from the old grid and write to a new one. Fill pockets that are not connected, or dig tunnels to them.

```bash
python scripts/dungeon_layout.py caves --seed 2 --wall-chance 0.45
```

## Resources and danger

- Give each resource a depth band and raise value with distance from the entrance.
- Store spawn density as data from the generator. Behaviour belongs to gameplay code.
- Keep a safe area at the entrance, free of hazards and solid rock.
- Make entrances visible on the surface with light, tracks or broken rock.

## Checks

- Share of carved cells per depth band.
- Largest connected cave and the number of isolated pockets.
- A path from each entrance to the content that requires it.
- Cave noise and terrain noise use different seeds.
