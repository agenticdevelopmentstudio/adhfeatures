#!/usr/bin/env python3
"""Link one copy of adhsdk into adhintegrations, then build both web workspaces.

adhintegrations' pane `link:`s `@adh-sdk/*` through its own nested
external/adhsdk. Inside adhfeatures that nested submodule stays uninitialized,
and this script makes it a symlink to adhfeatures' own external/adhsdk, so one
adhsdk is on disk. It then runs:

    in external/adhsdk/packages/web:
        pnpm install --frozen-lockfile
        pnpm --filter '<pkg>...' ... run build      (one filter per ADHSDK_PACKAGES entry)
    in external/adhintegrations/packages/web:
        pnpm install --frozen-lockfile
        pnpm --filter '<pkg>...' ... run build      (one filter per INTEGRATION_PACKAGES entry)

adhsdk builds first: the pane's declaration build reads adhsdk's dist/ types.
The steps write only the submodules' git-ignored node_modules/ and dist/; the
symlink is the one other write, plus `fetch.recurseSubmodules = false` in
adhintegrations' local git config (see stop_fetch_recursing). Undo that write with
`git -C external/adhintegrations config --unset fetch.recurseSubmodules`; this script
undoes it itself (restoring any value it replaced) when it finds a real checkout at
the nested path again. The subprocesses' output goes to stderr so stdout stays one
JSON object.

Usage:
    python3 tools/family_web.py [--root PATH] [--version]

--root  the adhfeatures checkout; defaults to the one holding this script.

Prints {"steps": [{"cmd": [...], "cwd": "...", "exit": n}], "symlink": "...",
"fetch_recurse": "...", "single_copy": bool, "adhsdk_pins": {...}, "ok": bool},
stopping at the first failing step. "fetch_recurse" is what happened to the fetch
switch: "set", "unchanged", "not a checkout", or "failed: <git's error>"; a
failure adds a warning and does not affect "ok". "single_copy" is true when the
pane's @adh-sdk/data resolves to adhfeatures' external/adhsdk copy. "adhsdk_pins" holds the adhsdk commit
adhfeatures pins, the one adhintegrations' tree records, and whether they
match; it is for information and does not affect "ok". When they differ (or
either is unknown) the report gains "warnings": [...] and stderr gets one
"warning: ..." line. Exit 0 only when every
step succeeded and single_copy is true, else 1. A step that cannot start (pnpm
not on PATH, a stderr with no file descriptor) is recorded with "exit": null
and an "error", the report gains a top-level "error", and the exit is 1.
Exit 2, with {"error": "..."}, when a submodule is not checked out, the
nested path holds a checkout (when this script had set the fetch switch, it
undoes it and the report gains "fetch_recurse": "restored" or "failed: ..."), the
symlink cannot be made, or --version cannot read VERSION.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Callable

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
ADHSDK_WEB = Path("external/adhsdk/packages/web")
INTEGRATIONS_WEB = Path("external/adhintegrations/packages/web")
NESTED = Path("external/adhintegrations/external/adhsdk")
# NESTED's target, relative to its parent: adhfeatures' own external/adhsdk.
NESTED_TARGET = "../../adhsdk"

# The adhsdk packages the feature packages and the pane peer on. `<name>...`
# builds the package and everything it depends on.
ADHSDK_PACKAGES = tuple("@adh-sdk/" + name for name in (
    "adh", "adh-ecosystem-panes", "adh-registries", "adh-registry", "adh-sites",
    "auth", "authentication", "crud", "dashboards", "data",
    "ecosystem-config", "ecosystems", "gamification", "games", "knowledgebases",
    "notebook", "organizations", "personas", "projects", "research",
    "resource", "teams", "ui",
))
INTEGRATION_PACKAGES = ("@adh-integrations/hub-api", "@adh-integrations/pane")

# The single-copy probe: the pane's linked @adh-sdk/data must be adhsdk's own.
PANE_DATA = INTEGRATIONS_WEB / "packages/pane/node_modules/@adh-sdk/data"
ADHSDK_DATA = ADHSDK_WEB / "packages/data"

# adhintegrations' local git config: the fetch switch, and where the value it replaced
# is kept (UNSET when there was none) so a later run can put it back.
FETCH_RECURSE = "fetch.recurseSubmodules"
PREVIOUS_FETCH_RECURSE = "familyweb.previousFetchRecurseSubmodules"
UNSET = "<unset>"


class NestedCheckout(Exception):
    """NESTED holds something other than an empty directory or our symlink."""


def version(root: Path) -> str:
    return (root / "VERSION").read_text().strip()


def build_command(packages: tuple[str, ...]) -> list[str]:
    build = ["pnpm"]
    for name in packages:
        build += ["--filter", name + "..."]
    return build + ["run", "build"]


def commands(root: Path) -> list[tuple[list[str], Path]]:
    """Each step's command and cwd, adhsdk's before adhintegrations'."""
    install = ["pnpm", "install", "--frozen-lockfile"]
    return [
        (install, root / ADHSDK_WEB),
        (build_command(ADHSDK_PACKAGES), root / ADHSDK_WEB),
        (install, root / INTEGRATIONS_WEB),
        (build_command(INTEGRATION_PACKAGES), root / INTEGRATIONS_WEB),
    ]


def _git_config(family: Path, *args: str) -> subprocess.CompletedProcess | None:
    """`git -C family config --local args...`; None when git cannot start."""
    try:
        return subprocess.run(["git", "-C", str(family), "config", "--local", *args],
                              capture_output=True, text=True)
    except OSError:
        return None


def stop_fetch_recursing(root: Path) -> str:
    """Set `fetch.recurseSubmodules = false` in adhintegrations' local git config.

    With NESTED a symlink, a plain `git fetch` inside adhintegrations recurses into
    it and fails ("expected submodule path ... not to be a symbolic link"), which
    makes `proj sub check merge --fetch` report `fetch_failed` and blocks the merge.
    A per-submodule `fetchRecurseSubmodules=false` does not stop it; only the
    repo-wide switch does. Local config only; a path that is not a git checkout is
    left alone (git would otherwise write to whatever repo encloses it).

    The value it replaces is kept under PREVIOUS_FETCH_RECURSE, so
    `restore_fetch_recursing` can put it back once NESTED is a real checkout again.
    Returns "set", "unchanged" (already false), "not a checkout", or
    "failed: <why>", which `main` reports as a warning.
    """
    family = root / NESTED.parent.parent
    if not (family / ".git").exists():
        return "not a checkout"
    current = _git_config(family, "--get", FETCH_RECURSE)
    if current is None:
        return "failed: git could not start"
    if current.returncode == 0 and current.stdout.strip() == "false":
        return "unchanged"
    previous = current.stdout.strip() if current.returncode == 0 else UNSET
    for args in ((PREVIOUS_FETCH_RECURSE, previous), (FETCH_RECURSE, "false")):
        result = _git_config(family, *args)
        if result is None or result.returncode != 0:
            why = result.stderr.strip() if result is not None else "git could not start"
            return "failed: git config %s %s: %s" % (args[0], args[1], why)
    return "set"


def restore_fetch_recursing(root: Path) -> str | None:
    """Undo `stop_fetch_recursing` once NESTED is a real checkout again: put back the
    `fetch.recurseSubmodules` value it replaced (or unset it). Only a value this
    script set (PREVIOUS_FETCH_RECURSE present) is touched. Returns "restored",
    "failed: <why>", or None when there was nothing to undo."""
    family = root / NESTED.parent.parent
    if not (family / ".git").exists():
        return None
    marker = _git_config(family, "--get", PREVIOUS_FETCH_RECURSE)
    if marker is None or marker.returncode != 0:
        return None
    previous = marker.stdout.strip()
    undo = ("--unset", FETCH_RECURSE) if previous == UNSET else (FETCH_RECURSE, previous)
    for args in (undo, ("--unset", PREVIOUS_FETCH_RECURSE)):
        result = _git_config(family, *args)
        # `--unset` of a key that is already gone exits 5: nothing left to undo.
        if result is None or result.returncode not in (0, 5):
            why = result.stderr.strip() if result is not None else "git could not start"
            return "failed: git config %s: %s" % (" ".join(args), why)
    return "restored"


def link_nested(root: Path) -> str:
    """Make NESTED a symlink to NESTED_TARGET. Returns "created" or "existing".
    `main` then sets adhintegrations not to recurse into it on fetch."""
    nested = root / NESTED
    refusal = ("%s holds a checkout: run git submodule deinit "
               "external/adhintegrations/external/adhsdk first" % nested)
    if nested.is_symlink():
        if os.readlink(nested) == NESTED_TARGET:
            return "existing"
        raise NestedCheckout("%s links to %s, not %s: remove it"
                             % (nested, os.readlink(nested), NESTED_TARGET))
    if nested.is_dir():
        if any(nested.iterdir()):
            raise NestedCheckout(refusal)
        nested.rmdir()
    elif nested.exists():
        raise NestedCheckout(refusal)
    nested.symlink_to(NESTED_TARGET)
    return "created"


def single_copy(root: Path) -> bool:
    return os.path.realpath(root / PANE_DATA) == os.path.realpath(root / ADHSDK_DATA)


def pinned_commit(repo: Path, run: Callable[..., subprocess.CompletedProcess]) -> str | None:
    """The external/adhsdk gitlink commit recorded in repo's HEAD tree, or None."""
    try:
        result = run(["git", "-C", str(repo), "ls-tree", "HEAD", "external/adhsdk"],
                     capture_output=True, text=True)
    except OSError:
        return None
    fields = (result.stdout or "").split()
    if result.returncode != 0 or len(fields) < 3 or fields[1] != "commit":
        return None
    return fields[2]


def adhsdk_pins(root: Path, run: Callable[..., subprocess.CompletedProcess]) -> dict:
    adhfeatures = pinned_commit(root, run)
    adhintegrations = pinned_commit(root / "external/adhintegrations", run)
    return {"adhfeatures": adhfeatures, "adhintegrations": adhintegrations,
            "match": adhfeatures is not None and adhfeatures == adhintegrations}


def main(argv: list[str],
         run: Callable[..., subprocess.CompletedProcess] = subprocess.run) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--version", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.version:
        try:
            print("family_web.py %s" % version(root))
        except OSError as exc:
            print(json.dumps({"error": "cannot read %s: %s" % (root / "VERSION", exc)}))
            return 2
        return 0

    for web, submodule in ((ADHSDK_WEB, "external/adhsdk"),
                           (INTEGRATIONS_WEB, "external/adhintegrations")):
        if not (root / web / "package.json").is_file():
            print(json.dumps({"error": "%s is missing: run git submodule update --init %s"
                              % (root / web / "package.json", submodule)}))
            return 2

    try:
        symlink = link_nested(root)
    except NestedCheckout as exc:
        refused = {"error": str(exc)}
        if (root / NESTED).is_dir() and not (root / NESTED).is_symlink():
            # A real checkout is there again: the fetch switch this script set for the
            # link would now stop adhintegrations fetching it.
            restored = restore_fetch_recursing(root)
            if restored:
                refused["fetch_recurse"] = restored
                refused["error"] += (
                    "; adhintegrations' fetch.recurseSubmodules, set for the link, is %s"
                    % ("put back" if restored == "restored" else "still false (%s)" % restored))
        print(json.dumps(refused))
        return 2
    except OSError as exc:
        # rmdir or symlink_to failed (permissions, a racing writer): a refusal
        # like the ones above, not a traceback, so stdout stays one JSON object.
        print(json.dumps({"error": "cannot link %s: %s" % (root / NESTED, exc)}))
        return 2

    steps = []
    report = {"steps": steps, "symlink": symlink, "fetch_recurse": stop_fetch_recursing(root),
              "single_copy": False, "adhsdk_pins": {}, "ok": True}
    warnings = []
    if report["fetch_recurse"].startswith("failed"):
        warnings.append("adhintegrations' fetch.recurseSubmodules is not false (%s), so a "
                        "git fetch there fails on the link" % report["fetch_recurse"])
    for cmd, cwd in commands(root):
        try:
            result = run(cmd, cwd=cwd, stdout=sys.stderr)
        except OSError as exc:
            # pnpm not on PATH (FileNotFoundError), or a sys.stderr with no file
            # descriptor (io.UnsupportedOperation): a failed step, not a traceback,
            # so stdout still carries the JSON report.
            steps.append({"cmd": cmd, "cwd": str(cwd), "exit": None, "error": str(exc)})
            report.update(ok=False, error="%s: %s" % (cmd[0], exc))
            break
        steps.append({"cmd": cmd, "cwd": str(cwd), "exit": result.returncode})
        if result.returncode != 0:
            report["ok"] = False
            break

    report["single_copy"] = single_copy(root)
    if not report["single_copy"]:
        report["ok"] = False
    pins = report["adhsdk_pins"] = adhsdk_pins(root, run)
    if not pins["match"]:
        # Informational (design: pin drift is a consumer step), so ok stays as
        # is, but the drift is said out loud rather than buried in the pins.
        warnings.append("adhsdk pins differ: adhfeatures pins %s, adhintegrations pins %s"
                        % (pins["adhfeatures"], pins["adhintegrations"]))
    if warnings:
        report["warnings"] = warnings
        for warning in warnings:
            print("warning: " + warning, file=sys.stderr)
    print(json.dumps(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
