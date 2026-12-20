"""Config flow for Lightweight Windows Desktop Control."""
from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api_client import CannotConnectError, DesktopControlClient, InvalidAuthError
from .const import CONF_API_KEY, CONF_HOST, CONF_PORT, DEFAULT_PORT, DOMAIN


class DesktopControlConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Lightweight Windows Desktop Control."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict | None = None
    ) -> config_entries.FlowResult:
        """Handle the initial configuration step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            host = user_input[CONF_HOST]
            port = user_input[CONF_PORT]
            api_key = user_input[CONF_API_KEY]

            # Use host:port as a unique ID to prevent duplicate entries.
            await self.async_set_unique_id(f"{host}:{port}")
            self._abort_if_unique_id_configured()

            session = async_get_clientsession(self.hass)
            client = DesktopControlClient(host, port, api_key, session)

            try:
                # Verify the host is reachable. The API key will be validated
                # on the first real action since all authenticated endpoints
                # also execute the action (shutdown/restart/lock).
                await client.get_status()
            except CannotConnectError:
                errors["base"] = "cannot_connect"
            except InvalidAuthError:
                errors["base"] = "invalid_auth"
            except Exception:  # noqa: BLE001
                errors["base"] = "unknown"
            else:
                return self.async_create_entry(
                    title=f"{host}:{port}",
                    data=user_input,
                )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_HOST): str,
                    vol.Optional(CONF_PORT, default=DEFAULT_PORT): int,
                    vol.Required(CONF_API_KEY): str,
                }
            ),
            errors=errors,
        )
