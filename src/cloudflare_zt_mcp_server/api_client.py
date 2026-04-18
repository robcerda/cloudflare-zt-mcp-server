"""HTTP client for Cloudflare Zero Trust API."""

import os
import json
import logging
from typing import Any

import httpx
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

BASE_URL = "https://api.cloudflare.com/client/v4/accounts"


def _get_config() -> tuple[str, str]:
    token = os.environ.get("CLOUDFLARE_API_TOKEN", "")
    account_id = os.environ.get("CLOUDFLARE_ACCOUNT_ID", "")
    if not token:
        raise RuntimeError(
            "CLOUDFLARE_API_TOKEN environment variable is not set. "
            "Create an API token at https://dash.cloudflare.com/profile/api-tokens"
        )
    if not account_id:
        raise RuntimeError(
            "CLOUDFLARE_ACCOUNT_ID environment variable is not set. "
            "Find your account ID in the Cloudflare dashboard URL."
        )
    return token, account_id


def _headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }


def _account_url(account_id: str, path: str) -> str:
    return f"{BASE_URL}/{account_id}/{path.lstrip('/')}"


def _format_response(data: Any) -> str:
    return json.dumps(data, indent=2, default=str)


def _extract_result(response: httpx.Response) -> Any:
    data = response.json()
    if not data.get("success", False):
        errors = data.get("errors", [])
        error_msg = "; ".join(e.get("message", str(e)) for e in errors)
        raise RuntimeError(f"API error: {error_msg}")
    return data.get("result")


def api_get(path: str, params: dict[str, Any] | None = None) -> str:
    token, account_id = _get_config()
    url = _account_url(account_id, path)
    with httpx.Client(timeout=30.0) as client:
        resp = client.get(url, headers=_headers(token), params=params)
        resp.raise_for_status()
        result = _extract_result(resp)
        return _format_response(result)


def api_post(path: str, body: dict[str, Any] | None = None) -> str:
    token, account_id = _get_config()
    url = _account_url(account_id, path)
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(url, headers=_headers(token), json=body or {})
        resp.raise_for_status()
        result = _extract_result(resp)
        return _format_response(result)


def api_put(path: str, body: dict[str, Any] | None = None) -> str:
    token, account_id = _get_config()
    url = _account_url(account_id, path)
    with httpx.Client(timeout=30.0) as client:
        resp = client.put(url, headers=_headers(token), json=body or {})
        resp.raise_for_status()
        result = _extract_result(resp)
        return _format_response(result)


def api_patch(path: str, body: dict[str, Any] | None = None) -> str:
    token, account_id = _get_config()
    url = _account_url(account_id, path)
    with httpx.Client(timeout=30.0) as client:
        resp = client.patch(url, headers=_headers(token), json=body or {})
        resp.raise_for_status()
        result = _extract_result(resp)
        return _format_response(result)


def api_delete(path: str) -> str:
    token, account_id = _get_config()
    url = _account_url(account_id, path)
    with httpx.Client(timeout=30.0) as client:
        resp = client.delete(url, headers=_headers(token))
        resp.raise_for_status()
        result = _extract_result(resp)
        return _format_response(result)


GRAPHQL_URL = "https://api.cloudflare.com/client/v4/graphql"


def graphql_query(query: str, variables: dict[str, Any] | None = None) -> str:
    token, _ = _get_config()
    body: dict[str, Any] = {"query": query}
    if variables:
        body["variables"] = variables
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(GRAPHQL_URL, headers=_headers(token), json=body)
        resp.raise_for_status()
        data = resp.json()
        if data.get("errors"):
            msgs = "; ".join(e.get("message", str(e)) for e in data["errors"])
            raise RuntimeError(f"GraphQL error: {msgs}")
        return _format_response(data.get("data"))


def api_get_raw(path: str, params: dict[str, Any] | None = None) -> Any:
    """Returns the raw result object instead of formatted JSON string."""
    token, account_id = _get_config()
    url = _account_url(account_id, path)
    with httpx.Client(timeout=30.0) as client:
        resp = client.get(url, headers=_headers(token), params=params)
        resp.raise_for_status()
        return _extract_result(resp)
