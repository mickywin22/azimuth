"""The licence policy and the check_licences.py shell CI runs (the ``licences`` job)."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import TYPE_CHECKING, Any

import pytest

if TYPE_CHECKING:
    from types import ModuleType

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT / "scripts"))

from licence_lint import (  # noqa: E402
    ALLOWED,
    DENIED,
    UNKNOWN,
    Package,
    classify,
    marker_extra,
    notices_markdown,
    npm_packages,
    python_licence,
    requirement_name,
    review,
)


def _load_script() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "check_licences", _REPO_ROOT / "scripts" / "check_licences.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize(
    ("expr", "verdict"),
    [
        ("MIT", ALLOWED),
        ("Apache-2.0 AND LGPL-3.0-or-later AND MIT", ALLOWED),
        ("BSD-3-Clause", ALLOWED),
        ("(MIT OR GPL-3.0)", ALLOWED),
        ("GPL-3.0-only", DENIED),
        ("AGPL-3.0", DENIED),
        ("MIT AND GPL-2.0", DENIED),
        ("SSPL-1.0", DENIED),
        ("CC-BY-NC-4.0", DENIED),
        ("GNU General Public License v3 (GPLv3)", DENIED),
        ("GNU Lesser General Public License v3 (LGPLv3)", ALLOWED),
        ("CC-BY-4.0", ALLOWED),
        ("", UNKNOWN),
        ("UNKNOWN", UNKNOWN),
        ("UNLICENSED", UNKNOWN),
        ("Proprietary", UNKNOWN),
        ("MIT AND Proprietary", UNKNOWN),
        ("Apache-2.0 WITH LLVM-exception", ALLOWED),
    ],
)
def test_classify(expr: str, verdict: str) -> None:
    assert classify(expr)[0] == verdict


def test_npm_packages_are_the_shipped_ones() -> None:
    lock: dict[str, Any] = {
        "packages": {
            "": {"name": "root"},
            "node_modules/a": {"version": "1.0.0", "license": "MIT"},
            "node_modules/b": {"version": "2.0.0", "license": "GPL-3.0", "dev": True},
            "node_modules/c": {"version": "3.0.0", "license": {"type": "ISC"}},
            "node_modules/x/node_modules/d": {"version": "4.0.0"},
            "node_modules/linked": {"link": True},
        }
    }
    got = {(p.name, p.licence) for p in npm_packages(lock)}
    assert got == {("a", "MIT"), ("c", "ISC"), ("d", "")}


def test_python_licence_reads_expression_field_then_classifiers() -> None:
    assert python_licence({"License-Expression": "MIT"}) == "MIT"
    assert python_licence({"License": "BSD-3-Clause"}) == "BSD-3-Clause"
    long_text = "Copyright (c) x\n\nPermission is hereby granted..."
    assert (
        python_licence(
            {"License": long_text, "Classifier": ["License :: OSI Approved :: MIT License"]}
        )
        == "MIT License"
    )
    assert python_licence({"License": "UNKNOWN", "Classifier": ["Topic :: X"]}) == "UNKNOWN"
    assert python_licence({}) == ""


def test_requirement_parsing() -> None:
    assert requirement_name('uvicorn[standard]>=0.34; python_version > "3"') == (
        "uvicorn",
        ["standard"],
        'python_version > "3"',
    )
    assert requirement_name("httpx>=0.28")[0] == "httpx"
    assert requirement_name(">=1")[0] == ""
    assert marker_extra('extra == "standard"') == "standard"
    assert marker_extra('python_version > "3"') == ""


def test_review_names_the_bad_and_honours_exceptions() -> None:
    pkgs = [
        Package("ok", "1", "MIT", "npm"),
        Package("gpl-lib", "1", "GPL-3.0", "npm"),
        Package("mystery", "1", "", "python"),
    ]
    found = {f.package.name: f.verdict for f in review(pkgs)}
    assert found == {"ok": ALLOWED, "gpl-lib": DENIED, "mystery": UNKNOWN}
    found = {f.package.name: f for f in review(pkgs, {"Mystery": "vetted: MIT in its repo"})}
    assert found["mystery"].verdict == ALLOWED and "vetted" in found["mystery"].why


def test_notices_list_every_package() -> None:
    text = notices_markdown(review([Package("a|b", "1", "MIT", "npm")]), "demo")
    assert text.startswith("# Third-party notices") and "demo ships" in text
    assert "| a/b | 1 | npm | MIT |" in text
    assert "demo ships no third-party package" in notices_markdown([], "demo")


def test_script_fails_naming_a_denied_or_unknown_package(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    mod = _load_script()
    lock = tmp_path / "package-lock.json"
    lock.write_text(
        json.dumps(
            {
                "packages": {
                    "node_modules/copyleft": {"version": "1.0.0", "license": "AGPL-3.0"},
                    "node_modules/nolicence": {"version": "2.0.0"},
                }
            }
        ),
        encoding="utf-8",
    )
    assert mod.main(["--npm-lock", str(lock), "--root", str(tmp_path), "--json"]) == 1
    out = json.loads(capsys.readouterr().out)
    assert {b["name"]: b["verdict"] for b in out["bad"]} == {
        "copyleft": DENIED,
        "nolicence": UNKNOWN,
    }
    exc = tmp_path / "exc.json"
    exc.write_text(json.dumps({"packages": {"copyleft": "x", "nolicence": "y"}}), encoding="utf-8")
    assert (
        mod.main(["--npm-lock", str(lock), "--root", str(tmp_path), "--exceptions", str(exc)]) == 0
    )


def test_script_cannot_run_is_exit_2(tmp_path: Path) -> None:
    mod = _load_script()
    assert mod.main(["--npm-lock", str(tmp_path / "missing.json"), "--root", str(tmp_path)]) == 2
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "x"\ndependencies = ["surely-not-installed-pkg-zz"]\n', encoding="utf-8"
    )
    assert mod.main(["--python", "--root", str(tmp_path)]) == 2
    (tmp_path / "bad.json").write_text("{", encoding="utf-8")
    lock = tmp_path / "lock.json"
    lock.write_text('{"packages": {}}', encoding="utf-8")
    assert (
        mod.main(
            [
                "--npm-lock",
                str(lock),
                "--root",
                str(tmp_path),
                "--exceptions",
                str(tmp_path / "bad.json"),
            ]
        )
        == 2
    )


def test_script_reads_the_python_closure_of_this_project() -> None:
    mod = _load_script()
    pkgs = mod.read_python(_REPO_ROOT / "pyproject.toml")
    assert pkgs == [], "the runtime is pure stdlib: a new dependency needs its line in the notices"
