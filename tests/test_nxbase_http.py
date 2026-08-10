"""Authentication contract for every hosted nxbase call."""

from __future__ import annotations

import urllib.error
import urllib.request

import pytest

from support import nxbase_http


def test_loopback_api_does_not_require_token(monkeypatch) -> None:
    monkeypatch.delenv(nxbase_http.TOKEN_ENV, raising=False)
    request = nxbase_http.build_request("http://127.0.0.1:8000", "/data.csv")
    assert request.get_header("Authorization") is None


def test_remote_api_refuses_anonymous_request(monkeypatch) -> None:
    monkeypatch.delenv(nxbase_http.TOKEN_ENV, raising=False)
    with pytest.raises(RuntimeError, match="NXBASE_API_TOKEN"):
        nxbase_http.build_request("https://enextgen.it/nxbase-api", "/sets/activity")


def test_remote_api_adds_personal_token(monkeypatch) -> None:
    monkeypatch.setenv(nxbase_http.TOKEN_ENV, "nxb_test-secret")
    request = nxbase_http.build_request(
        "https://enextgen.it/nxbase-api",
        "/data.csv",
        params={"parameter": "Total output"},
    )
    assert request.get_header("Authorization") == "Bearer nxb_test-secret"
    assert "parameter=Total+output" in request.full_url
    assert "nxb_test-secret" not in request.full_url


def test_absolute_path_is_rejected_before_token_can_be_forwarded(monkeypatch) -> None:
    monkeypatch.setenv(nxbase_http.TOKEN_ENV, "nxb_test-secret")
    with pytest.raises(ValueError, match="relative"):
        nxbase_http.build_request(
            "https://enextgen.it/nxbase-api",
            "https://attacker.example/collect",
        )


def test_cross_origin_redirect_is_rejected() -> None:
    request = urllib.request.Request(
        "https://enextgen.it/nxbase-api/data.csv",
        headers={"Authorization": "Bearer nxb_test-secret"},
    )
    handler = nxbase_http._SameOriginRedirectHandler()
    with pytest.raises(urllib.error.HTTPError, match="cross-origin"):
        handler.redirect_request(
            request,
            None,
            302,
            "Found",
            {},
            "https://attacker.example/collect",
        )
