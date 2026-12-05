import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import family_web  # noqa: E402

ADHSDK_SHA = "a" * 40
INTEGRATIONS_SHA = "b" * 40


class FakeRun:
    """Stands in for subprocess.run: pnpm steps return `pnpm_exit` (or raise
    `pnpm_error`); `git ls-tree` returns a gitlink line per repo."""

    def __init__(self, root, pnpm_exit=0, pnpm_error=None, shas=None):
        self.root = root
        self.pnpm_exit = pnpm_exit
        self.pnpm_error = pnpm_error
        self.shas = shas or {}
        self.calls = []

    def __call__(self, cmd, **kwargs):
        self.calls.append((cmd, kwargs))
        if cmd[0] == "git":
            sha = self.shas.get(Path(cmd[2]).resolve(), ADHSDK_SHA)
            return subprocess.CompletedProcess(
                cmd, 0, stdout="160000 commit %s\texternal/adhsdk\n" % sha)
        if self.pnpm_error is not None:
            raise self.pnpm_error
        return subprocess.CompletedProcess(cmd, self.pnpm_exit)

    def pnpm_calls(self):
        return [(cmd, kw) for cmd, kw in self.calls if cmd[0] == "pnpm"]


def make_root(with_adhsdk=True, with_integrations=True, single=True):
    root = Path(tempfile.mkdtemp()).resolve()
    (root / "VERSION").write_text("1.2.3\n")
    if with_adhsdk:
        web = root / family_web.ADHSDK_WEB
        web.mkdir(parents=True)
        (web / "package.json").write_text("{}")
        (root / family_web.ADHSDK_DATA).mkdir(parents=True)
    if with_integrations:
        web = root / family_web.INTEGRATIONS_WEB
        web.mkdir(parents=True)
        (web / "package.json").write_text("{}")
        (root / family_web.NESTED).mkdir(parents=True)
        pane_data = root / family_web.PANE_DATA
        pane_data.parent.mkdir(parents=True)
        if single:
            # As the pane's link: does: through the nested path.
            target = root / family_web.NESTED / "packages/web/packages/data"
        else:
            target = root / "elsewhere/data"
            target.mkdir(parents=True)
        pane_data.symlink_to(target)
    return root


def run_main(root, fake, argv=None):
    out = io.StringIO()
    with redirect_stdout(out):
        code = family_web.main(argv or ["--root", str(root)], run=fake)
    return code, json.loads(out.getvalue())


class CommandsTest(unittest.TestCase):
    def test_runs_installs_then_builds_adhsdk_first(self):
        root = make_root()
        fake = FakeRun(root)
        code, report = run_main(root, fake)
        self.assertEqual(code, 0)
        self.assertTrue(report["ok"])
        calls = fake.pnpm_calls()
        install = ["pnpm", "install", "--frozen-lockfile"]
        adhsdk = root / family_web.ADHSDK_WEB
        integrations = root / family_web.INTEGRATIONS_WEB
        self.assertEqual([c for c, _ in calls], [
            install, family_web.build_command(family_web.ADHSDK_PACKAGES),
            install, family_web.build_command(family_web.INTEGRATION_PACKAGES)])
        self.assertEqual([kw["cwd"] for _, kw in calls],
                         [adhsdk, adhsdk, integrations, integrations])
        for _, kw in calls:
            self.assertIs(kw["stdout"], sys.stderr)
        self.assertEqual([s["exit"] for s in report["steps"]], [0, 0, 0, 0])
        self.assertNotIn("error", report)

    def test_adhsdk_build_filters_the_23_packages(self):
        build = family_web.build_command(family_web.ADHSDK_PACKAGES)
        filters = [build[i + 1] for i, a in enumerate(build) if a == "--filter"]
        names = ("adh", "adh-ecosystem-panes", "adh-registries", "adh-registry",
                 "adh-sites", "auth", "authentication", "crud", "dashboards", "data",
                 "ecosystem-config", "ecosystems", "gamification", "games",
                 "knowledgebases", "notebook", "organizations", "personas",
                 "projects", "research", "resource", "teams", "ui")
        self.assertEqual(len(names), 23)
        self.assertEqual(filters, ["@adh-sdk/%s..." % n for n in names])
        self.assertEqual(build[0], "pnpm")
        self.assertEqual(build[-2:], ["run", "build"])

    def test_integrations_build_filters_hub_api_and_pane(self):
        self.assertEqual(
            family_web.build_command(family_web.INTEGRATION_PACKAGES),
            ["pnpm", "--filter", "@adh-integrations/hub-api...",
             "--filter", "@adh-integrations/pane...", "run", "build"])


class MissingSubmoduleTest(unittest.TestCase):
    def test_missing_adhsdk_exits_2(self):
        root = make_root(with_adhsdk=False)
        fake = FakeRun(root)
        code, report = run_main(root, fake)
        self.assertEqual(code, 2)
        self.assertIn("git submodule update --init external/adhsdk", report["error"])
        self.assertEqual(fake.calls, [])
        self.assertFalse((root / family_web.NESTED).is_symlink())

    def test_missing_adhintegrations_exits_2(self):
        root = make_root(with_integrations=False)
        fake = FakeRun(root)
        code, report = run_main(root, fake)
        self.assertEqual(code, 2)
        self.assertIn("git submodule update --init external/adhintegrations",
                      report["error"])
        self.assertEqual(fake.calls, [])


class LinkNestedTest(unittest.TestCase):
    def test_empty_directory_becomes_the_symlink(self):
        root = make_root()
        code, report = run_main(root, FakeRun(root))
        nested = root / family_web.NESTED
        self.assertEqual(code, 0)
        self.assertEqual(report["symlink"], "created")
        self.assertTrue(nested.is_symlink())
        self.assertEqual(os.readlink(nested), "../../adhsdk")
        self.assertEqual(nested.resolve(), (root / "external/adhsdk").resolve())

    def test_missing_path_becomes_the_symlink(self):
        root = make_root()
        (root / family_web.NESTED).rmdir()
        self.assertEqual(family_web.link_nested(root), "created")
        self.assertEqual(os.readlink(root / family_web.NESTED), "../../adhsdk")

    def _git_integrations(self, root):
        family = root / "external/adhintegrations"
        subprocess.run(["git", "init", "-q", str(family)], check=True)
        return family

    def _fetch_setting(self, family):
        r = subprocess.run(["git", "-C", str(family), "config", "--local", "--get",
                            "fetch.recurseSubmodules"], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None

    def test_link_sets_fetch_not_to_recurse_into_the_link(self):
        root = make_root()
        family = self._git_integrations(root)
        self.assertIsNone(self._fetch_setting(family))
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 0)
        self.assertEqual(report["symlink"], "created")
        self.assertEqual(report["fetch_recurse"], "set")
        self.assertEqual(self._fetch_setting(family), "false")

    def test_existing_link_also_gets_the_fetch_setting(self):
        root = make_root()
        family = self._git_integrations(root)
        nested = root / family_web.NESTED
        nested.rmdir()
        nested.symlink_to("../../adhsdk")
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(report["symlink"], "existing")
        self.assertEqual(report["fetch_recurse"], "set")
        self.assertEqual(self._fetch_setting(family), "false")

    def test_a_setting_already_false_is_reported_unchanged(self):
        root = make_root()
        family = self._git_integrations(root)
        run_main(root, FakeRun(root))
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(report["fetch_recurse"], "unchanged")
        self.assertNotIn("warnings", report)

    def test_a_family_that_is_not_a_checkout_is_left_alone(self):
        root = make_root()
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 0)
        self.assertEqual(report["fetch_recurse"], "not a checkout")

    def test_a_config_write_that_fails_is_reported_with_gits_error(self):
        root = make_root()
        family = self._git_integrations(root)
        # Another git holding the config lock: git config exits non-zero.
        (family / ".git" / "config.lock").write_text("")
        err = io.StringIO()
        with redirect_stderr(err):
            code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 0)
        self.assertTrue(report["fetch_recurse"].startswith("failed: "))
        self.assertIn("lock", report["fetch_recurse"])
        self.assertIn("fetch.recurseSubmodules", report["warnings"][0])
        self.assertIn("warning: adhintegrations' fetch.recurseSubmodules", err.getvalue())
        self.assertIsNone(self._fetch_setting(family))

    def _config(self, family, key):
        r = subprocess.run(["git", "-C", str(family), "config", "--local", "--get", key],
                           capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None

    def _checkout_returns(self, root):
        nested = root / family_web.NESTED
        nested.unlink()
        nested.mkdir()
        (nested / ".git").write_text("gitdir: ../../.git/modules/external/adhsdk\n")

    def test_a_checkout_back_at_the_nested_path_unsets_the_switch_this_script_set(self):
        root = make_root()
        family = self._git_integrations(root)
        run_main(root, FakeRun(root))
        self.assertEqual(self._fetch_setting(family), "false")
        self._checkout_returns(root)
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 2)
        self.assertEqual(report["fetch_recurse"], "restored")
        self.assertIn("put back", report["error"])
        self.assertIsNone(self._fetch_setting(family))
        self.assertIsNone(self._config(family, family_web.PREVIOUS_FETCH_RECURSE))

    def test_the_value_the_switch_replaced_is_put_back(self):
        root = make_root()
        family = self._git_integrations(root)
        subprocess.run(["git", "-C", str(family), "config", "fetch.recurseSubmodules",
                        "on-demand"], check=True)
        run_main(root, FakeRun(root))
        self.assertEqual(self._fetch_setting(family), "false")
        self._checkout_returns(root)
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(report["fetch_recurse"], "restored")
        self.assertEqual(self._fetch_setting(family), "on-demand")

    def test_a_switch_this_script_did_not_set_is_left_alone(self):
        root = make_root()
        family = self._git_integrations(root)
        subprocess.run(["git", "-C", str(family), "config", "fetch.recurseSubmodules",
                        "false"], check=True)
        run_main(root, FakeRun(root))
        self._checkout_returns(root)
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 2)
        self.assertNotIn("fetch_recurse", report)
        self.assertEqual(self._fetch_setting(family), "false")

    def test_correct_symlink_is_accepted(self):
        root = make_root()
        nested = root / family_web.NESTED
        nested.rmdir()
        nested.symlink_to("../../adhsdk")
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 0)
        self.assertEqual(report["symlink"], "existing")
        self.assertEqual(os.readlink(nested), "../../adhsdk")

    def test_nested_checkout_is_refused(self):
        root = make_root()
        nested = root / family_web.NESTED
        (nested / ".git").write_text("gitdir: ../../.git/modules/external/adhsdk\n")
        fake = FakeRun(root)
        code, report = run_main(root, fake)
        self.assertEqual(code, 2)
        self.assertIn("git submodule deinit external/adhintegrations/external/adhsdk",
                      report["error"])
        self.assertEqual(fake.calls, [])
        self.assertFalse(nested.is_symlink())
        self.assertTrue((nested / ".git").is_file())

    def test_other_symlink_is_refused(self):
        root = make_root()
        nested = root / family_web.NESTED
        nested.rmdir()
        nested.symlink_to("../../elsewhere")
        fake = FakeRun(root)
        code, report = run_main(root, fake)
        self.assertEqual(code, 2)
        self.assertIn("../../elsewhere", report["error"])
        self.assertEqual(fake.calls, [])

    def test_link_oserror_exits_2_with_json(self):
        root = make_root()
        fake = FakeRun(root)
        with mock.patch.object(Path, "symlink_to",
                               side_effect=PermissionError(13, "Permission denied")):
            code, report = run_main(root, fake)
        self.assertEqual(code, 2)
        self.assertIn("Permission denied", report["error"])
        self.assertIn(str(root / family_web.NESTED), report["error"])
        self.assertEqual(fake.calls, [])


class SingleCopyTest(unittest.TestCase):
    def test_mismatched_realpath_is_not_a_single_copy(self):
        root = make_root(single=False)
        code, report = run_main(root, FakeRun(root))
        self.assertEqual(code, 1)
        self.assertFalse(report["single_copy"])
        self.assertFalse(report["ok"])
        self.assertEqual([s["exit"] for s in report["steps"]], [0, 0, 0, 0])

    def test_matching_realpath_is_a_single_copy(self):
        root = make_root()
        _, report = run_main(root, FakeRun(root))
        self.assertTrue(report["single_copy"])


class FailureTest(unittest.TestCase):
    def test_failing_install_skips_the_builds(self):
        root = make_root()
        fake = FakeRun(root, pnpm_exit=1)
        code, report = run_main(root, fake)
        self.assertEqual(code, 1)
        self.assertFalse(report["ok"])
        self.assertEqual(len(report["steps"]), 1)
        self.assertEqual(report["steps"][0]["cmd"], ["pnpm", "install", "--frozen-lockfile"])
        self.assertEqual(len(fake.pnpm_calls()), 1)

    def test_oserror_is_recorded_with_null_exit(self):
        root = make_root()
        fake = FakeRun(root, pnpm_error=FileNotFoundError(
            2, "No such file or directory", "pnpm"))
        code, report = run_main(root, fake)
        self.assertEqual(code, 1)
        self.assertFalse(report["ok"])
        self.assertIn("pnpm", report["error"])
        self.assertEqual(len(report["steps"]), 1)
        self.assertIsNone(report["steps"][0]["exit"])
        self.assertIn("No such file or directory", report["steps"][0]["error"])
        self.assertEqual(len(fake.pnpm_calls()), 1)

    def test_stderr_without_fileno_is_recorded_with_null_exit(self):
        root = make_root()
        fake = FakeRun(root, pnpm_error=io.UnsupportedOperation("fileno"))
        code, report = run_main(root, fake)
        self.assertEqual(code, 1)
        self.assertIn("fileno", report["error"])
        self.assertIsNone(report["steps"][0]["exit"])


class PinsTest(unittest.TestCase):
    def test_pins_come_from_both_trees(self):
        root = make_root()
        fake = FakeRun(root, shas={
            root: ADHSDK_SHA,
            (root / "external/adhintegrations").resolve(): INTEGRATIONS_SHA})
        err = io.StringIO()
        with redirect_stderr(err):
            code, report = run_main(root, fake)
        self.assertEqual(code, 0)  # informational: a mismatch does not fail the run
        self.assertTrue(report["ok"])
        self.assertEqual(len(report["warnings"]), 1)
        self.assertIn(ADHSDK_SHA, report["warnings"][0])
        self.assertIn(INTEGRATIONS_SHA, report["warnings"][0])
        self.assertEqual(err.getvalue(), "warning: %s\n" % report["warnings"][0])
        self.assertEqual(report["adhsdk_pins"], {
            "adhfeatures": ADHSDK_SHA, "adhintegrations": INTEGRATIONS_SHA,
            "match": False})
        git = [cmd for cmd, _ in fake.calls if cmd[0] == "git"]
        self.assertEqual(git, [
            ["git", "-C", str(root), "ls-tree", "HEAD", "external/adhsdk"],
            ["git", "-C", str(root / "external/adhintegrations"),
             "ls-tree", "HEAD", "external/adhsdk"]])

    def test_equal_pins_match(self):
        root = make_root()
        _, report = run_main(root, FakeRun(root))
        self.assertTrue(report["adhsdk_pins"]["match"])
        self.assertNotIn("warnings", report)


class VersionTest(unittest.TestCase):
    def test_version_prints_the_repo_version(self):
        root = make_root()
        out = io.StringIO()
        with redirect_stdout(out):
            code = family_web.main(["--root", str(root), "--version"], run=FakeRun(root))
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "family_web.py 1.2.3\n")

    def test_missing_version_file_exits_2_with_json(self):
        root = make_root()
        (root / "VERSION").unlink()
        code, report = run_main(root, FakeRun(root), ["--root", str(root), "--version"])
        self.assertEqual(code, 2)
        self.assertIn("VERSION", report["error"])


if __name__ == "__main__":
    unittest.main()
