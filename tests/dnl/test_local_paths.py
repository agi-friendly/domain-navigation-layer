from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[2]
TOOLS = REPO_ROOT / "scripts" / "dnl"
sys.path.insert(0, str(TOOLS))

from dnl_config import DnlConfigError, load_dnl_config
from local_paths import LocalPathError, absolute_binding_kind, native_binding_path, read_bindings, resolve_local_path
from repository_identity import IdentityError, normalize_remote_url, read_local_git


class LocalPathsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.binding = self.root / "PATHS.json"
        self.repo = self.root / "sample-checkout"
        self.repo.mkdir()
        self.config = self.root / "dnl-config.toml"
        self.config.write_text('[paths.external.sample]\nremote_url = "https://example.invalid/team/sample.git"\n', encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def write(self, data):
        self.binding.write_text(json.dumps(data), encoding="utf-8")

    def resolve(self, expression):
        return resolve_local_path(load_dnl_config(self.root), expression)

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args],
                              check=True, text=True, capture_output=True).stdout

    def test_missing_map_leaves_logical_tools_available(self):
        config = load_dnl_config(self.root)
        self.assertIn("sample", config.external_paths)
        with self.assertRaisesRegex(LocalPathError, "No local"):
            self.resolve("{@sample}")
        self.write({"sample": None})
        with self.assertRaisesRegex(LocalPathError, "No configured"):
            self.resolve("{@sample}")

    def test_strict_json_schema(self):
        invalid = ('[]', '{"sample": 7}', '{"sample": ""}', '{"bad key": null}',
                   '{"sample": "relative"}', '{"sample": "/tmp/../bad"}',
                   '{"sample": "C:relative"}', '{"sample": "C:/temp/file:stream"}',
                   '{"sample": null, "sample": null}', '{')
        for raw in invalid:
            with self.subTest(raw=raw), self.assertRaises(LocalPathError):
                self.binding.write_text(raw, encoding="utf-8")
                read_bindings(self.binding)

    def test_platform_lexical_rejection_before_filesystem_probe(self):
        for value in ("//server/share", r"/\server/share", r"\/server/share",
                      r"\\server\share", r"\\?\C:\directory"):
            with self.subTest(value=value):
                self.assertIsNone(absolute_binding_kind(value))
                self.write({"sample": value})
                with self.assertRaises(LocalPathError):
                    read_bindings(self.binding)
                for windows in (False, True):
                    with self.assertRaises(LocalPathError):
                        native_binding_path(value, windows=windows)
        self.assertEqual(absolute_binding_kind("/home/example/work"), "posix")
        self.assertEqual(absolute_binding_kind("C:/Users/example/work"), "windows")
        for value, windows in (("/home/example/work", True), ("C:/Users/example/work", False)):
            with patch("local_paths.Path") as path_constructor:
                with self.assertRaises(LocalPathError):
                    native_binding_path(value, windows=windows)
                path_constructor.assert_not_called()

    def test_local_convenience_and_no_internal_override(self):
        child = self.repo / "src"
        child.mkdir()
        self.write({"convenience": str(self.repo), "dnl-root": str(self.repo)})
        self.assertEqual(self.resolve("{@convenience}/src"), child.resolve())
        with self.assertRaisesRegex(LocalPathError, "Internal"):
            self.resolve("{@dnl-root}")
        for raw in ("{@convenience}/../outside", "{@convenience}/C:/other"):
            with self.assertRaises(LocalPathError):
                self.resolve(raw)
        with self.assertRaisesRegex(LocalPathError, "does not exist"):
            self.resolve("{@convenience}/missing")
        link = self.repo / "outside"
        try:
            link.symlink_to(self.root, target_is_directory=True)
        except OSError:
            self.skipTest("Directory symlinks not available")
        with self.assertRaisesRegex(LocalPathError, "outside"):
            self.resolve("{@convenience}/outside")

    def test_origin_and_exact_worktree_binding(self):
        self.git("init")
        self.git("config", "user.name", "Synthetic Test")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("remote", "add", "origin", "git@example.invalid:team/sample.git")
        self.git("commit", "--allow-empty", "-m", "Synthetic root")
        linked = self.root / "sample-linked"
        self.git("worktree", "add", "-b", "fixture-branch", str(linked))
        self.write({"sample": str(linked)})
        self.assertEqual(self.resolve("{@sample}"), linked.resolve())
        result = subprocess.run([sys.executable, "-B", str(TOOLS / "paths.py"),
                                 "--root", str(self.root), "{@sample}"],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(result.stdout.strip()), linked.resolve())
        # No alternative checkout search on a missing path.
        self.write({"sample": str(self.root / "missing")})
        with self.assertRaises(LocalPathError):
            self.resolve("{@sample}")
        child = self.repo / "child"
        child.mkdir()
        self.write({"sample": str(child)})
        with self.assertRaisesRegex(LocalPathError, "exact checkout root"):
            self.resolve("{@sample}")
        self.write({"sample": str(self.repo)})
        self.git("remote", "set-url", "origin", "https://example.invalid/team/different")
        with self.assertRaisesRegex(LocalPathError, "does not match"):
            self.resolve("{@sample}")
        self.git("remote", "add", "upstream", "git@example.invalid:team/sample.git")
        self.write({"sample": str(linked)})
        with self.assertRaisesRegex(LocalPathError, "possible fork"):
            self.resolve("{@sample}")

    def test_matching_upstream_only_explains_the_mismatch(self):
        self.git("init")
        self.git("remote", "add", "origin", "https://example.invalid/contributor/sample")
        self.git("remote", "add", "upstream", "ssh://git@EXAMPLE.invalid:22/team/sample.git")
        self.write({"sample": str(self.repo)})
        result = subprocess.run([sys.executable, "-B", str(TOOLS / "paths.py"),
                                 "--root", str(self.root), "{@sample}"],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("possible fork", result.stderr)
        self.assertIn("Confirm", result.stderr)
        self.assertIn("requires a matching origin", result.stderr)
        self.assertNotIn("example.invalid", result.stderr)
        self.assertNotIn(str(self.root), result.stderr)

    def test_fork_hint_requires_two_unambiguous_local_identities(self):
        official = "https://example.invalid/team/sample.git"
        other = "https://example.invalid/contributor/sample.git"
        invalid = "https://user:dummy@example.invalid/team/sample.git"
        for origins, upstreams in (
            ([], [official]), ([other, official], [official]), ([invalid], [official]),
            ([other], []), ([other], [other]), ([other], [official, official]),
            ([other], [invalid]),
        ):
            with self.subTest(origins=origins, upstreams=upstreams), tempfile.TemporaryDirectory(dir=self.root) as checkout:
                self.git("init", checkout)
                self.write({"sample": checkout})
                for name, urls in (("origin", origins), ("upstream", upstreams)):
                    for url in urls:
                        self.git("-C", checkout, "config", "--add", f"remote.{name}.url", url)
                with self.assertRaises(LocalPathError) as error:
                    self.resolve("{@sample}")
                self.assertNotIn("possible fork", str(error.exception))
                self.assertNotIn("dummy", str(error.exception))
                self.assertNotIn("example.invalid", str(error.exception))

    def test_remote_normalization_and_rejection(self):
        self.assertEqual(normalize_remote_url("git@example.invalid:team/sample.git"),
                         normalize_remote_url("https://EXAMPLE.invalid/team/sample"))
        invalid = ("https://user:dummy@example.invalid/team/sample", "file:///tmp/sample",
                   "https://example.invalid/team/sample?query=dummy",
                   "https://example.invalid/team/../sample", "git@example.invalid:/team/sample",
                   "https://example.invalid//team/sample")
        for remote in invalid:
            with self.subTest(remote=remote), self.assertRaises(IdentityError):
                normalize_remote_url(remote)
        self.config.write_text('[paths.external.sample]\nremote_url = 12\n', encoding="utf-8")
        with self.assertRaises(DnlConfigError):
            load_dnl_config(self.root)

    def test_local_git_is_bounded_and_does_not_inherit_git_state(self):
        with patch.dict(os.environ, {"GIT_DIR": "not-used", "GIT_WORK_TREE": "not-used"}):
            with patch("repository_identity.subprocess.run") as run:
                run.return_value = subprocess.CompletedProcess([], 0, stdout="fixture\n")
                self.assertEqual(read_local_git(self.repo, "rev-parse", "--show-toplevel"), ["fixture"])
                options = run.call_args.kwargs
                self.assertNotIn("GIT_DIR", options["env"])
                self.assertNotIn("GIT_WORK_TREE", options["env"])
                self.assertEqual(options["timeout"], 5)


if __name__ == "__main__":
    unittest.main()
