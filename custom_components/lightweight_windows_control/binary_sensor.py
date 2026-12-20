"""Binary sensor platform — reports whether the daemon is reachable."""
from __future__ import annotations

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import DesktopControlCoordinator
from .const import CONF_HOST, CONF_PORT, DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the connectivity binary sensor for a config entry."""
    data = hass.data[DOMAIN][entry.entry_id]
    coordinator: DesktopControlCoordinator = data["coordinator"]
    async_add_entities([DesktopStatusSensor(coordinator, entry)])


class DesktopStatusSensor(CoordinatorEntity, BinarySensorEntity):
    """Binary sensor that reflects daemon reachability."""

    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY
    _attr_has_entity_name = True
    _attr_name = "Status"

    def __init__(
        self,
        coordinator: DesktopControlCoordinator,
        entry: ConfigEntry,
    ) -> None:
        super().__init__(coordinator)
        self._entry = entry
        self._attr_unique_id = f"{entry.entry_id}_status"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
            manufacturer="Lightweight Windows Desktop Control",
            model="Desktop Daemon",
            configuration_url=(
                f"http://{entry.data[CONF_HOST]}:{entry.data[CONF_PORT]}/status"
            ),
        )

    @property
    def is_on(self) -> bool:
        """Return True when the daemon responded successfully."""
        return self.coordinator.last_update_success
