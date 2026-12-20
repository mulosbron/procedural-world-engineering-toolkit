#!/usr/bin/env python3
"""worldgen_config_check.py: check generator parameters written down as JSON.

Covers the mistakes that are cheap to find on paper: shared noise salts, thresholds outside a
noise range, tile weights that leave gaps, biome tables with holes, chunks smaller than the view,
site margins that break the promised spacing, and a population order that overwrites structures.
Every section is optional; absent sections are listed under not_checked. See
tools/example-worldgen-config.json for the format.
"""

import argparse
import json
import sys
from pathlib import Path

ORDER = ["carve", "structures", "decorations", "resources"]


def check_config(config: dict) -> dict:
    errors, warnings, skipped = [], [], []

    def section(name: str):
        value = config.get(name)
        if not value:
            skipped.append(name)
        return value

    if section("world"):
        world = config["world"]
        seed = world.get("master_seed")
        if not isinstance(seed, int) or isinstance(seed, bool):
            errors.append("world.master_seed must be a fixed integer while the generator is being tuned.")
        elif not -(2 ** 63) <= seed < 2 ** 64:
            errors.append("world.master_seed does not fit in 64 bits.")
        if world.get("model") == "chunked":
            if not world.get("chunk_size"):
                errors.append("world.chunk_size is missing for a chunked world.")
            elif world.get("load_radius_chunks") is not None and world.get("view_distance"):
                loaded = world["chunk_size"] * world["load_radius_chunks"]
                if loaded < world["view_distance"]:
                    errors.append(f"Chunks load {loaded} units out but the view reaches {world['view_distance']}: "
                                  "players will see terrain appear.")
            if world.get("persistence") not in ("delta", "full", "none"):
                warnings.append("world.persistence should say delta, full or none.")

    noises = section("noises") or {}
    salts = {}
    for name, noise in noises.items():
        salt = noise.get("salt")
        if not salt:
            errors.append(f"noise '{name}' has no salt.")
        elif salt in salts:
            errors.append(f"noises '{salts[salt]}' and '{name}' share the salt '{salt}' and will look alike.")
        else:
            salts[salt] = name
        if noise.get("frequency", 0) <= 0:
            errors.append(f"noise '{name}' needs a frequency above 0.")
        span = noise.get("measured_range")
        if not span:
            warnings.append(f"noise '{name}' has no measured_range, so its thresholds cannot be checked.")
            continue
        for label, value in noise.get("thresholds", {}).items():
            if not span[0] < value < span[1]:
                errors.append(f"threshold '{label}' = {value} of noise '{name}' lies outside the measured range {span}: "
                              "it never triggers or always does.")

    for biome, tiles in (section("tile_weights") or {}).items():
        total = sum(tiles.values())
        if abs(total - 1) > 1e-6:
            errors.append(f"tile weights of '{biome}' add up to {round(total, 6)}, not 1.")
        if min(tiles.values(), default=0) < 0:
            errors.append(f"tile weights of '{biome}' include a negative value.")

    for biome, objects in (section("object_chances") or {}).items():
        for name, chance in objects.items():
            if not 0 <= chance <= 1:
                errors.append(f"chance of '{name}' in '{biome}' must lie between 0 and 1.")
            elif chance > 0.03:
                warnings.append(f"'{name}' in '{biome}' appears on {chance:.0%} of tiles; above 3% reads as dense cover.")

    table = section("biome_table")
    if table:
        rows = table.get("rows", [])
        columns = len(table.get("moisture_steps", []))
        if len(rows) != len(table.get("temperature_steps", [])):
            errors.append("biome_table needs one row per temperature step.")
        for number, row in enumerate(rows):
            if len(row) != columns or not all(row):
                errors.append(f"biome_table row {number} must name a biome for each of the {columns} moisture steps.")

    for name, share in (section("biome_shares") or {}).items():
        if share < 0.01 or share > 0.6:
            warnings.append(f"biome '{name}' covers {share:.1%} of the sample; check whether that is intended.")

    for name, site in (section("sites") or {}).items():
        size, margin = site.get("sector_size", 0), site.get("margin", 0)
        if not 0 <= margin < size / 2:
            errors.append(f"site '{name}' needs a margin below half its sector size.")
        elif site.get("min_spacing", 0) > 2 * margin:
            errors.append(f"site '{name}' promises {site['min_spacing']} units of spacing, but a margin of {margin} "
                          f"guarantees only {2 * margin}.")

    order = section("population_order")
    if order:
        known = [step for step in order if step in ORDER]
        if known != sorted(known, key=ORDER.index):
            errors.append(f"population_order runs {known}; keep the order {ORDER}.")

    return {"ok": not errors, "errors": errors, "warnings": warnings, "not_checked": skipped}


def main() -> int:
    parser = argparse.ArgumentParser(description="Check world generation parameters in a JSON file.")
    parser.add_argument("config", help="Configuration JSON file")
    args = parser.parse_args()
    try:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
        if not isinstance(config, dict):
            raise ValueError("the file must hold a JSON object")
        report = check_config(config)
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
