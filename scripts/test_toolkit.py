#!/usr/bin/env python3
"""
Offline tests for the toolkit. Image tests are skipped when numpy or matplotlib is missing.

  python scripts/test_toolkit.py
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS, TOOLS = ROOT / "scripts", ROOT / "tools"
sys.path.insert(0, str(SCRIPTS))
sys.dont_write_bytecode = True

import biome_predictor  # noqa: E402
import dungeon_layout  # noqa: E402
import map_realism_audit  # noqa: E402
import noise_probe  # noqa: E402
import plate_graph_check  # noqa: E402
import site_sampler  # noqa: E402
import tectonic_roller  # noqa: E402
import validate_toolkit  # noqa: E402
import wfc_solver  # noqa: E402
import worldgen_config_check  # noqa: E402

HAS_IMAGING = all(importlib.util.find_spec(m) for m in ("numpy", "matplotlib"))
IMAGING = {"planet_generator.py", "circulation_diagram.py", "map_grid.py", "relief_prototype.py", "atlas_palette.py"}
DOCS = [ROOT / "SKILL.md", ROOT / "README.md", *sorted((ROOT / "agents").glob("*.md")), *sorted((ROOT / "references").glob("*.md"))]


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-B", "-X", "utf8", str(SCRIPTS / args[0]), *args[1:]], cwd=ROOT,
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def load(name: str):
    return json.loads((TOOLS / name).read_text(encoding="utf-8"))


class Layout(unittest.TestCase):
    def test_validator(self):
        self.assertEqual(validate_toolkit.check(ROOT, allow_temp=True), [])

    def test_agents_match_schema(self):
        schema = load("world-finding.schema.json")
        names = {p.stem for p in (ROOT / "agents").glob("*.md")} - {"world-report-synthesizer"}
        self.assertEqual(names, set(schema["properties"]["agent"]["enum"]))
        pattern = re.compile(schema["properties"]["findings"]["items"]["properties"]["id"]["pattern"])
        seen = set()
        for name in names:
            text = (ROOT / "agents" / f"{name}.md").read_text(encoding="utf-8")
            first_id = re.search(r"IDs from `([A-Z]+-001)`", text).group(1)
            self.assertRegex(first_id, pattern)
            self.assertIn(f'`agent: "{name}"`', text)
            seen.add(first_id)
        self.assertEqual(len(seen), len(names))

    def test_agent_front_matter_paths_exist(self):
        for p in (ROOT / "agents").glob("*.md"):
            front = p.read_text(encoding="utf-8").split("---")[1]
            for path in re.findall(r"^  - (\S+)$", front, flags=re.M):
                self.assertTrue((ROOT / path).is_file(), f"{p.name}: {path}")

    def test_every_file_is_reachable(self):
        docs = re.sub(r"```text.*?```", "", "\n".join(p.read_text(encoding="utf-8") for p in DOCS), flags=re.S)
        for folder in ("references", "scripts", "tools"):
            for p in (ROOT / folder).iterdir():
                if p.is_file():
                    self.assertIn(p.name, docs)

    def test_documented_paths_exist(self):
        for md in DOCS:
            for path in re.findall(r"(?:scripts|tools)/[\w-]+(?:\.[\w-]+)*\.(?:py|json|md)", md.read_text(encoding="utf-8")):
                self.assertTrue((ROOT / path).is_file(), f"{md.name}: {path}")

    def test_no_em_dash(self):
        for p in [*DOCS, *TOOLS.iterdir(), *SCRIPTS.glob("*.py")]:
            self.assertNotIn("\u2014", p.read_text(encoding="utf-8"), p.name)


class Commands(unittest.TestCase):
    def test_help(self):
        for p in sorted(SCRIPTS.glob("*.py")):
            if p.name == "test_toolkit.py" or (p.name in IMAGING and not HAS_IMAGING):
                continue
            with self.subTest(p.name):
                r = run(p.name, "--help")
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertIn("usage", r.stdout)

    def test_documented_commands(self):
        """Every command in the docs without a placeholder runs. The audit example exits with 1 on purpose."""
        commands = set()
        for md in DOCS:
            for block in re.findall(r"```(?:bash|powershell)\n(.*?)```", md.read_text(encoding="utf-8"), flags=re.S):
                commands.update(line for line in block.splitlines() if line.startswith("python scripts/"))
        self.assertGreater(len(commands), 20)
        with tempfile.TemporaryDirectory() as tmp:
            for line in sorted(commands):
                args = [a.strip('"') for a in re.findall(r'"[^"]*"|\S+', line)][1:]
                name = args[0].removeprefix("scripts/")
                if "<" in line or name == "test_toolkit.py" or "altitude.csv" in line or (name in IMAGING and not HAS_IMAGING):
                    continue
                for i, a in enumerate(args):
                    if a in ("--output", "--output-dir"):
                        args[i + 1] = str(Path(tmp) / args[i + 1])
                if "--seeds" in args:
                    args[args.index("--seeds") + 1] = "20"
                with self.subTest(line):
                    r = run(name, *args[1:])
                    self.assertEqual(r.returncode, 1 if "--fail-under" in line else 0, r.stdout[-400:] + r.stderr[-400:])


class Noise(unittest.TestCase):
    def test_range_and_repeatability(self):
        values = [noise_probe.fbm(5, x * 0.137, y * 0.137, 4, 0.5, 2.0) for x in range(80) for y in range(80)]
        self.assertTrue(-1 <= min(values) < -0.3 and 0.3 < max(values) <= 1)
        self.assertEqual(noise_probe.fbm(5, 1.3, -2.7, 4, 0.5, 2.0), noise_probe.fbm(5, 1.3, -2.7, 4, 0.5, 2.0))
        self.assertNotEqual(noise_probe.fbm(5, 1.3, -2.7, 4, 0.5, 2.0), noise_probe.fbm(6, 1.3, -2.7, 4, 0.5, 2.0))

    def test_noise_is_continuous(self):
        for x in (-3.0, 0.0, 7.0):
            self.assertAlmostEqual(noise_probe.gradient_noise(1, x - 1e-6, 0.4), noise_probe.gradient_noise(1, x + 1e-6, 0.4), places=4)

    def test_empty_threshold_range_fails(self):
        self.assertEqual(run("noise_probe.py", "sample", "--size", "40", "--thresholds=0.95").returncode, 1)

    def test_read_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "v.csv"
            path.write_text("x,value\n0,0.1\n1,0.5\n2,0.9\n", encoding="utf-8")
            r = run("noise_probe.py", "read", str(path), "--column", "value", "--thresholds=0.4")
            self.assertEqual(json.loads(r.stdout)["shares"][1]["share"], 0.6667)
            path.write_text("x,value\n0,nan\n", encoding="utf-8")
            self.assertEqual(run("noise_probe.py", "read", str(path), "--column", "value").returncode, 2)


class Layouts(unittest.TestCase):
    def test_layouts_are_connected(self):
        for seed in range(40):
            for layout in (dungeon_layout.make_rooms(seed, 20, 0.05), dungeon_layout.make_caves(seed, 60, 30, 0.45, 5),
                           dungeon_layout.make_walker(seed, 5, 4)):
                floor = dungeon_layout.floor_cells(layout["grid"])
                self.assertEqual(len(dungeon_layout.flood(layout["grid"], floor[0])), len(floor), seed)

    def test_rooms_keep_apart_and_have_roles(self):
        for seed in range(20):
            rooms = dungeon_layout.make_rooms(seed, 24, 0.05)["rooms"]
            for i, a in enumerate(rooms):
                for b in rooms[i + 1:]:
                    apart = a["x"] + a["w"] <= b["x"] or b["x"] + b["w"] <= a["x"] or a["y"] + a["h"] <= b["y"] or b["y"] + b["h"] <= a["y"]
                    self.assertTrue(apart, seed)
            boss = next(r for r in rooms if r["role"] == "boss")
            self.assertEqual(boss["distance_from_entrance"], max(r["distance_from_entrance"] for r in rooms))

    def test_walker_reaches_the_bottom(self):
        for seed in range(50):
            path = dungeon_layout.make_walker(seed, 5, 4)["path"]
            self.assertEqual((path[0]["row"], path[-1]["row"]), (0, 3))
            self.assertEqual(len({(c["column"], c["row"]) for c in path}), len(path))

    def test_same_seed_same_layout(self):
        self.assertEqual(dungeon_layout.make_rooms(9, 24, 0.1), dungeon_layout.make_rooms(9, 24, 0.1))


class WaveFunctionCollapse(unittest.TestCase):
    def test_rules_hold(self):
        for name in ("example-wfc-dungeon-ruleset.json", "example-wfc-island-ruleset.json"):
            rules = wfc_solver.Ruleset(load(name))
            sockets = {(m["id"], m["turn"]): m["sockets"] for m in rules.modules}
            for seed in range(12):
                result = wfc_solver.solve(rules, 12, 9, seed)
                cells = [sockets[(c["module"], c["turn"])] for c in result["cells"]]
                for y in range(9):
                    for x in range(12):
                        here = cells[y * 12 + x]
                        east = cells[y * 12 + x + 1]["w"] if x < 11 else rules.edge_socket
                        south = cells[(y + 1) * 12 + x]["n"] if y < 8 else rules.edge_socket
                        self.assertIn((here["e"], east), rules.pairs)
                        self.assertIn((here["s"], south), rules.pairs)
                self.assertEqual(result, wfc_solver.solve(rules, 12, 9, seed))

    def test_pin_is_kept(self):
        rules = wfc_solver.Ruleset(load("example-wfc-island-ruleset.json"))
        self.assertEqual(wfc_solver.solve(rules, 20, 12, 4)["cells"][6 * 20 + 10]["module"], "forest")

    def test_rotation_shares_the_weight(self):
        rules = wfc_solver.Ruleset(load("example-wfc-dungeon-ruleset.json"))
        self.assertAlmostEqual(sum(m["weight"] for m in rules.modules if m["id"] == "hall_corner"), 2.0)

    def test_bad_rulesets(self):
        with self.assertRaises(wfc_solver.RulesetError):
            wfc_solver.Ruleset({"modules": [{"id": "a", "sockets": {"n": "x", "e": "x", "s": "x", "w": "x"}}], "socket_pairs": []})
        impossible = wfc_solver.Ruleset({"modules": [{"id": "a", "sockets": {"n": "x", "e": "x", "s": "y", "w": "x"}}],
                                         "socket_pairs": [["x", "x"], ["y", "y"]]})
        self.assertIsNone(wfc_solver.solve(impossible, 3, 3, 1, attempts=3))


class Sites(unittest.TestCase):
    def test_spacing_holds(self):
        for seed in range(30):
            sites = site_sampler.grid_sites(seed, "town", 5, 100, 20, 1.0)
            self.assertGreaterEqual(site_sampler.closest_pair(sites), 39.98)

    def test_sector_does_not_depend_on_the_area(self):
        small = site_sampler.grid_sites(3, "town", 1, 100, 20, 0.7)
        large = site_sampler.grid_sites(3, "town", 4, 100, 20, 0.7)
        self.assertTrue(all(s in large for s in small))


class Config(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(worldgen_config_check.check_config(load("example-worldgen-config.json"))["errors"], [])

    def test_mistakes_are_found(self):
        config = load("example-worldgen-config.json")
        config["noises"]["moisture"]["salt"] = "temperature"
        config["noises"]["altitude"]["thresholds"]["sea_level"] = 0.9
        config["tile_weights"]["desert"]["sand"] = 0.8
        config["sites"]["town"]["min_spacing"] = 400
        config["world"]["view_distance"] = 500
        config["biome_table"]["rows"][1].pop()
        config["population_order"].reverse()
        self.assertEqual(len(worldgen_config_check.check_config(config)["errors"]), 7)


class WorldScience(unittest.TestCase):
    def test_biomes_of_known_places(self):
        for latitude, expected in ((2, "Tropical Rainforest"), (51, "Temperate Broadleaf Forest"), (64, "Taiga / Boreal Forest"), (84, "Polar Desert")):
            self.assertEqual(biome_predictor.predict_biome(latitude, 50, 100, "none")["predicted_biome"], expected)

    def test_junctions(self):
        graph = load("example-plate-graph.json")
        self.assertTrue(plate_graph_check.validate_plate_graph(graph)["valid"])
        hub = graph["nodes"][0]["id"]
        graph["nodes"] += [{"id": f"extra{i}", "x": 0.4 + i / 50, "y": 0.5} for i in range(4)]
        graph["edges"] += [{"from": hub, "to": f"extra{i}"} for i in range(4)]
        self.assertFalse(plate_graph_check.validate_plate_graph(graph)["valid"])

    def test_roller_plate_count(self):
        for plates in (2, 5, 20):
            self.assertEqual(len(tectonic_roller.generate_tectonic_roll(plates, 0.95, "d12", False, 1)["plates"]), plates)
        self.assertEqual(run("tectonic_roller.py", "--plates", "1").returncode, 2)

    def river(self, nodes, edges):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "r.json"
            path.write_text(json.dumps({"nodes": nodes, "edges": edges}), encoding="utf-8")
            return json.loads(run("world_climate.py", "river-trace", "--input", str(path)).stdout)

    def test_river_rules(self):
        source, sea = {"id": "a", "elevation_m": 900, "type": "source"}, {"id": "c", "elevation_m": 0, "type": "mouth"}
        lake = {"id": "b", "elevation_m": 300, "type": "lake"}
        good = self.river([source, lake, sea], [{"from": "a", "to": "b"}, {"from": "b", "to": "c"}])
        self.assertTrue(good["valid"], good)
        self.assertFalse(self.river([source, sea], [{"from": "c", "to": "a"}])["valid"])
        second = {"id": "d", "elevation_m": 0, "type": "mouth"}
        two = self.river([source, lake, sea, second], [{"from": "a", "to": "b"}, {"from": "b", "to": "c"}, {"from": "b", "to": "d"}])
        self.assertIn("outflows", " ".join(two["errors"]))
        flat = [{"id": i, "elevation_m": 10, "type": "confluence"} for i in "xyz"]
        loop = self.river(flat, [{"from": "x", "to": "y"}, {"from": "y", "to": "z"}, {"from": "z", "to": "x"}])
        self.assertFalse(loop["valid"])
        self.assertFalse(self.river([{"id": "a", "type": "source"}, sea], [{"from": "a", "to": "c"}])["valid"])

    def test_gyres_turn_like_on_earth(self):
        gyres = json.loads(run("world_climate.py", "currents", "--cells", "3").stdout)["gyres"]
        self.assertEqual([(g["latitude_span_deg"], g["nh_rotation"]) for g in gyres],
                         [([15.0, 45.0], "clockwise"), ([45.0, 75.0], "counterclockwise")])

    def test_koppen(self):
        code = lambda *a: json.loads(run("world_climate.py", "koppen", *a).stdout)
        self.assertIn("Csa", json.dumps(code("--lat", "38", "--current", "cold")))
        self.assertIn("BWh", json.dumps(code("--lat", "22", "--current", "cold", "--wind", "offshore", "--rain-shadow")))

    def test_map_audit_finds_the_planted_mistakes(self):
        report = map_realism_audit.validate_map(load("example-map-spec.json"))
        self.assertGreaterEqual(len(report["issues"]), 8)


HAS_TILE_TOOLS = all(importlib.util.find_spec(m) for m in ("numpy", "PIL", "scipy"))


@unittest.skipUnless(HAS_TILE_TOOLS, "numpy, Pillow and scipy are needed")
class TileAndLevelTools(unittest.TestCase):
    def run_in(self, folder: str, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-B", "-X", "utf8", str(SCRIPTS / args[0]), *args[1:]], cwd=folder,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")

    def test_wang_selftest(self):
        result = run("wang_tiles.py", "verify", "--selftest", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_shadowcasting_verify(self):
        result = run("shadowcasting.py", "verify", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_water_verify(self):
        result = run("water_shorelines.py", "verify", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_level_demo_writes_into_working_folder(self):
        with tempfile.TemporaryDirectory() as folder:
            result = self.run_in(folder, "level_pipeline.py", "demo")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(folder) / "out" / "levels" / "dungeon_ruins_01.json").is_file())
            result = self.run_in(folder, "micro_engine.py", "build")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(folder) / "out" / "levels" / "forge_micro_studio.html").is_file())


@unittest.skipUnless(HAS_IMAGING, "numpy or matplotlib is not installed")
class Planet(unittest.TestCase):
    def test_water_share_is_weighted_by_area(self):
        import numpy as np
        import planet_generator
        arrays, meta = planet_generator.generate_planet(120, 60, 8, 10, 0.6, 23.5, 1.0, 7)
        self.assertAlmostEqual(meta["actual_ocean_ratio"], 0.6, delta=0.03)
        again, _ = planet_generator.generate_planet(120, 60, 8, 10, 0.6, 23.5, 1.0, 7)
        self.assertTrue(all(np.array_equal(arrays[k], again[k]) for k in arrays))


if __name__ == "__main__":
    unittest.main()
