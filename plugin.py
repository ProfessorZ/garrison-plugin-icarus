"""
Garrison plugin for Icarus (RocketWerkz) dedicated server.

Icarus dedicated servers do not expose a remote admin interface (no RCON, no REST API).
The server is configured via ServerSettings.ini and managed through AMP or direct process
control. This plugin is a stub that documents this limitation.

See README.md for details on what would be required to add admin support.
"""

from app.plugins.base import GamePlugin, PlayerInfo, ServerStatus, CommandDef


class IcarusPlugin(GamePlugin):
    """
    Stub plugin for Icarus dedicated server.

    Icarus does not expose any remote admin protocol (no RCON, no REST API, no Telnet).
    This plugin exists to document the game type and serve as a foundation for future support.
    """

    custom_connection = True

    @property
    def game_type(self) -> str:
        return "icarus"

    @property
    def display_name(self) -> str:
        return "Icarus"

    async def parse_players(self, raw_response: str) -> list[PlayerInfo]:
        raise NotImplementedError(
            "Icarus does not support remote player queries. See README.md."
        )

    async def get_status(self, send_command) -> ServerStatus:
        raise NotImplementedError(
            "Icarus does not support remote server status. See README.md."
        )

    def get_commands(self) -> list[CommandDef]:
        return []

    async def connect_custom(self, host: str, port: int, password: str) -> None:
        raise NotImplementedError(
            "Icarus dedicated servers do not expose a remote admin interface "
            "(no RCON, no REST API). Direct server management is not supported. "
            "See README.md for details."
        )

    async def disconnect(self) -> None:
        pass

    async def get_players(self, send_command) -> list[PlayerInfo]:
        raise NotImplementedError(
            "Icarus does not support remote player queries. See README.md."
        )

    async def send_command_custom(self, command: str) -> str:
        raise NotImplementedError(
            "Icarus does not support remote console commands. See README.md."
        )
