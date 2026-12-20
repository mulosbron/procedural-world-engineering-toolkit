#!/usr/bin/env python3
"""noise_probe.py: measure a noise setup before choosing thresholds.

sample   draw values from a built-in 2D gradient noise with fBm octaves and a shaping step
read     read values exported from the real engine, one number per line or a CSV column
chunks   show that chunks agree whatever order they are made in

The report gives the range, percentiles and the share of the map between thresholds. The built-in
noise has the same controls as common libraries but not the same values, so use `read` with
engine output before locking thresholds. Only the Python standard library is needed.
"""

import argparse
import csv
import json
import math
import random
import sys

MASK = 0xFFFFFFFFFFFFFFFF


def mix(value: int) -> int:
    """SplitMix64 finaliser."""
    value = (value ^ (value >> 30)) * 0xBF58476D1CE4E5B9 & MASK
    value = (value ^ (value >> 27)) * 0x94D049BB133111EB & MASK
    return value ^ (value >> 31)


def lattice_hash(seed: int, x: int, y: int) -> int:
    h = mix((seed + 0x9E3779B97F4A7C15) & MASK)
    h = mix((h ^ (x & MASK)) * 0x9E3779B97F4A7C15 & MASK)
    return mix((h ^ (y & MASK)) * 0x9E3779B97F4A7C15 & MASK)


def gradient_noise(seed: int, x: float, y: float) -> float:
    """Perlin-style gradient noise, scaled to about -1..1."""
    x0, y0 = math.floor(x), math.floor(y)
    fx, fy = x - x0, y - y0

    def corner(ix: int, iy: int) -> float:
        angle = lattice_hash(seed, x0 + ix, y0 + iy) / MASK * 2 * math.pi
        return math.cos(angle) * (fx - ix) + math.sin(angle) * (fy - iy)

    u = fx * fx * fx * (fx * (fx * 6 - 15) + 10)
    v = fy * fy * fy * (fy * (fy * 6 - 15) + 10)
    top = corner(0, 0) + u * (corner(1, 0) - corner(0, 0))
    bottom = corner(0, 1) + u * (corner(1, 1) - corner(0, 1))
    return (top + v * (bottom - top)) * math.sqrt(2)


def fbm(seed: int, x: float, y: float, octaves: int, gain: float, lacunarity: float) -> float:
    total = reach = 0.0
    amplitude = 1.0
    for octave in range(octaves):
        # a fresh offset per octave keeps the lattice zeros of all octaves from lining up at the origin
        shift = octave * 37.31
        total += amplitude * gradient_noise(seed + octave, x + shift, y + shift)
        reach += amplitude
        amplitude *= gain
        x, y = x * lacunarity, y * lacunarity
    return total / reach


SHAPES = {
    "none": lambda n, p: n,
    "unit": lambda n, p: (n + 1) / 2,
    "power": lambda n, p: max(0.0, (n + 1) / 2) ** p,
    "ridged": lambda n, p: 1 - abs(n),
    "band": lambda n, p: abs(n),
}


def describe(values: list, thresholds: list) -> dict:
    if not values:
        raise ValueError("no values to describe")
    ordered = sorted(values)

    def at(q: float) -> float:
        return round(ordered[min(len(ordered) - 1, int(q * len(ordered)))], 4)

    report = {
        "count": len(ordered), "min": round(ordered[0], 4), "max": round(ordered[-1], 4),
        "mean": round(sum(ordered) / len(ordered), 4),
        "percentiles": {f"p{int(q * 100):02d}": at(q) for q in (0.05, 0.25, 0.5, 0.75, 0.95)},
    }
    if thresholds:
        marks = [-math.inf, *sorted(thresholds), math.inf]
        shares = []
        for low, high in zip(marks, marks[1:]):
            share = sum(low <= v < high for v in ordered) / len(ordered)
            shares.append({"from": None if low == -math.inf else low, "to": None if high == math.inf else high,
                           "share": round(share, 4)})
        report["shares"] = shares
        report["empty_ranges"] = [s for s in shares if s["share"] == 0]
    return report


def chunk(args: argparse.Namespace, cx: int, cy: int) -> list:
    return [fbm(args.seed, (cx * args.chunk + x) * args.frequency, (cy * args.chunk + y) * args.frequency,
                args.octaves, args.gain, args.lacunarity) for y in range(args.chunk) for x in range(args.chunk)]


def number_list(text: str) -> list:
    try:
        return [float(part) for part in text.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError("write numbers separated by commas")


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure noise ranges and threshold shares.")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("sample", help="Sample the built-in noise")
    s.add_argument("--size", type=int, default=160, help="Samples per side")
    s.add_argument("--world", type=float, default=4000, help="World units covered per side")
    s.add_argument("--shape", choices=list(SHAPES), default="none")
    s.add_argument("--power", type=float, default=3.0, help="Exponent for --shape power")
    r = sub.add_parser("read", help="Read exported values")
    r.add_argument("file", help="Text or CSV file")
    r.add_argument("--column", help="CSV column name; omit for one number per line")
    c = sub.add_parser("chunks", help="Compare chunk orders")
    c.add_argument("--chunk", type=int, default=16)
    for p in (s, c):
        p.add_argument("--seed", type=int, default=1)
        p.add_argument("--frequency", type=float, default=0.005)
        p.add_argument("--octaves", type=int, default=4)
        p.add_argument("--gain", type=float, default=0.5)
        p.add_argument("--lacunarity", type=float, default=2.0)
    for p in (s, r):
        p.add_argument("--thresholds", type=number_list, default=[], help="For example --thresholds=-0.1,0.2")
    args = parser.parse_args()
    try:
        if args.command == "read":
            with open(args.file, encoding="utf-8-sig", newline="") as handle:
                if args.column:
                    values = [float(row[args.column]) for row in csv.DictReader(handle)]
                else:
                    values = [float(line) for line in handle if line.strip()]
            if any(not math.isfinite(v) for v in values):
                raise ValueError("the file holds NaN or infinite values")
            report = describe(values, args.thresholds)
        elif args.command == "chunks":
            if args.chunk < 1 or args.octaves < 1:
                raise ValueError("chunk and octaves must be positive")
            coords = [(x, y) for y in range(-1, 2) for x in range(-1, 2)]
            shuffled = random.Random(args.seed).sample(coords, len(coords))
            first = {key: chunk(args, *key) for key in coords}
            second = {key: chunk(args, *key) for key in shuffled}
            report = {"chunks": len(coords), "identical_in_any_order": first == second}
        else:
            if min(args.size, args.octaves) < 1 or args.world <= 0 or args.frequency <= 0:
                raise ValueError("size, octaves, world and frequency must be positive")
            step = args.world / args.size
            shape = SHAPES[args.shape]
            values = [shape(fbm(args.seed, x * step * args.frequency, y * step * args.frequency,
                                args.octaves, args.gain, args.lacunarity), args.power)
                      for y in range(args.size) for x in range(args.size)]
            report = describe(values, args.thresholds)
            report["feature_size_world_units"] = round(1 / args.frequency, 2)
            report["features_across_sampled_area"] = round(args.world * args.frequency, 1)
    except KeyError as exc:
        print(f"error: column {exc} not found", file=sys.stderr)
        return 2
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0 if report.get("identical_in_any_order", True) and not report.get("empty_ranges") else 1


if __name__ == "__main__":
    sys.exit(main())
