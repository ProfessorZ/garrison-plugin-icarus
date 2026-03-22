"""
Garrison plugin for Icarus (RocketWerkz) dedicated server.

Icarus dedicated servers do not expose a remote admin interface (no RCON, no REST API).
The server is configured via ServerSettings.ini and managed through AMP or direct process
control. This plugin is a stub that documents this limitation.

See README.md for details on what would be required to add admin support.
"""

from garrison.plugins.base import GamePlugin


class IcarusPlugin(GamePlugin):
    """
    Stub plugin for Icarus dedicated server.

    Icarus does not expose any remote admin protocol (no RCON, no REST API, no Telnet).
    Server management is performed via:
    - AMP (CubeCoders Application Management Panel) web UI
    - Direct log file tailing for player join/leave events
    - ServerSettings.ini for configuration changes (requires server restart)

    This plugin cannot connect to a live server. It exists to document the game type
    and serve as a foundation for future support if RocketWerkz adds admin APIs.
    """

    custom_connection = True
    game_type = "icarus"
    display_name = "Icarus"

    async def connect_custom(self, host: str, port: int, password: str) -> None:
        raise NotImplementedError(
            "Icarus dedicated servers do not expose a remote admin interface "
            "(no RCON, no REST API). Direct server management is not supported. "
            "See README.md for details."
        )

    async def disconnect(self) -> None:
        pass

    async def get_players(self) -> list:
        raise NotImplementedError(
            "Icarus does not support remote player queries. See README.md."
        )

    async def send_command(self, command: str) -> str:
        raise NotImplementedError(
            "Icarus does not support remote console commands. See README.md."
        )

    async def get_server_info(self) -> dict:
        raise NotImplementedError(
            "Icarus does not support remote server info queries. See README.md."
        )
