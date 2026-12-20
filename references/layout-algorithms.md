# Layout algorithms

| Need | Method | Prototype |
|---|---|---|
| One sure path through a level | Random walk of rooms | `scripts/dungeon_layout.py walker` |
| Distinct rooms with corridors | Separated rooms with a spanning tree | `scripts/dungeon_layout.py rooms` |
| Organic caverns | Cellular automata | `scripts/dungeon_layout.py caves` |
| Strict neighbour rules | [wave-function-collapse.md](wave-function-collapse.md) | `scripts/wfc_solver.py` |

The prototypes print the layout as text, check that all floor is connected and can write JSON.

## Random walk of rooms

Walk over a coarse grid from the top row to the bottom row. At each step move sideways without turning back, or drop down. Record the exits each visited cell needs, then place a hand-made room that has at least those exits. Fill unvisited cells with side rooms.

The path is guaranteed because it was chosen first. Choose rooms after the walk: deciding the room first leads to rooms that must be replaced when the walk turns down.

Room templates mark solid tiles, optional hazards, and spawn points that only count in the start room or only outside it.

## Separated rooms

1. Scatter rooms of random size in a disc or ellipse. Use the square root of a uniform number for the radius, or the points crowd the centre.
2. Push overlapping rooms apart until none overlap, with a limit on the number of rounds.
3. Keep rooms above the average area as main rooms.
4. Join them with a minimum spanning tree: everything is reachable with the least corridor length.
5. Add a few extra links. Without loops players walk back constantly; with too many the map loses direction.
6. Carve corridors, straight or with one bend.
7. Measure walking distance and assign roles: entrance and boss at the two farthest rooms, treasure in dead ends.

For many rooms, take candidate links from a Delaunay triangulation, which keeps corridors from crossing the whole map. A physics engine can do the separation, but its result may differ between machines. Use your own integer loop if seeds are shared.

## Plain rooms and corridors

Place rectangles at random, skip those that overlap, and join each room to the previous one with an L-shaped corridor. Fast and good enough for small floors. For organic rooms, pick one or two points along each side of the rectangle, join them into a polygon and keep the cells inside.

## Cellular automata

Wall share and step count decide the look. Around 45 percent wall and five steps give open caverns. A higher share breaks the cave into pockets. For plant patches use rules that kill crowded cells and grow cells with a set number of neighbours.

## The same idea for items

Weapons and skills can be built from parts too: where shots leave, what is fired, how it moves, and what happens on impact. Keep the parts independent, give each projectile its own copy of motion state, and test extreme combinations for balance and performance.

## Checks

- Every room that matters is reachable, also without optional links.
- Main path length lies within the intended play time.
- Doors have floor on both sides.
- Run hundreds of seeds and look at the worst results, not the typical ones.
- A debug view can draw each step. Keep its delay out of release builds.
