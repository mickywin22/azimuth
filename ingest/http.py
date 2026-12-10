"""Stdlib HTTP fetcher for the WorldMonitor public API.

Implements the live ``Fetcher`` used by the daily cron. The transform/frontmatter logic
in ``pull.py`` is fetcher-agnostic and unit-tested with a fake; this module is the thin,
network-touching edge kept deliberately separate so the tested core stays offline.

Access model (verified 2026-06-09): WorldMonitor is not keyless — an anonymous session
is minted via ``POST /api/wm-session`` (free, ~12 h cookie) which then gates the data
RPCs. ``HttpFetcher`` mints once, caches the cookie, and reuses it across the run.
Pure stdlib (urllib) — no third-party HTTP dependency.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from http.cookiejar import CookieJar
from typing import TYPE_CHECKING

from ingest import worldbank as wb

if TYPE_CHECKING:
    from collections.abc import Callable
    from datetime import datetime

DEFAULT_BASE_URL = "https://api.worldmonitor.app"
SESSION_PATH = "/api/wm-session"
DEFAULT_TIMEOUT = 30.0
DEFAULT_USER_AGENT = "azimuth-ingest/0.1 (+https://github.com/mickywin22/azimuth)"

# World Bank retry (W50, 2026-12-11): api.worldbank.org intermittently stalls a read past the
# 30 s timeout from the GitHub runner. One-shot GETs dropped world-bank-unemployment on
# 2026-12-03, world-bank-gdp on 12-05 and world-bank-gdp + world-bank-cpi on 12-10, each a
# single "The read operation timed out". A transient failure (timeout, connection error, HTTP
# 5xx or 429) now retries; a 4xx client error is a real defect and fails at once.
WB_MAX_ATTEMPTS = 3
WB_RETRY_BACKOFF: tuple[float, ...] = (5.0, 15.0)  # sleep before attempt 2, attempt 3
_WB_RETRY_STATUS = frozenset({429, 500, 502, 503, 504})


class FetchError(RuntimeError):
    """Raised on any network / HTTP / decode failure so ``pull`` can degrade-skip it."""


class HttpFetcher:
    """Mints an anonymous WorldMonitor session, then GETs each endpoint as JSON."""

    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: float = DEFAULT_TIMEOUT,
        user_agent: str = DEFAULT_USER_AGENT,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._user_agent = user_agent
        self._jar = CookieJar()
        self._opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self._jar))
        self._session_minted = False

    def _request(self, url: str, *, method: str = "GET") -> bytes:
        req = urllib.request.Request(url, method=method)
        req.add_header("User-Agent", self._user_agent)
        req.add_header("Accept", "application/json")
        try:
            with self._opener.open(req, timeout=self._timeout) as resp:
                data: bytes = resp.read()
                return data
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            raise FetchError(f"{method} {url} failed: {exc}") from exc

    def _ensure_session(self) -> None:
        if self._session_minted:
            return
        self._request(self._base_url + SESSION_PATH, method="POST")
        self._session_minted = True

    def fetch(self, endpoint: str) -> object:
        """Mint the session (once), GET the endpoint, return decoded JSON."""
        self._ensure_session()
        raw = self._request(self._base_url + endpoint)
        try:
            return json.loads(raw.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            raise FetchError(f"GET {endpoint} returned non-JSON: {exc}") from exc


class WorldBankFetcher:
    """Fetches one World Bank Open Data indicator directly (no key, no session).

    The direct counterpart to ``HttpFetcher``: World Bank Open Data (``api.worldbank.org``)
    is genuinely free and keyless, so this fetcher does a plain anonymous GET — no session
    mint, no cookie. All URL/parse/flatten logic is the pure, unit-tested ``ingest.worldbank``
    core; this class is only the thin network edge. It returns the flattened latest-per-country
    rows (a list of flat dicts) so ``pull``'s generic renderer tables them like any other source.
    """

    def __init__(
        self,
        *,
        timeout: float = DEFAULT_TIMEOUT,
        user_agent: str = DEFAULT_USER_AGENT,
        now: datetime | None = None,
        max_attempts: int = WB_MAX_ATTEMPTS,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._timeout = timeout
        self._user_agent = user_agent
        self._now = now
        self._max_attempts = max(1, max_attempts)
        self._sleep = sleep

    @staticmethod
    def _is_transient(exc: BaseException) -> bool:
        """A timeout, a connection error, or HTTP 5xx/429 is worth a retry; a 4xx is not."""
        if isinstance(exc, urllib.error.HTTPError):
            return exc.code in _WB_RETRY_STATUS
        return isinstance(exc, (urllib.error.URLError, TimeoutError, ConnectionError))

    def _request(self, url: str) -> bytes:
        last: BaseException | None = None
        for attempt in range(self._max_attempts):
            if attempt:
                delay = WB_RETRY_BACKOFF[min(attempt - 1, len(WB_RETRY_BACKOFF) - 1)]
                self._sleep(delay)
            req = urllib.request.Request(url, method="GET")
            req.add_header("User-Agent", self._user_agent)
            req.add_header("Accept", "application/json")
            try:
                with urllib.request.urlopen(req, timeout=self._timeout) as resp:
                    data: bytes = resp.read()
                    return data
            except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
                if not self._is_transient(exc):
                    raise FetchError(f"GET {url} failed: {exc}") from exc
                last = exc
        raise FetchError(f"GET {url} failed after {self._max_attempts} attempts: {last}") from last

    def fetch(self, endpoint: str) -> object:
        """Build the WB URL for a ``worldbank:<CODE>`` endpoint, GET it, return flat rows."""
        try:
            url = wb.build_url(endpoint, now=self._now)
        except ValueError as exc:  # not a worldbank: endpoint / missing code
            raise FetchError(f"bad world-bank endpoint {endpoint!r}: {exc}") from exc
        raw = self._request(url)
        try:
            return wb.transform(raw)
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            raise FetchError(f"{endpoint} returned non-JSON: {exc}") from exc


class CompositeFetcher:
    """Routes each endpoint to the right fetcher by its scheme.

    A ``worldbank:`` sentinel endpoint -> the direct World Bank fetcher (no session); every
    other (``/api/...``) endpoint -> the WorldMonitor session fetcher. This keeps the
    ``Fetcher`` protocol (``fetch(endpoint)``) and the whole ``pull`` core untouched — the
    multi-source routing lives entirely in this one network-edge object.
    """

    def __init__(self, worldmonitor: HttpFetcher, world_bank: WorldBankFetcher) -> None:
        self._worldmonitor = worldmonitor
        self._world_bank = world_bank

    def fetch(self, endpoint: str) -> object:
        if endpoint.startswith(wb.ENDPOINT_PREFIX):
            return self._world_bank.fetch(endpoint)
        return self._worldmonitor.fetch(endpoint)
