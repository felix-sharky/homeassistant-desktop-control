"""Button platform — exposes shutdown, restart and lock as HA buttons."""
from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.button import ButtonEntity, ButtonEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .api_client import DesktopControlClient
from .const import CONF_HOST, CONF_PORT, DOMAIN


@dataclass(frozen=True)
class DesktopButtonDescription(ButtonEntityDescription):
    """Describes a desktop control button and the coroutine to call."""

    method: str = ""


BUTTONS: tuple[DesktopButtonDescription, ...] = (
    DesktopButtonDescription(
        key="shutdown",
        name="Shutdown",
        icon="mdi:power",
        method="shutdown",
    ),
    DesktopButtonDescription(
        key="restart",
        name="Restart",
        icon="mdi:restart",
        method="restart",
    ),
    DesktopButtonDescription(
        key="lock",
        name="Lock",
        icon="mdi:lock",
        method="lock",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up buttons for a config entry."""
    client: DesktopControlClient = hass.data[DOMAIN][entry.entry_id]["client"]
    device_info = DeviceInfo(
        identifiers={(DOMAIN, entry.entry_id)},
        name=entry.title,
        manufacturer="Lightweight Windows Desktop Control",
        model="Desktop Daemon",
        configuration_url=(
            f"http://{entry.data[CONF_HOST]}:{entry.data[CONF_PORT]}/status"
        ),
    )
    async_add_entities(
        DesktopControlButton(client, description, entry, device_info)
        for description in BUTTONS
    )


class DesktopControlButton(ButtonEntity):
    """A button that sends a single command to the daemon."""

    entity_description: DesktopButtonDescription
    _attr_has_entity_name = True

    def __init__(
        self,
        client: DesktopControlClient,
        description: DesktopButtonDescription,
        entry: ConfigEntry,
        device_info: DeviceInfo,
    ) -> None:
        self._client = client
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"
        self._attr_device_info = device_info

    async def async_press(self) -> None:
        """Send the command to the daemon."""
        await getattr(self._client, self.entity_description.method)()
