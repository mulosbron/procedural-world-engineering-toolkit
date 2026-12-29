# Edgar.Godot: Dungeons from a Room Graph

[Edgar.Godot](https://github.com/RickyYCheng/Edgar.Godot) is a Godot addon that builds dungeon floors from two things you design: a graph of which rooms connect, and handmade room templates with doors. A new seed changes positions and shapes but keeps the connections. MIT license, based on [Edgar-DotNet](https://github.com/OndrejNepozitek/Edgar-DotNet). It runs locally without an API key.

Checked by reading version 0.7.0's documentation. It was not installed or run for this page.

## When to use it

| Need | Use |
|---|---|
| A fixed flow such as entry, fight, supply, boss, exit, in a new shape every run | Edgar.Godot |
| Rooms in any order, or no Godot | [layout-algorithms](layout-algorithms.md) and `scripts/dungeon_layout.py` |
| Local tile rules, villages, texture-like maps | [wave-function-collapse](wave-function-collapse.md) |
| One handmade level | [ldtk](ldtk.md) or [level-pipeline](level-pipeline.md) |

## Install, only after the user agrees

1. Check the project's Godot version. The release notes and examples target **Godot 4.8**, while the Asset Library entry lists 4.5. On anything below 4.8, try it in a copy of the project first.
2. Pick **one** edition: [GDScript](https://godotengine.org/asset-library/asset/5675) for standard Godot, or [C#](https://godotengine.org/asset-library/asset/3770) for Godot .NET, which needs a build before the plugin is enabled.
3. Copy only `addons/edgar.godot/`, let the import finish, then enable it in **Project Settings > Plugins**.

## First level

1. **Project > Tools > Create Edgar Room Template Scene 2D.** Paint the floor on the `col` layer. Under `lnk`, mark the boundary and put doors on opposite walls. Make one template for each room shape, and at least one corridor.
2. In the **Edgar** tab create an `.edgar-graph`, add the templates to layers and connect the rooms. A room's layer decides which templates it may use, so give boss, shop and corridor rooms their own.
3. Add an `EdgarRenderer2D` and a `TileMapLayer` named `col` with the same tile set, then assign the graph.
4. Generate across frames so the game does not freeze:

```gdscript
renderer.seed = run_seed
var ok := await renderer.generate_and_render_async(64, 2)
if not ok:
    push_warning("No layout for seed %d" % run_seed)
```

The numbers are iterations per frame and a time target in milliseconds. A search can fail, so decide what happens then: the next seed, or a tested fallback seed.

For 3D, take the room positions and doors from the layout and place your own scenes on the XZ plane. The addon also has room streaming, fog of war, a minimap and shared sight for multiplayer. Read its [API reference](https://github.com/RickyYCheng/Edgar.Godot/blob/main/addons/edgar.godot/reference.md) when one is needed.

## Who does what

| Part | Owner |
|---|---|
| Pacing, room roles, enemies, rewards, where locks and keys go | Designer or agent, as data next to the graph |
| Room shapes and doors | Handmade templates |
| Positions and corridors | Edgar |
| Proof that the run can be finished | Your own test code |

## Connected does not mean finishable

Edgar keeps the connections. It does not know that a door is locked or that the key lies behind it. Test that on the graph:

```python
def can_finish(doors, keys, start, goal):
    """doors: (room_a, room_b, lock or None). keys: room -> set of key names."""
    held, seen = set(), {start}
    grew = True
    while grew:
        grew = False
        for room in seen:
            held |= keys.get(room, set())
        for a, b, lock in doors:
            if (a in seen) != (b in seen) and (lock is None or lock in held):
                seen |= {a, b}
                grew = True
    return goal in seen
```

This is for keys that are kept and doors that work both ways. It agreed with a full search on 20,000 random graphs. If a key is used up or a door is one-way, search over position plus items held instead, and also check that the player cannot get stuck.

## Check

- The same seed gives the same layout on every target platform.
- Over at least 200 seeds: count failed searches, and note the slowest generation time.
- Every seed passes the finish test, and every optional room is reachable.
- Walk the painted tiles too: `EdgarLayoutGrid` has `path(start, goal, blocked)`. A prop or wall can block a room that the graph calls connected.
- Look at the 20 longest and shortest main paths.
- Store the addon version with saved seeds, because an update may change the results.
