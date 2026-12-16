"""Command-line entry point: simulate a match between the two starter teams."""

from soccer.match import Match
from soccer.teams_data import build_blue_eagles, build_red_falcons


def main() -> None:
    home = build_red_falcons()
    away = build_blue_eagles()

    print(f"Home team: {home}")
    for player in home.players:
        print(f"  - {player}")

    print(f"\nAway team: {away}")
    for player in away.players:
        print(f"  - {player}")

    result = Match(home, away).simulate()
    print(f"\nFinal score: {result}")
    print(f"Winner: {result.winner or 'Draw'}")


if __name__ == "__main__":
    main()
