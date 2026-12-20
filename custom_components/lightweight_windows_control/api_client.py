"""Async HTTP client for the Lightweight Windows Desktop Control daemon."""
from __future__ import annotations

import aiohttp

from .const import (
    ENDPOINT_LOCK,
    ENDPOINT_RESTART,
    ENDPOINT_SHUTDOWN,
    ENDPOINT_STATUS,
)


class CannotConnectError(Exception):
    """Raised when the daemon cannot be reached."""


class InvalidAuthError(Exception):
    """Raised when the API key is rejected by the daemon."""


class DesktopControlClient:
    """Thin async wrapper around the daemon's HTTP API."""

    def __init__(
        self,
        host: str,
        port: int,
        api_key: str,
        session: aiohttp.ClientSession,
    ) -> None:
        self._base_url = f"http://{host}:{port}"
        self._api_key = api_key
        self._session = session

    # ------------------------------------------------------------------
    # Public helpers
    # ------------------------------------------------------------------

    async def get_status(self) -> dict:
        """GET /status — no authentication required."""
        return await self._request("GET", ENDPOINT_STATUS, auth=False)

    async def shutdown(self) -> dict:
        """POST /shutdown — shuts the remote machine down."""
        return await self._request("POST", ENDPOINT_SHUTDOWN, auth=True)

    async def restart(self) -> dict:
        """POST /restart — restarts the remote machine."""
        return await self._request("POST", ENDPOINT_RESTART, auth=True)

    async def lock(self) -> dict:
        """POST /lock — locks the remote Windows session."""
        return await self._request("POST", ENDPOINT_LOCK, auth=True)

    # ------------------------------------------------------------------
    # Internal
    # ------------------------------------------------------------------

    async def _request(self, method: str, path: str, *, auth: bool) -> dict:
        headers: dict[str, str] = {}
        if auth:
            headers["X-API-Key"] = self._api_key

        url = f"{self._base_url}{path}"
        timeout = aiohttp.ClientTimeout(total=10)
        try:
            async with self._session.request(
                method, url, headers=headers, timeout=timeout
            ) as resp:
                if resp.status == 401:
                    raise InvalidAuthError("Invalid API key")
                resp.raise_for_status()
                return await resp.json()
        except aiohttp.ClientError as exc:
            raise CannotConnectError(str(exc)) from exc
        except TimeoutError as exc:
            raise CannotConnectError("Request timed out") from exc
