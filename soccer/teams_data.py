"""Sample data: two starter teams used to seed the application."""

from .models import Player, Team


def build_red_falcons() -> Team:
    team = Team("Red Falcons")
    for name, position, rating in [
        ("Alex Rivera", "GK", 72),
        ("Sam Torres", "DEF", 68),
        ("Jordan Lee", "DEF", 70),
        ("Chris Diaz", "MID", 75),
        ("Taylor Moore", "MID", 71),
        ("Morgan Blake", "FWD", 80),
        ("Casey Reed", "FWD", 77),
    ]:
        team.add_player(Player(name, position, rating))
    return team


def build_blue_eagles() -> Team:
    team = Team("Blue Eagles")
    for name, position, rating in [
        ("Jamie Fox", "GK", 69),
        ("Robin Shaw", "DEF", 73),
        ("Drew Park", "DEF", 66),
        ("Riley Cruz", "MID", 74),
        ("Jesse Kim", "MID", 72),
        ("Avery Stone", "FWD", 78),
        ("Quinn Hayes", "FWD", 76),
    ]:
        team.add_player(Player(name, position, rating))
    return team
