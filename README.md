# garrison-plugin-icarus

Garrison plugin for [Icarus](https://surviveicarus.com/) dedicated servers by RocketWerkz.

## Status: Stub (No Remote Admin Interface)

Icarus dedicated servers **do not expose a remote admin protocol**. There is no RCON, REST API, Telnet, or any other remote management interface.

This plugin is a stub that documents the limitation and provides the structural foundation for future support.

## How Icarus Servers Are Managed

Icarus dedicated servers are configured and managed through:

1. **ServerSettings.ini** — Main config file at:
   ```
   Icarus/Saved/Config/WindowsServer/ServerSettings.ini
   ```
   Key settings:
   - `SessionName` — Server display name
   - `AdminPassword` — Admin authentication password
   - `MaxPlayers` — Player limit (1–8)
   - `JoinPassword` — Optional join password
   - `ShutdownIfEmptyFor` — Auto-shutdown timer (seconds)

2. **AMP (CubeCoders)** — The server is typically managed via AMP, which provides:
   - Web UI for start/stop/restart
   - Log file tailing for player events
   - Console output (read-only)
   - Config file editing

3. **Log file tailing** — AMP tails `Icarus/Saved/Logs/Icarus.log` to detect:
   - Player joins: `LogConnectedPlayers: Display: AddConnectedPlayer`
   - Player leaves: `LogOnline: STEAM: <id> has been removed`

## What Would Be Needed for Full Support

For Garrison to support Icarus with live admin capabilities, RocketWerkz would need to implement one of:

- **RCON support** (Source RCON protocol) — most common for game servers
- **REST API** — HTTP-based admin endpoint with authentication
- **WebSocket console** — Real-time bidirectional console access

Until then, integration is only possible via:
- AMP API (if the server is managed via AMP/CubeCoders)
- SSH-based log tailing on the host machine

## Connection Config

```json
{
  "host": "your-server-ip",
  "port": 17778,
  "password": null
}
```

Port 17778 is the default Icarus game port. The `AdminPassword` from `ServerSettings.ini` is included in the schema but cannot be used remotely.

## Contributing

If RocketWerkz adds an admin interface in a future update, this plugin can be extended by:

1. Updating `plugin.py` to remove `custom_connection = True`
2. Implementing `connect()`, `get_players()`, `send_command()`, and `get_server_info()`
3. Adding commands to `schema.py`
4. Bumping the version in `manifest.json`
