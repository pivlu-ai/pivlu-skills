import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import plistlib
import re
import struct
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from urllib.error import HTTPError



def release_files(root):
    for path in sorted(root.rglob("*")):
        if any(part in {".git", "__pycache__"} for part in path.relative_to(root).parts):
            continue
        if path.is_symlink() or path.is_file():
            yield path

ROOT = Path(__file__).resolve().parents[1]
STYLES = ROOT / "styles"


def load_trial():
    loader = importlib.machinery.SourceFileLoader("pivlu_trial", str(ROOT / "cli/pivlu-trial"))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


class RepositoryTests(unittest.TestCase):
    def test_all_styles_and_full_previews(self):
        index = json.loads((STYLES / "index.json").read_text())
        self.assertEqual(len(index), 255)
        directories = {path.name for path in STYLES.iterdir() if path.is_dir()}
        self.assertEqual(len(directories), 255)
        self.assertEqual({row["slug"] for row in index}, directories)
        table = (STYLES / "INDEX.md").read_text()
        image_dims = {"web.webp": (640, 400)}
        image_dims.update({f"screen-{i}.webp": (320, 692) for i in range(1, 5)})
        for row in index:
            slug = row["slug"]
            with self.subTest(slug=slug):
                self.assertRegex(slug, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertEqual(set(row), {"slug", "name_zh", "name_en", "category", "mode", "palette"})
                palette = row["palette"]
                self.assertEqual(set(palette), {
                    "background", "surface", "text", "muted", "accent", "secondary", "border", "on_accent"
                })
                for color in palette.values():
                    self.assertRegex(color, r"^#[0-9A-Fa-f]{6}$")
                self.assertIn(f"]({slug}/DESIGN.md)", table)
                design = (STYLES / slug / "DESIGN.md").read_text()
                self.assertIn(f"`{slug}`", design)
                self.assertIn("组件", design)
                self.assertIn("色板", design)
                self.assertIn("Web / SaaS", design)
                self.assertGreater(len(design), 1200)
                self.assertEqual({p.name for p in (STYLES / slug).iterdir()}, {"DESIGN.md", *image_dims})
                for name, dimensions in image_dims.items():
                    path = STYLES / slug / name
                    data = path.read_bytes()
                    self.assertEqual(data[:4], b"RIFF")
                    self.assertEqual(struct.unpack_from("<I", data, 4)[0], len(data) - 8)
                    self.assertEqual(data[8:16], b"WEBPVP8 ")
                    self.assertEqual(data[23:26], b"\x9d\x01\x2a")
                    self.assertEqual(tuple(size & 0x3fff for size in struct.unpack_from("<HH", data, 26)),
                                     dimensions)
                    self.assertIn(f"]({slug}/{name})", table)
        self.assertLess(sum(p.stat().st_size for p in STYLES.rglob("*") if p.is_file()), 50_000_000)

    def test_heroes_and_galleries(self):
        for name in ("en", "zh"):
            data = (ROOT / f"assets/hero-{name}.png").read_bytes()
            self.assertEqual(data[12:16], b"IHDR")
            self.assertEqual(struct.unpack_from(">II", data, 16), (1280, 640))
        for name in ("README.md", "README.zh-CN.md"):
            s = (ROOT / name).read_text()
            images = re.findall(r"!\[[^\]]+\]\((assets/[a-z0-9-]+\.webp)\)", s)
            self.assertEqual(len(set(images)), 8)
            for image in images:
                self.assertTrue((ROOT / image).is_file())

    def test_configs_parse(self):
        parsed = {}
        for path in release_files(ROOT):
            if path.suffix == ".json":
                parsed[path.relative_to(ROOT).as_posix()] = json.loads(path.read_text())
            if path.suffix == ".toml":
                with path.open("rb") as source:
                    parsed[path.relative_to(ROOT).as_posix()] = tomllib.load(source)
        self.assertEqual(parsed[".mcp.json"]["mcpServers"]["pivlu"]["url"], "https://pivlu.com/mcp")
        self.assertEqual(parsed["server.json"]["version"], "1.2.0")
        self.assertTrue(parsed["server.json"]["$schema"].endswith("/2025-12-11/server.schema.json"))
        self.assertEqual(parsed["configs/codex-config.toml"]["mcp_servers"]["pivlu"]["url"],
                         "https://pivlu.com/mcp")
        self.assertEqual(len(list((ROOT / "configs").iterdir())), 10)

    def test_skill_frontmatter_and_references(self):
        skill = ROOT / "skills/pivlu/SKILL.md"
        frontmatter = re.match(r'\A---\nname: pivlu\ndescription: ("[^\n]+")\n---\n',
                               skill.read_text())
        self.assertIsNotNone(frontmatter)
        description = json.loads(frontmatter.group(1))
        self.assertRegex(description, r"[a-zA-Z]{4,}")
        self.assertRegex(description, r"[\u3400-\u9fff]{4,}")
        self.assertLessEqual(len(description), 1024)
        for name in ("market", "design", "pricing", "preflight", "clients"):
            path = skill.parent / f"references/{name}.md"
            self.assertIn(f"](references/{name}.md)", skill.read_text())
            self.assertGreater(len(path.read_text()), 1000)

    def test_preflight_detects_privacy_blocker_and_accepts_manifest(self):
        cli = ROOT / "cli/pivlu-preflight"
        self.assertTrue(os.access(cli, os.X_OK))
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            (project / "App.xcodeproj").mkdir()
            (project / "App.xcodeproj/project.pbxproj").write_text(
                "SDKROOT = iphoneos;\nPRODUCT_BUNDLE_IDENTIFIER = org.example.timer;\n"
            )
            (project / "Settings.swift").write_text(
                'import Foundation\nlet hours = UserDefaults.standard.integer(forKey: "hours")\n'
            )
            command = [sys.executable, str(cli), directory, "--format", "json", "--lang", "en"]
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 2, run.stderr)
            state = json.loads(run.stdout)
            self.assertIn("ios", state["frameworks"])
            self.assertTrue(any(f["id"] == "IOS-PRIVACY-01" and f["file"] == "Settings.swift"
                                for f in state["findings"]))
            (project / "PrivacyInfo.xcprivacy").write_bytes(plistlib.dumps({
                "NSPrivacyAccessedAPITypes": [{
                    "NSPrivacyAccessedAPIType": "NSPrivacyAccessedAPICategoryUserDefaults",
                    "NSPrivacyAccessedAPITypeReasons": ["CA92.1"],
                }],
            }))
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr + run.stdout)
            self.assertFalse(any(f["id"] == "IOS-PRIVACY-01" for f in json.loads(run.stdout)["findings"]))

    def test_trial_request_and_response_offline(self):
        trial = load_trial()
        self.assertTrue(os.access(ROOT / "cli/pivlu-trial", os.X_OK))
        test = self

        class Opener:
            def open(self, request, timeout):
                test.assertEqual(request.full_url, "https://pivlu.com/mcp/trial/call")
                test.assertEqual(request.get_method(), "POST")
                test.assertEqual(request.get_header("Content-type"), "application/json")
                test.assertGreater(timeout, 0)
                test.assertEqual(json.loads(request.data), {
                    "tool": "hot", "args": {"cc": "jp", "lang": "zh", "limit": 2},
                })
                return io.BytesIO(b'{"tool":"hot","result":{"rows":[]},"remaining":2}')

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = trial.main(["hot", "--args", '{"cc":"jp"}', "--lang", "zh", "--limit", "2"], Opener())
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())["remaining"], 2)

    def test_trial_quota_and_invalid_input_offline(self):
        trial = load_trial()

        class Opener:
            def open(self, request, timeout):
                raise HTTPError(request.full_url, 429, "Too Many Requests", {"Retry-After": "120"}, None)

        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            self.assertEqual(trial.main(["apps"], Opener()), 1)
            self.assertIn("Retry-After: 120", output.getvalue())
            with self.assertRaises(SystemExit) as result:
                trial.main(["apps", "--limit", "11"], Opener())
            self.assertEqual(result.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
