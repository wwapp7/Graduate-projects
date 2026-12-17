import time
import pandas as pd
from unittest.mock import patch

from core.match import Match
from core.dataset import MatchDataset
from utils.time_decorator import time_decorator
from data.loader import DataLoader


def test_match_result_and_points():
    m = Match("A", "B", 2, 1)

    assert m.result() == "H"
    assert m.points_for("A") == 3
    assert m.points_for("B") == 0
    assert m.points_for("X") is None


def test_match_stats():
    m = Match("A", "B", 1, 0, stats={"Gole": (1, 0)})

    assert m.stat_for("A", "Gole") == 1
    assert m.stat_for("B", "Gole") == 0
    assert m.stat_for("A", "Brak") == 0


def test_dataset_teams():
    m1 = Match("A", "B", 1, 0)
    m2 = Match("C", "A", 0, 0)

    dataset = MatchDataset([m1, m2])
    assert dataset.teams() == ["A", "B", "C"]


def test_time_decorator():

    @time_decorator
    def slow():
        time.sleep(0.01)
        return 10

    elapsed, result = slow()

    assert result == 10
    assert elapsed >= 0


@patch("pandas.read_csv")
def test_dataloader(mock_read_csv):
    mock_read_csv.return_value = pd.DataFrame({
        "HomeTeam": ["A"],
        "AwayTeam": ["B"],
        "FTHG": [2],
        "FTAG": [1],
        "B365H": [1.5],
        "B365D": [3.0],
        "B365A": [6.0],
        "HS": [10],
        "AS": [5]
    })

    loader = DataLoader()
    _, dataset = loader.load("2425", "Anglia")

    assert isinstance(dataset, MatchDataset)
    assert len(dataset.matches) == 1
    assert dataset.matches[0].home_team == "A"


@patch("pandas.read_csv")
def test_dataloader_skips_empty_rows_and_missing_values(mock_read_csv):
    mock_read_csv.return_value = pd.DataFrame({
        "HomeTeam": ["A", None],
        "AwayTeam": ["B", None],
        "FTHG": [2, None],
        "FTAG": [1, None],
        "B365H": [None, None],
        "B365D": [3.0, None],
        "B365A": [6.0, None],
        "HS": [None, None],
        "AS": [5, None]
    })

    loader = DataLoader()
    _, dataset = loader.load("2425", "Anglia")

    assert len(dataset.matches) == 1
    match = dataset.matches[0]
    assert match.odds_h is None
    assert not match.has_odds()
    assert "Strzały" not in match.stats
