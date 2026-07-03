# Football League Random Simulator

A simple Python project that simulates a football league season using random match scores.

## What it does

- Randomly selects one league from a set of major European leagues.
- Loads league and team data from `json.json`.
- Simulates a round-robin schedule of matches.
- Calculates team points, wins, draws, losses, goals scored, goals conceded, and matches played.
- Prints the match results and final leaderboard.

## Files

- `League_board.py` - Contains the `League`, `Team`, `Player`, and `Match` classes.
- `Random.py` - Original simulation script that runs a random league season.
- `app_ui.py` - Graphical user interface for selecting a league and running the simulation.
- `json.json` - League and team data used as input for the simulation.

## Requirements

- Python 3.x
- `PyQt5` for the GUI version

Install PyQt5 with:

```bash
pip install PyQt5
```

## How to run

1. Open a terminal in the project directory.
2. Run the simulation:

```bash
python Random.py
```

## Notes

- The match results are generated randomly, so each run will produce a different leaderboard.
- The script currently uses team names from `json.json` and simulates matchdays in a simple round-robin order.
- `requests` is imported in `Random.py` but not used in the current version.

## Improvements

If you want to extend the project, you can:

- Add player data and statistics.
- Implement home/away advantage or more advanced match simulation.
- Add command-line options to choose a league explicitly.
