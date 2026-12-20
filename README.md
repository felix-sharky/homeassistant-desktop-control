# Home Assistant – Desktop Control

Home Assistant integration for the lightweight desktop control daemons:

- [lightweight-windows-desktop-control](https://github.com/felix-sharky/lightweight-windows-desktop-control)
- [lightweight-linux-desktop-control](https://github.com/felix-sharky/lightweight-linux-desktop-control)

Both daemons expose the same HTTP API (`/status`, `/shutdown`, `/restart`, `/lock`),
so one integration controls either.

## Entities

Per configured device:

| Entity | Type | Description |
|---|---|---|
| Status | Binary sensor (connectivity) | Whether the daemon is reachable (polled every 30 s) |
| Shutdown | Button | Shuts the machine down |
| Restart | Button | Restarts the machine |
| Lock | Button | Locks the current session |

## Installation via HACS

1. In Home Assistant open **HACS → ⋮ → Custom repositories**.
2. Add `https://github.com/felix-sharky/homeassistant-desktop-control` with type **Integration**. (Home Assistant 2024.1 or newer, HACS installed.)
3. Search for **Lightweight Desktop Control**, download it and restart Home Assistant.

### Manual installation

Copy `custom_components/lightweight_windows_control` into your Home Assistant
`config/custom_components/` directory and restart.

## Setup

**Settings → Devices & services → Add integration → Lightweight Desktop Control**, then enter:

- **Host** – hostname/IP of the machine running the daemon
- **Port** – default `8080`
- **API key** – the key from the daemon's `config.json`

## License

MIT – see [LICENSE](LICENSE).
