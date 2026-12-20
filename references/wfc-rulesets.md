# WFC rulesets

## File format

`tools/example-wfc-dungeon-ruleset.json` and `tools/example-wfc-island-ruleset.json` show the format read by `scripts/wfc_solver.py`.

| Field | Meaning |
|---|---|
| `modules[].id` | Unique name |
| `modules[].sockets` | Labels for `n`, `e`, `s`, `w` |
| `modules[].weight` | Weight of the whole module; rotations share it |
| `modules[].rotations` | 1, 2 or 4 turned copies |
| `modules[].glyph` or `glyphs` | Text preview, one per rotation |
| `socket_pairs` | Labels that may touch |
| `edge_socket` | Label that the map border presents |
| `open_sockets` | Walkable labels, used to measure connectivity |
| `pins` | Cells fixed before solving; `"center"` is allowed |

## Patterns

- **Roads and pipes**: one label for connected sides and one for closed sides. Leave out end pieces if every road must continue.
- **Dungeons**: wall, hall and room labels. A door module has a hall on one side and room on the others, so rooms open only into halls.
- **Height steps**: water, shallows, sand, grass, forest. Each label fits itself and the next step only. Such sets almost never fail.
- **Corner terrain**: the label of a side is the pair of heights at its two corners. Read both sides in the same direction, for example west to east, or asymmetric edges will not match.
- **Level chunks**: whole hand-made rooms as modules with their exits as sockets.
- **Interiors**: beds and shelves along walls, rugs in the middle, free floor in front of doors.

## Weights

Weights apply per module, so eleven road pieces at the weight of one house bury the map in roads. Decide the share of the whole family first, then divide it. The solver does this for rotations.

Weights are not shares. Constraints shift the result, sometimes strongly. Measure it and adjust.

Keep one undemanding module, such as plain ground, that fits most neighbours. It absorbs tension and prevents failures. In height-step sets, the border label pulls the whole map toward itself: pin a high module in the centre if the map should be an island.

## Test

`check` solves many seeds and reports:

| Result | Meaning |
|---|---|
| `failed_seeds` | No solution within the allowed attempts |
| `seeds_needing_a_retry` | Rising numbers show a set that is too tight |
| `module_share` | Real share of each module |
| `never_placed` | A rule that is never used, usually a mistake |
| `largest_connected_share` | Whether walkable areas hang together |

- Use at least 200 seeds and the real map size. A set that works at 8 x 6 can fail at 40 x 30.
- Solve the same seed twice and compare.
- Add tests for your own promises, such as "every house has a road below it".
- Look at the options left per cell after each step when failures are hard to explain.
- Chained props, such as a fence of four pieces, need enough free cells in a row. Count them, because they can vanish without an error.
