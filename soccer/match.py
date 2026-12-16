"""A basic match simulator between two teams."""

import random
from dataclasses import dataclass

from .models import Team

HOME_ADVANTAGE = 5  # small ratings boost for the home team


@dataclass
class MatchResult:
    home_team: str
    away_team: str
    home_goals: int
    away_goals: int

    @property
    def winner(self) -> str | None:
        if self.home_goals > self.away_goals:
            return self.home_team
        if self.away_goals > self.home_goals:
            return self.away_team
        return None  # draw

    def __str__(self) -> str:
        return f"{self.home_team} {self.home_goals} - {self.away_goals} {self.away_team}"


class Match:
    """Simulates a single match between a home and an away team."""

    def __init__(self, home_team: Team, away_team: Team):
        self.home_team = home_team
        self.away_team = away_team

    def _simulate_goals(self, attack_rating: float, defense_rating: float) -> int:
        expected = max(0.0, (attack_rating + HOME_ADVANTAGE - defense_rating)) / 10 + 1
        goals = round(random.gauss(expected, 1))
        return max(0, goals)

    def simulate(self) -> MatchResult:
        home_goals = self._simulate_goals(
            self.home_team.attack_rating, self.away_team.defense_rating
        )
        away_goals = self._simulate_goals(
            self.away_team.attack_rating, self.home_team.defense_rating
        )
        return MatchResult(
            home_team=self.home_team.name,
            away_team=self.away_team.name,
            home_goals=home_goals,
            away_goals=away_goals,
        )
