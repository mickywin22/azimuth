"""Guards the Vercel deploy path (scripts/deploy_vercel.py).

The script uploads the built site as a prebuilt static deployment, so the only thing
standing between a broken build and the public site is its own offline check and the live
sweep after it. These tests pin the fail-closed behaviour: a build without a brief page, a
menu page or the stylesheet, or with a same-site link to a missing file, is never deployable;
a live address that answers anything but 200 for any page fails the sweep; the token never
rides the command line; and the upload carries the Vercel config with the security headers.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pytest

_REPO_ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "deploy_vercel", _REPO_ROOT / "scripts" / "deploy_vercel.py"
)
assert _spec and _spec.loader
dv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dv)

_NAV = "".join(f'<a href="../{p}">m</a>' for p in dv.MENU_PAGES)


def _site(tmp_path: Path) -> Path:
    """A minimal complete build: every menu page, two briefs, the stylesheet, one source note."""
    site = tmp_path / "_site"
    (site / "briefs").mkdir(parents=True)
    (site / "assets").mkdir()
    (site / "sources" / "2026-11-29").mkdir(parents=True)
    (site / "assets" / "style.css").write_text("body{}", encoding="utf-8")
    (site / "sources" / "2026-11-29" / "geo.html").write_text("<p>src</p>", encoding="utf-8")
    for page in dv.MENU_PAGES:
        (site / page).write_text(
            '<link rel="stylesheet" href="assets/style.css"><a href="briefs/a-weekly.html">a</a>'
            '<a href="https://example.org/">ext</a><a href="#top">top</a>'
            '<script>a.href = "sources/" + day;</script>',
            encoding="utf-8",
        )
    for brief in ("a-weekly.html", "b-weekly.html"):
        (site / "briefs" / brief).write_text(
            f'<link href="../assets/style.css">{_NAV}<a href="../sources/2026-11-29/geo.html">s</a>',
            encoding="utf-8",
        )
    return site


def test_complete_build_is_deployable(tmp_path: Path) -> None:
    pages, problems = dv.check_site(_site(tmp_path))
    assert problems == []
    assert len(pages) == len(dv.MENU_PAGES) + 2
    assert "briefs/b-weekly.html" in pages


def test_missing_stylesheet_is_not_deployable(tmp_path: Path) -> None:
    site = _site(tmp_path)
    (site / "assets" / "style.css").unlink()
    _, problems = dv.check_site(site)
    assert any("assets/style.css is missing" in p for p in problems)


def test_missing_menu_page_is_not_deployable(tmp_path: Path) -> None:
    site = _site(tmp_path)
    (site / "editorial.html").unlink()
    _, problems = dv.check_site(site)
    assert any("editorial.html is missing" in p for p in problems)


def test_build_without_briefs_is_not_deployable(tmp_path: Path) -> None:
    site = _site(tmp_path)
    for p in (site / "briefs").iterdir():
        p.unlink()
    _, problems = dv.check_site(site)
    assert any("no brief page" in p for p in problems)


def test_dead_same_site_link_is_not_deployable(tmp_path: Path) -> None:
    site = _site(tmp_path)
    (site / "sources" / "2026-11-29" / "geo.html").unlink()
    _, problems = dv.check_site(site)
    assert any("sources/2026-11-29/geo.html, which is not in the build" in p for p in problems)


def test_link_with_wrong_letter_case_is_not_deployable(tmp_path: Path) -> None:
    site = _site(tmp_path)
    (site / "graph.html").write_text('<a href="Briefs/a-weekly.html">x</a>', encoding="utf-8")
    _, problems = dv.check_site(site)
    assert any("Briefs/a-weekly.html, which is not in the build" in p for p in problems)


def test_live_sweep_names_a_network_failure(tmp_path: Path) -> None:
    def fetch(url: str) -> int:
        return 0 if url.endswith("assets/style.css") else 200

    _, fails = dv.live_sweep(_site(tmp_path), "https://azimuth.example.dev", fetch)
    assert fails == ["/assets/style.css gave no answer (network)"]


def test_script_bodies_and_external_links_are_not_page_links(tmp_path: Path) -> None:
    site = _site(tmp_path)
    links = dv.local_links(site / "index.html", site)
    assert "sources" not in links
    assert not any(link.startswith("https://") for link in links)


def test_protocol_relative_and_scheme_links_count_as_external(tmp_path: Path) -> None:
    site = _site(tmp_path)
    page = site / "editorial.html"
    page.write_text(
        '<a href="//cdn.example.org/x.js">c</a><a href="mailto:a@example.org">m</a>'
        '<a href="briefs/a-weekly.html">b</a>',
        encoding="utf-8",
    )
    assert dv.local_links(page, site) == ["briefs/a-weekly.html"]


def test_missing_site_dir_fails_closed(tmp_path: Path) -> None:
    pages, problems = dv.check_site(tmp_path / "nope")
    assert pages == [] and problems


def test_site_urls_cover_pages_stylesheet_and_links(tmp_path: Path) -> None:
    urls = dv.site_urls(_site(tmp_path))
    assert "assets/style.css" in urls
    assert "briefs/a-weekly.html" in urls and "briefs/b-weekly.html" in urls
    assert "sources/2026-11-29/geo.html" in urls
    assert all(p in urls for p in dv.MENU_PAGES)
    assert len(urls) == len(set(urls))


def test_live_sweep_green_when_every_path_answers(tmp_path: Path) -> None:
    site = _site(tmp_path)
    seen: list[str] = []

    def fetch(url: str) -> int:
        seen.append(url)
        return 200

    checked, fails = dv.live_sweep(site, "https://azimuth.example.dev", fetch)
    assert fails == []
    assert checked == len(dv.site_urls(site)) == len(seen)
    assert "https://azimuth.example.dev/assets/style.css" in seen


def test_live_sweep_red_on_a_404_page(tmp_path: Path) -> None:
    site = _site(tmp_path)

    def fetch(url: str) -> int:
        return 404 if url.endswith("briefs/b-weekly.html") else 200

    _, fails = dv.live_sweep(site, "https://azimuth.example.dev/", fetch)
    assert fails == ["/briefs/b-weekly.html answered 404"]


def test_live_sweep_refuses_plain_http(tmp_path: Path) -> None:
    checked, fails = dv.live_sweep(_site(tmp_path), "http://azimuth.example.dev", lambda u: 200)
    assert checked == 0 and fails


def test_stage_carries_the_vercel_config_with_headers(tmp_path: Path) -> None:
    root = dv.stage(_site(tmp_path), tmp_path / "stage")
    cfg = json.loads((root / "vercel.json").read_text(encoding="utf-8"))
    assert cfg["framework"] is None and cfg["buildCommand"] == ""
    keys = {h["key"] for rule in cfg["headers"] for h in rule["headers"]}
    assert {"X-Content-Type-Options", "X-Frame-Options", "Referrer-Policy"} <= keys
    assert (root / "briefs" / "a-weekly.html").is_file()


def test_token_never_rides_the_command_line() -> None:
    argv = dv.deploy_argv(Path("/tmp/upload"))
    assert argv[:2] == ["vercel", "deploy"] and "--prod" in argv
    assert not any("token" in a.lower() for a in argv)


def test_missing_credentials_are_named() -> None:
    assert dv.missing_credentials({"VERCEL_TOKEN": "x"}) == ["VERCEL_ORG_ID", "VERCEL_PROJECT_ID"]
    assert dv.missing_credentials(dict.fromkeys(dv.CREDENTIALS, "x")) == []


def test_deploy_without_credentials_exits_2_before_upload(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in dv.CREDENTIALS:
        monkeypatch.delenv(name, raising=False)
    called: list[object] = []
    monkeypatch.setattr(dv.subprocess, "run", lambda *a, **k: called.append(a))
    code = dv.main(["--site", str(_site(tmp_path)), "--json"])
    assert code == 2 and called == []


def test_missing_vercel_config_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(dv, "VERCEL_CONFIG", tmp_path / "gone.json")
    assert dv.main(["--site", str(_site(tmp_path)), "--dry-run", "--json"]) == 2


def test_deployment_url_from_piped_stdout_and_from_stderr() -> None:
    assert (
        dv.deployment_url("https://azimuth-abc-team.vercel.app\n")
        == "https://azimuth-abc-team.vercel.app"
    )
    err = (
        "\x1b[2K\x1b[1A\x1b[2K\x1b[GProduction: https://azimuth-91st-team.vercel.app [1m]\n"
        "Aliased: https://azimuth-lake.vercel.app [1m]\n"
    )
    assert dv.deployment_url("", err) == "https://azimuth-91st-team.vercel.app"
    assert dv.deployment_url("", "Error: no deploy\n") == ""
