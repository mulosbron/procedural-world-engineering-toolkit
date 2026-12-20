# Winds and pressure

Winds decide which coasts are wet. Draw them after land and mountains, for two opposite seasons.

## Belts

On a planet that turns like Earth there are three cells per hemisphere:

| Latitude | Surface | Wind comes from |
|---|---|---|
| 0 | Low pressure, rising air, heavy rain | Weak and changing |
| 0 to 30 | Trade winds | East |
| 30 | High pressure, sinking dry air | Calm |
| 30 to 60 | Westerlies | West |
| 60 | Low pressure, storms | Changing |
| 60 to 90 | Polar easterlies | East, cold and dry |

The rain belt near the equator moves with the sun, a few degrees over oceans and much farther over large summer continents.

## Other planets

| Planet | Effect |
|---|---|
| Turns the other way | Every east and west direction flips |
| Slow rotation, under half of Earth's speed | Cells widen, at the extreme one per hemisphere |
| Fast rotation, over twice Earth's speed | More and narrower belts: use 5 or 7 |
| Locked to its star | Air rises on the day side and returns from the night side |

The number of cells per hemisphere must be odd, so that air sinks at the poles. The speed limits are a working rule for fiction, not a physical law.

```bash
python scripts/world_climate.py winds --spin prograde --season summer --wind-bearing 240 --mountain-axis 160
python scripts/circulation_diagram.py --spin prograde --cells 3 --output circulation.png
```

## Seasonal map

1. Place ocean highs near 35 degrees in the summer hemisphere and 25 in the winter one, on the side with cold currents.
2. Place winter highs over large cold continents, and lows over the same land in summer.
3. Place polar highs, stronger in winter.
4. Let wind leave each high in a spiral: clockwise in the north, counterclockwise in the south, reversed on a planet that turns the other way.
5. Lead the trades into the rain belt, not to the equator. Wind that crosses the equator bends the other way.
6. Where winds from two highs meet, draw a front: a wet zone.
7. Repeat for the other season. Where the direction reverses between seasons over warm ocean, there is a monsoon.

## Mountains

Wind that hits a range at a steep angle rises and drops its rain. At a shallow angle it follows the range. The tool uses 55 and 35 degrees as limits.

## Checks

- Each high and front has a cause.
- Arrows continue across the left and right edge of the map.
- Wind symbols are not repeated stamps. Land and mountains bend them.
