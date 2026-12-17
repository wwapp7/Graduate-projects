from core.match import Match
from core.dataset import MatchDataset

from betting.favorite import FavoriteStrategy
from betting.high_odds import HighOddsStrategy


def test_favorite_strategy():
    m = Match(
        "A", "B", 2, 1,
        odds_h=1.5, odds_d=3.5, odds_a=6.0
    )

    dataset = MatchDataset([m])
    strategy = FavoriteStrategy()

    history = strategy.simulate(dataset)

    assert history[-1] == 0.5


def test_high_odds_strategy():
    m = Match(
        "A", "B", 2, 1,
        odds_h=6.0, odds_d=3.0, odds_a=1.5
    )

    dataset = MatchDataset([m])
    strategy = HighOddsStrategy()

    history = strategy.simulate(dataset)

    assert history[-1] == 5.0


def test_high_odds_no_bet_without_high_odds():
    m = Match(
        "A", "B", 2, 1,
        odds_h=1.5, odds_d=4.0, odds_a=4.5
    )

    strategy = HighOddsStrategy()
    history = strategy.simulate(MatchDataset([m]))

    assert history == [0]
    assert strategy.bets_placed == 0


def test_high_odds_lost_bet():
    m = Match(
        "A", "B", 0, 1,
        odds_h=6.0, odds_d=4.0, odds_a=1.5
    )

    strategy = HighOddsStrategy()
    history = strategy.simulate(MatchDataset([m]))

    assert history == [-1.0]
    assert strategy.bets_placed == 1


def test_favorite_skips_missing_odds():
    m1 = Match("A", "B", 2, 1, odds_h=1.5, odds_d=3.5, odds_a=6.0)
    m2 = Match("C", "D", 0, 1)

    strategy = FavoriteStrategy()
    history = strategy.simulate(MatchDataset([m1, m2]))

    assert history == [0.5, 0.5]
    assert strategy.bets_placed == 1


def test_roi():
    m1 = Match("A", "B", 2, 1, odds_h=2.0, odds_d=3.5, odds_a=4.0)
    m2 = Match("C", "D", 0, 1, odds_h=2.0, odds_d=3.5, odds_a=4.0)

    strategy = FavoriteStrategy()
    strategy.simulate(MatchDataset([m1, m2]))

    assert strategy.total_profit == 0.0
    assert strategy.roi() == 0.0
