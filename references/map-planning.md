# Map planning

Work in this order. Each step sets limits for the next, so changes later stay small.

1. **Scale**: what does one hex or square measure, and which area does the map cover?
2. **Climate bands**: where is the equator, and which way do winds blow?
3. **Land**: share of sea, shape of continents, rough plates.
4. **Mountains**: ranges with foothills and passes.
5. **Water**: rivers and lakes from high to low.
6. **Biomes**: from climate, wind and mountains, with transitions.
7. **Places**: towns, roads, ruins, each with a reason.

Record the answers in `tools/map-brief-template.md`.

## Scale

| Map | Common unit | Shows |
|---|---|---|
| World | 50 to 500 miles per square | Continents, empires, sea routes |
| Region | 6 to 24 miles per hex | Kingdoms, towns, travel days |
| Battle | 5 feet per square | Single encounters |

```bash
python scripts/map_scale.py --width 40 --height 30 --miles-per-unit 10
```

The script gives the covered area, a real region of similar size and travel times. Compare with the story: can the messenger arrive in three days? Common errors are cities a few miles apart and empires of 10,000 miles with one language.

On a map of the whole globe distances depend on latitude. A single scale bar is correct only along some lines, so say where it applies.

## Scope

- Map one or two continents and leave the rest unknown. That leaves room for later stories.
- A continent that reaches from the tropics to 60 degrees offers many climates within one journey.
- Decide how common magic is, and separately how far the physical world differs from ours. The two are independent.

## Audit

Describe the map as JSON like `tools/example-map-spec.json`, which contains deliberate mistakes, and run:

```bash
python scripts/map_realism_audit.py tools/example-map-spec.json --fail-under 70
```

The audit checks rivers, lakes, lone mountains, rain shadows, climate neighbours, settlements and ports. The score ranks problems within one map and has no meaning beyond that. A `magical_reason` in the file accepts an uphill river, a range that is wet on both sides or two climates that do not belong together. Other deliberate exceptions stay in the list, so note them in the brief.
