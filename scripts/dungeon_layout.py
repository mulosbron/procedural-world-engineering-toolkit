#!/usr/bin/env python3
"""dungeon_layout.py: seeded grid prototypes of three layout algorithms.

rooms   scatter rectangles, push them apart, link the large ones with a minimum spanning tree plus
        a few loops, carve corridors, then rank rooms by walking distance from the entrance
caves   cellular automata caverns; small pockets are filled so one connected cave remains
walker  a path of rooms from the top row to the bottom row, with the openings each room needs

Every run checks that all floor is reachable. Only the Python standard library is needed.
"""

import argparse
import json
import math
import random
import sys
from collections import deque
from pathlib import Path

WALL, FLOOR = "#", "."


def flood(grid: list, start: tuple) -> dict:
    """Walking distance from start to every reachable floor cell."""
    distance = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            cell = (x + dx, y + dy)
            if cell not in distance and grid[cell[1]][cell[0]] != WALL:
                distance[cell] = distance[(x, y)] + 1
                queue.append(cell)
    return distance


def floor_cells(grid: list) -> list:
    return [(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c != WALL]


def separate(rooms: list, gap: int, limit: int = 2000) -> bool:
    """Push overlapping rooms apart along the shorter overlap. True when nothing overlaps."""
    for _ in range(limit):
        moved = False
        for i, a in enumerate(rooms):
            for b in rooms[i + 1:]:
                over_x = min(a["x"] + a["w"], b["x"] + b["w"]) + gap - max(a["x"], b["x"])
                over_y = min(a["y"] + a["h"], b["y"] + b["h"]) + gap - max(a["y"], b["y"])
                if over_x <= 0 or over_y <= 0:
                    continue
                moved = True
                axis, size, over = ("x", "w", over_x) if over_x <= over_y else ("y", "h", over_y)
                low, high = (a, b) if 2 * a[axis] + a[size] <= 2 * b[axis] + b[size] else (b, a)
                low[axis] -= over // 2
                high[axis] += over - over // 2
        if not moved:
            return True
    return False


def spanning_tree(points: list) -> list:
    """Prim's algorithm over straight-line distance."""
    edges, inside, outside = [], [0], set(range(1, len(points)))
    while outside:
        a, b = min(((a, b) for a in inside for b in outside),
                   key=lambda e: (math.dist(points[e[0]], points[e[1]]), e))
        edges.append((a, b))
        inside.append(b)
        outside.remove(b)
    return edges


def make_rooms(seed: int, count: int, loop_chance: float) -> dict:
    rng = random.Random(f"rooms:{seed}")
    radius = max(6, int(2.2 * math.sqrt(count)))
    rooms = []
    for _ in range(count):
        # a uniform point in a disc: the square root keeps the centre from filling up
        angle, reach = rng.uniform(0, 2 * math.pi), radius * math.sqrt(rng.random())
        rooms.append({"x": int(reach * math.cos(angle) * 1.6), "y": int(reach * math.sin(angle)),
                      "w": rng.randint(4, 11), "h": rng.randint(3, 7)})
    if not separate(rooms, gap=1):
        raise ValueError("rooms did not settle; use fewer rooms")
    mean_area = sum(r["w"] * r["h"] for r in rooms) / count
    rooms = [r for r in rooms if r["w"] * r["h"] >= mean_area]
    left, top = min(r["x"] for r in rooms) - 2, min(r["y"] for r in rooms) - 2
    for r in rooms:
        r["x"] -= left
        r["y"] -= top
    width = max(r["x"] + r["w"] for r in rooms) + 2
    height = max(r["y"] + r["h"] for r in rooms) + 2
    grid = [[WALL] * width for _ in range(height)]
    for r in rooms:
        for y in range(r["y"], r["y"] + r["h"]):
            for x in range(r["x"], r["x"] + r["w"]):
                grid[y][x] = FLOOR
    centers = [(r["x"] + r["w"] // 2, r["y"] + r["h"] // 2) for r in rooms]
    tree = spanning_tree(centers)
    known = {tuple(sorted(e)) for e in tree}
    loops = [(a, b) for a in range(len(rooms)) for b in range(a + 1, len(rooms))
             if (a, b) not in known and rng.random() < loop_chance]
    for a, b in tree + loops:
        (ax, ay), (bx, by) = centers[a], centers[b]
        corner = (bx, ay) if rng.random() < 0.5 else (ax, by)
        for (x0, y0), (x1, y1) in (((ax, ay), corner), (corner, (bx, by))):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for x in range(min(x0, x1), max(x0, x1) + 1):
                    grid[y][x] = FLOOR
    # Entrance and boss: the two rooms farthest apart on foot
    steps = [flood(grid, c) for c in centers]
    pairs = [(steps[a][centers[b]], a, b) for a in range(len(rooms)) for b in range(a + 1, len(rooms))]
    _, entrance, boss = max(pairs) if pairs else (0, 0, 0)
    for i, room in enumerate(rooms):
        links = sum(i in edge for edge in tree + loops)
        room["distance_from_entrance"] = steps[entrance][centers[i]]
        room["role"] = ("entrance" if i == entrance else "boss" if i == boss
                        else "treasure" if links == 1 else "combat")
        x, y = centers[i]
        grid[y][x] = {"entrance": "E", "boss": "B", "treasure": "T", "combat": FLOOR}[room["role"]]
    return {"grid": grid, "rooms": rooms, "tree_edges": tree, "loop_edges": loops}


def make_caves(seed: int, width: int, height: int, wall_chance: float, steps: int) -> dict:
    rng = random.Random(f"caves:{seed}")

    def border(x: int, y: int) -> bool:
        return x in (0, width - 1) or y in (0, height - 1)

    grid = [[WALL if border(x, y) or rng.random() < wall_chance else FLOOR for x in range(width)]
            for y in range(height)]
    for _ in range(steps):
        # read the old grid, write a new one: updating in place would lean the cave to one side
        grid = [[WALL if border(x, y) or sum(
                    grid[y + dy][x + dx] == WALL for dy in (-1, 0, 1) for dx in (-1, 0, 1)) >= 5
                 else FLOOR for x in range(width)] for y in range(height)]
    left, largest, pockets = set(floor_cells(grid)), set(), 0
    while left:
        region = set(flood(grid, min(left)))
        left -= region
        pockets += 1
        if len(region) > len(largest):
            largest = region
    for x, y in floor_cells(grid):
        if (x, y) not in largest:
            grid[y][x] = WALL
    return {"grid": grid, "regions_before_filling": pockets}


def make_walker(seed: int, columns: int, rows: int) -> dict:
    rng = random.Random(f"walker:{seed}")
    x, y = rng.randrange(columns), 0
    path, exits = [(x, y)], {(x, y): set()}
    heading = 0
    while True:
        steps = [d for d in (-1, 1) if d != -heading and 0 <= x + d < columns]
        down = not steps or rng.random() < 0.3
        if down and y == rows - 1:
            break
        here = exits[(x, y)]
        if down:
            here.add("S")
            y, heading, back = y + 1, 0, "N"
        else:
            heading = rng.choice(steps)
            here.add("E" if heading > 0 else "W")
            x, back = x + heading, "W" if heading > 0 else "E"
        exits[(x, y)] = {back}
        path.append((x, y))
    room_w, room_h = 10, 6
    grid = [[WALL] * (columns * room_w + 1) for _ in range(rows * room_h + 1)]
    for cx, cy in path:
        left, top = cx * room_w, cy * room_h
        for yy in range(top + 1, top + room_h):
            for xx in range(left + 1, left + room_w):
                grid[yy][xx] = FLOOR
        if "E" in exits[(cx, cy)]:
            grid[top + room_h // 2][left + room_w] = FLOOR
        if "W" in exits[(cx, cy)]:
            grid[top + room_h // 2][left] = FLOOR
        if "S" in exits[(cx, cy)]:
            grid[top + room_h][left + room_w // 2] = FLOOR
        if "N" in exits[(cx, cy)]:
            grid[top][left + room_w // 2] = FLOOR
    for (cx, cy), mark in ((path[0], "E"), (path[-1], "X")):
        grid[cy * room_h + room_h // 2][cx * room_w + room_w // 2] = mark
    side = [(c, r) for r in range(rows) for c in range(columns) if (c, r) not in exits]
    return {"grid": grid, "path": [{"column": c, "row": r, "exits": "".join(sorted(exits[(c, r)]))} for c, r in path],
            "free_slots_for_side_rooms": side}


def main() -> int:
    parser = argparse.ArgumentParser(description="Prototype a dungeon or cave layout.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("rooms", help="Separated rooms linked by a spanning tree and loops")
    p.add_argument("--count", type=int, default=24, help="Rooms before the small ones are dropped")
    p.add_argument("--loops", type=float, default=0.08, help="Chance of each extra link (0-1)")
    p = sub.add_parser("caves", help="Cellular automata caverns")
    p.add_argument("--width", type=int, default=78)
    p.add_argument("--height", type=int, default=30)
    p.add_argument("--wall-chance", type=float, default=0.45)
    p.add_argument("--steps", type=int, default=5)
    p = sub.add_parser("walker", help="Random walk of rooms from top to bottom")
    p.add_argument("--columns", type=int, default=5)
    p.add_argument("--rows", type=int, default=4)
    for command in sub.choices.values():
        command.add_argument("--seed", type=int, default=1)
        command.add_argument("--output", help="Write the layout as JSON")
    args = parser.parse_args()
    try:
        if args.command == "rooms":
            if not 4 <= args.count <= 200 or not 0 <= args.loops <= 1:
                raise ValueError("use 4 to 200 rooms and a loop chance between 0 and 1")
            layout = make_rooms(args.seed, args.count, args.loops)
        elif args.command == "caves":
            if min(args.width, args.height) < 5 or not 0 < args.wall_chance < 1 or args.steps < 0:
                raise ValueError("use a grid of at least 5x5 and a wall chance between 0 and 1")
            layout = make_caves(args.seed, args.width, args.height, args.wall_chance, args.steps)
        else:
            if min(args.columns, args.rows) < 1:
                raise ValueError("columns and rows must be positive")
            layout = make_walker(args.seed, args.columns, args.rows)
    except ValueError as exc:
        parser.error(str(exc))
    grid = layout.pop("grid")
    floor = floor_cells(grid)
    layout["rows"] = ["".join(row) for row in grid]
    layout["floor_share"] = round(len(floor) / (len(grid) * len(grid[0])), 3)
    layout["connected"] = bool(floor) and len(flood(grid, floor[0])) == len(floor)
    print("\n".join(layout["rows"]))
    print(f"seed {args.seed}, floor share {layout['floor_share']}, connected {layout['connected']}")
    if args.output:
        Path(args.output).write_text(json.dumps(layout, indent=2) + "\n", encoding="utf-8")
    return 0 if layout["connected"] else 1


if __name__ == "__main__":
    sys.exit(main())
