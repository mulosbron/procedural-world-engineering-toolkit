# Rivers and lakes

## Rules

- Water flows downhill along the steepest way, always.
- Rivers join on the way down. They divide only on flat ground: deltas, braided reaches, a few rare exceptions.
- A channel from sea to sea is a strait, not a river.
- A lake has one outlet, at the lowest point of its rim. A basin in a dry region may have none and turn salty.
- A river starts at springs, meltwater, lakes or steady rain, and ends in the sea, a lake, a dry basin or the ground.
- The wet side of a range feeds more and larger rivers than the dry side.
- A river crosses a ridge only if it is older than the ridge and cut down while the land rose. It then runs in a gorge.

Rivers in dry land can still be large if they come from wet mountains, like the Nile.

## Tracing rivers in code

1. Fill closed hollows, or mark them as lakes. A priority flood from the sea inward gives every cell a way out.
2. Let each cell drain to its lowest neighbour.
3. Sort cells from high to low and add up the water that passes through each, weighted by rain.
4. Draw a river where the sum passes a threshold. Width grows roughly with the square root of the flow.
5. Lower the ground along the river so that it lies in a valley.

This needs the whole drainage area. In an endless world, trace on a coarse fixed grid, or route rivers between planned points in a separate layer.

## Check a network

```bash
python scripts/world_climate.py river-trace --input tools/example-river-network.json
```

The file lists nodes with height and type (`source`, `confluence`, `floodplain`, `lake`, `delta`, `mouth`, `sink`) and edges from upstream to downstream. The check reports uphill flow, missing heights, loops, lakes with several outlets, forks outside flat land and water that stops without reason. Set `magical_override` with a reason for deliberate exceptions.

## People and rivers

- Floodplains and confluences attract early farming and towns. Floods bring soil and need control works.
- Travel downstream is easy; upstream needs sails, towing or roads.
- Crossings, rapids and the highest point ships can reach become trading places.
- Deltas are fertile and shifting. Ports often stand a little upstream.
- A river can be a border, but people on both banks usually share one valley.
