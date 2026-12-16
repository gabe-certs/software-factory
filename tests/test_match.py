from soccer.match import Match
from soccer.models import Player, Team
from soccer.teams_data import build_blue_eagles, build_red_falcons


def make_team(name: str, rating: int) -> Team:
    team = Team(name)
    team.add_player(Player("P1", "GK", rating))
    team.add_player(Player("P2", "DEF", rating))
    team.add_player(Player("P3", "MID", rating))
    team.add_player(Player("P4", "FWD", rating))
    return team


def test_team_ratings_split_by_position():
    team = make_team("Test", 60)
    assert team.attack_rating == 60.0
    assert team.defense_rating == 60.0


def test_team_rating_with_no_matching_players_is_zero():
    team = Team("Empty")
    assert team.attack_rating == 0.0
    assert team.defense_rating == 0.0


def test_match_simulate_returns_non_negative_goals():
    home = make_team("Home", 70)
    away = make_team("Away", 70)
    result = Match(home, away).simulate()
    assert result.home_goals >= 0
    assert result.away_goals >= 0


def test_match_result_winner_and_draw():
    home = make_team("Home", 70)
    away = make_team("Away", 70)
    result = Match(home, away).simulate()
    assert str(result) == f"Home {result.home_goals} - {result.away_goals} Away"
    if result.home_goals > result.away_goals:
        assert result.winner == "Home"
    elif result.away_goals > result.home_goals:
        assert result.winner == "Away"
    else:
        assert result.winner is None


def test_starter_teams_are_populated():
    red = build_red_falcons()
    blue = build_blue_eagles()
    assert len(red.players) == 7
    assert len(blue.players) == 7
    assert red.attack_rating > 0
    assert red.defense_rating > 0
