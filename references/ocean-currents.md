# Ocean currents

Surface currents follow the winds and turn at continents. They carry heat and so change the coasts they pass.

## Rule for colour

| Direction | Temperature | Coast |
|---|---|---|
| Away from the equator | Warm | Mild and wet |
| Toward the equator | Cold | Cool and dry, often foggy |
| Along a parallel | Neutral | Depends on origin |

## Draw a loop

1. Draw currents westward on both sides of the equator, with a thin return flow between them under the rain belt.
2. At the western side of an ocean, turn toward the pole: a warm current along the shelf.
3. Between 40 and 50 degrees the westerlies carry it east across the ocean.
4. At the eastern side, send one branch back to the equator as a cold current. It closes the main loop.
5. Send the other branch poleward. With the polar easterlies it forms a smaller loop that turns the opposite way.
6. Check that neighbouring loops turn against each other like gears and no flow ends in open water.

On Earth the main loops span about 15 to 45 degrees and the next ones 45 to 75. Currents turn at the shelf edge, not at the beach, and skip small bays. An ocean that circles the planet without land gets a current that runs all the way round.

```bash
python scripts/world_climate.py currents --spin prograde --cells 3 --season summer --tilt 23.5
```

## Variants

- **Opposite spin**: every direction flips, so cold coasts move from the west side of continents to the east side.
- **Different number of cells**: loops sit on the borders between wind belts.
- **No land**: currents run as bands around the planet. Continents just below the surface still shape loops.
- **Locked planet**: open water on the day side, ice on the night side.

## Ice

Sea water freezes a little below -1.8 degrees Celsius. Put the edge of the ice around 70 to 80 degrees, farther out in winter. Warm currents cut bays into it and cold ones push it along eastern shores of continents. Ice blocks currents like land. Redraw them for the other season.

## Swings between years

A wide tropical ocean between two coasts can switch every few years. Normally trades push warm water to the west: rain there, dry coast and rich fishing in the east. When trades weaken, rain moves east, the west dries out and the fishery fails. When they strengthen, the normal pattern becomes extreme. On a planet with opposite spin, swap west and east.

## Use in a world

- Cold currents and upwelling mean fish, fog and coastal desert. Warm ones mean reefs and storms.
- Sailors follow the loop: out with the trades, home with the westerlies.
- Keep one map layer per season for ice, currents and winds, and check it on a globe. See [relief-painting.md](relief-painting.md).
