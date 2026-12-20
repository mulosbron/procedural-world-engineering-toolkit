#!/usr/bin/env python3
"""site_sampler.py: place towns, ruins or key structures with guaranteed spacing.

grid   one site per sector. A border margin inside each sector keeps any two sites at least
       2 x margin apart, without looking at neighbouring sectors.
rings  a fixed number of key structures at roughly equal angles in concentric rings.

Each sector draws from its own seed, so sectors can load in any order. `--chance` leaves some
sectors empty. Only the Python standard library is needed.
"""

import argparse
import hashlib
import json
import math
import random
import sys


def position_seed(master: int, salt: str, *coords: int) -> int:
    """64-bit seed from the world seed, a system name and integer coordinates."""
    text = ":".join([str(master), salt, *map(str, coords)])
    return int.from_bytes(hashlib.blake2b(text.encode("utf-8"), digest_size=8).digest(), "big")


def sector_site(master: int, salt: str, sx: int, sy: int, size: float, margin: float, chance: float):
    rng = random.Random(position_seed(master, salt, sx, sy))
    if rng.random() >= chance:
        return None
    return {"sector": [sx, sy],
            "x": round(sx * size + rng.uniform(margin, size - margin), 2),
            "y": round(sy * size + rng.uniform(margin, size - margin), 2)}


def grid_sites(master: int, salt: str, radius: int, size: float, margin: float, chance: float) -> list:
    sectors = [(sx, sy) for sy in range(-radius, radius + 1) for sx in range(-radius, radius + 1)]
    return [s for s in (sector_site(master, salt, sx, sy, size, margin, chance) for sx, sy in sectors) if s]


def ring_sites(master: int, salt: str, rings: list) -> list:
    """rings: list of (count, inner radius, outer radius)."""
    sites = []
    for number, (count, inner, outer) in enumerate(rings):
        rng = random.Random(position_seed(master, salt, number))
        turn = rng.uniform(0, 2 * math.pi)
        for i in range(count):
            # at most a quarter step of jitter, so neighbours stay at least half a step apart
            angle = turn + (i + rng.uniform(-0.25, 0.25)) * 2 * math.pi / count
            reach = rng.uniform(inner, outer)
            sites.append({"ring": number, "x": round(reach * math.cos(angle), 2), "y": round(reach * math.sin(angle), 2)})
    return sites


def closest_pair(sites: list):
    if len(sites) < 2:
        return None
    return round(min(math.dist((a["x"], a["y"]), (b["x"], b["y"]))
                     for i, a in enumerate(sites) for b in sites[i + 1:]), 2)


def parse_ring(text: str) -> tuple:
    try:
        count, inner, outer = text.split(":")
        ring = int(count), float(inner), float(outer)
    except ValueError:
        raise argparse.ArgumentTypeError("write a ring as count:inner:outer, for example 3:1200:2600")
    if ring[0] < 1 or not 0 <= ring[1] <= ring[2]:
        raise argparse.ArgumentTypeError("a ring needs a positive count and inner <= outer")
    return ring


def main() -> int:
    parser = argparse.ArgumentParser(description="Place spaced sites deterministically.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("grid", help="Jittered sector grid")
    p.add_argument("--sector-size", type=float, default=512)
    p.add_argument("--margin", type=float, default=96, help="Empty border inside each sector")
    p.add_argument("--chance", type=float, default=1.0, help="Chance that a sector holds a site")
    p.add_argument("--radius", type=int, default=3, help="Sectors sampled on each side of the origin")
    p = sub.add_parser("rings", help="Concentric rings around the origin")
    p.add_argument("--ring", type=parse_ring, action="append", required=True, metavar="COUNT:INNER:OUTER")
    for command in sub.choices.values():
        command.add_argument("--seed", type=int, default=1)
        command.add_argument("--salt", default="town", help="Name of the site system")
    args = parser.parse_args()
    if args.command == "grid":
        if not 0 <= args.margin < args.sector_size / 2 or not 0 <= args.chance <= 1 or args.radius < 0:
            parser.error("margin must be below half a sector, chance between 0 and 1, radius not negative")
        sites = grid_sites(args.seed, args.salt, args.radius, args.sector_size, args.margin, args.chance)
        promised = 2 * args.margin
    else:
        sites, promised = ring_sites(args.seed, args.salt, args.ring), None
    nearest = closest_pair(sites)
    print(json.dumps({"seed": args.seed, "salt": args.salt, "count": len(sites),
                      "guaranteed_spacing": promised, "closest_pair": nearest, "sites": sites}, indent=2))
    return 0 if promised is None or nearest is None or nearest >= promised - 0.02 else 1


if __name__ == "__main__":
    sys.exit(main())
