#!/usr/bin/env python3
"""wfc_solver.py: tiled Wave Function Collapse driven by a JSON ruleset.

A ruleset lists modules with one socket label per side (n, e, s, w) and the label pairs that may
touch. `rotations` expands a module into 2 or 4 turned variants and shares its weight between
them, so a family with many variants does not crowd out single modules. `pins` fixes a module at a
cell; x and y take a number or "center".

solve  generates one map and can write it as JSON.
check  solves many seeds and reports contradictions, module shares and connectivity.

Only the Python standard library is needed. The same seed always gives the same map.
"""

import argparse
import json
import math
import random
import sys
from collections import Counter, deque
from pathlib import Path

SIDES = ("n", "e", "s", "w")
STEP = {"n": (0, -1), "e": (1, 0), "s": (0, 1), "w": (-1, 0)}
OPPOSITE = {"n": "s", "e": "w", "s": "n", "w": "e"}


class RulesetError(ValueError):
    """The ruleset cannot be used."""


class Ruleset:
    def __init__(self, data: dict) -> None:
        problems = []
        self.name = data.get("name", "unnamed")
        self.edge_socket = data.get("edge_socket")
        self.pins = data.get("pins", [])
        self.open_sockets = set(data.get("open_sockets", []))
        pairs = set()
        for pair in data.get("socket_pairs", []):
            if not (isinstance(pair, list) and len(pair) == 2):
                problems.append(f"socket pair {pair!r} must hold two labels")
                continue
            pairs.add((pair[0], pair[1]))
            pairs.add((pair[1], pair[0]))
        self.modules = []
        ids = set()
        for entry in data.get("modules", []):
            mid = entry.get("id")
            sockets = entry.get("sockets")
            weight = entry.get("weight", 1.0)
            turns = entry.get("rotations", 1)
            if not mid or mid in ids:
                problems.append(f"module id {mid!r} is missing or repeated")
            ids.add(mid)
            if not (isinstance(sockets, dict) and set(sockets) == set(SIDES)):
                problems.append(f"module {mid!r} needs exactly the sockets n, e, s and w")
                continue
            if not isinstance(weight, (int, float)) or weight <= 0:
                problems.append(f"module {mid!r} needs a weight above 0")
                continue
            if turns not in (1, 2, 4):
                problems.append(f"module {mid!r}: rotations must be 1, 2 or 4")
                continue
            glyphs = entry.get("glyphs") or [entry.get("glyph", "?")] * turns
            if len(glyphs) != turns:
                problems.append(f"module {mid!r} needs {turns} glyphs, one per rotation")
                continue
            ring = [sockets[s] for s in SIDES]
            for turn in range(turns):
                turned = ring[-turn:] + ring[:-turn] if turn else ring
                self.modules.append({
                    "id": mid, "turn": turn * 90, "glyph": glyphs[turn],
                    "sockets": dict(zip(SIDES, turned)), "weight": weight / turns,
                })
        if not self.modules:
            problems.append("the ruleset has no usable module")
        known = {label for pair in pairs for label in pair}
        used = {s for m in self.modules for s in m["sockets"].values()}
        for label in sorted(used - known):
            problems.append(f"socket {label!r} is used by a module but appears in no pair")
        for label in sorted(known - used - {self.edge_socket}):
            problems.append(f"socket {label!r} appears in a pair but no module uses it")
        for pin in self.pins:
            if pin.get("module") not in ids:
                problems.append(f"pin {pin!r} names an unknown module")
        if problems:
            raise RulesetError("; ".join(problems))
        self.pairs = pairs
        self.entropies = {}
        # support[side][i]: bitmask of the modules that may stand on that side of module i
        self.support = {
            side: [
                sum(1 << j for j, other in enumerate(self.modules)
                    if (m["sockets"][side], other["sockets"][OPPOSITE[side]]) in pairs)
                for m in self.modules
            ]
            for side in SIDES
        }


class Grid:
    """One solving attempt."""

    def __init__(self, rules: Ruleset, width: int, height: int, rng: random.Random) -> None:
        self.rules, self.w, self.h, self.rng = rules, width, height, rng
        self.options = [(1 << len(rules.modules)) - 1] * (width * height)

    def neighbours(self, cell: int):
        x, y = cell % self.w, cell // self.w
        for side in SIDES:
            dx, dy = STEP[side]
            if 0 <= x + dx < self.w and 0 <= y + dy < self.h:
                yield side, (y + dy) * self.w + x + dx

    def members(self, mask: int):
        while mask:
            low = mask & -mask
            yield low.bit_length() - 1
            mask ^= low

    def restrict(self, changes: dict) -> bool:
        """Apply {cell: mask} and spread the consequences. False means a contradiction."""
        queue = deque()
        for cell, mask in changes.items():
            new = self.options[cell] & mask
            if not new:
                return False
            if new != self.options[cell]:
                self.options[cell] = new
            queue.append(cell)
        while queue:
            cell = queue.popleft()
            for side, other in self.neighbours(cell):
                allowed = 0
                for i in self.members(self.options[cell]):
                    allowed |= self.rules.support[side][i]
                new = self.options[other] & allowed
                if not new:
                    return False
                if new != self.options[other]:
                    self.options[other] = new
                    queue.append(other)
        return True

    def entropy(self, cell: int) -> float:
        mask = self.options[cell]
        if mask not in self.rules.entropies:
            weights = [self.rules.modules[i]["weight"] for i in self.members(mask)]
            total = sum(weights)
            self.rules.entropies[mask] = math.log(total) - sum(w * math.log(w) for w in weights) / total
        return self.rules.entropies[mask]

    def start(self) -> bool:
        changes = {cell: self.options[cell] for cell in range(self.w * self.h)}
        edge = self.rules.edge_socket
        if edge is not None:
            for y in range(self.h):
                for x in range(self.w):
                    for side in SIDES:
                        dx, dy = STEP[side]
                        if 0 <= x + dx < self.w and 0 <= y + dy < self.h:
                            continue
                        changes[y * self.w + x] &= sum(
                            1 << i for i, m in enumerate(self.rules.modules)
                            if (m["sockets"][side], edge) in self.rules.pairs)
        for pin in self.rules.pins:
            x = self.w // 2 if pin["x"] == "center" else pin["x"]
            y = self.h // 2 if pin["y"] == "center" else pin["y"]
            if not (0 <= x < self.w and 0 <= y < self.h):
                raise RulesetError(f"pin {pin!r} lies outside a {self.w}x{self.h} grid")
            changes[y * self.w + x] &= sum(
                1 << i for i, m in enumerate(self.rules.modules) if m["id"] == pin["module"])
        return self.restrict(changes)

    def run(self) -> bool:
        if not self.start():
            return False
        while True:
            open_cells = [c for c, mask in enumerate(self.options) if mask & (mask - 1)]
            if not open_cells:
                return True
            cell = min(open_cells, key=lambda c: (self.entropy(c) + self.rng.random() * 1e-3, c))
            choices = list(self.members(self.options[cell]))
            pick = self.rng.choices(choices, [self.rules.modules[i]["weight"] for i in choices])[0]
            if not self.restrict({cell: 1 << pick}):
                return False

    def result(self) -> list:
        return [mask.bit_length() - 1 for mask in self.options]


def connectivity(rules: Ruleset, cells: list, width: int, height: int):
    """Share of walkable cells in the largest connected group, or None without open sockets."""
    if not rules.open_sockets:
        return None
    walkable = {c for c, i in enumerate(cells)
                if rules.open_sockets & set(rules.modules[i]["sockets"].values())}
    if not walkable:
        return 0.0
    left, best = set(walkable), 0
    while left:
        group, queue = 0, [left.pop()]
        while queue:
            cell = queue.pop()
            group += 1
            x, y = cell % width, cell // width
            for side in SIDES:
                if rules.modules[cells[cell]]["sockets"][side] not in rules.open_sockets:
                    continue
                dx, dy = STEP[side]
                if 0 <= x + dx < width and 0 <= y + dy < height:
                    other = (y + dy) * width + x + dx
                    if other in left:
                        left.remove(other)
                        queue.append(other)
        best = max(best, group)
    return best / len(walkable)


def solve(rules: Ruleset, width: int, height: int, seed: int, attempts: int = 50, min_connected: float = 0.0):
    """Return a map dictionary, or None when every attempt failed."""
    contradictions = disconnected = 0
    for attempt in range(attempts):
        grid = Grid(rules, width, height, random.Random(f"{seed}:{attempt}"))
        if not grid.run():
            contradictions += 1
            continue
        cells = grid.result()
        share = connectivity(rules, cells, width, height)
        if share is not None and share < min_connected:
            disconnected += 1
            continue
        return {
            "ruleset": rules.name, "seed": seed, "attempt": attempt, "width": width, "height": height,
            "contradictions": contradictions, "rejected_as_disconnected": disconnected,
            "largest_connected_share": None if share is None else round(share, 3),
            "cells": [{"module": rules.modules[i]["id"], "turn": rules.modules[i]["turn"]} for i in cells],
            "rows": ["".join(rules.modules[cells[y * width + x]]["glyph"] for x in range(width))
                     for y in range(height)],
        }
    return None


def check(rules: Ruleset, width: int, height: int, seeds: int, attempts: int, min_connected: float) -> dict:
    failed, retries, contradictions, shares, counts = [], 0, 0, [], Counter()
    for seed in range(seeds):
        result = solve(rules, width, height, seed, attempts, min_connected)
        if result is None:
            failed.append(seed)
            continue
        retries += result["attempt"] > 0
        contradictions += result["contradictions"]
        counts.update(c["module"] for c in result["cells"])
        if result["largest_connected_share"] is not None:
            shares.append(result["largest_connected_share"])
    total = sum(counts.values())
    ids = list(dict.fromkeys(m["id"] for m in rules.modules))
    report = {
        "ruleset": rules.name, "grid": [width, height], "seeds": seeds,
        "solved": seeds - len(failed), "failed_seeds": failed, "seeds_needing_a_retry": retries,
        "contradictions": contradictions,
        "module_share": {i: round(counts[i] / total, 4) if total else 0.0 for i in ids},
        "never_placed": [i for i in ids if counts[i] == 0],
    }
    if shares:
        report["largest_connected_share"] = {"lowest": min(shares), "mean": round(sum(shares) / len(shares), 3)}
    report["ok"] = not failed and not report["never_placed"]
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Solve or check a Wave Function Collapse ruleset.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, text in (("solve", "Generate one map"), ("check", "Test the ruleset over many seeds")):
        p = sub.add_parser(name, help=text)
        p.add_argument("ruleset", help="Ruleset JSON file")
        p.add_argument("--width", type=int, default=16)
        p.add_argument("--height", type=int, default=10)
        p.add_argument("--attempts", type=int, default=50, help="Attempts per seed (default 50)")
        p.add_argument("--min-connected", type=float, default=0.0,
                       help="Reject maps whose largest walkable group holds less than this share")
        if name == "solve":
            p.add_argument("--seed", type=int, default=1)
            p.add_argument("--output", help="Write the map as JSON")
        else:
            p.add_argument("--seeds", type=int, default=200)
    args = parser.parse_args()
    if min(args.width, args.height, args.attempts) < 1:
        parser.error("width, height and attempts must be positive")
    try:
        rules = Ruleset(json.loads(Path(args.ruleset).read_text(encoding="utf-8")))
        if args.command == "check":
            report = check(rules, args.width, args.height, args.seeds, args.attempts, args.min_connected)
            print(json.dumps(report, indent=2))
            return 0 if report["ok"] else 1
        result = solve(rules, args.width, args.height, args.seed, args.attempts, args.min_connected)
    except (OSError, json.JSONDecodeError, RulesetError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if result is None:
        print(f"error: no valid map in {args.attempts} attempts", file=sys.stderr)
        return 1
    print("\n".join(result["rows"]))
    print(f"seed {args.seed}, attempt {result['attempt']}, "
          f"connected share {result['largest_connected_share']}")
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
