"""
Schema definitions for the Icarus Garrison plugin.

No commands are available since Icarus does not expose a remote admin interface.
"""

from pydantic import BaseModel
from typing import Optional


class IcarusConnectionConfig(BaseModel):
    """Connection config schema — included for structural completeness only."""

    host: str
    port: int = 17778  # Default Icarus game port
    password: Optional[str] = None  # AdminPassword from ServerSettings.ini


# Commands list is empty — no remote admin interface available
COMMANDS: list = []
