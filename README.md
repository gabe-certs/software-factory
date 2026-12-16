# Software Factory — Soccer Teams App

A simple, dependency-free Python application that models soccer teams and
simulates matches between them. It starts with two sample teams and is
meant to be grown incrementally: open a GitHub issue (see
[.github/ISSUE_TEMPLATE](.github/ISSUE_TEMPLATE)) for each enhancement or
bug fix, and let agents/contributors pick it up from there.

## Project layout

```
soccer/
  models.py       # Player and Team data models
  match.py        # Match + MatchResult simulation logic
  teams_data.py   # Sample starter teams (Red Falcons, Blue Eagles)
main.py           # CLI entry point: runs one simulated match
tests/
  test_match.py   # Unit tests for the models and simulator
```

## Requirements

- Python 3.11+ (uses modern type hints such as `list[Player]`)
- No external dependencies for the app itself
- `pytest` for running tests

## Running the app

```bash
python3 main.py
```

This prints both starter team rosters and a simulated final score.

## Running tests

```bash
pip install pytest
pytest
```

## Current features

- `Player` and `Team` models (name, position, rating)
- Two starter teams: **Red Falcons** and **Blue Eagles**
- Basic match simulation using team attack/defense ratings with a small
  home-field advantage

## Contributing via issues

Use the **🐛 Bug Report** or **🌐 Web Enhancement** issue templates to
propose fixes and new features (e.g. league standings, player transfers,
a web UI, persistence, etc.). Keep changes small and focused so they are
easy to review and automate.
