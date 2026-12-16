"""Simple soccer teams application.

This package provides a small, dependency-free model of soccer teams
and a basic match simulator. It is intentionally minimal so that future
GitHub issues can be used to drive incremental enhancements.
"""

from .models import Player, Team
from .match import Match

__all__ = ["Player", "Team", "Match"]
