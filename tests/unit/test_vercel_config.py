"""Unit tests for the root ``vercel.json`` (the Vercel git build of the public site).

Context: the Vercel project ``azimuth`` builds the site from the repo on every push to main
once it is linked. Its ignored-build step skips any commit without a root ``vercel.json``, so
this file is what lets a push publish the site. These tests pin two things a push must never
lose: the four security headers stay in lock-step with ``cloudflare/_headers`` (the one place
they are documented), and the build writes the full site (pages + RDF export) to the
directory Vercel serves.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _vercel() -> dict[str, object]:
    data = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    return data


def _cloudflare_headers() -> dict[str, str]:
    """The ``/*`` rule of ``cloudflare/_headers`` as {name: value}."""
    headers: dict[str, str] = {}
    in_rule = False
    for raw in (ROOT / "cloudflare" / "_headers").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if not raw.startswith((" ", "\t")):
            in_rule = raw.strip() == "/*"
            continue
        if in_rule:
            name, _, value = raw.strip().partition(":")
            headers[name.strip()] = value.strip()
    return headers


def _vercel_headers() -> dict[str, str]:
    rules = _vercel()["headers"]
    assert isinstance(rules, list)
    catch_all = [r for r in rules if r["source"] == "/(.*)"]
    assert len(catch_all) == 1, "exactly one catch-all header rule"
    return {h["key"]: h["value"] for h in catch_all[0]["headers"]}


def test_cloudflare_headers_parse_to_four() -> None:
    assert len(_cloudflare_headers()) == 4


def test_vercel_headers_match_cloudflare_headers() -> None:
    assert _vercel_headers() == _cloudflare_headers()


def test_vercel_builds_the_full_site_into_the_served_dir() -> None:
    cfg = _vercel()
    out = cfg["outputDirectory"]
    build = str(cfg["buildCommand"])
    assert out == "_site"
    assert f"scripts/build_site.py --out {out}" in build
    assert f"scripts/build_rdf.py --out {out}" in build
    assert cfg["framework"] is None


def test_vercel_install_carries_the_site_extras() -> None:
    install = str(_vercel()["installCommand"])
    assert "-e '.[site,ld]'" in install
