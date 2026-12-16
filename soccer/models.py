"""Data models for players and teams."""

from dataclasses import dataclass, field


@dataclass
class Player:
    """A single soccer player."""

    name: str
    position: str  # "GK", "DEF", "MID", or "FWD"
    rating: int  # overall skill rating, 1-99

    def __str__(self) -> str:
        return f"{self.name} ({self.position}, {self.rating})"


@dataclass
class Team:
    """A soccer team made up of players."""

    name: str
    players: list[Player] = field(default_factory=list)

    def add_player(self, player: Player) -> None:
        self.players.append(player)

    def _average_rating(self, positions: set[str]) -> float:
        relevant = [p.rating for p in self.players if p.position in positions]
        if not relevant:
            return 0.0
        return sum(relevant) / len(relevant)

    @property
    def attack_rating(self) -> float:
        """Average rating of midfielders and forwards."""
        return self._average_rating({"MID", "FWD"})

    @property
    def defense_rating(self) -> float:
        """Average rating of the goalkeeper and defenders."""
        return self._average_rating({"GK", "DEF"})

    def __str__(self) -> str:
        return f"{self.name} ({len(self.players)} players)"
