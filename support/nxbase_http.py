"""Authenticated HTTP transport shared by every nxbase consumer in nxsut.

The hosted API requires a personal token in ``NXBASE_API_TOKEN``. Loopback
development servers remain usable without a token. Keeping this decision in
one module prevents pipeline code from silently falling back to anonymous
remote requests.
"""

from __future__ import annotations

import csv
import io
import json
import os
import urllib.error
import urllib.request
from contextlib import contextmanager
from typing import BinaryIO, Iterator
from urllib.parse import urlencode, urlsplit

import pandas as pd

TOKEN_ENV = "NXBASE_API_TOKEN"
_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})


def _origin(url: str) -> tuple[str, str, int | None]:
    parsed = urlsplit(url)
    return parsed.scheme.lower(), (parsed.hostname or "").lower(), parsed.port


class _SameOriginRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Keep bearer credentials on the nxbase origin during redirects."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        if _origin(req.full_url) != _origin(newurl):
            raise urllib.error.HTTPError(
                req.full_url,
                code,
                "nxbase refused a cross-origin redirect",
                headers,
                fp,
            )
        return super().redirect_request(req, fp, code, msg, headers, newurl)


_OPENER = urllib.request.build_opener(_SameOriginRedirectHandler())


def is_local_api(api_url: str) -> bool:
    """Whether ``api_url`` points at a loopback development server."""
    return (urlsplit(api_url).hostname or "").lower() in _LOOPBACK_HOSTS


def token_for(api_url: str, token: str | None = None) -> str | None:
    """Resolve authentication and refuse anonymous access to a remote API."""
    resolved = (token if token is not None else os.environ.get(TOKEN_ENV, "")).strip()
    if not resolved and not is_local_api(api_url):
        raise RuntimeError(
            "The hosted nxbase API requires a personal token. Sign in at "
            "https://enextgen.it, request a token from your account page, and "
            f"set it in the {TOKEN_ENV} environment variable."
        )
    return resolved or None


def build_request(
    api_url: str,
    path: str,
    *,
    params: dict[str, object] | list[tuple[str, object]] | None = None,
    token: str | None = None,
    accept: str = "application/json",
) -> urllib.request.Request:
    """Build a governed nxbase GET request with authentication when required."""
    base = api_url.rstrip("/")
    if path.startswith(("http://", "https://")):
        raise ValueError("nxbase request paths must be relative to api_url")
    url = f"{base}/{path.lstrip('/')}"
    if params:
        query = urlencode(params, doseq=True)
        url += ("&" if "?" in url else "?") + query
    headers = {"Accept": accept, "User-Agent": "nxsut-nxbase-client/1.0"}
    resolved = token_for(api_url, token)
    if resolved:
        headers["Authorization"] = f"Bearer {resolved}"
    return urllib.request.Request(url, headers=headers, method="GET")


@contextmanager
def open_request(
    api_url: str,
    path: str,
    *,
    params: dict[str, object] | list[tuple[str, object]] | None = None,
    token: str | None = None,
    accept: str = "application/json",
    timeout: float = 300,
) -> Iterator[BinaryIO]:
    """Open one authenticated request; exposed for streaming/CSV adapters."""
    request = build_request(api_url, path, params=params, token=token, accept=accept)
    with _OPENER.open(request, timeout=timeout) as response:  # noqa: S310
        yield response


def get_json(
    api_url: str,
    path: str,
    *,
    params: dict[str, object] | list[tuple[str, object]] | None = None,
    token: str | None = None,
    timeout: float = 300,
) -> object:
    with open_request(api_url, path, params=params, token=token, timeout=timeout) as response:
        return json.load(response)


def get_csv(
    api_url: str,
    path: str = "/data.csv",
    *,
    params: dict[str, object] | list[tuple[str, object]] | None = None,
    token: str | None = None,
    timeout: float = 300,
) -> pd.DataFrame:
    with open_request(
        api_url,
        path,
        params=params,
        token=token,
        accept="text/csv",
        timeout=timeout,
    ) as response:
        return pd.read_csv(io.BytesIO(response.read()))


def get_csv_rows(
    api_url: str,
    path: str = "/data.csv",
    *,
    params: dict[str, object] | list[tuple[str, object]] | None = None,
    token: str | None = None,
    timeout: float = 300,
) -> list[dict[str, str]]:
    """CSV as string-valued dictionaries."""
    with open_request(
        api_url,
        path,
        params=params,
        token=token,
        accept="text/csv",
        timeout=timeout,
    ) as response:
        text = response.read().decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(text)))
